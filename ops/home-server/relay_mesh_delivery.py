"""Transfer validated mesh artifacts to a configured private storage root.

The validator is a trusted local producer, not a job-supplied path or claim.
This verifies its receipts and bytes, not Blender's semantic/visual checks.
No catalog admission, server completion, GPU release or scratch deletion.
"""
import hashlib
import json
import re
from pathlib import Path

from relay_mesh_executor import (COLOUR_PROFILES, _attempt_id, _local_directory, mesh_payload,
                                 plain_or_coloured)
from relay_mesh_staging import MAX_MESH_BYTES, _publish, _read


MAX_RECEIPT_BYTES = 64 * 1024


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _json(path):
    raw = _read(path, MAX_RECEIPT_BYTES)
    value = json.loads(raw)
    if not isinstance(value, dict) or type(value.get("schemaVersion")) is not int or value["schemaVersion"] != 1:
        raise ValueError("Invalid mesh handoff receipt")
    return value, _sha(raw)


def _folder(path):
    if path.is_symlink() or path.resolve(strict=True) != path or not path.is_dir():
        raise ValueError("Mesh handoff directory redirected")
    return path


def _artifact(folder, entry, name):
    if (not isinstance(entry, dict) or entry.get("filename") != name
            or type(entry.get("bytes")) is not int
            or not 20 <= entry["bytes"] <= MAX_MESH_BYTES
            or not isinstance(entry.get("sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])):
        raise ValueError("Invalid mesh artifact identity")
    data = _read(folder / name, entry["bytes"])
    if (len(data) != entry["bytes"] or _sha(data) != entry["sha256"]
            or data[:8] != b"glTF\x02\x00\x00\x00"
            or int.from_bytes(data[8:12], "little") != len(data)):
        raise ValueError("Mesh artifact digest or header mismatch")
    return data


def deliver_validated_mesh(job, *, staging_root, delivery_root):
    """Return None until a trusted validation receipt exists; never auto-approve.

    The local validator must publish validated.glb, then validation.json,
    exclusively, with schemaVersion=1, status='validated', validator='blender',
    validatorVersion, sourceReceiptSha256 and artifact {filename,bytes,sha256}.
    The existing storage preflight must pass for the configured private root.
    """
    spec = mesh_payload(job)
    attempt = _attempt_id(job)
    stage = _local_directory(staging_root)
    root = Path(delivery_root)
    if not root.is_absolute():
        raise ValueError("Expected absolute private delivery root")
    root = root.resolve(strict=True)
    if not root.is_dir() or root == stage or root in stage.parents or stage in root.parents:
        raise ValueError("Delivery root must be a separate existing directory")
    folder = stage / attempt
    validation = folder / "validation.json"
    if not validation.exists() and not validation.is_symlink():
        return None
    _folder(folder)
    staged, source_digest = _json(folder / "receipt.json")
    if (staged.get("status") != "staged-candidate" or staged.get("approval") != "not-reviewed"
            or not plain_or_coloured(staged, spec["profile"])
            or type(staged.get("jobId")) is not int or staged["jobId"] != job["id"]
            or type(staged.get("attempt")) is not int or staged["attempt"] != job["attempts"]
            or staged.get("referenceArtImageId") != spec["referenceArtImageId"]
            or staged.get("profile") != spec["profile"] or staged.get("seed") != spec["seed"]
            or not isinstance(staged.get("promptId"), str)
            or not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", staged["promptId"])):
        raise ValueError("Staged receipt does not match reserved attempt")
    _artifact(folder, staged.get("artifact"), "model.glb")
    approved, validation_digest = _json(validation)
    if (approved.get("status") != "validated" or approved.get("validator") != "blender"
            or approved.get("sourceReceiptSha256") != source_digest
            or not isinstance(approved.get("validatorVersion"), str)
            or not 0 < len(approved["validatorVersion"]) <= 100):
        raise ValueError("Validation receipt does not bind staged candidate")
    data = _artifact(folder, approved.get("artifact"), "validated.glb")
    target = root / attempt
    target.mkdir(exist_ok=True)
    _folder(target)
    receipt = {"schemaVersion": 1, "status": "private-delivery", "approval": "not-catalogued",
               "jobId": job["id"], "attempt": job["attempts"], "promptId": staged["promptId"],
               "referenceArtImageId": spec["referenceArtImageId"], "sourceReceiptSha256": source_digest,
               "validationReceiptSha256": validation_digest,
               "artifact": {"filename": "model.glb", "bytes": len(data), "sha256": _sha(data)}}
    if spec["profile"] in COLOUR_PROFILES:
        receipt["coloured"] = staged["geometryOnly"] is False
    encoded = (json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n").encode()
    marker = target / "delivery.json"
    if marker.exists() and _read(marker, len(encoded)) != encoded:
        raise ValueError("Conflicting private delivery receipt")
    _publish(target / "model.glb", data)
    _publish(marker, encoded)
    return receipt


def read_staged_candidate(job, *, staging_root):
    """Read an exact committed candidate without requiring Comfy history.

    An absent receipt is not committed. An invalid receipt is a reconciliation
    failure, not permission to generate again.
    """
    spec = mesh_payload(job)
    folder = _local_directory(staging_root) / _attempt_id(job)
    if folder.is_symlink() or folder.resolve() != folder:
        raise ValueError("Mesh staging directory redirected")
    if not folder.exists():
        return None
    _folder(folder)
    marker = folder / "receipt.json"
    if not marker.exists() and not marker.is_symlink():
        return None
    staged, _ = _json(marker)
    if (staged.get("status") != "staged-candidate"
            or staged.get("approval") != "not-reviewed"
            or not plain_or_coloured(staged, spec["profile"])
            or type(staged.get("jobId")) is not int or staged["jobId"] != job["id"]
            or type(staged.get("attempt")) is not int or staged["attempt"] != job["attempts"]
            or type(staged.get("referenceArtImageId")) is not int
            or staged["referenceArtImageId"] != spec["referenceArtImageId"]
            or staged.get("profile") != spec["profile"]
            or type(staged.get("seed")) is not int or staged["seed"] != spec["seed"]
            or not isinstance(staged.get("referenceSha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", staged["referenceSha256"])
            or not isinstance(staged.get("promptId"), str)
            or not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", staged["promptId"])):
        raise ValueError("Staged receipt does not match reserved attempt")
    _artifact(folder, staged.get("artifact"), "model.glb")
    return staged
