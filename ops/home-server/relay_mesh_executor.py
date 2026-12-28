"""Local Python bridge to Holodeck's trusted mesh executor.

The existing relay must own the GPU lease throughout submission/polling and
reconcile uncertain attempts before retrying. No second worker or catalog
completion. All roots are operator-configured, not supplied by job payloads.
"""
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

from relay_subprocess import background_creation_flags

MAX_REFERENCE_BYTES = 32 * 1024 * 1024
MAX_SAFE_INTEGER = 2**53 - 1
COLOUR_PROFILES = {"trellis2"}
PROFILES = {"mv-turbo", "v2.1"} | COLOUR_PROFILES
NODE_DRIVER = """
import { readFileSync } from 'node:fs'
import { submitMeshCandidate, pollMeshCandidate } from './tools/mesh-executor.mjs'
try {
  const { operation, request, config } = JSON.parse(readFileSync(0, 'utf8'))
  if (!['submit', 'poll'].includes(operation)) throw Error('Invalid operation')
  const fn = operation === 'submit' ? submitMeshCandidate : pollMeshCandidate
  process.stdout.write(JSON.stringify(await fn(request, config)))
} catch (error) {
  // Only fixed categories, never raw messages, paths, or credentials.
  const message = error instanceof Error ? error.message : ''
  const category = message === 'Unregistered option: LoadImage.image' ? 'reference-not-listed'
    : message === 'Staged reference request failed' && error.cause?.name === 'TimeoutError' ? 'reference-timeout'
    : message === 'Staged reference request failed' ? 'reference-transport'
    : message === 'Staged reference unavailable in ComfyUI' ? 'reference-unavailable'
    : message === 'Staged reference integrity mismatch' ? 'reference-integrity'
    : message.startsWith('Comfy schema request failed') ? 'schema-request'
    : message.startsWith('Comfy schema deadline') ? 'schema-deadline'
    : message.startsWith('ComfyUI HTTP ') ? 'comfy-http'
    : message.startsWith('Unregistered option: ') ? 'graph-option'
    : message === 'Mesh attempt output already exists' ? 'output-exists'
    : message === 'Existing local directory required' ? 'local-directory'
    : error?.name === 'TimeoutError' ? 'comfy-timeout'
    : error?.code === 'ENOENT' ? 'local-file-missing'
    : error?.code === 'EACCES' || error?.code === 'EPERM' ? 'local-access'
    : error?.code === 'ENOSPC' ? 'local-space'
    : message.startsWith('Mesh submission uncertain') ? 'submission-uncertain'
    : message === 'ComfyUI mesh execution failed' ? 'generation-failed'
    : 'executor-error'
  process.stderr.write('MESH_ERROR:' + category + '\\n')
  process.exitCode = 1
}
"""
# Never forward KR bearer tokens or NODE_OPTIONS to the child.
CHILD_ENV = {
    "PATH", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "TEMP", "TMP",
    "TMPDIR", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "LANG",
    "LC_ALL",
}


class MeshReconciliationRequired(RuntimeError):
    """Do not release an owned prompt or submit a fresh attempt on this error."""


class MeshNativeExit(MeshReconciliationRequired):
    """Native termination needs an operator restart, not automatic child retries."""


class MeshGenerationFailed(MeshReconciliationRequired):
    """ComfyUI ended this prompt with an error, or its private engine is gone.

    Nothing is still running, so the attempt can be failed and the GPU freed.
    """


def _integer(value, minimum):
    return type(value) is int and minimum <= value <= MAX_SAFE_INTEGER


def mesh_payload(job):
    payload = job.get("payload")
    if isinstance(payload, str):
        payload = json.loads(payload)
    if not isinstance(payload, dict) or payload.get("media") != "mesh-3d":
        raise ValueError("Expected mesh-3d ArtJob")
    spec = payload.get("mesh3d")
    if (
        not isinstance(spec, dict)
        or set(spec) != {"schemaVersion", "profile", "referenceArtImageId", "seed"}
        or type(spec["schemaVersion"]) is not int
        or spec["schemaVersion"] != 1
        or not isinstance(spec["profile"], str)
        or spec["profile"] not in PROFILES
        or not _integer(spec["referenceArtImageId"], 1)
        or not _integer(spec["seed"], 0)
        or "workflow" in payload
        or "images" in payload
    ):
        raise ValueError("Invalid mesh-3d v1 request")
    if job.get("engine") != "COMFY" or job.get("status") != "RUNNING":
        raise ValueError("Expected claimed COMFY ArtJob")
    if not _integer(job.get("id"), 1) or not _integer(job.get("attempts"), 1):
        raise ValueError("Invalid ArtJob attempt identity")
    return spec


def plain_or_coloured(receipt, profile):
    """A shape-only profile must say so; a colour one may fall back to its plain shape."""
    value = receipt.get("geometryOnly")
    return value is True or (value is False and profile in COLOUR_PROFILES)


