"""Aggregate numeric local TextJob timing receipts; never print log contents."""
import argparse
import json
import math
from pathlib import Path
import re
import statistics
import sys

EVENT = re.compile(
    r"text latency: job=([1-9][0-9]{0,15}) attempt=([1-9][0-9]{0,9}) "
    r"phase=(claim|queue_wait|cold_load|stream_first_content|executor_first_content|"
    r"generation_complete|durable_done|failed_attempt|cancelled|expired) "
    r"ms=([0-9]{1,12}) residency=(cold|warm|unknown)\s*$"
)
TERMINAL = ("durable_done", "failed_attempt", "cancelled", "expired")
MAX_ATTEMPTS = 10_000
QUEUE_WAIT_MAX_MS = 30 * 24 * 60 * 60 * 1000


def stats(values):
    if not values:
        return {"samples": 0, "median_ms": None, "p95_ms": None}
    ordered = sorted(values)
    return {"samples": len(ordered), "median_ms": statistics.median(ordered),
            "p95_ms": ordered[math.ceil(len(ordered) * 0.95) - 1]}


def summarize(lines):
    attempts, conflicts = {}, set()
    queue_waits, queue_conflicts = {}, set()
    for line in lines:
        match = EVENT.search(line)
        if not match:
            continue
        job, attempt, phase, ms, residency = match.groups()
        if phase == "queue_wait":
            wait = int(ms)
            if attempt != "1" or residency != "unknown" or wait > QUEUE_WAIT_MAX_MS:
                continue
            if job not in queue_waits and len(queue_waits) >= MAX_ATTEMPTS:
                raise ValueError("Queue receipt limit exceeded; use a bounded log window")
            if job in queue_waits and queue_waits[job] != wait:
                queue_conflicts.add(job)
            queue_waits[job] = wait
            continue
        key = (job, attempt)
        if key not in attempts and len(attempts) >= MAX_ATTEMPTS:
            raise ValueError("Timing receipt limit exceeded; use a bounded log window")
        state = attempts.setdefault(key, {})
        value = (int(ms), residency)
        if phase in state and state[phase] != value:
            conflicts.add(key)
        state[phase] = value
    result = {"attempts": len(attempts), "conflicting_attempts": len(conflicts),
              "incomplete_attempts": 0, "unmeasured_done": 0, "terminal": {phase: 0 for phase in TERMINAL},
              "residency": {},
              "interactive_first_claim_wait": stats([
                  wait for job, wait in queue_waits.items() if job not in queue_conflicts
              ])}
    timings = {mode: {phase: [] for phase in (
        "cold_load", "stream_first_content", "executor_first_content",
        "generation_complete", "durable_done")} for mode in ("cold", "warm")}
    for key, state in attempts.items():
        if key in conflicts:
            continue
        terminal = [phase for phase in TERMINAL if phase in state]
        if len(terminal) != 1:
            result["incomplete_attempts"] += 1
            continue
        result["terminal"][terminal[0]] += 1
        first = state.get("executor_first_content")
        if terminal[0] != "durable_done":
            continue
        if "claim" not in state or first is None or first[1] not in timings:
            result["unmeasured_done"] += 1
            continue
        mode = first[1]
        for phase, values in timings[mode].items():
            if phase in state:
                ms, residency = state[phase]
                if residency == mode or phase == "durable_done":
                    values.append(ms)
    result["residency"] = {
        mode: {phase: stats(values) for phase, values in phases.items()}
        for mode, phases in timings.items()
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="log file, or - for standard input")
    args = parser.parse_args()
    try:
        if str(args.log) == "-":
            report = summarize(sys.stdin)
        else:
            with args.log.open(encoding="utf-8", errors="replace") as stream:
                report = summarize(stream)
    except (OSError, ValueError):
        parser.exit(2, "Cannot read or aggregate timing receipts safely.\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
