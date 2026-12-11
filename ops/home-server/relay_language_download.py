"""Opt-in language-model lane for kr-download; never loads a model."""
from contextlib import contextmanager
import hashlib
import os
from pathlib import Path
import re
import sys
import threading

import language_model_download as gguf
import ollama_model_download as ollama

HEARTBEAT_SECONDS = 60
LEASE_TOKEN = re.compile(
    r"[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}\Z"
)
LOCK_ROOT = Path("D:/language-models")
# hf.co/<owner>/<repo>:<tag> models Ollama pulled from Hugging Face. Accepted
# only to corroborate that the live daemon uses the D: store, never as a
# download target.
HF_TAG = re.compile(
    r"hf\.co/([A-Za-z0-9][A-Za-z0-9._-]{0,99})/([A-Za-z0-9][A-Za-z0-9._-]{0,99})"
    r":([A-Za-z0-9][A-Za-z0-9._-]{0,99})\Z"
)
# Fixed messages raised by this lane and its helpers. They carry no URL,
# token or manifest value, so they are safe to log as a failure reason.
SAFE_REASONS = frozenset({
    "claim does not match worker capability",
    "unsupported language model manifest",
    "language-model root is missing or redirected",
    "Ollama local store unavailable",
    "invalid Ollama listing",
    "live Ollama listing does not corroborate local D: manifests",
    "unapproved GGUF download destination",
    "unexpected compressed GGUF response",
    "remote GGUF size differs from manifest",
    "insufficient disk space for GGUF plus safety reserve",
    "GGUF exceeds expected size",
    "GGUF size or SHA-256 mismatch",
    "not a GGUF header",
    "unsupported GGUF version",
    "existing model path is not the expected file",
    "existing model digest mismatch; refusing overwrite",
    "local Ollama model store is unavailable",
    "insufficient disk space for model plus safety reserve",
    "Ollama pull did not report success",
    "Ollama download API failed",
    "Ollama endpoint redirect refused",
    "Ollama response exceeds limit",
    "invalid Ollama model listing",
    "ambiguous installed model tag",
    "requested model missing after pull",
    "installed model does not match trusted catalog receipt",
    "invalid language download capability configuration",
    "redirected language-model lock path",
    "language download lease no longer valid",
    "language download API did not acknowledge operation",
    "language download heartbeat lost",
    "malformed language download claim",
    "expected an explicit Hugging Face owner/model repository",
    "model revision must be a full immutable commit SHA",
    "expected a single GGUF filename",
    "expected a full lowercase SHA-256 digest",
    "invalid expected GGUF size",
    "explicit license identifier required",
    "explicit quantization required",
    "explicit Ollama library tag required",
    "expected full registry manifest SHA-256",
    "invalid expected installed size",
    "unsupported download API operation",
})


def failure_reason(exc):
    """A loggable reason: a known fixed message, else only the class name."""
    message = str(exc)
    if message in SAFE_REASONS:
        return message
    return type(exc).__name__


def configured_capabilities(env, platform=sys.platform):
    if platform != "win32":
        return []
    raw = env.get("KR_LANGUAGE_DOWNLOAD_CAPABILITIES", "").strip()
    if not raw:
        return []
    kinds = raw.split(",")
    if len(set(kinds)) != len(kinds) or not set(kinds) <= {"gguf", "ollama"}:
        raise ValueError("invalid language download capability configuration")
    return kinds


def local_path(path):
    if not path.is_absolute() or path.resolve() != path:
        raise RuntimeError("language-model root is missing or redirected")
    return path


def verify_ollama_root(root=ollama.MODEL_ROOT, request=ollama.local_json, *, expected=None):
    """Corroborate at least one live library manifest against the local D: store.

    An empty or unverifiable store is not eligible for unattended downloads.
    When expected is provided, corroborate that exact tag and digest on D:.
    This is an additional check, not a substitute for host setup verification.
    """
    local_path(root)
    if not root.is_dir():
        raise RuntimeError("Ollama local store unavailable")
    rows = request("/api/tags").get("models")
    if not isinstance(rows, list):
        raise RuntimeError("invalid Ollama listing")
    for row in rows:
        if not isinstance(row, dict):
            continue
        tag = row.get("name") or row.get("model")
        digest = row.get("digest")
        if not isinstance(tag, str):
            continue
        if not isinstance(digest, str) or not ollama.HEX_SHA.fullmatch(digest):
            continue
        if expected is not None and (tag != expected.tag or digest != expected.digest):
            continue
        if ollama.TAG.fullmatch(tag):
            name, version = tag.split(":")
            manifest = root / "manifests" / "registry.ollama.ai" / "library" / name / version
        elif expected is None and (hf := HF_TAG.fullmatch(tag)):
            owner, repo, version = hf.groups()
            manifest = root / "manifests" / "hf.co" / owner / repo / version
        else:
            continue
        if manifest.resolve() != manifest or not manifest.is_file():
            continue
        if manifest.stat().st_size > 4 * 1024**2:
            continue
        if hashlib.sha256(manifest.read_bytes()).hexdigest() == digest:
            return
    raise RuntimeError("live Ollama listing does not corroborate local D: manifests")


