from pathlib import Path
import sys

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import resolve_comfy_text_dependencies as resolver  # noqa: E402

TORCH = "2.9.0+cu130"


def test_plan_only_dry_run_uses_fixed_venv_and_indexes():
    args = resolver.resolution_command(resolver.ROOT, TORCH, Path("report.json"))
    assert args[0].endswith("venv/Scripts/python.exe")
    assert "--dry-run" in args
    assert "--ignore-installed" in args
    assert "--only-binary=:all:" in args
    assert "--isolated" in args
    assert "https://download.pytorch.org/whl/cu130" in args
    assert f"torch=={TORCH}" in args
    assert sum(arg == "-r" for arg in args) == 2


@pytest.mark.parametrize("version", ["latest", "2.9.0", "2.9.0+cpu",
                                    "2.9.0+cu130;bad", "https://evil.invalid"])
def test_invalid_torch_pin(version):
    with pytest.raises(ValueError, match="explicit CUDA"):
        resolver.resolution_command(resolver.ROOT, version, Path("report.json"))


def test_blob_id_normalizes_windows_checkout():
    assert resolver.git_blob_id(b"hello\n") == "ce013625030ba8dba906f756967f9e9ca394464a"
    assert resolver.git_blob_id(b"hello\r\n") == resolver.git_blob_id(b"hello\n")


def test_requirements_mismatch_fails_before_resolution(tmp_path):
    path = tmp_path / resolver.CORE_REQUIREMENTS
    path.parent.mkdir(parents=True)
    path.write_text("untrusted\n")
    with pytest.raises(ValueError, match="pinned upstream"):
        list(resolver.verified_inputs(tmp_path))


def test_path_rejects_escape(tmp_path):
    with pytest.raises(ValueError, match="redirected"):
        resolver.fixed_path(tmp_path, "../outside")


def fixture_report():
    items = []
    for name, version in {**resolver.PINNED_PACKAGES, "torch": TORCH}.items():
        wheel = name.replace("-", "_") + "-" + version + "-py3-none-any.whl"
        host = "download.pytorch.org" if name == "torch" else "files.pythonhosted.org"
        items.append({
            "metadata": {"name": name, "version": version},
            "download_info": {
                "url": f"https://{host}/{wheel}",
                "archive_info": {"hashes": {"sha256": "a" * 64}},
            },
            "is_direct": False, "is_yanked": False,
        })
    return {
        "version": "1",
        "environment": {
            "python_full_version": "3.13.7",
            "implementation_name": "cpython",
            "sys_platform": "win32",
            "platform_machine": "AMD64",
        },
        "install": items,
    }


def test_resolution_preserves_upstream_pins():
    report = fixture_report()
    lock = resolver.validate_resolution(report, TORCH)
    assert "comfyui-frontend-package==1.55.17" in lock
    assert f"torch=={TORCH}" in lock


def test_missing_pinned_input_fails():
    report = fixture_report()
    report["install"].pop(1)
    with pytest.raises(ValueError, match="missing or mismatched"):
        resolver.validate_resolution(report, TORCH)


def test_torch_wrong_index_fails():
    report = fixture_report()
    torch = report["install"][-1]
    info = torch["download_info"]
    info["url"] = info["url"].replace("download.pytorch.org", "files.pythonhosted.org")
    with pytest.raises(ValueError, match="official PyTorch"):
        resolver.validate_resolution(report, TORCH)
