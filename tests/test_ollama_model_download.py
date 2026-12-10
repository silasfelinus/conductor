from dataclasses import replace
import importlib.util
from pathlib import Path
import sys
from unittest.mock import patch

import pytest


path = Path(__file__).resolve().parents[1] / "ops/home-server/ollama_model_download.py"
module_spec = importlib.util.spec_from_file_location("ollama_model_download", path)
models = importlib.util.module_from_spec(module_spec)
sys.modules[module_spec.name] = models
module_spec.loader.exec_module(models)

SPEC = models.LibrarySpec("qwen3:4b", "a" * 64, 2500, "apache-2.0", "Q4_K_M")
ROW = {
    "name": SPEC.tag,
    "digest": SPEC.digest,
    "size": SPEC.size_bytes,
    "details": {"format": "gguf", "quantization_level": SPEC.quantization},
}


@pytest.fixture(autouse=True)
def disk_space():
    with patch.object(models, "RESERVE_BYTES", 0):
        yield


def test_existing_verified_model_never_pulls(tmp_path):
    def request(path):
        assert path == "/api/tags"
        return {"models": [ROW]}

    result = models.pull_library_model(SPEC, request, tmp_path)
    assert result.reused
    assert result.digest == SPEC.digest


def test_pull_then_verify(tmp_path):
    calls = []

    def request(path, body=None, timeout=30):
        calls.append(path)
        if path == "/api/pull":
            assert body == {"model": SPEC.tag, "stream": False}
            assert timeout == 3600
            return {"status": "success"}
        return {"models": [ROW] if len(calls) == 3 else []}

    result = models.pull_library_model(SPEC, request, tmp_path)
    assert calls == ["/api/tags", "/api/pull", "/api/tags"]
    assert not result.reused


@pytest.mark.parametrize("row", [
    {**ROW, "digest": "b" * 64},
    {**ROW, "size": 2499},
    {**ROW, "details": {"format": "gguf", "quantization_level": "Q8_0"}},
    {**ROW, "details": {"format": "unknown", "quantization_level": "Q4_K_M"}},
])
def test_existing_mismatch_does_not_overwrite(tmp_path, row):
    def request(path):
        assert path == "/api/tags"
        return {"models": [row]}

    with pytest.raises(RuntimeError, match="trusted catalog"):
        models.pull_library_model(SPEC, request, tmp_path)


def test_success_response_without_installed_model_fails(tmp_path):
    def request(path, body=None, timeout=30):
        return {"status": "success"} if body else {"models": []}

    with pytest.raises(RuntimeError, match="missing after pull"):
        models.pull_library_model(SPEC, request, tmp_path)


def test_post_pull_digest_mismatch_fails(tmp_path):
    calls = []

    def request(path, body=None, timeout=30):
        calls.append(path)
        if body:
            return {"status": "success"}
        return {"models": [{**ROW, "digest": "b" * 64}] if len(calls) == 3 else []}

    with pytest.raises(RuntimeError, match="trusted catalog"):
        models.pull_library_model(SPEC, request, tmp_path)
    assert calls == ["/api/tags", "/api/pull", "/api/tags"]


def test_disk_reserve_prevents_pull(tmp_path):
    def request(path):
        assert path == "/api/tags"
        return {"models": []}

    with patch.object(models, "RESERVE_BYTES", 10**30):
        with pytest.raises(RuntimeError, match="disk space"):
            models.pull_library_model(SPEC, request, tmp_path)


@pytest.mark.parametrize("tag", [
    "qwen3", "qwen3:latest", "https://host/model:tag", "host/model:tag",
    "hf.co/owner/model:tag", "../model:tag", "model:tag;delete",
])
def test_reject_non_library_or_implicit_tags(tag):
    with pytest.raises(ValueError):
        replace(SPEC, tag=tag)


@pytest.mark.parametrize("field,value", [
    ("digest", "a" * 12), ("size_bytes", True), ("size_bytes", -1),
    ("license_id", "unknown"), ("quantization", ""),
])
def test_invalid_manifest(field, value):
    with pytest.raises(ValueError):
        replace(SPEC, **{field: value})


def test_local_api_cannot_generate_or_delete():
    for path in ("/api/generate", "/api/delete", "https://example.com"):
        with pytest.raises(ValueError):
            models.local_json(path, {})


def test_local_api_refuses_redirect():
    handler = models.NoRedirect()
    request = models.urllib.request.Request(models.BASE + "/api/tags")
    with pytest.raises(RuntimeError, match="redirect"):
        handler.redirect_request(request, None, 302, "Found", {}, "https://example.com")
