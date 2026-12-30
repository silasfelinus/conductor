from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from foundry_inventory import checkpoints, sanitize


class FoundryInventoryTests(unittest.TestCase):
    def test_scan_only_weight_metadata_in_named_categories(self):
        with TemporaryDirectory() as temp:
            path = Path(temp)
            (path / "SDXL").mkdir()
            (path / "SDXL" / "sample.safetensors").write_bytes(b"x")
            (path / "remainder.gguf").touch()
            (path / "unrelated.png").touch()
            self.assertEqual(checkpoints(path), [
                {"file": "remainder.gguf", "bytes": 0},
                {"file": "SDXL/sample.safetensors", "bytes": 1},
            ])

    def test_private_audit_fields_are_independent_and_strict(self):
        row = dict(id="pet-01", reference="canonical-private", model="local-glb",
                   rig="verified", authorization="absent", runtime_evidence="fixture", rights="owner")
        self.assertEqual(sanitize([row]), [row])
        for altered in (dict(row, id="private-name"), dict(row, rights="https://example.test"),
                        dict(row, notes="private"), row):
            with self.subTest(altered=altered), self.assertRaises(ValueError):
                sanitize([row, altered])


if __name__ == "__main__":
    unittest.main()
