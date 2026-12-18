"""Prepare a non-catalogued, digest-bound static prop for runtime review."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from relay_mesh_executor import CHILD_ENV
from relay_mesh_staging import MAX_MESH_BYTES, _publish, _read
from relay_mesh_validation import preflight_glb
from relay_subprocess import background_creation_flags

BUDGET = 10_000


def sha(data):
    return hashlib.sha256(data).hexdigest()


def prepare(source, expected_sha, blender, output, *, run=subprocess.run):
    source, blender, output = map(Path, (source, blender, output))
    if not re.fullmatch(r"[a-f0-9]{64}", expected_sha):
        raise ValueError("Expected delivered SHA-256")
    if not blender.is_absolute() or not blender.is_file():
        raise ValueError("Expected configured absolute Blender executable")
    if not output.is_absolute() or output.exists() or output.is_symlink():
        raise ValueError("Output must be a new absolute candidate directory")
    if output.parent.resolve(strict=True) != output.parent:
        raise ValueError("Output parent redirected")
    data = _read(source.absolute(), MAX_MESH_BYTES)
    if sha(data) != expected_sha:
        raise ValueError("Source SHA-256 does not match delivered receipt")
    preflight_glb(data)
    probe = Path(__file__).resolve().with_name("relay_mesh_blender_probe.py")
    with tempfile.TemporaryDirectory(prefix="holodeck-runtime-", dir=output.parent) as tmp:
        work = Path(tmp)
        model, report, derivative = work / "source.glb", work / "metrics.json", work / "optimized.glb"
        model.write_bytes(data)
        result = run(
            [str(blender.resolve()), "--background", "--factory-startup", "--disable-autoexec",
             "--python-exit-code", "1", "--python", str(probe), "--",
             str(model), str(report), str(derivative), str(BUDGET)],
            cwd=work, env={k: v for k, v in os.environ.items() if k.upper() in CHILD_ENV},
            timeout=120, check=False, shell=False, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, creationflags=background_creation_flags(),
        )
        if result.returncode:
            raise ValueError("Blender rejected runtime candidate")
        metrics = json.loads(_read(report, 4096))
        triangles, original = metrics.get("triangles"), metrics.get("sourceTriangles")
        changed = original != triangles
        if (metrics.get("schemaVersion") != 1 or type(triangles) is not int
                or type(original) is not int or not 0 < triangles <= BUDGET
                or not triangles <= original <= 2_000_000
                or type(metrics.get("meshObjects")) is not int
                or not 0 < metrics["meshObjects"] <= 128
                or not isinstance(metrics.get("blenderVersion"), str)
                or not re.fullmatch(r"[0-9.]{1,30}", metrics["blenderVersion"])
                or changed != (original > BUDGET)
                or metrics.get("optimization") != ("blender-decimate-collapse" if changed else "none")
                or changed != derivative.exists()):
            raise ValueError("Invalid runtime candidate metrics")
        candidate = _read(derivative, MAX_MESH_BYTES) if changed else data
        preflight_glb(candidate)
        if changed and sha(candidate) == expected_sha:
            raise ValueError("Optimization must produce a distinct artifact")
    if _read(source.absolute(), MAX_MESH_BYTES) != data:
        raise ValueError("Delivered source changed during candidate preparation")
    output.mkdir()
    receipt = {
        "schemaVersion": 1, "status": "runtime-candidate", "approval": "not-reviewed",
        "sourceSha256": expected_sha, "triangleBudget": BUDGET, "metrics": metrics,
        "artifact": {"filename": "model.glb", "bytes": len(candidate), "sha256": sha(candidate)},
    }
    _publish(output / "model.glb", candidate)
    _publish(output / "receipt.json", (json.dumps(receipt, sort_keys=True) + "\n").encode())
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--blender", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    print(json.dumps(prepare(args.source, args.sha256, args.blender, args.output), indent=2))


if __name__ == "__main__":
    main()
