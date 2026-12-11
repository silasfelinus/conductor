import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render_kind_radio_speech import APPROVED, TARGETS, plan, render


def rows():
    entries = []
    for station, (total, existing) in TARGETS.items():
        for i in range(total):
            entries.append({
                "id": len(entries) + 1, "station": station, "kind": "segment",
                "audioStatus": "DONE" if i < existing else "NONE",
                "isActive": True, "audioJobId": None, "audioArtImageId": None,
                "doc": {"script": [{"speaker": "host", "text": "Original broadcast."}]},
            })
    return entries


class VoiceTest(unittest.TestCase):
    def setUp(self):
        self.rows = rows()
        self.posts = []

    def request(self, method, path):
        if method == "GET":
            return {"entries": self.rows}
        id = int(path.split("/")[-2])
        self.posts.append(id)
        row = next(row for row in self.rows if row["id"] == id)
        self.assertEqual(row["audioStatus"], "NONE")
        row["audioStatus"] = "DONE"
        return {"entry": {"id": id, "audioStatus": "DONE"}, "durationSec": 12.5}

    def test_exact_approved_count_and_dry_run(self):
        self.assertEqual(sum(total for total, _ in TARGETS.values()), 153)
        self.assertEqual(len(plan(self.rows)), APPROVED)
        self.assertEqual(APPROVED, 133)
        render(self.request, report=lambda _: None)
        self.assertEqual(self.posts, [])

    def test_full_catalog_once_and_idempotent_resume(self):
        receipts = render(self.request, True, lambda _: None)
        self.assertEqual(len(receipts), APPROVED)
        self.assertEqual(len(set(self.posts)), APPROVED)
        render(self.request, True, lambda _: None)
        self.assertEqual(len(self.posts), APPROVED)

    def test_skips_failed_running_and_other_media(self):
        candidates = plan(self.rows)
        candidates[0]["audioStatus"] = "FAILED"
        candidates[1]["audioStatus"] = "RUNNING"
        self.rows.append(dict(candidates[2], id=1000, station="attract-mode"))
        self.rows.append(dict(candidates[2], id=1001, kind="song"))
        self.assertEqual(len(plan(self.rows)), APPROVED - 2)

    def test_rejects_changed_catalog_and_bad_script_before_paid_calls(self):
        self.rows.append(dict(self.rows[0], id=1000))
        with self.assertRaises(RuntimeError):
            render(self.request, True, lambda _: None)
        self.rows.pop()
        self.rows[0]["doc"] = {"script": [{"sfx": "coin-drop"}]}
        with self.assertRaises(RuntimeError):
            render(self.request, True, lambda _: None)
        self.assertEqual(self.posts, [])

    def test_stops_on_ambiguous_receipt(self):
        def broken(method, path):
            if method == "GET":
                return self.request(method, path)
            self.posts.append(path)
            return {}
        with self.assertRaises(RuntimeError):
            render(broken, True, lambda _: None)
        self.assertEqual(len(self.posts), 1)


if __name__ == "__main__":
    unittest.main()
