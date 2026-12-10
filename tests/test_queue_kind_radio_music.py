import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from queue_kind_radio_music import batch


def row(id, status="NONE", kind="song", station="kind-fm", active=True, job=None):
    return {"id": id, "station": station, "kind": kind, "audioStatus": status,
            "isActive": active, "audioJobId": job, "audioArtImageId": None,
            "sortOrder": id}


class RadioBatchTest(unittest.TestCase):
    def setUp(self):
        self.rows = [
            row(1, "DONE"), row(2, "PENDING", job=20), row(3, "FAILED", job=30),
            row(4, kind="segment"), row(5, station="purr-fm"), row(6, active=False),
            row(7), row(8), row(9), row(10, job=100),
        ]
        self.posts = []

    def request(self, method, path):
        if method == "GET":
            return {"entries": self.rows}
        id = int(path.split("/")[-2])
        self.posts.append(id)
        return {"entry": {"id": id, "audioJobId": id + 100, "audioStatus": "PENDING"}}

    def test_bounded_never_rendered_music_only(self):
        receipts = batch(self.request, "kind-fm", 2, True, lambda _: None)
        self.assertEqual(self.posts, [7, 8])
        self.assertEqual([r["artJobId"] for r in receipts], [107, 108])

    def test_plan_has_no_posts(self):
        batch(self.request, "kind-fm", 8, False, lambda _: None)
        self.assertEqual(self.posts, [])

    def test_stops_on_missing_receipt(self):
        def broken(method, path):
            if method == "GET":
                return self.request(method, path)
            self.posts.append(path)
            return {}
        with self.assertRaises(RuntimeError):
            batch(broken, "kind-fm", 3, True, lambda _: None)
        self.assertEqual(len(self.posts), 1)

    def test_rechecks_state(self):
        count = 0
        def changed(method, path):
            nonlocal count
            if method == "GET":
                count += 1
                if count == 2:
                    self.rows[6]["audioStatus"] = "PENDING"
            return self.request(method, path)
        batch(changed, "kind-fm", 2, True, lambda _: None)
        self.assertEqual(self.posts, [8])

    def test_rejects_excessive_batch(self):
        with self.assertRaises(ValueError):
            batch(self.request, "kind-fm", 9, True, lambda _: None)
        self.assertEqual(self.posts, [])


if __name__ == "__main__":
    unittest.main()
