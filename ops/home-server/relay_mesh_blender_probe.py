"""Executed only by Blender with factory startup and autoexec disabled."""
import json
import math
import sys
from pathlib import Path

import bpy

MAX_TRIANGLES = 100_000
TARGET_TRIANGLES = 90_000
MAX_SOURCE_TRIANGLES = 2_000_000


def import_mesh(model):
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    if bpy.ops.import_scene.gltf(filepath=str(model)) != {"FINISHED"}:
        raise ValueError("GLB import failed")


def geometry_metrics(limit):
    triangles = 0
    objects = []
    for obj in bpy.context.scene.objects:
        if not all(math.isfinite(value) for row in obj.matrix_world for value in row):
            raise ValueError("Nonfinite transform")
        if obj.type == "EMPTY":
            continue
        if obj.type != "MESH" or obj.modifiers or obj.data.shape_keys:
            raise ValueError("Expected static geometry")
        objects.append(obj)
        mesh = obj.data
        if not mesh.vertices or not mesh.polygons:
            raise ValueError("Empty mesh")
        if not all(math.isfinite(value) for vertex in mesh.vertices for value in obj.matrix_world @ vertex.co):
            raise ValueError("Nonfinite vertex")
        mesh.calc_loop_triangles()
        if not mesh.loop_triangles or any(not math.isfinite(tri.area) or tri.area <= 0 for tri in mesh.loop_triangles):
            raise ValueError("Degenerate triangle")
        triangles += len(mesh.loop_triangles)
        if len(objects) > 128 or triangles > limit:
            raise ValueError("Pilot geometry budget exceeded")
    if not objects or not triangles:
        raise ValueError("Missing geometry")
    return objects, triangles


def simplify(objects, source_triangles, output):
    # Only geometry is admitted by this pilot. Original bytes remain immutable.
    ratio = TARGET_TRIANGLES / source_triangles
    for obj in objects:
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        modifier = obj.modifiers.new(name="Holodeck runtime budget", type="DECIMATE")
        modifier.decimate_type = "COLLAPSE"
        modifier.ratio = ratio
        modifier.use_collapse_triangulate = True
        if bpy.ops.object.modifier_apply(modifier=modifier.name) != {"FINISHED"}:
            raise ValueError("Mesh simplification failed")
    geometry_metrics(MAX_TRIANGLES)
    if bpy.ops.export_scene.gltf(filepath=str(output), export_format="GLB",
                                 export_materials="NONE", export_animations=False) != {"FINISHED"}:
        raise ValueError("Optimized GLB export failed")
    # Validate the actual exported bytes by importing them into a clean scene.
    import_mesh(output)
    return geometry_metrics(MAX_TRIANGLES)


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    model, report = map(Path, args[:2])
    optimized = Path(args[2]) if len(args) == 3 else None
    import_mesh(model)
    objects, source_triangles = geometry_metrics(
        MAX_SOURCE_TRIANGLES if optimized is not None else MAX_TRIANGLES
    )
    triangles = source_triangles
    method = "none"
    if source_triangles > MAX_TRIANGLES:
        if optimized is None:
            raise ValueError("Pilot geometry budget exceeded")
        objects, triangles = simplify(objects, source_triangles, optimized)
        method = "blender-decimate-collapse"
    report.write_text(json.dumps({"schemaVersion": 1, "blenderVersion": ".".join(map(str, bpy.app.version)),
                                  "meshObjects": len(objects), "triangles": triangles,
                                  "sourceTriangles": source_triangles, "optimization": method}), encoding="utf-8")


if __name__ == "__main__":
    main()
