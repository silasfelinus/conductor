from contextlib import contextmanager
import hashlib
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
