"""Download-only Ollama library adapter for the future kr-download dispatch.

The caller must provide a trusted catalog receipt and serialize pulls. Never
call generation, create, delete, shell commands or an externally supplied URL.
"""
from dataclasses import dataclass
import json
from pathlib import Path
import re
import shutil
import urllib.request

BASE = "http://127.0.0.1:11434"
MODEL_ROOT = Path("D:/ollama/models")
RESERVE_BYTES = 10 * 1024**3
MAX_MODEL_BYTES = 128 * 1024**3
MAX_RESPONSE = 4 * 1024**2
# Explicit official-library model name and tag only; no host/namespace/path,
# mutable :latest alias, or implicit default tag.
TAG = re.compile(r"[a-z0-9][a-z0-9_-]{0,99}:[a-z0-9][a-z0-9._-]{0,99}\Z")
HEX_SHA = re.compile(r"[a-f0-9]{64}\Z")
METADATA = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,199}\Z")


@dataclass(frozen=True)
class LibrarySpec:
    tag: str
    digest: str
    size_bytes: int
    license_id: str
    quantization: str

    def __post_init__(self):
        if not TAG.fullmatch(self.tag) or self.tag.endswith(":latest"):
            raise ValueError("explicit Ollama library tag required")
        if not HEX_SHA.fullmatch(self.digest):
            raise ValueError("expected full registry manifest SHA-256")
        if type(self.size_bytes) is not int or not 0 < self.size_bytes <= MAX_MODEL_BYTES:
            raise ValueError("invalid expected installed size")
        if (
            not METADATA.fullmatch(self.license_id)
            or self.license_id.lower() in {"unknown", "none"}
        ):
            raise ValueError("explicit license identifier required")
        if not METADATA.fullmatch(self.quantization):
            raise ValueError("explicit quantization required")


@dataclass(frozen=True)
class InstalledModel:
    tag: str
    digest: str
    size_bytes: int
    quantization: str
    reused: bool


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RuntimeError("Ollama endpoint redirect refused")


def local_json(path, body=None, timeout=30):
    if (path, body is None) not in {
        ("/api/tags", True),
        ("/api/pull", False),
    }:
        raise ValueError("unsupported download API operation")
    data = None if body is None else json.dumps(body).encode("utf-8")
    request = urllib.request.Request(
        BASE + path,
        data=data,
        headers={"Content-Type": "application/json"},
    )
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect()
    )
    with opener.open(request, timeout=timeout) as response:
        raw = response.read(MAX_RESPONSE + 1)
    if len(raw) > MAX_RESPONSE:
        raise RuntimeError("Ollama response exceeds limit")
    result = json.loads(raw)
    if not isinstance(result, dict) or result.get("error"):
        raise RuntimeError("Ollama download API failed")
    return result


def find_model(spec, request):
    models = request("/api/tags").get("models")
    if not isinstance(models, list) or any(not isinstance(row, dict) for row in models):
        raise RuntimeError("invalid Ollama model listing")
    matches = [
        row for row in models
        if row.get("name") == spec.tag or row.get("model") == spec.tag
    ]
    if len(matches) > 1:
        raise RuntimeError("ambiguous installed model tag")
    return matches[0] if matches else None


def verify_model(spec, row, reused):
    if row is None:
        raise RuntimeError("requested model missing after pull")
    details = row.get("details")
    if (
        row.get("digest") != spec.digest
        or type(row.get("size")) is not int
        or row["size"] != spec.size_bytes
        or not isinstance(details, dict)
        or details.get("format") != "gguf"
        or details.get("quantization_level") != spec.quantization
    ):
        raise RuntimeError("installed model does not match trusted catalog receipt")
    return InstalledModel(
        spec.tag, spec.digest, spec.size_bytes, spec.quantization, reused
    )


def pull_library_model(spec, request=local_json, root=MODEL_ROOT):
    """Install or verify a model without loading it into GPU memory.

    Tag references are mutable upstream: the trusted catalog receipt is
    verified against the installed manifest after pull, never inferred from a
    successful HTTP response. Existing mismatched tags fail before pulling.
    The caller must check the live Ollama model root and enforce an exclusive
    download claim before calling this helper. Failed verification leaves the
    model unregistered; no automatic delete or rollback of Ollama's blobs.
    """
    root = Path(root)
    if not root.is_dir():
        raise RuntimeError("local Ollama model store is unavailable")
    current = find_model(spec, request)
    if current is not None:
        return verify_model(spec, current, reused=True)
    # Conservative full-size reservation even when Ollama can reuse blobs.
    if shutil.disk_usage(root).free < spec.size_bytes + RESERVE_BYTES:
        raise RuntimeError("insufficient disk space for model plus safety reserve")
    result = request(
        "/api/pull", {"model": spec.tag, "stream": False}, timeout=3600
    )
    if result.get("error") or result.get("status") != "success":
        raise RuntimeError("Ollama pull did not report success")
    return verify_model(spec, find_model(spec, request), reused=False)
