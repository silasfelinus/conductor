import json
from pathlib import Path
import subprocess
import sys
import zipfile

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import install_comfy_text_dependencies as installer  # noqa: E402

LOCK = "example==1.2.3 --hash=sha256:" + "a" * 64 + "\n"


def test_install_command_is_offline_and_locked(tmp_path):
    run = tmp_path / "dependency-resolution-test"
    command = installer.install_command(tmp_path, run)
    assert command[0] == str(tmp_path / "venv/Scripts/python.exe")
    assert "--no-index" in command
    assert "--no-deps" in command
    assert "--require-hashes" in command
    assert "--only-binary=:all:" in command
    assert "--index-url" not in command
    assert str(run / "requirements.lock") in command


def test_inventory_must_match_locked_versions():
    expected = installer.locked_versions(LOCK)
    assert expected == {"example": "1.2.3"}
    installer.verify_packages({"example": "1.2.3", "pip": "25.0"}, expected)
    with pytest.raises(ValueError, match="versions"):
        installer.verify_packages({"example": "2.0"}, expected)
    with pytest.raises(ValueError, match="unexpected"):
        installer.verify_packages({"example": "1.2.3", "other": "1"}, expected)
    with pytest.raises(ValueError, match="ambiguous"):
        installer.package_versions([
            {"name": "x_y", "version": "1"},
            {"name": "x-y", "version": "2"},
        ])


def test_expanded_budget(tmp_path, monkeypatch):
    with zipfile.ZipFile(tmp_path / "example.whl", "w") as archive:
        archive.writestr("payload", b"example")
    rows = [{"filename": "example.whl"}]
    assert installer.expanded_bytes(tmp_path, rows) == 7
    monkeypatch.setattr(installer, "MAX_EXPANDED", 5)
    with pytest.raises(ValueError, match="budget"):
        installer.expanded_bytes(tmp_path, rows)


@pytest.fixture
def setup(tmp_path, monkeypatch):
    (tmp_path / "venv").mkdir()
    run = tmp_path / "dependency-resolution-test"
    run.mkdir()
    (run / "wheelhouse").mkdir()
    monkeypatch.setattr(installer, "inspect",
                        lambda *_: (run, [], LOCK, 5, 10, {}))
    monkeypatch.setattr(installer, "verify_wheelhouse", lambda *_: 5)
    monkeypatch.setattr(installer, "RESERVE", 0)
    return tmp_path, run


def test_install_receipt_only_after_check(setup):
    root, run = setup
    calls = []
    installed = False

    def runner(command, **_):
        nonlocal installed
        calls.append(command)
        if "install" in command:
            installed = True
        data = [{"name": "pip", "version": "25.0"}]
        if installed:
            data.append({"name": "example", "version": "1.2.3"})
        return subprocess.CompletedProcess(command, 0, stdout=json.dumps(data))

    result = installer.install(root, run.name, runner)
    assert result["verified_packages"] == 1
    assert result["pip_check_passed"]
    assert not result["engine_launch_authorized"]
    assert not result["gpu_tested"]
    assert any("check" in call for call in calls)
    assert (root / "venv/.kr-comfy-text-install-receipt.json").is_file()
    with pytest.raises(ValueError, match="prior install"):
        installer.install(root, run.name, runner)


def test_failed_install_preserves_marker_without_receipt(setup):
    root, run = setup

    def runner(command, **_):
        if "install" in command:
            raise subprocess.CalledProcessError(1, command)
        return subprocess.CompletedProcess(command, 0, stdout="[]")

    with pytest.raises(subprocess.CalledProcessError):
        installer.install(root, run.name, runner)
    assert (root / "venv/.kr-comfy-text-install-started").is_file()
    assert not (root / "venv/.kr-comfy-text-install-receipt.json").exists()


def test_existing_packages_fail_before_mutation(setup):
    root, run = setup

    def runner(command, **_):
        assert "list" in command
        return subprocess.CompletedProcess(
            command, 0, stdout='[{"name":"existing","version":"1.0"}]',
        )

    with pytest.raises(ValueError, match="fresh dedicated"):
        installer.install(root, run.name, runner)
    assert not (root / "venv/.kr-comfy-text-install-started").exists()
