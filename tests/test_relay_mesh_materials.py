"""Exercise the shared headless Blender optimizer against a generated GLB.

No GPU, licensed assets or network; CI without Blender skips this host test.
"""
import json
import shutil
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path

BLENDER = shutil.which("blender")
PROBE = Path(__file__).resolve().parents[1] / "ops/home-server/relay_mesh_blender_probe.py"
FIXTURE = """
import bpy, sys
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64)
obj = bpy.context.object
mat = bpy.data.materials.new('Fixture material')
mat.use_nodes = True
node = mat.node_tree.nodes.new('ShaderNodeTexImage')
image = bpy.data.images.new('Fixture', width=8, height=8)
image.pixels = [0.1, 0.7, 0.3, 1.0] * 64
image.pack()
node.image = image
mat.node_tree.links.new(node.outputs['Color'],
    mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'])
obj.data.materials.append(mat)
bpy.ops.export_scene.gltf(filepath=sys.argv[sys.argv.index('--') + 1],
    export_format='GLB')
"""

# Cubes in a 3D checkerboard: four faces meet at every shared edge, so collapse
# cannot remove any of them. All in one untextured material.
STUBBORN = """
import bpy, bmesh, sys
from mathutils import Matrix
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
shape = bmesh.new()
for x in range(14):
    for y in range(14):
        for z in range(14):
            if (x + y + z) % 2 == 0:
                bmesh.ops.create_cube(shape, size=1, matrix=Matrix.Translation((x, y, z)))
mesh = bpy.data.meshes.new('Stubborn')
shape.to_mesh(mesh)
mesh.materials.append(bpy.data.materials.new('Default grey'))
bpy.context.collection.objects.link(bpy.data.objects.new('Stubborn', mesh))
bpy.ops.export_scene.gltf(filepath=sys.argv[sys.argv.index('--') + 1], export_format='GLB')
"""


def document(path):
    data = path.read_bytes()
    size = struct.unpack_from("<I", data, 12)[0]
    return json.loads(data[20:20 + size])


@unittest.skipUnless(BLENDER, "Blender executable unavailable")
class MeshMaterialTests(unittest.TestCase):
    def test_textured_derivative_retains_embedded_image_and_uv(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            fixture, source = root / "fixture.py", root / "source.glb"
            report, output = root / "report.json", root / "optimized.glb"
            fixture.write_text(FIXTURE, encoding="utf-8")
            command = [BLENDER, "--background", "--factory-startup", "--disable-autoexec",
                       "--python-exit-code", "1", "--python"]
            subprocess.run([*command, str(fixture), "--", str(source)],
                           check=True, timeout=60, capture_output=True)
            original = source.read_bytes()
            subprocess.run([*command, str(PROBE), "--", str(source), str(report),
                            str(output), "10000"], check=True, timeout=90, capture_output=True)
            metrics = json.loads(report.read_text(encoding="utf-8"))
            self.assertGreater(metrics["sourceTriangles"], 10_000)
            self.assertLessEqual(metrics["triangles"], 10_000)
            self.assertEqual(source.read_bytes(), original)
            gltf = document(output)
            self.assertTrue(gltf["images"])
            self.assertIn("bufferView", gltf["images"][0])
            primitive = gltf["meshes"][0]["primitives"][0]
            self.assertIn("TEXCOORD_0", primitive["attributes"])
            material = gltf["materials"][primitive["material"]]
            self.assertIn("baseColorTexture", material["pbrMetallicRoughness"])

    def test_geometry_only_derivative_has_no_new_material(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            fixture, source = root / "fixture.py", root / "source.glb"
            report, output = root / "report.json", root / "optimized.glb"
            fixture.write_text(FIXTURE.replace("export_format='GLB')",
                "export_format='GLB', export_materials='NONE')"), encoding="utf-8")
            command = [BLENDER, "--background", "--factory-startup", "--disable-autoexec",
                       "--python-exit-code", "1", "--python"]
            subprocess.run([*command, str(fixture), "--", str(source)],
                           check=True, timeout=60, capture_output=True)
            subprocess.run([*command, str(PROBE), "--", str(source), str(report),
                            str(output), "10000"], check=True, timeout=90, capture_output=True)
            self.assertLessEqual(json.loads(report.read_text(encoding="utf-8"))["triangles"], 10000)
            self.assertFalse(document(output).get("materials"))
            self.assertFalse(document(output).get("images"))

    def test_flat_default_material_does_not_stop_simplifying(self):
        """ComfyUI gives shape-only models one grey material (#85119)."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            fixture, source = root / "fixture.py", root / "source.glb"
            report, output = root / "report.json", root / "optimized.glb"
            fixture.write_text(STUBBORN, encoding="utf-8")
            command = [BLENDER, "--background", "--factory-startup", "--disable-autoexec",
                       "--python-exit-code", "1", "--python"]
            subprocess.run([*command, str(fixture), "--", str(source)],
                           check=True, timeout=60, capture_output=True)
            subprocess.run([*command, str(PROBE), "--", str(source), str(report),
                            str(output), "10000"], check=True, timeout=90, capture_output=True)
            metrics = json.loads(report.read_text(encoding="utf-8"))
            self.assertLessEqual(metrics["triangles"], 10_000)
            self.assertEqual(len(document(output)["materials"]), 1)


if __name__ == "__main__":
    unittest.main()
