from contextlib import contextmanager
import hashlib
from io import BytesIO
from pathlib import Path
import sys
import threading

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import relay_language_download as lane  # noqa: E402

TOKEN = "a1234567-1234-4123-8123-123456789abc"
MANIFEST = {"kind": "gguf"}
RECEIPT = {"kind": "gguf", "digest": "a" * 64}


@contextmanager
def acquired():
    yield True


@contextmanager
def busy():
    yield False


def test_capabilities_are_explicit_and_windows_only():
    assert lane.configured_capabilities({}, "win32") == []
    env = {"KR_LANGUAGE_DOWNLOAD_CAPABILITIES": "gguf,ollama"}
    assert lane.configured_capabilities(env, "linux") == []
    assert lane.configured_capabilities(env, "win32") == ["gguf", "ollama"]
    with pytest.raises(ValueError):
        lane.configured_capabilities({"KR_LANGUAGE_DOWNLOAD_CAPABILITIES": "art"}, "win32")


def fake_api(calls, fail_at=None):
    def api(body):
        calls.append(body)
        if body["operation"] == fail_at:
            return 409, {"success": False}
        if body["operation"] == "claim":
            return 200, {"success": True, "data": {"request": {
                "id": 5, "leaseToken": TOKEN, "manifest": MANIFEST,
            }}}
        return 200, {"success": True}
    return api


def test_disabled_or_locked_lane_does_not_claim():
    calls = []
    assert not lane.process_one(fake_api(calls), [], lambda _: None, lock=acquired)
    assert not lane.process_one(fake_api(calls), ["gguf"], lambda _: None, lock=busy)
    assert calls == []


def test_claim_heartbeat_download_completion():
    calls = []
    assert lane.process_one(fake_api(calls), ["gguf"], lambda _: None,
                            download=lambda _: RECEIPT, lock=acquired)
    assert [row["operation"] for row in calls] == ["claim", "heartbeat", "heartbeat", "complete"]
    assert calls[-1] == {"operation": "complete", "id": 5, "leaseToken": TOKEN,
                         "receipt": RECEIPT}


def test_lease_rejected_before_download():
    calls = []

    def download(_):
        pytest.fail("must not download after lease loss")

    assert lane.process_one(fake_api(calls, "heartbeat"), ["gguf"], lambda _: None,
                            download=download, lock=acquired)
    assert [row["operation"] for row in calls] == ["claim", "heartbeat"]


def test_completion_loss_is_not_failure():
    calls = []
    assert lane.process_one(fake_api(calls, "complete"), ["gguf"], lambda _: None,
                            download=lambda _: RECEIPT, lock=acquired)
    assert not any(row["operation"] == "fail" for row in calls)


def test_local_failure_reports_without_exception_details():
    calls = []
    logs = []

    def download(_):
        raise RuntimeError("private test detail")

    assert lane.process_one(fake_api(calls), ["gguf"], logs.append,
                            download=download, lock=acquired)
    assert calls[-1] == {"operation": "fail", "id": 5, "leaseToken": TOKEN}
    assert not any("private test detail" in line for line in logs)


def test_heartbeat_runs_during_download():
    calls = []
    renewed = threading.Event()

    def api(body):
        calls.append(body)
        if len(calls) >= 2:
            renewed.set()
        return 200, {"success": True}

    with lane.Heartbeat(api, {"id": 5, "leaseToken": TOKEN}, interval=0.01):
        assert renewed.wait(2)
    assert len(calls) >= 2


def test_local_ollama_root_requires_matching_manifest(tmp_path):
    manifest = tmp_path / "manifests/registry.ollama.ai/library/qwen3/4b"
    manifest.parent.mkdir(parents=True)
    manifest.write_bytes(b"manifest")
    digest = hashlib.sha256(b"manifest").hexdigest()

    def request(_):
        return {"models": [{"name": "qwen3:4b", "digest": digest}]}

    lane.verify_ollama_root(tmp_path, request)
    manifest.write_bytes(b"wrong")
    with pytest.raises(RuntimeError, match="corroborate"):
        lane.verify_ollama_root(tmp_path, request)


