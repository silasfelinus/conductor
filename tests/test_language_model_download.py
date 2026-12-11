from dataclasses import replace
import hashlib
import importlib.util
import io
from pathlib import Path
import sys
from unittest.mock import patch

import pytest


path = Path(__file__).resolve().parents[1] / "ops/home-server/language_model_download.py"
module_spec = importlib.util.spec_from_file_location("language_model_download", path)
models = importlib.util.module_from_spec(module_spec)
sys.modules[module_spec.name] = models
module_spec.loader.exec_module(models)

DATA = b"GGUF" + (3).to_bytes(4, "little") + bytes(16) + b"fixture"
SPEC = models.GGUFSpec(
    "example/model", "a" * 40, "model-Q4_K_M.gguf",
    hashlib.sha256(DATA).hexdigest(), len(DATA), "apache-2.0", "Q4_K_M"
)


@pytest.fixture(autouse=True)
def disk_space():
    with patch.object(models, "RESERVE_BYTES", 0):
        yield


def test_verified_install_and_duplicate_skip_fetch(tmp_path):
    result = models.stage_gguf(SPEC, lambda: io.BytesIO(DATA), tmp_path)
    assert result.path.name == SPEC.sha256 + ".gguf"
    assert result.path.read_bytes() == DATA
    assert not result.reused

    def unexpected():
        pytest.fail("duplicate must not download again")

    duplicate = models.stage_gguf(SPEC, unexpected, tmp_path)
    assert duplicate.reused
    assert list(tmp_path.iterdir()) == [result.path]


@pytest.mark.parametrize("payload", [
    b"HTML" + DATA[4:],
    DATA[:-1],
    DATA + b"extra",
    DATA[:-1] + b"x",
    b"GGUF" + (99).to_bytes(4, "little") + DATA[8:],
])
def test_invalid_bytes_never_publish(tmp_path, payload):
    with pytest.raises(ValueError):
        models.stage_gguf(SPEC, lambda: io.BytesIO(payload), tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_conflicting_existing_file_is_not_overwritten(tmp_path):
    destination = tmp_path / (SPEC.sha256 + ".gguf")
    destination.write_bytes(b"x" * len(DATA))
    with pytest.raises(ValueError):
        models.stage_gguf(SPEC, lambda: io.BytesIO(DATA), tmp_path)
    assert destination.read_bytes() == b"x" * len(DATA)


def test_disk_reserve_prevents_download(tmp_path):
    with patch.object(models, "RESERVE_BYTES", 10**30):
        with pytest.raises(RuntimeError, match="disk space"):
            models.stage_gguf(SPEC, lambda: pytest.fail("download started"), tmp_path)
    assert list(tmp_path.iterdir()) == []


@pytest.mark.parametrize("field,value", [
    ("repo", "../model"),
    ("revision", "main"),
    ("filename", "../model.gguf"),
    ("filename", "model.exe"),
    ("sha256", "a" * 12),
    ("size_bytes", -1),
    ("size_bytes", True),
    ("license_id", "unknown"),
    ("quantization", ""),
])
def test_reject_invalid_manifest(field, value):
    with pytest.raises(ValueError):
        replace(SPEC, **{field: value})


@pytest.mark.parametrize("url", [
    "http://huggingface.co/model",
    "https://huggingface.co.evil.example/model",
    "https://huggingface.co@127.0.0.1/model",
    "https://huggingface.co:444/model",
    "https://127.0.0.1/model",
    "https://user:pass@huggingface.co/model",
    "https://us.aws.cdn.hf.co.evil.example/model",
    "https://eu.aws.cdn.hf.co/model",
])
def test_reject_unapproved_download_destination(url):
    with pytest.raises(ValueError):
        models.validate_download_url(url)


def test_pinned_url_and_known_cdn():
    assert SPEC.url == (
        "https://huggingface.co/example/model/resolve/" + "a" * 40
        + "/model-Q4_K_M.gguf"
    )
    assert models.validate_download_url(
        "https://cas-bridge.xethub.hf.co/file?signature=example"
    ).startswith("https://cas-bridge.xethub.hf.co/")
    assert models.validate_download_url(
        "https://us.aws.cdn.hf.co/xet-bridge-us/abc?Signature=example"
    ).startswith("https://us.aws.cdn.hf.co/")


def test_redirect_is_checked_before_following():
    handler = models.RestrictedRedirect()
    request = models.urllib.request.Request(SPEC.url)
    with pytest.raises(ValueError):
        handler.redirect_request(
            request, None, 302, "Found", {}, "http://127.0.0.1/private"
        )


def test_concurrent_publish_preserves_winner(tmp_path):
    destination = tmp_path / (SPEC.sha256 + ".gguf")

    def concurrent_publish(source, dest):
        dest.write_bytes(DATA)
        raise FileExistsError()

    with patch.object(models.os, "link", concurrent_publish):
        result = models.stage_gguf(SPEC, lambda: io.BytesIO(DATA), tmp_path)
    assert result.reused
    assert destination.read_bytes() == DATA
    assert list(tmp_path.iterdir()) == [destination]
