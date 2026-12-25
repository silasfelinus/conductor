"""Executed only by Blender with factory startup and autoexec disabled."""
import json
import math
import sys
from pathlib import Path

import bpy
import bmesh  # after bpy: bmesh only loads once bpy has

MAX_TRIANGLES = 100_000
TARGET_TRIANGLES = 90_000
MAX_SOURCE_TRIANGLES = 2_000_000
# Islands smaller than this share of the source are specks, not parts.
FLOATER_SHARE = 0.01
COLLAPSE_PASSES = 4
REMESH_HEADROOM = 1.5
# The rebuild starts with voxels this small against the longest side, then lets
# collapse do the shrinking. Voxels sized for the budget itself melted chests
# and tore thin hat brims (#85159, #85177, #85194, #85195 at 10,000).
REMESH_DETAIL = 160
# Faces this small against the object's own size are slivers that round to
# zero area once the GLB stores float32 positions.
SLIVER_SHARE = 1e-5


class Reject(ValueError):
    """The geometry itself is unacceptable; the same bytes always fail."""

    def __init__(self, reason, detail=None):
        super().__init__(reason)
        self.reason = reason
        # Only a size refusal carries what was measured, so the operator can
        # tell a too-big model from one that would not simplify far enough.
        self.detail = detail


def import_mesh(model):
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    if bpy.ops.import_scene.gltf(filepath=str(model)) != {"FINISHED"}:
        raise Reject("import-failed")


def geometry_metrics(limit, stage="source"):
    triangles = 0
    objects = []
    for obj in bpy.context.scene.objects:
        if not all(math.isfinite(value) for row in obj.matrix_world for value in row):
            raise Reject("nonfinite-geometry")
        if obj.type == "EMPTY":
            continue
        if obj.type != "MESH" or obj.modifiers or obj.data.shape_keys:
            raise Reject("not-static")
        objects.append(obj)
        mesh = obj.data
        if not mesh.vertices or not mesh.polygons:
            raise Reject("empty-mesh")
        if not all(math.isfinite(value) for vertex in mesh.vertices for value in obj.matrix_world @ vertex.co):
            raise Reject("nonfinite-geometry")
        mesh.calc_loop_triangles()
        if not mesh.loop_triangles or any(not math.isfinite(tri.area) or tri.area <= 0 for tri in mesh.loop_triangles):
            raise Reject("degenerate-triangle")
        triangles += len(mesh.loop_triangles)
    if len(objects) > 128 or triangles > limit:
        raise Reject("over-budget", {"stage": stage, "triangles": triangles,
                                     "meshObjects": len(objects)})
    if not objects or not triangles:
        raise Reject("missing-geometry")
    return objects, triangles


def weld_distance(objects):
    # Merge only coincident points: a millionth of the model's diagonal.
    points = [obj.matrix_world @ vertex.co for obj in objects for vertex in obj.data.vertices]
    low = [min(point[i] for point in points) for i in range(3)]
    high = [max(point[i] for point in points) for i in range(3)]
    return max(math.dist(low, high) * 1e-6, 1e-9)


def weld(mesh, distance):
    shape = bmesh.new()
    shape.from_mesh(mesh)
    bmesh.ops.remove_doubles(shape, verts=shape.verts, dist=distance)
    shape.to_mesh(mesh)
    shape.free()


def open_edge_fraction(objects, distance):
    """Share of edges with one face once coincident points are merged."""
    open_edges = edges = 0
    for obj in objects:
        shape = bmesh.new()
        shape.from_mesh(obj.data)
        bmesh.ops.remove_doubles(shape, verts=shape.verts, dist=distance)
        edges += len(shape.edges)
        open_edges += sum(1 for edge in shape.edges if len(edge.link_faces) == 1)
        shape.free()
    return open_edges / edges if edges else 1.0


def drop_floaters(objects, source_triangles):
    """Delete welded islands below FLOATER_SHARE of the model's triangles.

    Hunyuan's surface-net decode leaves thousands of specks around the body.
    Collapse cannot shrink a tiny closed island, so they alone kept #84699's
    simplified copy at 529,594 triangles. The largest island always stays.
    """
    floor = source_triangles * FLOATER_SHARE
    islands = []
    for obj in objects:
        shape = bmesh.new()
        shape.from_mesh(obj.data)
        shape.faces.ensure_lookup_table()
        seen = set()
        for start in shape.faces:
            if start.index in seen:
                continue
            seen.add(start.index)
            group, stack = [], [start]
            while stack:
                face = stack.pop()
                group.append(face.index)
                for edge in face.edges:
                    for other in edge.link_faces:
                        if other.index not in seen:
                            seen.add(other.index)
                            stack.append(other)
            triangles = sum(len(shape.faces[i].verts) - 2 for i in group)
            islands.append((triangles, obj, group))
        shape.free()
    keep = max(islands, key=lambda island: island[0])
    doomed = {}
    for island in islands:
        triangles, obj, group = island
        if triangles < floor and island is not keep:
            doomed.setdefault(obj.name, []).extend(group)
    for obj in objects:
        if obj.name not in doomed:
            continue
        shape = bmesh.new()
        shape.from_mesh(obj.data)
        shape.faces.ensure_lookup_table()
        bmesh.ops.delete(shape, geom=[shape.faces[i] for i in doomed[obj.name]], context="FACES")
        shape.to_mesh(obj.data)
        shape.free()
    survivors = [obj for obj in objects if obj.data.polygons]
    for obj in objects:
        if not obj.data.polygons:
            bpy.data.objects.remove(obj, do_unlink=True)
    remaining = 0
    for obj in survivors:
        obj.data.calc_loop_triangles()
        remaining += len(obj.data.loop_triangles)
    return survivors, remaining


