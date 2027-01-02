"""Run in local Blender: blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P mesh_inspection_blender_test.py."""

import hashlib
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from relay_mesh_inspection import inspect, preflight


class MeshInspectionTests(unittest.TestCase):
    def test_static_and_skinned_fixtures_are_read_only(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bpy.ops.object.select_all(action="SELECT")
            bpy.ops.object.delete(use_global=False)
            bpy.ops.mesh.primitive_cube_add()
            mesh = bpy.context.object
            static = root / "static.glb"
            bpy.ops.export_scene.gltf(filepath=str(static), export_format="GLB")
            bpy.ops.object.armature_add()
            rig = bpy.context.object
            group = mesh.vertex_groups.new(name=rig.data.bones[0].name)
            group.add(list(range(len(mesh.data.vertices))), 1, "REPLACE")
            mesh.modifiers.new("Armature", "ARMATURE").object = rig
            mesh.parent = rig
            skinned = root / "skinned.glb"
            bpy.ops.export_scene.gltf(filepath=str(skinned), export_format="GLB")
            for candidate, expected in ((static, None), (skinned, "not-static")):
                original = candidate.read_bytes()
                receipt = inspect(candidate)
                self.assertEqual(candidate.read_bytes(), original)
                self.assertEqual(
                    receipt["sourceSha256"], hashlib.sha256(original).hexdigest()
                )
                self.assertEqual(receipt["staticProbeRejection"], expected)
                self.assertEqual(receipt["triangles"], 12)
                self.assertEqual(receipt["meshObjects"], 1)
                self.assertEqual(receipt["unweightedVertices"], 0)
                self.assertEqual(receipt["bones"], 0 if expected is None else 1)
                self.assertEqual(receipt["skinnedMeshes"], 0 if expected is None else 1)

    def test_malformed_and_external_dependency_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.glb"
            path.write_bytes(b"bad")
            with self.assertRaises(ValueError):
                preflight(path)
            doc = json.dumps({"buffers": [{"uri": "/private/sample.bin"}]}).encode()
            doc += b" " * (-len(doc) % 4)
            path.write_bytes(
                struct.pack("<4sIIII", b"glTF", 2, len(doc) + 20, len(doc), 0x4E4F534A)
                + doc
            )
            with self.assertRaisesRegex(ValueError, "external dependencies"):
                preflight(path)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(MeshInspectionTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise RuntimeError("Mesh inspection behavior tests failed")
