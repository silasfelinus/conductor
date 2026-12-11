import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render_kind_radio_bumpers import MAX_BUMPERS, TARGET, eligible, render_batch


def bumper(id, **changes):
    row = {
        "id": id, "station": "attract-mode", "kind": "segment",
        "audioStatus": "NONE", "isActive": True, "audioJobId": None,
        "audioArtImageId": None, "slug": f"kind-radio-attract-coin-{id}",
        "doc": {"script": [{"sfx": "coin-drop"}]}, "sortOrder": id,
    }
    row.update(changes)
    return row


class BumperBatchTest(unittest.TestCase):
    def setUp(self):
        self.rows = [bumper(i) for i in range(1, 36)]
        self.posts = []

    def request(self, method, path):
        if method == "GET":
            return {"entries": self.rows}
        id = int(path.split("/")[-2])
        self.posts.append(id)
        self.rows[id - 1]["audioStatus"] = "DONE"
        return {"entry": {"id": id, "audioStatus": "DONE"}, "durationSec": 1.4}

    def test_only_exact_procedural_scripts(self):
        self.assertTrue(eligible(bumper(1)))
        for changes in [
            {"doc": {"script": [{"speaker": "ami", "text": "hello"}]}},
            {"doc": {"script": [{"sfx": "coin-drop"}, {"speaker": "ami", "text": "hi"}]}},
            {"doc": {"script": [{"sfx": "wind"}]}},
            {"audioStatus": "DONE"}, {"audioStatus": "FAILED"},
            {"audioStatus": "RUNNING"}, {"audioJobId": 8},
            {"audioArtImageId": 9}, {"isActive": False},
            {"kind": "song"}, {"station": "kind-fm"}, {"slug": "other"},
        ]:
            self.assertFalse(eligible(bumper(1, **changes)), changes)

    def test_bounded_selection_and_receipts(self):
        self.rows[0]["audioStatus"] = "DONE"
        self.rows[1]["doc"] = {"script": [{"speaker": "ami", "text": "hi"}]}
        receipts = render_batch(self.request, lambda _: None)
        # Rows 3..35 are eligible; one row is already covered toward TARGET.
        expected = list(range(3, 36))[:min(MAX_BUMPERS, TARGET - 1)]
        self.assertEqual(self.posts, expected)
        self.assertEqual(len(receipts), len(expected))

    def test_rechecks_script_before_render(self):
        gets = 0
        def changed(method, path):
            nonlocal gets
            if method == "GET":
                gets += 1
                if gets == 2:
                    self.rows[0]["doc"] = {"script": [{"speaker": "ami", "text": "hi"}]}
            return self.request(method, path)
        render_batch(changed, lambda _: None)
        self.assertNotIn(1, self.posts)

    def test_stops_on_unconfirmed_receipt(self):
        def broken(method, path):
            if method == "GET":
                return self.request(method, path)
            self.posts.append(path)
            return {"entry": {"id": 1, "audioStatus": "RUNNING"}}
        with self.assertRaises(RuntimeError):
            render_batch(broken, lambda _: None)
        self.assertEqual(len(self.posts), 1)

    def test_completed_catalog_no_posts(self):
        for row in self.rows:
            row["audioStatus"] = "DONE"
        self.rows.append(bumper(36))
        render_batch(self.request, lambda _: None)
        self.assertEqual(self.posts, [])


if __name__ == "__main__":
    unittest.main()
