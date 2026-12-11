import hashlib
from io import BytesIO
from pathlib import Path
import sys

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import stage_comfy_text_wheels as wheels  # noqa: E402

DATA = b"fixture wheel bytes"
DIGEST = hashlib.sha256(DATA).hexdigest()
NAME = "test-1.0-py3-none-any.whl"
URL = "https://files.pythonhosted.org/" + NAME


def test_write_and_verify(tmp_path):
    path = tmp_path / NAME
    assert wheels.write_wheel(
        BytesIO(DATA), path, DIGEST, 100, lambda: wheels.RESERVE + 100,
    ) == len(DATA)
    rows = [{"filename": NAME, "sha256": DIGEST}]
    assert wheels.verify_wheelhouse(tmp_path, rows) == len(DATA)
    path.write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="SHA-256"):
        wheels.verify_wheelhouse(tmp_path, rows)


@pytest.mark.parametrize("budget,space", [(1, wheels.RESERVE + 100),
                                         (100, wheels.RESERVE)])
def test_stream_rejects_budget_or_disk_reserve(tmp_path, budget, space):
    with pytest.raises(ValueError):
        wheels.write_wheel(BytesIO(DATA), tmp_path / NAME, DIGEST, budget, lambda: space)


def test_extra_files_rejected(tmp_path):
    (tmp_path / NAME).write_bytes(DATA)
    (tmp_path / "extra.whl").write_bytes(DATA)
    with pytest.raises(ValueError, match="unexpected"):
        wheels.verify_wheelhouse(tmp_path, [{"filename": NAME, "sha256": DIGEST}])


def test_no_redirect():
    with pytest.raises(ValueError, match="redirect"):
        wheels.NoRedirect().redirect_request(None, None, 302, "", {}, URL)


def test_stage_only_verified_bytes_and_reuse(tmp_path, monkeypatch):
    run = tmp_path / "dependency-resolution-test"
    run.mkdir()
    monkeypatch.setattr(wheels, "RESERVE", 0)
    rows = [{"filename": NAME, "url": URL, "sha256": DIGEST}]

    def opener(url, timeout):
        assert url == URL
        assert timeout == 60
        return BytesIO(DATA)

    assert wheels.stage(tmp_path, run, rows, opener) == len(DATA)
    assert (run / "wheelhouse" / NAME).read_bytes() == DATA
    assert wheels.stage(tmp_path, run, rows, lambda *a, **kw: pytest.fail("unexpected fetch")) == len(DATA)


def test_corrupt_download_never_published(tmp_path, monkeypatch):
    run = tmp_path / "dependency-resolution-test"
    run.mkdir()
    monkeypatch.setattr(wheels, "RESERVE", 0)
    rows = [{"filename": NAME, "url": URL, "sha256": DIGEST}]
    with pytest.raises(ValueError, match="SHA-256"):
        wheels.stage(tmp_path, run, rows, lambda *a, **kw: BytesIO(b"bad"))
    assert not (run / "wheelhouse").exists()


def test_wheel_entries_require_safe_unique_names():
    row = {
        "download_info": {
            "url": URL,
            "archive_info": {"hashes": {"sha256": DIGEST}},
        }
    }
    assert wheels.entries({"install": [row]})[0]["filename"] == NAME
    with pytest.raises(ValueError, match="duplicate"):
        wheels.entries({"install": [row, row]})
