"""Validate a staged static mesh with a trusted local Blender subprocess."""
import json
import os
import re
import struct
import subprocess
import tempfile
from pathlib import Path

from relay_mesh_delivery import _artifact, _folder, _json, _sha
from relay_mesh_executor import (CHILD_ENV, _attempt_id, _local_directory, mesh_payload,
                                 plain_or_coloured)
from relay_mesh_staging import MAX_MESH_BYTES, _publish, _read
from relay_subprocess import background_creation_flags

MAX_JSON_BYTES = 4 * 1024 * 1024
MAX_TRIANGLES = 100_000
MAX_SOURCE_TRIANGLES = 2_000_000
REJECTIONS = {
    "import-failed", "nonfinite-geometry", "not-static", "empty-mesh", "degenerate-triangle",
    "over-budget", "missing-geometry", "simplify-failed", "surface-torn", "export-failed",
}


class MeshRejected(ValueError):
    """Blender examined the staged bytes and refused them; a retry cannot pass."""

    def __init__(self, reason, detail=None):
        super().__init__(f"Blender rejected staged mesh ({reason})")
        self.reason = reason
        self.detail = detail


def rejection_detail(value):
    """What Blender measured when it refused a mesh, or None if malformed."""
    if (isinstance(value, dict) and set(value) == {"stage", "triangles", "meshObjects"}
            and value["stage"] in {"source", "simplified"}
            and all(type(value[key]) is int and 0 <= value[key] <= 2**31 - 1
                    for key in ("triangles", "meshObjects"))):
        return {"stage": value["stage"], "triangles": value["triangles"],
                "meshObjects": value["meshObjects"]}
    return None


def _check_metrics(metrics, *, optimized):
    version = metrics.get("blenderVersion")
    triangles = metrics.get("triangles")
    source = metrics.get("sourceTriangles", triangles)
    method = metrics.get("optimization", "none")
    if (not isinstance(version, str) or not re.fullmatch(r"[0-9.]{1,30}", version)
            or type(triangles) is not int or not 0 < triangles <= MAX_TRIANGLES
            or type(source) is not int or not triangles <= source <= MAX_SOURCE_TRIANGLES
            or type(metrics.get("meshObjects")) is not int or not 0 < metrics["meshObjects"] <= 128
            or (optimized and (method != "blender-decimate-collapse" or source <= MAX_TRIANGLES))
            or (not optimized and (method != "none" or source != triangles))):
        raise ValueError("Invalid Blender geometry metrics")
    return version


def preflight_glb(data):
    """The pilot accepts only self-contained, unextended GLB 2.0 geometry."""
    if len(data) < 20 or data[:8] != b"glTF\x02\x00\x00\x00":
        raise ValueError("Invalid GLB header")
    size, length, kind = struct.unpack_from("<III", data, 8)
    if size != len(data) or not 0 < length <= MAX_JSON_BYTES or length % 4:
        raise ValueError("Invalid GLB JSON size")
    end = 20 + length
    if kind != 0x4E4F534A or end + 8 > size:
        raise ValueError("Expected JSON and embedded BIN chunks")
    binary_size, binary_kind = struct.unpack_from("<II", data, end)
    if binary_kind != 0x004E4942 or binary_size % 4 or end + 8 + binary_size != size:
        raise ValueError("Invalid GLB binary chunk")
    doc = json.loads(data[20:end])
    if (not isinstance(doc, dict) or doc.get("asset", {}).get("version") != "2.0"
            or not doc.get("meshes") or doc.get("animations") or doc.get("skins")
            or doc.get("extensionsRequired") or doc.get("extensionsUsed")):
        raise ValueError("Expected static unextended GLB")
    # URI and extension keys anywhere are rejected before Blender sees bytes.
    stack = [doc]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            if "uri" in item or "extensions" in item:
                raise ValueError("External or extended GLB resources refused")
            stack.extend(item.values())
        elif isinstance(item, list):
            stack.extend(item)
    buffers = doc.get("buffers")
    if (not isinstance(buffers, list) or len(buffers) != 1
            or not isinstance(buffers[0], dict)
            or type(buffers[0].get("byteLength")) is not int
            or not 0 < buffers[0]["byteLength"] <= binary_size
            or binary_size - buffers[0]["byteLength"] > 3):
        raise ValueError("Expected one embedded buffer")


