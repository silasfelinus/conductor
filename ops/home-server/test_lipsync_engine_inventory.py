import tempfile
import unittest
from pathlib import Path

from lipsync_engine_inventory import engines_for, inventory


class InventoryTests(unittest.TestCase):
    def test_names_map_to_engines(self):
        self.assertEqual(engines_for("ComfyUI-MuseTalk"), ["musetalk"])
        self.assertEqual(engines_for("ComfyUI-LivePortraitKJ"), ["liveportrait"])
        self.assertEqual(engines_for("wan2.1_vace_14B.safetensors"), ["vace", "wan"])
        self.assertEqual(engines_for("ComfyUI-Manager"), [])
        self.assertEqual(engines_for("shallow_model"), [])

    def test_reads_names_sizes_and_license_line_only(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            node = root / "custom_nodes" / "ComfyUI-MuseTalk"
            node.mkdir(parents=True)
            (node / "LICENSE").write_text("\nMIT License\nmore text\n", encoding="utf-8")
            (root / "custom_nodes" / "ComfyUI-Manager").mkdir()
            (root / "custom_nodes" / "ComfyUI-LivePortraitKJ").mkdir()
            weights = root / "models" / "musetalk"
            weights.mkdir(parents=True)
            (weights / "unet.pth").write_bytes(b"x" * 12)
            (weights / "notes.txt").write_text("ignored", encoding="utf-8")
            (root / "models" / "checkpoints").mkdir()
            (root / "models" / "checkpoints" / "sdxl.safetensors").write_bytes(b"y")
            result = inventory(root)
        self.assertEqual(
            [entry["name"] for entry in result["customNodes"]],
            ["ComfyUI-LivePortraitKJ", "ComfyUI-MuseTalk"],
        )
        self.assertIsNone(result["customNodes"][0]["license"])
        self.assertEqual(result["customNodes"][1]["license"], "MIT License")
        self.assertEqual(result["models"], [
            {"path": "musetalk/unet.pth", "engines": ["musetalk"], "bytes": 12},
        ])
        self.assertTrue(result["modelListComplete"])
        self.assertEqual(result["enginesSeen"], ["liveportrait", "musetalk"])

    def test_missing_folders_are_unknown_not_empty_success(self):
        with tempfile.TemporaryDirectory() as folder:
            result = inventory(folder)
        self.assertFalse(result["customNodesFolder"])
        self.assertFalse(result["modelsFolder"])
        self.assertFalse(result["modelListComplete"])
        with self.assertRaises(ValueError):
            inventory(Path(folder) / "missing")

    def test_separate_model_folder(self):
        with tempfile.TemporaryDirectory() as comfy, tempfile.TemporaryDirectory() as shared:
            (Path(shared) / "liveportrait").mkdir()
            (Path(shared) / "liveportrait" / "appearance.safetensors").write_bytes(b"z")
            result = inventory(comfy, shared)
        self.assertEqual(result["enginesSeen"], ["liveportrait"])
        self.assertTrue(result["modelListComplete"])


if __name__ == "__main__":
    unittest.main()