@contextmanager
def host_lock(root=LOCK_ROOT):
    """Windows process lock released by the OS on process exit."""
    import msvcrt
    local_path(root)
    root.mkdir(parents=True, exist_ok=True)
    lock_path = root / ".kr-language-download.lock"
    if lock_path.resolve() != lock_path:
        raise RuntimeError("redirected language-model lock path")
    with lock_path.open("a+b") as handle:
        if handle.seek(0, os.SEEK_END) == 0:
            handle.write(b"\0")
            handle.flush()
        handle.seek(0)
        try:
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            yield False
            return
        try:
            yield True
        finally:
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)


class LeaseLost(RuntimeError):
    pass


def checked_response(api, body):
    status, payload = api(body)
    if status == 409:
        raise LeaseLost("language download lease no longer valid")
    if status != 200 or not isinstance(payload, dict) or payload.get("success") is not True:
        raise RuntimeError("language download API did not acknowledge operation")
    return payload


class Heartbeat:
    def __init__(self, api, identity, interval=HEARTBEAT_SECONDS):
        self.api = api
        self.identity = identity
        self.interval = interval
        self.stop = threading.Event()
        self.lost = threading.Event()
        self.thread = None

    def renew(self):
        if self.lost.is_set():
            raise LeaseLost("language download heartbeat lost")
        checked_response(self.api, {"operation": "heartbeat", **self.identity})

    def run(self):
        while not self.stop.wait(self.interval):
            try:
                self.renew()
            except Exception:
                # Fail closed even on transient transport loss. Do not publish
                # a receipt from a potentially superseded claim.
                self.lost.set()
                return

    def __enter__(self):
        self.renew()
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, *_):
        self.stop.set()
        self.thread.join()


def download_receipt(manifest):
    kind = manifest.get("kind")
    metadata = {
        "size_bytes": manifest["sizeBytes"],
        "license_id": manifest["licenseId"],
        "quantization": manifest["quantization"],
    }
    if kind == "ollama":
        spec = ollama.LibrarySpec(tag=manifest["tag"], digest=manifest["digest"], **metadata)
        verify_ollama_root()
        result = ollama.pull_library_model(spec)
        verify_ollama_root(expected=spec)
        return {
            "kind": kind, "digest": result.digest, "sizeBytes": result.size_bytes,
            "tag": result.tag, "quantization": result.quantization,
        }
    if kind == "gguf":
        local_path(gguf.MODEL_ROOT)
        spec = gguf.GGUFSpec(
            repo=manifest["repo"], revision=manifest["revision"],
            filename=manifest["filename"], sha256=manifest["digest"], **metadata,
        )
        result = gguf.download_gguf(spec)
        return {
            "kind": kind, "digest": result.sha256, "sizeBytes": result.size_bytes,
            "path": result.path.as_posix(),
        }
    raise ValueError("unsupported language model manifest")


def process_one(api, capabilities, log, download=download_receipt, lock=host_lock):
    if not capabilities:
        return False
    with lock() as acquired:
        if not acquired:
            return False
        data = checked_response(api, {"operation": "claim", "capabilities": capabilities})
        request = data.get("data", {}).get("request")
        if request is None:
            return False
        request_id, token = request.get("id"), request.get("leaseToken")
        if type(request_id) is not int or request_id <= 0 or not isinstance(token, str) or not LEASE_TOKEN.fullmatch(token):
            raise RuntimeError("malformed language download claim")
        identity = {"id": request_id, "leaseToken": token}
        manifest = request.get("manifest")
        try:
            with Heartbeat(api, identity) as heartbeat:
                if not isinstance(manifest, dict) or manifest.get("kind") not in capabilities:
                    raise ValueError("claim does not match worker capability")
                receipt = download(manifest)
            # Join the background renewer before the final fence. A renewal
            # failure during shutdown must not be hidden by a concurrent success.
            heartbeat.renew()
        except LeaseLost:
            log(f"language download {request_id}: lease lost; receipt withheld")
            return True
        except Exception as exc:
            # Do not leak URLs, tokens, manifest values or exception details:
            # log only a fixed known message or the exception class name.
            reason = failure_reason(exc)
            try:
                checked_response(api, {"operation": "fail", **identity})
            except Exception:
                log(f"language download {request_id}: failure report not acknowledged ({reason})")
            else:
                log(f"language download {request_id}: download or verification failed ({reason})")
            return True

        # A lost completion response is ambiguous, not evidence of failure.
        # Let the server lease recover; the next claim re-verifies local bytes.
        try:
            checked_response(api, {"operation": "complete", **identity, "receipt": receipt})
        except Exception:
            log(f"language download {request_id}: completion not acknowledged; preserve local files")
        else:
            log(f"language download {request_id}: verified Resource completion")
        return True
