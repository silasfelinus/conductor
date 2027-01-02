"""Check in Blender that a repaired GLB copy still moves like its source.

Reads two local GLBs and writes one new report. Kind Robots' mesh workshop makes
the copy and proves it byte by byte, texture coordinates and normals included;
this is the independent second opinion on the rig, weights, face shapes,
materials and clips, through Blender's own importer, skinning and playback.

A slimmed copy keeps a subset of the source's points, so its surface is also
measured: how far any source point ends up from the copy in every pose and clip.
"""

import hashlib
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relay_mesh_blender_probe import import_mesh
from relay_mesh_inspection import model_meshes, preflight

POSES = 4
POSE_REACH = 0.5
CLIP_SAMPLES = 3
# glTF stores float32 positions, so two metres round to about a ten-millionth.
TOLERANCE = 1e-5
# A slimmed surface may sit this far from its source, as a share of the model's size.
SLIM_TOLERANCE = 0.02


class Changed(ValueError):
    """The copy lost or moved something its source had."""


def evaluated_points(meshes):
    graph = bpy.context.evaluated_depsgraph_get()
    graph.update()
    points = {}
    for obj in meshes:
        shape = obj.evaluated_get(graph)
        points[obj.name] = [tuple(obj.matrix_world @ vertex.co) for vertex in shape.data.vertices]
    return points


def image_digest(image):
    pixels = bytes(image.packed_file.data) if image.packed_file else repr(tuple(image.size)).encode()
    return hashlib.sha256(pixels).hexdigest()


def materials_of(obj):
    found = []
    for slot in obj.data.materials:
        nodes = slot.node_tree.nodes if slot and slot.use_nodes and slot.node_tree else []
        found.append(sorted(image_digest(node.image) for node in nodes
                            if node.type == "TEX_IMAGE" and node.image))
    return found


def identities(obj):
    """Name each vertex by where it is, what moves it and how its face shapes move it."""
    names = {group.index: group.name for group in obj.vertex_groups}
    keys = obj.data.shape_keys.key_blocks if obj.data.shape_keys else []
    return [(
        tuple(vertex.co),
        tuple(sorted((names[item.group], item.weight) for item in vertex.groups if item.weight > 0)),
        tuple(tuple(key.data[vertex.index].co) for key in keys),
    ) for vertex in obj.data.vertices]


