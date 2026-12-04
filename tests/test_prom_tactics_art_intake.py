"""Keep the fast art-intake lane independent of expensive rendering work."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PromTacticsArtIntakeTests(unittest.TestCase):
    def test_manifests_have_36_unique_unpublished_requests(self):
        from scripts.verify_prom_tactics_art_intake import LEDGERS, verify

        self.assertEqual(sum(count for _, count in LEDGERS.values()), 36)
        self.assertTrue(verify(require_jobs=False))


if __name__ == "__main__":
    unittest.main()