def _attempt_id(job):
    return f"artjob-{job['id']}-attempt-{job['attempts']}"


def _local_directory(value):
    path = Path(value)
    if not path.is_absolute():
        raise ValueError("Expected absolute local directory")
    root = path.resolve(strict=True)
    if str(root).startswith(("\\\\", "//")) or not root.is_dir():
        raise ValueError("Expected existing local directory")
    return root


def _image_extension(raw):
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if raw.startswith(b"\xff\xd8\xff"):
        return "jpg"
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "webp"
    raise ValueError("Unsupported reference image signature")


def _digest_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def stage_reference(job, *, art_image_id, raw, input_root):
    """Stage authorized bytes obtained by the caller, never a caller file path.

    A content-addressed filename binds the journal request to immutable bytes.
    The source ID must already have been authorized by Kind Robots.
    """
    spec = mesh_payload(job)
    if type(art_image_id) is not int or art_image_id != spec["referenceArtImageId"]:
        raise ValueError("Reference image ID does not match claimed request")
    if not isinstance(raw, bytes) or not 0 < len(raw) <= MAX_REFERENCE_BYTES:
        raise ValueError("Reference bytes outside limits")
    ext = _image_extension(raw)
    sha = hashlib.sha256(raw).hexdigest()
    root = _local_directory(input_root)
    folder = root / "kr-mesh" / _attempt_id(job)
    # Ensure a pre-existing junction/symlink cannot redirect the writes.
    for directory in (root / "kr-mesh", folder):
        if directory.is_symlink() or directory.resolve() != directory:
            raise ValueError("Reference directory redirected")
        directory.mkdir(exist_ok=True)
        if directory.resolve(strict=True) != directory or not directory.is_dir():
            raise ValueError("Reference directory redirected")
    target = folder / f"reference-{sha}.{ext}"
    if not target.exists():
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(
                dir=folder, prefix=".reference-", delete=False
            ) as stream:
                temporary = Path(stream.name)
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            try:
                os.link(temporary, target)
            except FileExistsError:
                pass
        finally:
            if temporary is not None:
                temporary.unlink()
    if (
        target.is_symlink()
        or target.resolve(strict=True) != target
        or not target.is_file()
        or target.stat().st_size != len(raw)
        or _digest_file(target) != sha
    ):
        raise ValueError("Staged reference failed immutable readback")
    return target.relative_to(root).as_posix()


