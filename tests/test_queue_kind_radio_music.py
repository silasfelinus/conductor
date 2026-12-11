import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from queue_kind_radio_music import CATALOG_TARGETS, MAX_BATCH, MAX_IN_FLIGHT, batch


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

    def test_catalog_order_and_fixed_targets(self):
        self.assertEqual(len(CATALOG_TARGETS), 30)
        self.assertEqual(sum(CATALOG_TARGETS.values()), 268)
        self.rows = [
            *(row(i, "DONE") for i in range(1, 9)),
            row(9), row(10, station="kslm"),
            row(11, station="purr-fm"), row(12, station="unknown"),
            row(13, kind="segment"),
        ]
        batch(self.request, "catalog", 8, True, lambda _: None)
        self.assertEqual(self.posts, [10, 11])

    def test_cap_counts_pending_across_stations(self):
        self.rows = [
            *(row(i, "PENDING", station="purr-fm", job=i)
              for i in range(1, MAX_IN_FLIGHT)),
            row(100), row(101), row(102, station="kslm"),
        ]
        batch(self.request, "catalog", 8, True, lambda _: None)
        self.assertEqual(self.posts, [100])

    def test_cap_rechecked_before_post(self):
        self.rows = [row(100), row(101)]
        count = 0
        def changed(method, path):
            nonlocal count
            if method == "GET":
                count += 1
                if count == 2:
                    self.rows.extend(
                        row(i, "RUNNING", station="purr-fm", job=i)
                        for i in range(1, MAX_IN_FLIGHT + 1)
                    )
            return self.request(method, path)
        batch(changed, "catalog", 8, True, lambda _: None)
        self.assertEqual(self.posts, [])

    def test_full_large_batch_across_station_targets(self):
        self.rows = [
            row(i * 100 + j, station=station)
            for i, station in enumerate(CATALOG_TARGETS, 1)
            for j in range(1, CATALOG_TARGETS[station] + 1)
        ]
        receipts = batch(self.request, "catalog", MAX_BATCH, True, lambda _: None)
        self.assertEqual(len(receipts), 32)
        self.assertEqual(len(set(self.posts)), 32)
        self.assertEqual(self.posts[:8], list(range(101, 109)))

    def test_rejects_excessive_batch(self):
        with self.assertRaises(ValueError):
            batch(self.request, "kind-fm", MAX_BATCH + 1, True, lambda _: None)
        self.assertEqual(self.posts, [])


if __name__ == "__main__":
    unittest.main()
