"""Verified GGUF staging for the existing kr-download worker.

No inference, model activation, arbitrary URLs, or Ollama blob-store writes.
The API integration must supply immutable, validated request metadata.
"""
from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
import re
import shutil
import tempfile
import urllib.request
from urllib.parse import urlsplit

MODEL_ROOT = Path("D:/language-models/gguf")
RESERVE_BYTES = 10 * 1024**3
CHUNK_BYTES = 1024 * 1024
MAX_MODEL_BYTES = 128 * 1024**3
SAFE_COMPONENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,199}\Z")
HEX_SHA = re.compile(r"[0-9a-f]{64}\Z")
REVISION = re.compile(r"[0-9a-f]{40}\Z")
DOWNLOAD_HOSTS = {
    "huggingface.co",
    "cdn-lfs.huggingface.co",
    "cdn-lfs-us-1.hf.co",
    "cdn-lfs-eu-1.hf.co",
    "cdn-lfs.hf.co",
    "cas-bridge.xethub.hf.co",
    # Observed 2026-12-11: Xet-backed repos now 302 to this regional CDN.
    "us.aws.cdn.hf.co",
}


@dataclass(frozen=True)
class GGUFSpec:
    repo: str
    revision: str
    filename: str
    sha256: str
    size_bytes: int
    license_id: str
    quantization: str

    def __post_init__(self):
        parts = self.repo.split("/")
        if len(parts) != 2 or not all(SAFE_COMPONENT.fullmatch(p) for p in parts):
            raise ValueError("expected an explicit Hugging Face owner/model repository")
        if not REVISION.fullmatch(self.revision):
            raise ValueError("model revision must be a full immutable commit SHA")
        if not SAFE_COMPONENT.fullmatch(self.filename) or not self.filename.lower().endswith(".gguf"):
            raise ValueError("expected a single GGUF filename")
        if not HEX_SHA.fullmatch(self.sha256):
            raise ValueError("expected a full lowercase SHA-256 digest")
        if type(self.size_bytes) is not int or not 24 <= self.size_bytes <= MAX_MODEL_BYTES:
            raise ValueError("invalid expected GGUF size")
        if not SAFE_COMPONENT.fullmatch(self.license_id) or self.license_id.lower() in {"unknown", "none"}:
            raise ValueError("explicit license identifier required")
        if not SAFE_COMPONENT.fullmatch(self.quantization):
            raise ValueError("explicit quantization required")

    @property
    def url(self):
        return f"https://huggingface.co/{self.repo}/resolve/{self.revision}/{self.filename}"


@dataclass(frozen=True)
class StagedModel:
    path: Path
    sha256: str
    size_bytes: int
    reused: bool


def validate_download_url(url):
    parsed = urlsplit(url)
    if (
        parsed.scheme != "https"
        or parsed.hostname not in DOWNLOAD_HOSTS
        or parsed.username is not None
        or parsed.password is not None
        or parsed.port not in (None, 443)
        or parsed.fragment
    ):
        raise ValueError("unapproved GGUF download destination")
    return url


class RestrictedRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_download_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def verify_existing(path, spec):
    """Verify content, not merely the filename, before claiming a duplicate."""
    if path.is_symlink() or not path.is_file() or path.stat().st_size != spec.size_bytes:
        raise ValueError("existing model path is not the expected file")
    sha = hashlib.sha256()
    with path.open("rb") as source:
        header = source.read(24)
        verify_header(header)
        sha.update(header)
        for chunk in iter(lambda: source.read(CHUNK_BYTES), b""):
            sha.update(chunk)
    if sha.hexdigest() != spec.sha256:
        raise ValueError("existing model digest mismatch; refusing overwrite")


def verify_header(header):
    if len(header) != 24 or header[:4] != b"GGUF":
        raise ValueError("not a GGUF header")
    if int.from_bytes(header[4:8], "little") not in (2, 3):
        raise ValueError("unsupported GGUF version")


def stage_gguf(spec, source_factory, root=MODEL_ROOT):
    """Stream a trusted source, verify bytes, atomically publish without overwrite.

    source_factory is called only for a missing digest and must yield a binary
    stream context manager. The root is trusted host configuration, never a
    request path. The default lives outside the art and Ollama internal stores.
    """
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    destination = root / f"{spec.sha256}.gguf"
    if destination.exists() or destination.is_symlink():
        verify_existing(destination, spec)
        return StagedModel(destination, spec.sha256, spec.size_bytes, True)

    if shutil.disk_usage(root).free < spec.size_bytes + RESERVE_BYTES:
        raise RuntimeError("insufficient disk space for GGUF plus safety reserve")

    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix=".gguf-", suffix=".part", dir=root, delete=False
        ) as target:
            temp_path = Path(target.name)
            sha = hashlib.sha256()
            size = 0
            with source_factory() as source:
                header = source.read(24)
                verify_header(header)
                target.write(header)
                sha.update(header)
                size += len(header)
                while size < spec.size_bytes:
                    chunk = source.read(min(CHUNK_BYTES, spec.size_bytes - size))
                    if not chunk:
                        break
                    if len(chunk) > spec.size_bytes - size:
                        raise ValueError("GGUF exceeds expected size")
                    target.write(chunk)
                    sha.update(chunk)
                    size += len(chunk)
                if source.read(1):
                    raise ValueError("GGUF exceeds expected size")
            if size != spec.size_bytes or sha.hexdigest() != spec.sha256:
                raise ValueError("GGUF size or SHA-256 mismatch")
            target.flush()
            os.fsync(target.fileno())
        # NTFS supports same-volume hard links. Do not fall back to os.replace,
        # which would overwrite a file published by another downloader.
        try:
            os.link(temp_path, destination)
        except FileExistsError:
            verify_existing(destination, spec)
            return StagedModel(destination, spec.sha256, spec.size_bytes, True)
        return StagedModel(destination, spec.sha256, spec.size_bytes, False)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def download_gguf(spec, root=MODEL_ROOT, timeout=60):
    """Fetch public, immutable HF bytes without forwarding credentials.

    Each redirect is allowlisted; unsupported CDN hosts fail closed. No
    arbitrary request URL or auth token is accepted. Digest and exact size
    verification are authoritative even when Content-Length is absent.
    """
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}), RestrictedRedirect()
    )

    def source():
        request = urllib.request.Request(
            validate_download_url(spec.url),
            headers={"User-Agent": "kr-download/gguf", "Accept-Encoding": "identity"},
        )
        response = opener.open(request, timeout=timeout)
        try:
            validate_download_url(response.geturl())
            if response.headers.get("Content-Encoding", "identity").lower() != "identity":
                raise ValueError("unexpected compressed GGUF response")
            length = response.headers.get("Content-Length")
            if length is not None and int(length) != spec.size_bytes:
                raise ValueError("remote GGUF size differs from manifest")
        except Exception:
            response.close()
            raise
        return response

    return stage_gguf(spec, source, root)