def test_requested_ollama_manifest_must_be_on_d_store(tmp_path):
    first = tmp_path / "manifests/registry.ollama.ai/library/qwen3/4b"
    first.parent.mkdir(parents=True)
    first.write_bytes(b"unrelated")
    first_digest = hashlib.sha256(b"unrelated").hexdigest()
    digest = hashlib.sha256(b"target").hexdigest()
    spec = lane.ollama.LibrarySpec("qwen3:8b", digest, 100, "apache-2.0", "Q4_K_M")

    def request(_):
        return {"models": [
            {"name": "qwen3:4b", "digest": first_digest},
            {"name": spec.tag, "digest": digest},
        ]}

    lane.verify_ollama_root(tmp_path, request)
    with pytest.raises(RuntimeError, match="corroborate"):
        lane.verify_ollama_root(tmp_path, request, expected=spec)
    (first.parent / "8b").write_bytes(b"target")
    lane.verify_ollama_root(tmp_path, request, expected=spec)


def test_real_gguf_staging_through_worker(tmp_path, monkeypatch):
    payload = b"GGUF" + (3).to_bytes(4, "little") + bytes(16) + b"fixture"
    digest = hashlib.sha256(payload).hexdigest()
    manifest = {
        "kind": "gguf", "repo": "owner/model", "revision": "b" * 40,
        "filename": "model-Q4_K_M.gguf", "digest": digest,
        "sizeBytes": len(payload), "licenseId": "apache-2.0",
        "quantization": "Q4_K_M",
    }
    monkeypatch.setattr(lane.gguf, "MODEL_ROOT", tmp_path)
    monkeypatch.setattr(lane.gguf, "RESERVE_BYTES", 0)
    downloads = []

    def fetch(spec):
        def source():
            downloads.append(spec.url)
            return BytesIO(payload)
        return lane.gguf.stage_gguf(spec, source, tmp_path)

    monkeypatch.setattr(lane.gguf, "download_gguf", fetch)
    calls = []

    def api(body):
        calls.append(body)
        if body["operation"] == "claim":
            return 200, {"success": True, "data": {"request": {
                "id": 5, "leaseToken": TOKEN, "manifest": manifest,
            }}}
        return 200, {"success": True}

    for _ in range(2):
        assert lane.process_one(api, ["gguf"], lambda _: None, lock=acquired)
        assert calls[-1] == {
            "operation": "complete", "id": 5, "leaseToken": TOKEN,
            "receipt": {"kind": "gguf", "digest": digest,
                        "sizeBytes": len(payload),
                        "path": (tmp_path / f"{digest}.gguf").as_posix()},
        }
    assert len(downloads) == 1
    assert (tmp_path / f"{digest}.gguf").read_bytes() == payload


def test_real_ollama_adapter_through_worker(tmp_path, monkeypatch):
    manifest_path = tmp_path / "manifests/registry.ollama.ai/library/qwen3/4b"
    manifest_path.parent.mkdir(parents=True)
    manifest_path.write_bytes(b"registry manifest")
    digest = hashlib.sha256(b"registry manifest").hexdigest()
    manifest = {
        "kind": "ollama", "tag": "qwen3:4b", "digest": digest,
        "sizeBytes": 100, "licenseId": "apache-2.0", "quantization": "Q4_K_M",
    }
    row = {"name": manifest["tag"], "digest": digest, "size": 100,
           "details": {"format": "gguf", "quantization_level": "Q4_K_M"}}

    def local_request(path):
        assert path == "/api/tags"
        return {"models": [row]}

    original_verify = lane.verify_ollama_root
    original_pull = lane.ollama.pull_library_model

    def verify(*, expected=None):
        return original_verify(tmp_path, local_request, expected=expected)

    def pull(spec):
        return original_pull(spec, request=local_request, root=tmp_path)

    monkeypatch.setattr(lane, "verify_ollama_root", verify)
    monkeypatch.setattr(lane.ollama, "pull_library_model", pull)
    calls = []

    def api(body):
        calls.append(body)
        if body["operation"] == "claim":
            return 200, {"success": True, "data": {"request": {
                "id": 5, "leaseToken": TOKEN, "manifest": manifest,
            }}}
        return 200, {"success": True}

    assert lane.process_one(api, ["ollama"], lambda _: None, lock=acquired)
    assert calls[-1]["receipt"] == {
        "kind": "ollama", "tag": manifest["tag"], "digest": digest,
        "sizeBytes": 100, "quantization": "Q4_K_M",
    }


