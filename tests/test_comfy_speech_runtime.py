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
    assert "transformers>=4.57.0" in lines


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
    text = runtime.constraints(installed, ["transformers"])
    assert "torch==2.15.0+cu132" in text and "transformers" not in text
    with pytest.raises(ValueError):
        runtime.constraints(installed, ["numpy"])


def test_overlay_lock_lists_additions_and_refuses_shadowing():
    installed = runtime.parse_freeze(FREEZE)
    audio = wheel("torchaudio", "2.11.1+cu132", "cp313-cp313-win_amd64", "download-r2.pytorch.org")
    lock, detail = runtime.overlay_lock(report(audio, wheel("librosa", "0.11.0")), installed)
    assert "librosa==0.11.0 --hash=sha256:" in lock
    assert detail["added"] == ["librosa==0.11.0", "torchaudio==2.11.1+cu132"]
    with pytest.raises(ValueError, match="without --allow-upgrade"):
        runtime.overlay_lock(report(audio, wheel("transformers", "4.58.0")), installed)
    _, detail = runtime.overlay_lock(report(audio, wheel("transformers", "4.58.0")), installed,
                                     ["transformers"])
    assert detail["upgraded"] == ["transformers 4.57.1 -> 4.58.0"]
    with pytest.raises(ValueError, match="shadow"):
        runtime.overlay_lock(report(audio, wheel("numpy", "2.4.0", "cp313-cp313-win_amd64")),
                             installed, ["transformers"])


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
        Path(cmd[cmd.index("--report") + 1]).write_text(json.dumps(report(audio)), encoding="utf-8")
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
