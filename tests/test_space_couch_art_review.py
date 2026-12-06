import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from space_couch_art_review import approved_plan, review_rows


class SpaceCouchArtReviewTest(unittest.TestCase):
    def test_frozen_roster(self):
        rows = review_rows()
        self.assertEqual(len(rows), 86)
        self.assertEqual(
            Counter(row["target"] for row in rows),
            {
                "consequencePaintings.ts": 57,
                "casinoEpisodePaintings.ts": 25,
                "onboardingArt.ts": 2,
                "artManifest.ts": 2,
            },
        )
        self.assertEqual(len({row["art_image_id"] for row in rows}), 86)
        self.assertNotIn(
            "episode/casino-serendipity-haunt-2-document-failure",
            {row["asset"] for row in rows},
        )

    def test_only_explicit_keeps_enter_plan(self):
        rows = review_rows()
        rows = [{**row, "state": "curation-needed"} for row in rows]
        plan = approved_plan(rows)
        self.assertTrue(all(not entries for entries in plan["maps"].values()))
        self.assertEqual(plan["static_endings"], [])
        rows[0]["state"] = "keep"
        rows[1]["state"] = "reject"
        rows[2]["state"] = "render-changed"
        ending = next(row for row in rows if row["target"] == "artManifest.ts")
        ending["state"] = "keep"
        plan = approved_plan(rows)
        self.assertEqual(
            plan["maps"][rows[0]["target"]],
            {rows[0]["asset"]: rows[0]["art_image_id"]},
        )
        self.assertEqual(len(plan["static_endings"]), 1)
        self.assertEqual(plan["static_endings"][0]["art_image_id"],
                         ending["art_image_id"])


if __name__ == "__main__":
    unittest.main()
