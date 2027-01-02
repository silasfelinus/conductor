"""Run in local Blender: blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P mesh_compare_blender_test.py."""

import sys
import tempfile
import unittest
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relay_mesh_compare import Changed, compare


def write_arm(path, *, smooth=False, upper=1.0, joint=1.0, swing=0.8, colour=0.2, drop=False):
    """A two-bone arm: a tall box whose top half follows the upper bone."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.object.armature_add()
    rig = bpy.context.object
    bpy.ops.object.mode_set(mode="EDIT")
    lower = rig.data.edit_bones[0]
    lower.name, lower.tail = "lower", (0, 0, joint)
    bone = rig.data.edit_bones.new("upper")
    bone.head, bone.tail, bone.parent = (0, 0, joint), (0, 0, 2), lower
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1))
    box = bpy.context.object
    box.name = "box"
    for polygon in box.data.polygons:
        polygon.use_smooth = smooth
    if drop:
        box.data.vertices[0].co.x *= 1.1
    for name, vertices, weight in (
        ("lower", [v.index for v in box.data.vertices if v.co.z < 0], 1.0),
        ("upper", [v.index for v in box.data.vertices if v.co.z > 0], upper),
        ("lower", [v.index for v in box.data.vertices if v.co.z > 0], 1 - upper),
    ):
        group = box.vertex_groups.get(name) or box.vertex_groups.new(name=name)
        if weight:
            group.add(vertices, weight, "REPLACE")
    box.modifiers.new("Armature", "ARMATURE").object = rig
    box.parent = rig
    image = bpy.data.images.new("skin", width=2, height=2)
    image.pixels = [colour, 0.5, 0.5, 1.0] * 4
    image.pack()
    material = bpy.data.materials.new("skin")
    material.use_nodes = True
    texture = material.node_tree.nodes.new("ShaderNodeTexImage")
    texture.image = image
    shader = next(node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    material.node_tree.links.new(texture.outputs["Color"], shader.inputs["Base Color"])
    box.data.materials.append(material)
    pose = rig.pose.bones["upper"]
    pose.rotation_mode = "XYZ"
    for frame, angle in ((1, 0.0), (20, swing)):
        pose.rotation_euler = (angle, 0, 0)
        pose.keyframe_insert("rotation_euler", frame=frame)
    bpy.ops.export_scene.gltf(filepath=str(path), export_format="GLB")
    return path


class MeshCompareTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.source = write_arm(self.root / "source.glb")

    def test_a_copy_with_fewer_points_that_moves_the_same_passes(self):
        copy = write_arm(self.root / "copy.glb", smooth=True)
        self.assertNotEqual(copy.read_bytes(), self.source.read_bytes())
        report = compare(self.source, copy)
        self.assertEqual(report["bones"], 2)
        self.assertGreater(report["momentsCompared"], 4)
        self.assertGreater(report["furthestBend"], 0.1)
        self.assertLessEqual(report["furthestDifference"], 1e-5)

    def test_every_kind_of_damage_is_named(self):
        for reason, damage in (
            ("vertices", {"upper": 0.5}),
            ("vertices", {"drop": True}),
            ("bones", {"joint": 0.7}),
            ("movement", {"swing": 0.2}),
            ("materials", {"colour": 0.9}),
        ):
            with self.subTest(reason=reason, damage=damage):
                copy = write_arm(self.root / "damaged.glb", **damage)
                with self.assertRaisesRegex(Changed, reason):
                    compare(self.source, copy)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(MeshCompareTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise RuntimeError("Mesh comparison behavior tests failed")
