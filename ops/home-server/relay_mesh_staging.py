"""Immutable local mesh handoff; never publishes or completes an ArtJob."""
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

from relay_mesh_executor import _attempt_id, _local_directory, mesh_payload, plain_or_coloured

MAX_MESH_BYTES = 64 * 1024 * 1024


def _file(path):
    if path.is_symlink() or path.resolve(strict=True) != path or not path.is_file():
        raise ValueError("Expected ordinary file inside configured root")
    return path


def _read(path, limit):
    with _file(path).open("rb") as stream:
        data = stream.read(limit + 1)
    if not data or len(data) > limit:
        raise ValueError("Mesh artifact outside size limits")
    return data


def _publish(path, data):
    """Publish exclusively, accepting an identical artifact on retry."""
    temporary = None
    try:
        if not path.exists():
            with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".stage-", delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            try:
                os.link(temporary, path)
            except FileExistsError:
                pass
        if _read(path, len(data)) != data:
            raise ValueError("Existing staging artifact conflicts with attempt")
    finally:
        if temporary is not None:
            temporary.unlink()


def stage_mesh_candidate(job, candidate, *, input_root, output_root, staging_root):
    """Bind the exact reference and candidate bytes to a local immutable receipt.

    Only trusted executor receipts are accepted; structural/visual validation and
    private Alexandria publication are separate. Local roots are operator config.
    No mutation of source files, catalog, or server job state.
    """
    spec = mesh_payload(job)
    attempt = _attempt_id(job)
    input_root, output_root, staging_root = map(_local_directory, (input_root, output_root, staging_root))
    for root in (input_root, output_root):
        if root == staging_root or root in staging_root.parents or staging_root in root.parents:
            raise ValueError("Staging root must be disjoint from Comfy roots")
    if (not isinstance(candidate, dict) or candidate.get("schemaVersion") != 1
            or candidate.get("jobId") != attempt or candidate.get("status") != "candidate"
            or not plain_or_coloured(candidate, spec["profile"]) or candidate.get("approval") != "not-reviewed"
            or candidate.get("profile") != spec["profile"] or candidate.get("seed") != spec["seed"]
            or not isinstance(candidate.get("promptId"), str)
            or not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", candidate["promptId"])):
        raise ValueError("Mesh candidate does not match job attempt")
    reference = candidate.get("reference")
    output = candidate.get("output")
    if not isinstance(reference, str) or not isinstance(output, str):
        raise ValueError("Mesh candidate path outside attempt")
    ref_match = re.fullmatch(rf"kr-mesh/{attempt}/reference-([0-9a-f]{{64}})\.(png|jpg|webp)", reference or "")
    if not ref_match or not re.fullmatch(rf"holodeck/benchmark/{attempt}/(mesh|shape)_[0-9]+_?\.glb", output or "", re.IGNORECASE):
        raise ValueError("Mesh candidate path outside attempt")
    ref_digest = hashlib.sha256(_read(input_root / reference, 32 * 1024 * 1024)).hexdigest()
    if ref_digest != ref_match[1]:
        raise ValueError("Reference changed after staging")
    data = _read(output_root / output, MAX_MESH_BYTES)
    sha = hashlib.sha256(data).hexdigest()
    inspection = candidate.get("inspection")
    if (not isinstance(inspection, dict) or inspection.get("schemaVersion") != 1
            or inspection.get("sha256") != sha or type(inspection.get("bytes")) is not int
            or inspection["bytes"] != len(data) or data[:8] != b"glTF\x02\x00\x00\x00"
            or len(data) < 20 or int.from_bytes(data[8:12], "little") != len(data)):
        raise ValueError("Mesh candidate bytes do not match inspection")
    receipt = {"schemaVersion": 1, "status": "staged-candidate", "approval": "not-reviewed",
               "jobId": job["id"], "attempt": job["attempts"], "promptId": candidate["promptId"],
               "referenceArtImageId": spec["referenceArtImageId"], "referenceSha256": ref_digest,
               "profile": spec["profile"], "seed": spec["seed"],
               "geometryOnly": candidate["geometryOnly"],
               "artifact": {"filename": "model.glb", "bytes": len(data), "sha256": sha}}
    folder = staging_root / attempt
    folder.mkdir(exist_ok=True)
    if folder.is_symlink() or folder.resolve(strict=True) != folder or not folder.is_dir():
        raise ValueError("Mesh staging directory redirected")
    # Receipt is the commit marker. A crash between links is resumable.
    receipt_bytes = (json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n").encode()
    receipt_path = folder / "receipt.json"
    if receipt_path.exists() and _read(receipt_path, len(receipt_bytes)) != receipt_bytes:
        raise ValueError("Existing staging receipt conflicts with attempt")
    _publish(folder / "model.glb", data)
    _publish(receipt_path, receipt_bytes)
    return receipt
