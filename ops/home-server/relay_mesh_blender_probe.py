"""Executed only by Blender with factory startup and autoexec disabled."""
import json
import math
import sys
from pathlib import Path

import bpy


def main():
    model, report = map(Path, sys.argv[sys.argv.index("--") + 1:])
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    if bpy.ops.import_scene.gltf(filepath=str(model)) != {"FINISHED"}:
        raise ValueError("GLB import failed")
    triangles = 0
    count = 0
    for obj in bpy.context.scene.objects:
        if not all(math.isfinite(value) for row in obj.matrix_world for value in row):
            raise ValueError("Nonfinite transform")
        if obj.type == "EMPTY":
            continue
        if obj.type != "MESH" or obj.modifiers or obj.data.shape_keys:
            raise ValueError("Expected static geometry")
        count += 1
        mesh = obj.data
        if not mesh.vertices or not mesh.polygons:
            raise ValueError("Empty mesh")
        if not all(math.isfinite(value) for vertex in mesh.vertices for value in obj.matrix_world @ vertex.co):
            raise ValueError("Nonfinite vertex")
        mesh.calc_loop_triangles()
        if not mesh.loop_triangles or any(not math.isfinite(tri.area) or tri.area <= 0 for tri in mesh.loop_triangles):
            raise ValueError("Degenerate triangle")
        triangles += len(mesh.loop_triangles)
        if count > 128 or triangles > 100_000:
            raise ValueError("Pilot geometry budget exceeded")
    if not count or not triangles:
        raise ValueError("Missing geometry")
    report.write_text(json.dumps({"schemaVersion": 1, "blenderVersion": ".".join(map(str, bpy.app.version)),
                                  "meshObjects": count, "triangles": triangles}), encoding="utf-8")


if __name__ == "__main__":
    main()
