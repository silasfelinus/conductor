import copy
import unittest

from avatar_timing_benchmark import summarize


def fixture():
    return {
        "source": "synthetic",
        "turns": [
            {
                "id": str(i),
                "mode": "cold" if i < 5 else "warm",
                "firstAudioMs": 900,
                "peakVramMiB": 0,
                "frames": [
                    {"shownMs": 1000 + j * 40, "audioPositionMs": 100 + j * 40, "mouthPositionMs": 110 + j * 40}
                    for j in range(26)
                ],
            }
            for i in range(25)
        ],
    }


class TimingTests(unittest.TestCase):
    def test_synthetic_pass_is_not_host_evidence(self):
        result = summarize(fixture())
        self.assertTrue(result["timingTargetsMet"])
        self.assertFalse(result["hostTimingEvidence"])
        self.assertFalse(result["commissioningVerified"])
        self.assertEqual(result["metrics"]["warm"]["minimumFps"], 25)
        self.assertEqual(result["metrics"]["warm"]["absoluteSkewP95Ms"], 10)

    def test_insufficient_turns(self):
        value = fixture()
        value["turns"].pop()
        self.assertFalse(summarize(value)["timingTargetsMet"])

    def test_slow_and_out_of_sync(self):
        value = fixture()
        for turn in value["turns"]:
            for i, frame in enumerate(turn["frames"]):
                frame["shownMs"] = 1000 + i * 60
                frame["mouthPositionMs"] += 300
        self.assertFalse(summarize(value)["timingTargetsMet"])

    def test_bad_receipts(self):
        value = fixture()
        for key, replacement in [("firstAudioMs", float("nan")), ("peakVramMiB", True), ("id", "1")]:
            broken = copy.deepcopy(value)
            broken["turns"][0][key] = replacement
            with self.assertRaises(ValueError):
                summarize(broken)
        value["turns"][0]["frames"][1]["shownMs"] = 1000
        with self.assertRaises(ValueError):
            summarize(value)


if __name__ == "__main__":
    unittest.main()
