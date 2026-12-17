"""Summarize measured avatar timing receipts; never starts an engine or GPU."""
import argparse
import json
import math
import statistics
from pathlib import Path

MIN_CAPTURE_MS = 1000
MAX_FRAME_GAP_MS = 100


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"invalid {label}")
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"invalid {label}")
    return value


def percentile(values, fraction):
    return sorted(values)[math.ceil(len(values) * fraction) - 1]


def summarize(receipt):
    if receipt.get("source") not in ("synthetic", "host"):
        raise ValueError("source must identify synthetic or host observations")
    turns = receipt.get("turns")
    if not isinstance(turns, list) or not 1 <= len(turns) <= 100:
        raise ValueError("expected 1-100 turns")
    groups = {"cold": [], "warm": []}
    ids = set()
    for turn in turns:
        if not isinstance(turn, dict):
            raise ValueError("invalid turn")
        key = turn.get("id")
        mode = turn.get("mode")
        if not isinstance(key, str) or not key or key in ids or mode not in groups:
            raise ValueError("invalid or duplicate turn identity")
        ids.add(key)
        audio = number(turn.get("firstAudioMs"), "firstAudioMs")
        frames = turn.get("frames")
        if not isinstance(frames, list) or not 2 <= len(frames) <= 3600:
            raise ValueError("expected 2-3600 measured frame samples")
        times, skew = [], []
        for frame in frames:
            if not isinstance(frame, dict):
                raise ValueError("invalid frame sample")
            shown = number(frame.get("shownMs"), "shownMs")
            position = number(frame.get("audioPositionMs"), "audioPositionMs")
            target = number(frame.get("mouthPositionMs"), "mouthPositionMs")
            if times and shown <= times[-1]:
                raise ValueError("display timestamps must increase")
            times.append(shown)
            skew.append(abs(position - target))
        if times[0] < audio:
            raise ValueError("first synchronized frame precedes audible audio")
        duration = times[-1] - times[0]
        gaps = [right - left for left, right in zip(times, times[1:])]
        fps = (len(times) - 1) * 1000 / duration
        groups[mode].append((audio, times[0], fps, skew, number(turn.get("peakVramMiB"), "peakVramMiB"), duration, max(gaps), percentile(gaps, .95)))
    metrics = {}
    for mode, rows in groups.items():
        if not rows:
            continue
        all_skew = [value for row in rows for value in row[3]]
        metrics[mode] = {
            "turns": len(rows),
            "firstAudioP50Ms": statistics.median(row[0] for row in rows),
            "firstAudioP95Ms": percentile([row[0] for row in rows], .95),
            "firstFrameP50Ms": statistics.median(row[1] for row in rows),
            "firstFrameP95Ms": percentile([row[1] for row in rows], .95),
            "minimumFps": min(row[2] for row in rows),
            "absoluteSkewP50Ms": statistics.median(all_skew),
            "absoluteSkewP95Ms": percentile(all_skew, .95),
            "peakVramMiB": max(row[4] for row in rows),
            "minimumCaptureMs": min(row[5] for row in rows),
            "maximumFrameGapMs": max(row[6] for row in rows),
            "worstTurnFrameGapP95Ms": max(row[7] for row in rows),
        }
    complete = len(groups["cold"]) >= 5 and len(groups["warm"]) >= 20
    timing_targets_met = complete and all(
        row["firstAudioP95Ms"] < 3000
        and row["firstFrameP95Ms"] < 3000
        and row["minimumFps"] >= 24
        and row["minimumCaptureMs"] >= MIN_CAPTURE_MS
        and row["maximumFrameGapMs"] <= MAX_FRAME_GAP_MS
        and row["absoluteSkewP50Ms"] <= 100
        and row["absoluteSkewP95Ms"] <= 200
        for row in metrics.values()
    )
    return {
        "source": receipt["source"],
        "metrics": metrics,
        "sampleCountComplete": complete,
        "timingTargetsMet": timing_targets_met,
        "hostTimingEvidence": receipt["source"] == "host" and timing_targets_met,
        "commissioningVerified": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    if args.receipt.stat().st_size > 16 * 1024 * 1024:
        parser.error("receipt exceeds 16 MiB")
    print(json.dumps(summarize(json.loads(args.receipt.read_text(encoding="utf-8"))), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
