"""Read-only local GLB workshop inspection; never modifies a source mesh."""

import hashlib
import json
import math
import struct
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relay_mesh_blender_probe import MAX_SOURCE_TRIANGLES, Reject, geometry_metrics, import_mesh

MAX_BYTES = 64 * 1024 * 1024
MAX_MESHES = 128


def preflight(path):
    if path.suffix.lower() != ".glb" or not path.is_file():
        raise ValueError("Expected a local GLB")
    if not 20 <= path.stat().st_size <= MAX_BYTES:
        raise ValueError("GLB size outside inspection limit")
    source = path.read_bytes()
    magic, version, total, size, kind = struct.unpack_from("<4sIIII", source)
    if magic != b"glTF" or version != 2 or total != len(source):
        raise ValueError("Invalid GLB header")
    if kind != 0x4E4F534A or size > total - 20 or size % 4:
        raise ValueError("Invalid GLB JSON chunk")
    document = json.loads(source[20:20 + size])
    if not isinstance(document, dict):
        raise ValueError("Invalid GLB document")
    for collection in ("buffers", "images"):
        entries = document.get(collection, [])
        if not isinstance(entries, list) or any(
            not isinstance(entry, dict) or "uri" in entry for entry in entries
        ):
            raise ValueError("GLB external dependencies are not supported")
    return hashlib.sha256(source).hexdigest()


def model_meshes():
    """Scene meshes without the sphere Blender's importer adds to draw bones."""
    helpers = {
        bone.custom_shape for obj in bpy.context.scene.objects if obj.type == "ARMATURE"
        for bone in obj.pose.bones if bone.custom_shape is not None
    }
    return [obj for obj in bpy.context.scene.objects
            if obj.type == "MESH" and obj not in helpers]


def inspect(path):
    source_hash = preflight(path)
    import_mesh(path)
    meshes = model_meshes()
    if not meshes or len(meshes) > MAX_MESHES:
        raise ValueError("Mesh object count outside inspection limit")
    triangles = vertices = degenerate = coincident = zero_normals = 0
    skinned = morph_meshes = unweighted = non_normalized = 0
    materials = set()
    limits = [[math.inf] * 3, [-math.inf] * 3]
    armatures = {obj for obj in bpy.context.scene.objects if obj.type == "ARMATURE"}
    for obj in meshes:
        mesh = obj.data
        mesh.calc_loop_triangles()
        triangles += len(mesh.loop_triangles)
        vertices += len(mesh.vertices)
        if triangles > MAX_SOURCE_TRIANGLES or vertices > MAX_SOURCE_TRIANGLES * 3:
            raise ValueError("Geometry outside inspection limit")
        degenerate += sum(
            not math.isfinite(tri.area) or tri.area <= 0 for tri in mesh.loop_triangles
        )
        positions = set()
        for vertex in mesh.vertices:
            point = obj.matrix_world @ vertex.co
            if not all(math.isfinite(value) for value in point):
                raise ValueError("Nonfinite geometry")
            positions.add(tuple(vertex.co))
            for axis in range(3):
                limits[0][axis] = min(limits[0][axis], point[axis])
                limits[1][axis] = max(limits[1][axis], point[axis])
            normal = vertex.normal
            zero_normals += not all(math.isfinite(n) for n in normal) or normal.length == 0
        coincident += len(mesh.vertices) - len(positions)
        materials.update(mat.as_pointer() for mat in mesh.materials if mat is not None)
        morph_meshes += mesh.shape_keys is not None
        armature_modifiers = [mod for mod in obj.modifiers if mod.type == "ARMATURE"]
        if armature_modifiers:
            skinned += 1
            for vertex in mesh.vertices:
                weights = [group.weight for group in vertex.groups if group.weight > 0]
                unweighted += not weights
                non_normalized += bool(weights) and abs(sum(weights) - 1) > 0.001
    if not triangles or not vertices:
        raise ValueError("Missing geometry")
    static_rejection = None
    try:
        geometry_metrics(MAX_SOURCE_TRIANGLES)
    except Reject as exc:
        static_rejection = exc.reason
    if preflight(path) != source_hash:
        raise ValueError("Source changed during inspection")
    return {
        "schemaVersion": 1,
        "sourceSha256": source_hash,
        "meshObjects": len(meshes),
        "triangles": triangles,
        "vertices": vertices,
        "degenerateTriangles": degenerate,
        "coincidentVertices": coincident,
        "zeroOrInvalidNormals": zero_normals,
        "bounds": {"min": limits[0], "max": limits[1]},
        "materials": len(materials),
        "armatures": len(armatures),
        "bones": sum(len(obj.data.bones) for obj in armatures),
        "skinnedMeshes": skinned,
        "morphMeshes": morph_meshes,
        "unweightedVertices": unweighted,
        "nonNormalizedVertices": non_normalized,
        "staticProbeRejection": static_rejection,
    }


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    if len(args) != 2:
        raise ValueError("Expected source GLB and new report path")
    source, report = map(Path, args)
    if source.resolve() == report.resolve() or report.exists():
        raise ValueError("Report must be a new file distinct from source")
    result = inspect(source)
    with report.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, allow_nan=False)


if __name__ == "__main__":
    main()
