"""Observe an ordinary art window; never submit, pause, unload or restart work.

Reads only fixed loopback endpoints and the existing relay/training log files.
Prints aggregate evidence, not prompts, log lines, file paths or model names.
Sampling cannot prove continuous exclusive GPU ownership.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import statistics
import time
import urllib.request

from text_benchmark_baseline import summarize_history, MAX_ITEMS

LOG_DIR = Path(__file__).resolve().parent / "logs"
RELAY_LOG = "kr-relay.out.log"
TRAIN_LOG = "kr-lora-train.out.log"
MAX_LOG_BYTES = 16 * 1024**2
MAX_JSON_BYTES = 32 * 1024**2
MARKER_BYTES = 256
# relay_agent.py logs "DONE (image ArtImage 9)"; relay_media_agent.py, which
# kr-relay actually runs, appends "; media <destination>" inside the parens.
# The suffix excludes parens, so the pattern stays linear.
DONE = re.compile(
    r"\brelay job ([0-9]+): DONE \((image|video|audio) ArtImage ([0-9]+)"
    r"(?:; media [^()\r\n]{1,1024})?\)[ \t]*$"
)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("local observation redirect rejected")


def local_json(path):
    urls = {
        "ollama": "http://127.0.0.1:11434/api/ps",
        "history": f"http://127.0.0.1:8188/history?max_items={MAX_ITEMS}",
        "queue": "http://127.0.0.1:8188/queue",
    }
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}), NoRedirect(),
    )
    with opener.open(urls[path], timeout=10) as response:
        data = response.read(MAX_JSON_BYTES + 1)
    if len(data) > MAX_JSON_BYTES:
        raise ValueError("local response exceeded limit")
    value = json.loads(data)
    if not isinstance(value, dict):
        raise ValueError("expected local response object")
    return value


def snapshot_log(path):
    try:
        with path.open("rb") as file:
            stat = path.stat()
            file.seek(max(0, stat.st_size - MARKER_BYTES))
            tail = file.read(stat.st_size - file.tell())
        return (stat.st_dev, stat.st_ino, stat.st_size, tail)
    except OSError:
        return None


def new_lines(path, before):
    """Only bytes appended after the initial observation; refuse log rotation."""
    if before is None:
        return None
    try:
        with path.open("rb") as file:
            stat = path.stat()
            device, inode, offset, tail = before
            if (
                (stat.st_dev, stat.st_ino) != (device, inode)
                or stat.st_size < offset
                or stat.st_size - offset > MAX_LOG_BYTES
            ):
                return None
            file.seek(offset - len(tail))
            if file.read(len(tail)) != tail:
                return None
            data = file.read(MAX_LOG_BYTES + 1)
        if len(data) > MAX_LOG_BYTES:
            return None
        # A partial boundary is ambiguous; do not count an incomplete receipt.
        if (tail and not tail.endswith(b"\n")) or (data and not data.endswith(b"\n")):
            return None
        return data.decode("utf-8", errors="replace").splitlines()
    except OSError:
        return None


def delivery_summary(lines, duration_seconds):
    if lines is None:
        return None
    jobs = {}
    conflicts = set()
    for line in lines:
        match = DONE.search(line)
        if not match:
            continue
        job, kind, image = match.groups()
        if job in jobs and jobs[job] != (kind, image):
            conflicts.add(job)
        jobs[job] = (kind, image)
    for job in conflicts:
        jobs.pop(job, None)
    counts = Counter(kind for kind, _ in jobs.values())
    return {
        "unique_delivered_jobs": len(jobs),
        "conflicting_job_receipts": len(conflicts),
        "by_output_kind": dict(sorted(counts.items())),
        "observed_deliveries_per_hour": (
            round(len(jobs) * 3600 / duration_seconds, 2)
            if duration_seconds > 0 and not conflicts else None
        ),
    }


def observe_engines(request=local_json):
    result = {"ollama_loaded_models": None, "comfy_running": None,
              "comfy_pending": None}
    try:
        models = request("ollama").get("models")
        if isinstance(models, list):
            result["ollama_loaded_models"] = len(models)
    except (OSError, ValueError, KeyError):
        pass
    try:
        queue = request("queue")
        for source, target in (("queue_running", "comfy_running"),
                               ("queue_pending", "comfy_pending")):
            rows = queue.get(source)
            if isinstance(rows, list):
                result[target] = len(rows)
    except (OSError, ValueError, KeyError):
        pass
    return result


def collect(minutes, interval, request=local_json, log_dir=LOG_DIR):
    relay_path = log_dir / RELAY_LOG
    train_path = log_dir / TRAIN_LOG
    relay_start = snapshot_log(relay_path)
    train_start = snapshot_log(train_path)
    start = datetime.now(timezone.utc)
    deadline = time.monotonic() + minutes * 60
    samples = []
    while True:
        samples.append(observe_engines(request))
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        time.sleep(min(interval, remaining))
    end = datetime.now(timezone.utc)
    relay_lines = new_lines(relay_path, relay_start)
    train_lines = new_lines(train_path, train_start)
    elapsed = (end - start).total_seconds()
    deliveries = delivery_summary(relay_lines, elapsed)
    history = None
    try:
        history = summarize_history(request("history"), start, end)
    except (OSError, ValueError, KeyError, TypeError):
        pass
    ollama = [sample["ollama_loaded_models"] for sample in samples]
    running = [sample["comfy_running"] for sample in samples
               if sample["comfy_running"] is not None]
    return {
        "start_utc": start.isoformat(),
        "end_utc": end.isoformat(),
        "duration_seconds": round(elapsed, 2),
        "poll_interval_seconds": interval,
        "sample_count": len(samples),
        "ollama_unavailable_samples": ollama.count(None),
        "ollama_loaded_samples": sum(value is not None and value > 0 for value in ollama),
        "comfy_unavailable_samples": len(samples) - len(running),
        "comfy_running_samples": sum(value > 0 for value in running),
        "median_comfy_running": statistics.median(running) if running else None,
        "training_log_available": train_lines is not None,
        "training_log_activity_lines": len(train_lines) if train_lines is not None else None,
        "relay_log_available": relay_lines is not None,
        "relay_deliveries": deliveries,
        "comfy_history": history,
        "exclusive_gpu_verified": False,
        "evidence_note": (
            "Passive same-window observations only. Log activity can be benign; "
            "empty logs and sampled empty Ollama do not exclude between-sample "
            "inference, pre-existing training or other GPU consumers. "
            "Engine completions and relay deliveries are separate counts, "
            "not per-job matched receipts. Verify workload mix and interruptions."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minutes", type=float, default=30)
    parser.add_argument("--interval", type=int, default=15)
    args = parser.parse_args()
    if not 1 <= args.minutes <= 60 or not 5 <= args.interval <= 60:
        parser.error("observe 1-60 minutes with a 5-60 second interval")
    print(json.dumps(collect(args.minutes, args.interval), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