class MeshExecutor:
    """One bounded Node invocation per operation; caller keeps the GPU lease."""

    def __init__(self, *, checkout, input_root, journal_root, output_root,
                 comfy_url, node="node", run=subprocess.run, colour_engine=None):
        self.checkout = _local_directory(checkout)
        self.input_root = _local_directory(input_root)
        self.config = {
            "journalRoot": str(_local_directory(journal_root)),
            "outputRoot": str(_local_directory(output_root)),
            "comfyUrl": comfy_url,
        }
        endpoint = urlsplit(comfy_url)
        if (
            endpoint.scheme != "http"
            or endpoint.hostname not in {"127.0.0.1", "::1", "localhost"}
            or endpoint.username is not None
            or endpoint.password is not None
            or endpoint.path not in {"", "/"}
            or endpoint.query
            or endpoint.fragment
        ):
            raise ValueError("ComfyUI must be loopback HTTP")
        if not (self.checkout / "tools" / "mesh-executor.mjs").is_file():
            raise ValueError("Holodeck mesh executor unavailable")
        self.node = node
        self.run = run
        self.colour_engine = colour_engine

    def colour_ready(self):
        return (self.colour_engine is not None and self.colour_engine.available()
                and (self.checkout / "tools" / "trellis-workflow.mjs").is_file())

    def finish(self, job):
        """Give the card back once a coloured attempt has ended, however it ended."""
        if self.colour_engine is not None and mesh_payload(job)["profile"] in COLOUR_PROFILES:
            self.colour_engine.stop()

    def _colour_config(self, operation, attempt):
        """The private engine's address, started for a new prompt only.

        A prompt lives and dies with that engine: once the journal names one,
        a missing engine means the prompt is over, never something to resubmit.
        """
        engine = self.colour_engine
        journal = Path(self.config["journalRoot"])
        submitted = any((journal / f"{attempt}{end}").exists()
                        for end in (".prompt.json", ".submitting.json"))
        if engine is None:
            raise MeshGenerationFailed(f"No colour engine on this PC for {attempt}")
        if submitted:
            if not engine.running():
                raise MeshGenerationFailed(f"Colour engine stopped during {attempt}")
        elif operation == "submit":
            try:
                engine.start()
            except (OSError, RuntimeError) as error:
                raise MeshGenerationFailed(
                    f"Colour engine unavailable for {attempt} ({type(error).__name__})") from error
        return {**self.config, "comfyUrl": engine.url}

    def _request(self, job, reference):
        spec = mesh_payload(job)
        attempt = _attempt_id(job)
        if not isinstance(reference, str) or not re.fullmatch(
            rf"kr-mesh/{attempt}/reference-[0-9a-f]{{64}}\.(png|jpg|webp)",
            reference,
        ):
            raise ValueError("Reference outside claimed attempt")
        file = self.input_root / reference
        if (
            file.resolve(strict=True) != file
            or not file.is_file()
            or file.stat().st_size > MAX_REFERENCE_BYTES
            or _digest_file(file) != file.stem.removeprefix("reference-")
        ):
            raise ValueError("Staged reference integrity check failed")
        return {
            "jobId": attempt,
            "profile": spec["profile"],
            "seed": spec["seed"],
            "reference": reference,
        }

    def invoke(self, operation, job, reference, *, lease_held):
        if operation not in {"submit", "poll"} or lease_held is not True:
            raise ValueError("Mesh operation requires existing GPU lease")
        request = self._request(job, reference)
        colour = request["profile"] in COLOUR_PROFILES
        config = self._colour_config(operation, request["jobId"]) if colour else self.config
        packet = {"operation": operation, "request": request, "config": config}
        env = {k: v for k, v in os.environ.items() if k.upper() in CHILD_ENV}
        try:
            completed = self.run(
                [self.node, "--input-type=module", "-e", NODE_DRIVER],
                input=json.dumps(packet), text=True, encoding="utf-8",
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=self.checkout,
                env=env, timeout=90, check=False, shell=False,
                creationflags=background_creation_flags(),
            )
            if completed.returncode != 0:
                codes = {"reference-not-listed", "reference-unavailable",
                         "reference-integrity", "reference-timeout", "reference-transport",
                         "schema-request", "schema-deadline", "comfy-http", "graph-option",
                         "output-exists", "local-directory", "comfy-timeout",
                         "local-file-missing", "local-access", "local-space",
                         "submission-uncertain", "generation-failed", "executor-error"}
                category = next((line[11:] for line in completed.stderr.splitlines()
                                 if line.startswith("MESH_ERROR:") and line[11:] in codes),
                                "native-or-unclassified")
                status = completed.returncode & 0xffffffff
                error_type = (MeshNativeExit if completed.returncode < 0 or status >= 0xc0000000
                              else MeshGenerationFailed if category == "generation-failed"
                              else MeshReconciliationRequired)
                raise error_type(
                    f"Mesh {operation} outcome uncertain; reconcile {_attempt_id(job)}; "
                    f"node exit={completed.returncode} "
                    f"(0x{completed.returncode & 0xffffffff:08x}) category={category}"
                )
            result = json.loads(completed.stdout)
            self._validate_result(operation, request, result)
            return result
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            # A timeout or lost response might leave Comfy running. No automatic
            # retry, image fallback, or successful completion here.
            category = ("child-timeout" if isinstance(exc, subprocess.TimeoutExpired)
                        else "child-launch" if isinstance(exc, OSError)
                        else "invalid-child-receipt")
            raise MeshReconciliationRequired(
                f"Mesh {operation} outcome uncertain; reconcile {_attempt_id(job)}; category={category}"
            ) from exc

    @staticmethod
    def _validate_result(operation, request, result):
        if not isinstance(result, dict):
            raise ValueError("Invalid mesh receipt")
        prompt_id = result.get("promptId")
        if not isinstance(prompt_id, str) or not re.fullmatch(
            r"[a-zA-Z0-9_-]{1,128}", prompt_id
        ):
            raise ValueError("Invalid mesh prompt ID")
        if operation == "poll" and result.get("status") == "pending":
            return
        fields = result.get("plan") if operation == "submit" else result
        if not isinstance(fields, dict) or any(
            fields.get(key) != value for key, value in request.items()
        ):
            raise ValueError("Mismatched mesh receipt")
        if operation == "submit":
            if result.get("schemaVersion") != 1 or fields.get("outputKind") != (
                    "textured" if request["profile"] in COLOUR_PROFILES else "geometry-only"):
                raise ValueError("Invalid mesh submission receipt")
            return
        if (
            result.get("schemaVersion") != 1
            or result.get("status") != "candidate"
            or not plain_or_coloured(result, request["profile"])
            or result.get("approval") != "not-reviewed"
            or not isinstance(result.get("inspection"), dict)
            or not isinstance(result["inspection"].get("sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", result["inspection"]["sha256"])
            or not isinstance(result.get("output"), str)
            or not re.fullmatch(
                rf"holodeck/benchmark/{request['jobId']}/"
                rf"{'shape' if request['profile'] in COLOUR_PROFILES and result['geometryOnly'] else 'mesh'}"
                r"_[0-9]+_?\.glb",
                result["output"], re.IGNORECASE
            )
        ):
            raise ValueError("Invalid geometry candidate receipt")