def capture(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    digest = preflight(path)
    import_mesh(path)
    meshes = model_meshes()
    rigs = [obj for obj in bpy.context.scene.objects if obj.type == "ARMATURE"]
    result = {
        "digest": digest,
        "bones": {rig.name: [(bone.name, bone.parent.name if bone.parent else None,
                              [tuple(row) for row in bone.matrix_local]) for bone in rig.data.bones]
                  for rig in rigs},
        "materials": {obj.name: materials_of(obj) for obj in meshes},
        "vertices": {obj.name: identities(obj) for obj in meshes},
        "triangles": sum(len(face.vertices) - 2 for obj in meshes for face in obj.data.polygons),
        "faces": {obj.name: [tuple(face.vertices) for face in obj.data.polygons] for obj in meshes},
        "moments": {},
    }
    clips = sorted(bpy.data.actions, key=lambda action: action.name)
    for rig in rigs:
        if rig.animation_data:
            rig.animation_data_clear()
    for rig in rigs:
        for bone in rig.pose.bones:
            bone.matrix_basis.identity()
    for pose in range(POSES):
        for rig in rigs:
            for index, bone in enumerate(rig.pose.bones):
                bone.rotation_mode = "XYZ"
                bone.rotation_euler = [
                    math.sin((index + 1) * (axis + 1.3) + pose * 2.1) * POSE_REACH * bool(pose)
                    for axis in range(3)]
        bpy.context.view_layer.update()
        result["moments"][f"pose {pose}"] = evaluated_points(meshes)
    for rig in rigs:
        for bone in rig.pose.bones:
            bone.rotation_euler = (0, 0, 0)
            bone.rotation_mode = "QUATERNION"
    for clip in clips:
        for rig in rigs:
            rig.animation_data_create().action = clip
            if getattr(clip, "slots", None) and rig.animation_data.action_slot is None:
                fitting = [slot for slot in clip.slots if slot.target_id_type == "OBJECT"]
                if fitting:
                    rig.animation_data.action_slot = fitting[0]
        start, end = clip.frame_range
        for sample in range(CLIP_SAMPLES):
            frame = start + (end - start) * (sample + 0.5) / CLIP_SAMPLES
            bpy.context.scene.frame_set(int(frame), subframe=frame % 1)
            result["moments"][f"{clip.name} at {frame:.2f}"] = evaluated_points(meshes)
    return result


def surface_gap(before, after):
    """The furthest any source point sits from the copy's surface, over every moment."""
    furthest = 0.0
    for moment, parts in before["moments"].items():
        for name, points in parts.items():
            surface = BVHTree.FromPolygons(after["moments"][moment][name], after["faces"][name])
            used = {vertex for face in before["faces"][name] for vertex in face}
            furthest = max([furthest, *(surface.find_nearest(points[vertex])[3] for vertex in used)])
    return furthest


def model_size(captured):
    points = [point for part in captured["moments"]["pose 0"].values() for point in part]
    return math.dist(*([pick(point[axis] for point in points) for axis in range(3)]
                       for pick in (min, max)))


def compare(source, copy, slimmed=False):
    before, after = capture(source), capture(copy)
    for part in ("bones", "materials"):
        if before[part] != after[part]:
            raise Changed(part)
    if before["moments"].keys() != after["moments"].keys():
        raise Changed("animations")
    if before["vertices"].keys() != after["vertices"].keys():
        raise Changed("parts")
    pairs = {}
    for name, vertices in before["vertices"].items():
        known = {}
        for index, identity in enumerate(vertices):
            known.setdefault(identity, index)
        try:
            pairs[name] = [known[identity] for identity in after["vertices"][name]]
        except KeyError:
            raise Changed("vertices") from None
        if slimmed:
            continue
        kept = set(after["vertices"][name])
        low, high = ([pick(point[axis] for point, *_ in vertices) for axis in range(3)]
                     for pick in (min, max))
        if any(min(point[axis] for point, *_ in kept) != low[axis]
               or max(point[axis] for point, *_ in kept) != high[axis] for axis in range(3)):
            raise Changed("bounds")
    furthest = moved = 0.0
    rest = before["moments"]["pose 0"]
    for moment, parts in before["moments"].items():
        for name, points in parts.items():
            for own, source_index in zip(after["moments"][moment][name], pairs[name], strict=True):
                furthest = max(furthest, math.dist(own, points[source_index]))
                moved = max(moved, math.dist(points[source_index], rest[name][source_index]))
    if furthest > TOLERANCE:
        raise Changed("movement")
    gap = surface_gap(before, after) / model_size(before) if slimmed else 0.0
    if gap > SLIM_TOLERANCE:
        raise Changed("surface")
    return {
        "schemaVersion": 1,
        "blenderVersion": bpy.app.version_string,
        "sourceSha256": before["digest"],
        "copySha256": after["digest"],
        "triangles": [before["triangles"], after["triangles"]],
        "bones": sum(len(bones) for bones in before["bones"].values()),
        "momentsCompared": len(before["moments"]),
        "furthestBend": moved,
        "furthestDifference": furthest,
        "surfaceGapShare": gap,
    }


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    slimmed = "--slimmed" in args
    args = [value for value in args if value != "--slimmed"]
    if len(args) != 3:
        raise ValueError("Expected source GLB, copy GLB, new report path and optional --slimmed")
    source, copy, report = map(Path, args)
    if report.exists():
        raise ValueError("Report must be a new file")
    result = compare(source, copy, slimmed)
    with report.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, allow_nan=False)


if __name__ == "__main__":
    main()