class BlenderMeshValidator:
    """Validate geometry and derive a budgeted runtime copy when necessary."""

    def __init__(self, executable, *, run=subprocess.run):
        path = Path(executable)
        if not path.is_absolute() or not path.is_file():
            raise ValueError("Expected configured absolute Blender executable")
        self.executable = path.resolve(strict=True)
        self.script = Path(__file__).resolve().with_name("relay_mesh_blender_probe.py")
        self.run = run

    def validate(self, job, *, staging_root):
        spec = mesh_payload(job)
        folder = _folder(_local_directory(staging_root) / _attempt_id(job))
        source, source_digest = _json(folder / "receipt.json")
        if (source.get("status") != "staged-candidate"
                or source.get("approval") != "not-reviewed"
                or not plain_or_coloured(source, spec["profile"])
                or source.get("jobId") != job["id"] or source.get("attempt") != job["attempts"]
                or source.get("referenceArtImageId") != spec["referenceArtImageId"]
                or source.get("profile") != spec["profile"] or source.get("seed") != spec["seed"]):
            raise ValueError("Staged receipt does not match reserved attempt")
        data = _artifact(folder, source.get("artifact"), "model.glb")
        preflight_glb(data)
        marker = folder / "validation.json"
        if marker.exists() or marker.is_symlink():
            receipt, _ = _json(marker)
            if (receipt.get("status") != "validated" or receipt.get("validator") != "blender"
                    or receipt.get("sourceReceiptSha256") != source_digest):
                raise ValueError("Conflicting validation receipt")
            validated = _artifact(folder, receipt.get("artifact"), "validated.glb")
            optimized = validated != data
            metrics = receipt.get("metrics")
            if not isinstance(metrics, dict):
                raise ValueError("Missing validation metrics")
            _check_metrics(metrics, optimized=optimized)
            if optimized and receipt.get("sourceArtifactSha256") != _sha(data):
                raise ValueError("Optimized receipt does not bind original bytes")
            preflight_glb(validated)
            return receipt
        # A private snapshot prevents Blender reading a changing staged file.
        with tempfile.TemporaryDirectory(dir=folder, prefix=".blender-") as work:
            work = Path(work)
            model, report = work / "candidate.glb", work / "report.json"
            optimized_path = work / "optimized.glb"
            model.write_bytes(data)
            env = {k: v for k, v in os.environ.items() if k.upper() in CHILD_ENV}
            result = self.run(
                [str(self.executable), "--background", "--factory-startup", "--disable-autoexec",
                 "--python-exit-code", "1", "--python", str(self.script), "--",
                 str(model), str(report), str(optimized_path)],
                cwd=work, env=env, timeout=90, check=False, shell=False,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                creationflags=background_creation_flags(),
            )
            if result.returncode != 0:
                # Only a reason the probe wrote itself is final. A crash, a
                # timeout or a missing report stays an ordinary retryable error.
                try:
                    verdict, _ = _json(report)
                except (OSError, ValueError):
                    verdict = None
                if (isinstance(verdict, dict)
                        and set(verdict) in ({"schemaVersion", "rejected"},
                                             {"schemaVersion", "rejected", "detail"})
                        and verdict["schemaVersion"] == 1 and verdict["rejected"] in REJECTIONS):
                    # Counts only explain the refusal; malformed ones are dropped,
                    # never allowed to turn a final verdict back into a retry.
                    raise MeshRejected(verdict["rejected"], rejection_detail(verdict.get("detail")))
                raise ValueError(f"Blender rejected staged mesh (exit={result.returncode})")
            metrics, _ = _json(report)
            optimized = optimized_path.exists() or optimized_path.is_symlink()
            version = _check_metrics(metrics, optimized=optimized)
            validated = _read(optimized_path, MAX_MESH_BYTES) if optimized else data
            preflight_glb(validated)
            if optimized and validated == data:
                raise ValueError("Optimization did not produce a derivative")
        # Bind both immutable source bytes and the actual validated output.
        if _artifact(folder, source.get("artifact"), "model.glb") != data or _json(folder / "receipt.json")[1] != source_digest:
            raise ValueError("Staged candidate changed during validation")
        receipt = {"schemaVersion": 1, "status": "validated", "validator": "blender",
                   "validatorVersion": version, "sourceReceiptSha256": source_digest,
                   "sourceArtifactSha256": _sha(data),
                   "metrics": metrics, "artifact": {"filename": "validated.glb",
                   "bytes": len(validated), "sha256": _sha(validated)}}
        _publish(folder / "validated.glb", validated)
        _publish(marker, (json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n").encode())
        return receipt
