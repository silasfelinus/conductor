import copy
from pathlib import Path
import sys

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
from lock_comfy_text_dependencies import lock_report, wheel_filename  # noqa: E402


def entry(name, version, filename, host="files.pythonhosted.org"):
    return {
        "metadata": {"name": name, "version": version},
        "download_info": {
            "url": f"https://{host}/wheels/{filename}",
            "archive_info": {"hashes": {"sha256": "a" * 64}},
        },
        "is_direct": False,
        "is_yanked": False,
    }


@pytest.fixture
def report():
    return {
        "version": "1",
        "environment": {
            "python_full_version": "3.13.7",
            "implementation_name": "cpython",
            "sys_platform": "win32",
            "platform_machine": "AMD64",
        },
        "install": [
            entry("torch", "2.9.0+cu130",
                  "torch-2.9.0%2Bcu130-cp313-cp313-win_amd64.whl",
                  "download.pytorch.org"),
            entry("comfyui_frontend_package", "1.2.3",
                  "comfyui_frontend_package-1.2.3-py3-none-any.whl"),
        ],
    }


def test_deterministic_hash_lock(report):
    suffix = " --hash=sha256:" + "a" * 64
    expected = (
        "comfyui-frontend-package==1.2.3" + suffix + "\n"
        "torch==2.9.0+cu130" + suffix + "\n"
    )
    assert lock_report(report) == expected
    report["install"].reverse()
    assert lock_report(report) == expected


@pytest.mark.parametrize("key,value", [
    ("python_full_version", "3.12.7"),
    ("sys_platform", "linux"),
    ("platform_machine", "arm64"),
    ("implementation_name", "pypy"),
])
def test_wrong_target_rejected(report, key, value):
    report["environment"][key] = value
    with pytest.raises(ValueError, match="native Windows"):
        lock_report(report)


@pytest.mark.parametrize("url", [
    "https://evil.invalid/torch-2.9.0+cu130-cp313-cp313-win_amd64.whl",
    "https://files.pythonhosted.org/torch-2.9.0+cu130.tar.gz",
    "https://download.pytorch.org/torch-2.9.0+cu130-cp313-cp313-manylinux.whl",
    "https://download.pytorch.org/torch-2.9.0+cu130-cp313-cp313-win_amd64.whl?token=secret",
    "https://download.pytorch.org/other-2.9.0+cu130-cp313-cp313-win_amd64.whl",
    "http://download.pytorch.org/torch-2.9.0+cu130-cp313-cp313-win_amd64.whl",
])
def test_bad_wheel_rejected(report, url):
    report["install"][0]["download_info"]["url"] = url
    with pytest.raises(ValueError):
        lock_report(report)


def test_duplicate_and_missing_core(report):
    duplicate = copy.deepcopy(report)
    duplicate["install"].append(duplicate["install"][0])
    with pytest.raises(ValueError, match="duplicate"):
        lock_report(duplicate)
    report["install"].pop()
    with pytest.raises(ValueError, match="core dependencies"):
        lock_report(report)


@pytest.mark.parametrize("field,value", [("is_direct", True), ("is_yanked", True)])
def test_untrusted_dependency(report, field, value):
    report["install"][0][field] = value
    with pytest.raises(ValueError, match="direct and yanked"):
        lock_report(report)


def test_missing_or_bad_digest(report):
    hashes = report["install"][0]["download_info"]["archive_info"]["hashes"]
    for value in ("a" * 12, "", None):
        hashes["sha256"] = value
        with pytest.raises(ValueError, match="SHA-256"):
            lock_report(report)

@pytest.mark.parametrize("tags", ["cp312-cp312-win_amd64", "cp314-cp314-win_amd64",
                                  "pp313-pypy313_pp73-win_amd64", "cp313-cp313t-win_amd64"])
def test_wrong_abi_rejected(report, tags):
    report["install"][0]["download_info"]["url"] = (
        "https://download.pytorch.org/torch-2.9.0+cu130-" + tags + ".whl"
    )
    with pytest.raises(ValueError, match="wheel ABI"):
        lock_report(report)


def test_stable_abi_accepted(report):
    report["install"][1]["download_info"]["url"] = (
        "https://files.pythonhosted.org/comfyui_frontend_package-1.2.3-cp39-abi3-win_amd64.whl"
    )
    assert "comfyui-frontend-package==1.2.3" in lock_report(report)


def test_official_pytorch_r2_cdn_host_is_accepted():
    url = ("https://download-r2.pytorch.org/whl/cu132/"
           "torch-2.15.0%2Bcu132-cp313-cp313-win_amd64.whl")
    assert wheel_filename(url)[0] == "torch"


def test_lookalike_pytorch_host_is_rejected():
    with pytest.raises(ValueError):
        wheel_filename("https://download-r2.pytorch.org.evil.example/"
                       "torch-2.15.0%2Bcu132-cp313-cp313-win_amd64.whl")