def test_background_failure_at_exit_withholds_receipt(monkeypatch):
    class FailedAtExit(lane.Heartbeat):
        def __exit__(self, *args):
            super().__exit__(*args)
            self.lost.set()

    monkeypatch.setattr(lane, "Heartbeat", FailedAtExit)
    calls = []
    assert lane.process_one(fake_api(calls), ["gguf"], lambda _: None,
                            download=lambda _: RECEIPT, lock=acquired)
    assert [row["operation"] for row in calls] == ["claim", "heartbeat"]


def test_hf_co_manifest_corroborates_d_store_but_not_a_target(tmp_path):
    tag = "hf.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF:Q4_K_M"
    manifest = tmp_path / "manifests/hf.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF/Q4_K_M"
    manifest.parent.mkdir(parents=True)
    manifest.write_bytes(b"hf manifest")
    digest = hashlib.sha256(b"hf manifest").hexdigest()

    def request(_):
        return {"models": [{"name": tag, "digest": digest}]}

    lane.verify_ollama_root(tmp_path, request)
    spec = lane.ollama.LibrarySpec("qwen3:4b", digest, 100, "apache-2.0", "Q4_K_M")
    with pytest.raises(RuntimeError, match="corroborate"):
        lane.verify_ollama_root(tmp_path, request, expected=spec)
    manifest.write_bytes(b"other")
    with pytest.raises(RuntimeError, match="corroborate"):
        lane.verify_ollama_root(tmp_path, request)


@pytest.mark.parametrize("tag", [
    "hf.co/../evil:latest",
    "hf.co/owner/repo/extra:tag",
    "example.com/owner/repo:tag",
    "hf.co/owner/repo",
])
def test_unrecognised_hf_tags_do_not_corroborate(tmp_path, tag):
    def request(_):
        return {"models": [{"name": tag, "digest": "a" * 64}]}

    with pytest.raises(RuntimeError, match="corroborate"):
        lane.verify_ollama_root(tmp_path, request)


def test_failure_reason_logs_fixed_messages_or_class_only():
    assert lane.failure_reason(ValueError("unapproved GGUF download destination")) == (
        "unapproved GGUF download destination"
    )
    leaky = OSError("https://huggingface.co/x?token=secret failed")
    assert lane.failure_reason(leaky) == "OSError"


def test_safe_reasons_match_fixed_raise_messages():
    import re
    root = Path(lane.__file__).parent
    source = "".join(
        (root / name).read_text(encoding="utf-8")
        for name in ("relay_language_download.py", "language_model_download.py", "ollama_model_download.py")
    )
    assert lane.SAFE_REASONS == set(re.findall(r'raise \w+\("([^"]+)"\)', source))


def test_failed_download_logs_safe_reason():
    logs = []
    calls = []

    def api(body):
        calls.append(body["operation"])
        if body["operation"] == "claim":
            return 200, {"success": True, "data": {"request": {
                "id": 9, "leaseToken": TOKEN, "manifest": {"kind": "gguf"},
            }}}
        return 200, {"success": True}

    def download(_):
        raise ValueError("unapproved GGUF download destination")

    @contextmanager
    def lock():
        yield True

    assert lane.process_one(api, ["gguf"], logs.append, download=download, lock=lock)
    assert calls[-1] == "fail"
    assert logs == ["language download 9: download or verification failed (unapproved GGUF download destination)"]