def triangle_count(objects):
    total = 0
    for obj in objects:
        obj.data.calc_loop_triangles()
        total += len(obj.data.loop_triangles)
    return total


def apply_modifier(objects, kind, **settings):
    for obj in objects:
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        modifier = obj.modifiers.new(name="Holodeck runtime budget", type=kind)
        for key, value in settings.items():
            setattr(modifier, key, value)
        if bpy.ops.object.modifier_apply(modifier=modifier.name) != {"FINISHED"}:
            raise Reject("simplify-failed")


def collapse(objects, target):
    """Collapse towards the target until it is met or stops shrinking."""
    current = triangle_count(objects)
    for _ in range(COLLAPSE_PASSES):
        if current <= target:
            break
        apply_modifier(objects, "DECIMATE", decimate_type="COLLAPSE",
                       ratio=min(1.0, target / current), use_collapse_triangulate=True)
        after = triangle_count(objects)
        stalled = after > current * 0.95
        current = after
        if stalled:
            break
    return current


def remesh(objects, target, limit):
    """Voxel-rebuild each object, finely first, then collapse to the target."""
    areas = []
    for obj in objects:
        # Work in world units so one voxel size means the same everywhere.
        obj.data.transform(obj.matrix_world)
        obj.matrix_world.identity()
        areas.append(sum(polygon.area for polygon in obj.data.polygons))
    total = sum(areas)
    if not math.isfinite(total) or total <= 0:
        raise Reject("simplify-failed")
    # A voxel quad is two triangles; this size lands a little above the target
    # and is the coarsest worth using. Start finer and only grow towards it.
    coarsest = math.sqrt(2 * total / (REMESH_HEADROOM * target))
    corners = [vertex.co for obj in objects for vertex in obj.data.vertices]
    longest = max(max(co[i] for co in corners) - min(co[i] for co in corners) for i in range(3))
    voxel = min(coarsest, longest / REMESH_DETAIL)
    while True:
        apply_modifier(objects, "REMESH", mode="VOXEL", voxel_size=voxel, adaptivity=0.0)
        for obj in [obj for obj in objects if not obj.data.polygons]:
            objects.remove(obj)
            bpy.data.objects.remove(obj, do_unlink=True)
        if not objects:
            raise Reject("simplify-failed")
        current = collapse(objects, target)
        if current <= limit or voxel >= coarsest:
            return current
        voxel = min(coarsest, voxel * 1.5)


def local_diagonal(mesh):
    points = [vertex.co for vertex in mesh.vertices]
    low = [min(point[i] for point in points) for i in range(3)]
    high = [max(point[i] for point in points) for i in range(3)]
    return math.dist(low, high)


def drop_slivers(objects):
    """Collapse or delete the zero-area faces that collapse and remesh leave.

    #84972 simplified within budget and was then refused as
    degenerate-triangle: repeated collapse leaves needle faces whose area
    is zero, or rounds to zero in the exported float32 positions.
    """
    for obj in objects:
        mesh = obj.data
        size = max(local_diagonal(mesh) * SLIVER_SHARE, 1e-12)
        shape = bmesh.new()
        shape.from_mesh(mesh)
        bmesh.ops.dissolve_degenerate(shape, dist=size, edges=shape.edges[:])
        slivers = [face for face in shape.faces
                   if not math.isfinite(face.calc_area()) or face.calc_area() <= size * size]
        if slivers:
            bmesh.ops.delete(shape, geom=slivers, context="FACES")
        loose = [vertex for vertex in shape.verts if not vertex.link_faces]
        if loose:
            bmesh.ops.delete(shape, geom=loose, context="VERTS")
        shape.to_mesh(mesh)
        shape.free()
    for obj in [obj for obj in objects if not obj.data.polygons]:
        objects.remove(obj)
        bpy.data.objects.remove(obj, do_unlink=True)
    if not objects:
        raise Reject("simplify-failed")


def material_profile(objects):
    """Count used materials and embedded texture dimensions, not unused slots.

    GLB imports may split mesh primitives or rename datablocks. Compare unique
    used material datablocks and their image dimensions, not Blender names.
    This is a preservation guard, not a visual similarity measurement.
    """
    used = {}
    for obj in objects:
        slots = obj.data.materials
        for index in {face.material_index for face in obj.data.polygons}:
            if index >= len(slots) or slots[index] is None:
                continue
            material = slots[index]
            dimensions = []
            if material.use_nodes and material.node_tree:
                for node in material.node_tree.nodes:
                    if node.type != "TEX_IMAGE" or node.image is None:
                        continue
                    width, height = map(int, node.image.size)
                    if not 0 < width <= 2048 or not 0 < height <= 2048:
                        raise Reject("over-budget")
                    if not obj.data.uv_layers:
                        raise Reject("import-failed")
                    dimensions.append((width, height))
            used[material.as_pointer()] = tuple(sorted(dimensions))
    return sorted(used.values())


