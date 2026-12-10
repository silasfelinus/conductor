"""Read-only local ComfyUI baseline. Never submit, interrupt, or free a job."""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
import statistics
import urllib.request

HISTORY_URL = "http://127.0.0.1:8188/history"
MAX_ITEMS = 200


def event_time(entry, event_name):
    for message in entry.get("status", {}).get("messages", []):
        if not isinstance(message, (list, tuple)) or len(message) != 2:
            continue
        name, data = message
        if name == event_name and isinstance(data, dict):
            stamp = data.get("timestamp")
            if isinstance(stamp, (int, float)) and not isinstance(stamp, bool):
                return stamp / 1000
    return None


def media_kind(entry):
    kinds = set()
    for output in entry.get("outputs", {}).values():
        if not isinstance(output, dict):
            continue
        if output.get("images"):
            kinds.add("image")
        if output.get("audio"):
            kinds.add("audio")
        if output.get("gifs") or output.get("videos") or output.get("video"):
            kinds.add("video")
    return "+".join(sorted(kinds)) or "unknown"


def summarize_history(history, start, end, limit=MAX_ITEMS):
    """Count successful engine completions, not canonical ArtJob deliveries."""
    if not isinstance(history, dict):
        raise ValueError("ComfyUI history must be an object")
    if start >= end:
        raise ValueError("start must precede end")
    low, high = start.timestamp(), end.timestamp()
    counts = Counter()
    durations = []
    observed = []
    failures = 0
    missing = 0
    for entry in history.values():
        if not isinstance(entry, dict):
            missing += 1
            continue
        status = entry.get("status") or {}
        started = event_time(entry, "execution_start")
        successful = status.get("completed") is True and status.get("status_str") == "success"
        finished = event_time(entry, "execution_success" if successful else "execution_error")
        if started is not None:
            observed.append(started)
        if finished is None:
            missing += 1
            continue
        if not low < finished <= high:
            continue
        if not successful:
            failures += 1
            continue
        counts[media_kind(entry)] += 1
        if started is not None and started <= finished:
            durations.append(finished - started)

    # Even uncapped history can have been cleared or lost on restart. Evidence
    # predating the window is necessary, but not sufficient, for full coverage.
    covers_start = bool(observed and min(observed) <= low)
    capped = len(history) >= limit
    total = sum(counts.values())
    hours = (end - start).total_seconds() / 3600
    return {
        "start_utc": start.astimezone(timezone.utc).isoformat(),
        "end_utc": end.astimezone(timezone.utc).isoformat(),
        "history_entries": len(history),
        "history_limit_reached": capped,
        "history_evidence_predates_window": covers_start,
        "entries_without_terminal_timestamp": missing,
        "successful_engine_completions": total,
        "failed_engine_completions": failures,
        "successful_by_output_kind": dict(sorted(counts.items())),
        "timed_successes": len(durations),
        "median_execution_seconds": round(statistics.median(durations), 2) if durations else None,
        "observed_completions_per_hour": round(total / hours, 2) if covers_start and not capped and not missing else None,
        "coverage_note": (
            "Observed engine history only; verify no restart, history clear, "
            "or competing GPU workload. Not an ArtJob delivery or GPU utilization metric."
        ),
    }


def parse_end(value):
    """Allow a historical comparison window without guessing a local offset."""
    try:
        end = datetime.fromisoformat(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("use an ISO timestamp with UTC offset") from error
    if end.tzinfo is None or end.utcoffset() is None:
        raise argparse.ArgumentTypeError("timestamp must include a UTC offset")
    return end.astimezone(timezone.utc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hours", type=float, default=1)
    parser.add_argument("--end", type=parse_end, help="historical ISO timestamp with UTC offset")
    args = parser.parse_args()
    if not 0 < args.hours <= 24:
        parser.error("--hours must be greater than zero and at most 24")
    now = datetime.now(timezone.utc)
    end = args.end or now
    if end > now:
        parser.error("--end must not be in the future")
    start = end - timedelta(hours=args.hours)
    with urllib.request.urlopen(f"{HISTORY_URL}?max_items={MAX_ITEMS}", timeout=15) as response:
        history = json.load(response)
    print(json.dumps(summarize_history(history, start, end), indent=2))


if __name__ == "__main__":
    main()
