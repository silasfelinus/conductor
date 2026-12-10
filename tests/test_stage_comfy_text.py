import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import stage_comfy_text as staging  # noqa: E402

CONFIG = json.loads((HOME / "comfy-text-benchmark.json").read_text(encoding="utf-8"))


def test_pinned_manifest():
    staging.validate_pins(CONFIG)
    assert sum(asset["size"] for asset in CONFIG["llama"]["assets"]) == 553249359
    assert CONFIG["launch_enabled"] is False


@pytest.mark.parametrize("field,value", [("sha256", "bad"), ("size", 0), ("name", "other.zip")])
def test_bad_asset_pin(field, value):
    config = copy.deepcopy(CONFIG)
    config["llama"]["assets"][0][field] = value
    with pytest.raises(ValueError):
        staging.validate_pins(config)


@pytest.mark.parametrize("name", ["../bad", "D:/bad", "/bad", "dir/../bad",
                                  "dir\\bad", "file:stream", "NUL", "trailing."])
def test_unsafe_zip_member(name):
    with pytest.raises(ValueError):
        staging.zip_member_path(name)


def test_verified_download(tmp_path):
    data = b"fake archive"
    asset = {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    target = tmp_path / "archive.zip"
    staging.write_verified(io.BytesIO(data), target, asset)
    assert target.read_bytes() == data
    with pytest.raises(FileExistsError):
        staging.write_verified(io.BytesIO(data), target, asset)


def test_reject_bad_digest(tmp_path):
    with pytest.raises(ValueError, match="SHA-256"):
        staging.write_verified(io.BytesIO(b"bad"), tmp_path / "bad.zip",
                               {"size": 3, "sha256": "0" * 64})


def test_zip_extraction_no_overwrite(tmp_path):
    archive = tmp_path / "archive.zip"
    with zipfile.ZipFile(archive, "w") as output:
        output.writestr("llama-server.exe", b"fixture")
    dest = tmp_path / "runtime"
    assert staging.extract_archive(archive, dest, 100) == 93
    with pytest.raises(FileExistsError):
        staging.extract_archive(archive, dest, 100)
    assert (dest / "llama-server.exe").read_bytes() == b"fixture"


def test_zip_budget(tmp_path):
    archive = tmp_path / "archive.zip"
    with zipfile.ZipFile(archive, "w") as output:
        output.writestr("file", b"fixture")
    with pytest.raises(ValueError, match="safety limit"):
        staging.extract_archive(archive, tmp_path / "runtime", 1)