def carries_artwork(profile):
    """True when remeshing or pruning would lose authored materials.

    ComfyUI's SaveGLB gives every shape-only model one flat grey material.
    Treating that as artwork switched off the speck removal and the remesh
    fallback for all Hunyuan models (#85119 stuck at 239,700 triangles). A
    single untextured material survives both steps, so only textures or
    several materials need protecting.
    """
    return len(profile) > 1 or any(profile)


def simplify(objects, source_triangles, output, *, target=TARGET_TRIANGLES, limit=MAX_TRIANGLES):
    # Preserve authored materials and UVs; do not discard small textured parts.
    source_materials = material_profile(objects)
    artwork = carries_artwork(source_materials)
    # Original bytes remain immutable.
    # glTF import keeps one vertex per face corner wherever normals split, so
    # an unwelded mesh decimates as thousands of loose pieces and tears open
    # (Mushroom Throne runtime-v1: 61% open edges from a closed source).
    distance = weld_distance(objects)
    for obj in objects:
        weld(obj.data, distance)
    if artwork:
        remaining = triangle_count(objects)
    else:
        objects, remaining = drop_floaters(objects, source_triangles)
    source_open = open_edge_fraction(objects, distance)
    # Collapse can stall on a raw surface-net decode: #84875 stopped at
    # 324,724 of a 90,000 target in one pass. Repeat while it still shrinks.
    # A stalled collapse has already mangled the surface, so keep the shape as
    # it was for the rebuild to start from.
    untouched = [obj.data.copy() for obj in objects] if remaining > target and not artwork else []
    current = collapse(objects, target)
    # A collapse that stalls short of its target leaves creases even when the
    # count squeaks under the limit (#85192 at 29,052 of 27,000).
    if current > (limit if artwork else target * 1.02):
        if artwork:
            # Voxel remeshing destroys UVs and material boundaries. Refuse an
            # oversized textured candidate instead of silently stripping it.
            raise Reject("over-budget", {"stage": "simplified", "triangles": current,
                                         "meshObjects": len(objects)})
        # Still blocked: rebuild the original surface on a clean voxel grid,
        # which drops the tangled topology collapse cannot pass.
        for obj, mesh in zip(objects, untouched):
            obj.data = mesh
        current = remesh(objects, target, limit)
    drop_slivers(objects)
    for obj in objects:
        obj.data.shade_smooth()
    if open_edge_fraction(objects, distance) > max(source_open * 1.5, 0.02):
        raise Reject("surface-torn")
    geometry_metrics(limit, "simplified")
    if bpy.ops.export_scene.gltf(filepath=str(output), export_format="GLB",
                                 export_materials="EXPORT" if source_materials else "NONE",
                                 export_animations=False) != {"FINISHED"}:
        raise Reject("export-failed")
    # Validate the actual exported bytes by importing them into a clean scene.
    import_mesh(output)
    objects, triangles = geometry_metrics(limit, "simplified")
    if material_profile(objects) != source_materials:
        raise Reject("export-failed")
    return objects, triangles


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    model, report = map(Path, args[:2])
    if len(args) not in (2, 3, 4):
        raise ValueError("Expected model, report and optional optimized path/target")
    optimized = Path(args[2]) if len(args) >= 3 else None
    # An explicit runtime candidate has a stricter budget than the delivery lane.
    limit = int(args[3]) if len(args) == 4 else MAX_TRIANGLES
    if not 1000 <= limit <= MAX_TRIANGLES:
        raise ValueError("Runtime triangle budget outside limits")
    target = min(TARGET_TRIANGLES, int(limit * 0.9))
    try:
        import_mesh(model)
        objects, source_triangles = geometry_metrics(
            MAX_SOURCE_TRIANGLES if optimized is not None else limit
        )
        material_profile(objects)
        triangles = source_triangles
        method = "none"
        if source_triangles > limit:
            if optimized is None:
                raise Reject("over-budget", {"stage": "source", "triangles": source_triangles,
                                             "meshObjects": len(objects)})
            objects, triangles = simplify(objects, source_triangles, optimized, target=target, limit=limit)
            method = "blender-decimate-collapse"
    except Reject as rejection:
        # Name the reason for the relay, then still exit nonzero.
        verdict = {"schemaVersion": 1, "rejected": rejection.reason}
        if rejection.detail is not None:
            verdict["detail"] = rejection.detail
        report.write_text(json.dumps(verdict), encoding="utf-8")
        raise
    report.write_text(json.dumps({"schemaVersion": 1, "blenderVersion": ".".join(map(str, bpy.app.version)),
                                  "meshObjects": len(objects), "triangles": triangles,
                                  "sourceTriangles": source_triangles, "optimization": method}), encoding="utf-8")


if __name__ == "__main__":
    main()
