"""Serendipity t-027 overlay runtime: shared torch, hash lock, no text-venv changes."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import comfy_speech_runtime as runtime

FREEZE = "torch==2.15.0+cu132\ntorchvision==0.29.2+cu132\nnumpy==2.3.4\ntransformers==4.57.1\n"


def wheel(name, version, tag="py3-none-any", host="files.pythonhosted.org"):
    return {"is_direct": False, "is_yanked": False,
            "metadata": {"name": name, "version": version},
            "download_info": {"url": f"https://{host}/p/{name}-{version}-{tag}.whl",
                              "archive_info": {"hashes": {"sha256": "a" * 64}}}}


def report(*rows):
    return {"version": "1", "install": list(rows), "environment": {
        "python_full_version": "3.13.7", "implementation_name": "cpython",
        "sys_platform": "win32", "platform_machine": "AMD64"}}


def test_embedded_requirements_match_pinned_blob_and_drop_whisper():
    lines = runtime.speech_requirements("torchaudio>=2.9.1")
    assert "torchaudio>=2.9.1" in lines
    assert not any("whisper" in line for line in lines)
    assert "transformers==4.57.3" in lines


def test_torchaudio_pin_follows_shared_torch_build():
    installed = runtime.parse_freeze(FREEZE)
    assert runtime.torchaudio_pin(installed) == ("torchaudio>=2.9.1", "cu132")
    assert runtime.torchaudio_pin(installed, "2.11.1+cu132") == ("torchaudio==2.11.1+cu132", "cu132")
    with pytest.raises(ValueError):
        runtime.torchaudio_pin(installed, "2.11.1+cu128")
    with pytest.raises(ValueError):
        runtime.parse_freeze("torch @ file:///D:/wheel.whl\n")


def test_constraints_hold_everything_and_never_release_shared_packages():
    installed = runtime.parse_freeze(FREEZE)
    text = runtime.constraints(installed)
    assert "torch==2.15.0+cu132" in text and "transformers" not in text
    with pytest.raises(ValueError):
        runtime.constraints(installed, ["numpy"])


def test_overlay_lock_lists_additions_and_refuses_shadowing():
    installed = runtime.parse_freeze(FREEZE + "tokenizers==0.24.0\nhuggingface-hub==1.4.0\nscipy==1.17.0\n")
    audio = wheel("torchaudio", "2.11.1+cu132", "cp313-cp313-win_amd64", "download-r2.pytorch.org")
    pinned = wheel("transformers", "4.57.3")
    lock, detail = runtime.overlay_lock(report(audio, pinned, wheel("librosa", "0.11.0"),
                                               wheel("tokenizers", "0.22.1", "cp39-abi3-win_amd64"),
                                               wheel("huggingface_hub", "0.36.0")), installed)
    assert "librosa==0.11.0 --hash=sha256:" in lock
    assert detail["added"] == ["librosa==0.11.0", "torchaudio==2.11.1+cu132"]
    assert detail["replaced"] == ["huggingface-hub 1.4.0 -> 0.36.0 (speech only)",
                                  "tokenizers 0.24.0 -> 0.22.1 (speech only)",
                                  "transformers 4.57.1 -> 4.57.3 (speech only)"]
    with pytest.raises(ValueError, match="without --allow-upgrade"):
        runtime.overlay_lock(report(audio, pinned, wheel("scipy", "1.18.0", "cp313-cp313-win_amd64")),
                             installed)
    with pytest.raises(ValueError, match="did not pin transformers"):
        runtime.overlay_lock(report(audio, wheel("transformers", "4.58.0")), installed)
    with pytest.raises(ValueError, match="shadow"):
        runtime.overlay_lock(report(audio, pinned, wheel("numpy", "2.4.0", "cp313-cp313-win_amd64")),
                             installed)


def test_constraints_release_the_speech_only_packages():
    installed = runtime.parse_freeze(FREEZE + "tokenizers==0.24.0\nhuggingface-hub==1.4.0\n")
    text = runtime.constraints(installed)
    assert "tokenizers" not in text and "huggingface-hub" not in text and "numpy==2.3.4" in text


def test_commands_never_install_into_the_text_venv():
    dry = runtime.dependency_command("py", "req.txt", "c.txt", "cu132", "r.json")
    assert "--dry-run" in dry and "--target" not in dry
    install = runtime.install_command("py", "D:/x/site-overlay", "lock.txt", "cu132")
    assert install[install.index("--target") + 1] == "D:/x/site-overlay"
    assert {"--no-deps", "--require-hashes", "--only-binary=:all:"} <= set(install)


def test_speech_env_is_offline_and_drops_tokens():
    env = runtime.speech_env("D:/o", {"PATH": "p", "KR_RELAY_TOKEN": "secret", "HF_TOKEN": "t"})
    assert env["HF_HUB_OFFLINE"] == "1" and env["PYTHONPATH"] == "D:/o"
    assert "KR_RELAY_TOKEN" not in env and "HF_TOKEN" not in env


def test_check_dependencies_writes_lock_from_a_compatible_resolution(tmp_path):
    audio = wheel("torchaudio", "2.11.1+cu132", "cp313-cp313-win_amd64", "download-r2.pytorch.org")

    class Done:
        def __init__(self, stdout="", returncode=0):
            self.stdout, self.stderr, self.returncode = stdout, "", returncode

    def run(cmd, **kwargs):
        if "list" in cmd:
            return Done(FREEZE)
        Path(cmd[cmd.index("--report") + 1]).write_text(
            json.dumps(report(audio, wheel("transformers", "4.57.3"))), encoding="utf-8")
        return Done()

    summary = runtime.check_dependencies(tmp_path, run=run)
    assert summary["compatible"] and summary["added"] == ["torchaudio==2.11.1+cu132"]
    folder = tmp_path / summary["resolution"]
    assert (folder / "overlay-lock.txt").is_file()
    assert "openai-whisper" not in (folder / "speech-requirements.txt").read_text()


def test_plan_mode_touches_nothing(capsys):
    assert runtime.main([]) == 0
    assert json.loads(capsys.readouterr().out)["textVenvModified"] is False


def test_overlay_lock_refuses_cpu_only_torchaudio():
    installed = runtime.parse_freeze(FREEZE)
    cpu = wheel("torchaudio", "2.11.1", "cp313-cp313-win_amd64")
    with pytest.raises(ValueError, match="CUDA"):
        runtime.overlay_lock(report(cpu), installed)


def test_stage_keeps_an_earlier_overlay_of_ours_and_installs_the_new_lock(tmp_path, monkeypatch):
    import hashlib
    import stage_comfy_text

    root = tmp_path / "speech"
    node = root / "custom_nodes/ComfyUI-QwenTTS"
    overlay = root / "site-overlay"
    node.mkdir(parents=True)
    (node / "requirements.txt").write_bytes(runtime.NODE_REQUIREMENTS)
    overlay.mkdir()
    (overlay / ".kr-overlay-receipt.json").write_text(json.dumps({"lockSha256": "old", "resolution": "speech-resolution-a"}))
    receipts = tmp_path / "receipts"
    folder = receipts / "speech-resolution-b"
    folder.mkdir(parents=True)
    lock = "transformers==4.57.3 --hash=sha256:" + "a" * 64 + "\n"
    (folder / "overlay-lock.txt").write_text(lock)
    (folder / "summary.json").write_text(json.dumps({
        "compatible": True, "torch": "2.15.0+cu132", "lockSha256": hashlib.sha256(lock.encode()).hexdigest()}))
    monkeypatch.setattr(runtime, "ROOT", root)
    monkeypatch.setattr(runtime, "NODE_DIR", node)
    monkeypatch.setattr(runtime, "OVERLAY", overlay)
    monkeypatch.setattr(runtime, "RESERVE", 0)
    monkeypatch.setattr(stage_comfy_text, "stage_source", lambda *a: "already pinned")
    monkeypatch.setattr(runtime, "import_check", lambda *a: {"transformers": "4.57.3"})

    class Done:
        def __init__(self, stdout=""):
            self.stdout, self.stderr, self.returncode = stdout, "", 0

    def run(cmd, **kwargs):
        if "list" in cmd:
            return Done(FREEZE)
        if "--target" in cmd:
            Path(cmd[cmd.index("--target") + 1]).mkdir(parents=True)
        return Done()

    result = runtime.stage(receipts, "speech-resolution-b", "test", python="py", run=run)
    assert result["overlay"] == "installed"
    assert (root / "site-overlay.previous-speech-resolution-a" / ".kr-overlay-receipt.json").is_file()
    assert json.loads((overlay / ".kr-overlay-receipt.json").read_text())["resolution"] == "speech-resolution-b"


def test_latest_resolution_skips_incompatible_and_picks_newest(tmp_path):
    import os
    for name, ok, when in (("speech-resolution-a", True, 100), ("speech-resolution-b", False, 300),
                           ("speech-resolution-c", True, 200)):
        folder = tmp_path / name
        folder.mkdir()
        (folder / "summary.json").write_text(json.dumps({"compatible": ok}))
        os.utime(folder / "summary.json", (when, when))
    assert runtime.latest_resolution(tmp_path) == "speech-resolution-c"
    assert runtime.latest_resolution(tmp_path / "missing") is None
