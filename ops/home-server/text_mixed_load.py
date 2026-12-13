"""Owner-run mixed text + art load verification on Ferngrotto (text-generation/t-021).

Precondition: kr-relay runs with KR_TEXT_JOBS_ENABLED=1 (its log shows
"text scheduler ENABLED"). The run has two passive-observed windows:

1. art-only baseline (--baseline-minutes, default 15): no text is enqueued;
   observe_art_baseline.collect records relay deliveries and engine samples.
2. mixed window (--minutes, default 30): a bounded synthetic text workload is
   enqueued through the same admin API the console uses while art keeps
   running; the same collector observes art, and the lane status is polled
   for the worker's GPU state (art / text / hold / quarantine).

Checks: every job reaches a terminal state; DONE jobs ran on a local provider
by the polling worker; urgent deadlines are met; a re-sent idempotency key
returns the same job; a cancelled job never runs; optional relay restart
recovery (--restart-relay); Ollama is loopback-only; the API refuses an
unauthenticated read; no GPU quarantine is reported; JSON todo output passes
the t-020 schema (preview only with --todo-project, nothing is created).

Prompts are fixed and synthetic. No generated text is printed or stored, only
lengths, timings and counts. The relay token is read from the environment (or
the Windows user environment) and never printed. One aggregate JSON receipt
is written to --receipt-dir.

    C:\\Python312\\python.exe text_mixed_load.py --receipt-dir D:\\text-generation-receipts
"""

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parent))
from observe_art_baseline import collect  # noqa: E402
from text_lane_smoke import LOCAL_PROVIDERS, api, relay_token  # noqa: E402

TERMINAL = ("DONE", "FAILED", "CANCELLED")
TODO_PROMPT = (
    'Return only JSON shaped {"todos":[{"title":"...","priority":"LOW|NORMAL|HIGH"}]} '
    "with two short garden chores for a robot. No other keys."
)
TEXT_PROMPTS = (
    "Write one sentence about a kind robot watering ferns.",
    "List three colors of a sunrise, comma separated.",
    "Give a two-sentence bedtime line for a robot.",
)


def utc(minutes):
    return (datetime.now(timezone.utc) + timedelta(minutes=minutes)).isoformat().replace("+00:00", "Z")


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")) if isinstance(value, str) else None


def plan(models, jobs, stamp):
    """Deterministic mix: urgent text, normal text, JSON todos, two models."""
    out = []
    for i in range(jobs):
        model = models[i % len(models)]
        if i % 4 == 3:
            kind, fmt, prompt, due, prio = "json-todos", "json", TODO_PROMPT, 30, 0
        elif i % 3 == 0:
            kind, fmt, prompt, due, prio = "urgent", "text", TEXT_PROMPTS[i % 3], 5, 50
        else:
            kind, fmt, prompt, due, prio = "normal", "text", TEXT_PROMPTS[i % 3], 30, 0
        out.append({"kind": kind, "body": {
            "provider": "ollama", "model": model, "prompt": prompt, "format": fmt,
            "maxTokens": 192, "temperature": 0.2, "priority": prio, "deadlineAt": utc(due),
            "idempotencyKey": f"t021-{stamp}-{i}"}})
    return out


def loopback_only(port=11434):
    """Windows/POSIX netstat: every LISTEN socket on the port is loopback."""
    try:
        out = subprocess.run(["netstat", "-ano", "-p", "TCP"] if os.name == "nt" else ["netstat", "-ltn"],
                             capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    listeners = [line.split()[1] for line in out.splitlines()
                 if f":{port} " in line + " " and "LISTEN" in line.upper() and len(line.split()) > 1]
    if not listeners:
        return None
    return all(addr.startswith(("127.0.0.1:", "[::1]:")) for addr in listeners)


class Observer(threading.Thread):
    def __init__(self, minutes):
        super().__init__(daemon=True)
        self.minutes, self.result, self.error = minutes, None, None

    def run(self):
        try:
            self.result = collect(self.minutes, 15)
        except Exception as error:  # noqa: BLE001 - reported, never fatal
            self.error = type(error).__name__


def restart_relay():
    pm2 = shutil.which("pm2.cmd") or shutil.which("pm2")
    if not pm2:
        return "pm2 not found"
    done = subprocess.run([pm2, "restart", "kr-relay", "--update-env"], capture_output=True, timeout=60)
    return "restarted" if done.returncode == 0 else f"pm2 exit {done.returncode}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--models", default="qwen3:4b,qwen3:8b")
    parser.add_argument("--jobs", type=int, default=12)
    parser.add_argument("--minutes", type=float, default=30)
    parser.add_argument("--baseline-minutes", type=float, default=15)
    parser.add_argument("--restart-relay", action="store_true",
                        help="pm2 restart kr-relay once after the first DONE job")
    parser.add_argument("--todo-project", type=int, default=0,
                        help="Project id for a t-020 schema PREVIEW of json-todos results")
    parser.add_argument("--receipt-dir", default=".")
    args = parser.parse_args(argv)
    if not 2 <= args.jobs <= 40 or not 10 <= args.minutes <= 60 or not 0 <= args.baseline_minutes <= 60:
        parser.error("--jobs 2-40, --minutes 10-60, --baseline-minutes 0-60")

    base = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")
    token = relay_token()
    if not token:
        print("KR_RELAY_TOKEN is not set (process or user environment).")
        return 2
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    receipt = {"stamp": stamp, "base": base, "checks": {}}
    checks = receipt["checks"]

    status, body = api(base, token, "GET", "/api/text-jobs/status")
    lane = (body.get("data") or {}) if status == 200 else {}
    workers = [w for w in lane.get("workers", []) if w.get("live")]
    if (lane.get("lane") or {}).get("paused") or not workers:
        print("No live text worker, or the text lane is paused. Enable the scheduler on kr-relay "
              "(KR_TEXT_JOBS_ENABLED=1) and resume the lane first.")
        return 2
    receipt["worker_ids"] = sorted(w.get("workerId") for w in workers)
    status, body = api(base, token, "GET", "/api/text-jobs/models")
    served = {m["model"] for m in (body.get("data") or {}).get("models", []) if m.get("served")}
    models = list(dict.fromkeys(m.strip() for m in args.models.split(",") if m.strip()))
    if not models or not set(models).issubset(served):
        print(f"Requested verified models unavailable: {sorted(set(models) - served)}.")
        return 2
    receipt["models"] = models

    checks["ollama_loopback_only"] = loopback_only()
    try:
        urllib.request.urlopen(base + "/api/text-jobs/status", timeout=20)
        unauth_status = 200
    except urllib.error.HTTPError as error:
        unauth_status = error.code
        error.close()
    except OSError:
        unauth_status = None
    checks["unauthenticated_read_refused"] = unauth_status in (401, 403)

    if args.baseline_minutes:
        print(f"[{stamp}] art-only baseline window: {args.baseline_minutes} min (no text enqueued)")
        receipt["art_baseline"] = collect(args.baseline_minutes, 15)

    print(f"mixed window: {args.minutes} min, {args.jobs} jobs on {models}")
    observer = Observer(args.minutes)
    observer.start()
    started = time.monotonic()
    jobs = []
    workload = plan(models, args.jobs, stamp)
    for item in workload:
        status, body = api(base, token, "POST", "/api/text-jobs", item["body"])
        job = (body.get("data") or {}).get("job") if status in (200, 201) else None
        jobs.append({"kind": item["kind"], "id": job.get("id") if job else None,
                     "deadline": item["body"]["deadlineAt"], "enqueue_status": status})
    first = workload[0]["body"]
    status, body = api(base, token, "POST", "/api/text-jobs", first)
    dup = (body.get("data") or {})
    checks["duplicate_key_returns_same_job"] = (
        status == 200 and jobs[0]["id"] is not None
        and (dup.get("job") or {}).get("id") == jobs[0]["id"] and dup.get("created") is False)
    status, body = api(base, token, "POST", "/api/text-jobs", {
        "provider": "ollama", "model": models[0], "prompt": "Cancelled before it runs.",
        "format": "text", "maxTokens": 16, "deadlineAt": utc(30),
        "notBefore": utc(20), "idempotencyKey": f"t021-{stamp}-cancel"})
    cancel_id = ((body.get("data") or {}).get("job") or {}).get("id")
    if cancel_id:
        api(base, token, "POST", f"/api/text-jobs/{cancel_id}/cancel")

    gpu_states, restarted, final, announced = {}, None, {}, False
    until = started + args.minutes * 60
    while time.monotonic() < until:
        status, body = api(base, token, "GET", "/api/text-jobs/status")
        for worker in ((body.get("data") or {}).get("workers") or []) if status == 200 else []:
            state = (worker.get("gpu") or {}).get("state") or "unknown"
            gpu_states[state] = gpu_states.get(state, 0) + 1
        pending = 0
        for entry in jobs:
            if not entry["id"] or entry["id"] in final:
                continue
            status, body = api(base, token, "GET", f"/api/text-jobs/{entry['id']}")
            job = (body.get("data") or {}).get("job") if status == 200 else None
            if isinstance(job, dict) and job.get("status") in TERMINAL:
                final[entry["id"]] = job
            else:
                pending += 1
        if args.restart_relay and restarted is None and any(j.get("status") == "DONE" for j in final.values()):
            restarted = restart_relay()
            print(f"relay restart: {restarted}")
        if not pending and not announced:
            announced = True
            print("all jobs terminal; observing art until the window closes")
        time.sleep(15)
    observer.join(timeout=60)

    status, body = api(base, token, "GET", f"/api/text-jobs/{cancel_id}") if cancel_id else (0, {})
    cancelled = (body.get("data") or {}).get("job") or {}
    checks["cancelled_job_never_ran"] = (
        cancelled.get("status") == "CANCELLED"
        and cancelled.get("attempts") == 0 and not cancelled.get("result"))

    rows = []
    for entry in jobs:
        job = final.get(entry["id"]) or {}
        result, prov = job.get("result") or {}, job.get("provenance") or {}
        created, finished = parse_time(job.get("createdAt")), parse_time(job.get("finishedAt"))
        latency = (finished - created).total_seconds() if created and finished else None
        tokens = (result.get("usage") or {}).get("completionTokens")
        duration = result.get("durationMs")
        rows.append({
            "kind": entry["kind"], "model": job.get("model"), "status": job.get("status") or "NOT_TERMINAL",
            "attempts": job.get("attempts"), "latency_s": round(latency, 1) if latency is not None else None,
            "deadline_met": bool(finished and finished <= parse_time(entry["deadline"])),
            "tok_per_s": round(tokens / (duration / 1000), 1) if tokens and duration else None,
            "local": prov.get("provider") in LOCAL_PROVIDERS and prov.get("workerId") in receipt["worker_ids"],
            "text_chars": len(result.get("text") or ""),
            # Server-side reason only (e.g. lease or deadline), never output.
            "error": (job.get("error") or "")[:160] if job.get("status") != "DONE" else "",
            "id": entry["id"],
        })
    done = [r for r in rows if r["status"] == "DONE"]
    checks["all_jobs_terminal"] = all(r["status"] in TERMINAL for r in rows)
    checks["all_jobs_done"] = len(done) == args.jobs
    checks["unique_job_ids"] = all(r["id"] is not None for r in rows) and len({r["id"] for r in rows}) == args.jobs
    checks["all_requested_models_completed"] = {r["model"] for r in done} == set(models)
    checks["all_done_local_provider_and_worker"] = bool(done) and all(r["local"] for r in done)
    urgent = [r for r in rows if r["kind"] == "urgent"]
    checks["urgent_deadlines_met"] = bool(urgent) and all(r["deadline_met"] for r in urgent)
    if args.restart_relay:
        checks["relay_restart_recovered"] = restarted == "restarted" and checks["all_jobs_terminal"]
    if args.todo_project:
        ok = []
        for r in (r for r in done if r["kind"] == "json-todos"):
            status, body = api(base, token, "POST", f"/api/text-jobs/{r['id']}/todos",
                               {"projectId": args.todo_project, "mode": "preview"})
            ok.append(status == 200)
        checks["json_todos_pass_t020_schema_preview"] = bool(ok) and all(ok)
    mixed = observer.result or {}
    checks["gpu_telemetry_observed"] = bool(set(gpu_states) - {"unknown"})
    checks["no_gpu_quarantine_reported"] = checks["gpu_telemetry_observed"] and not gpu_states.get("quarantine")
    receipt["mixed_art"] = mixed or {"error": observer.error}
    receipt["gpu_state_polls"] = gpu_states
    by_kind = {}
    for r in done:
        by_kind.setdefault(r["kind"], []).append(r)
    receipt["text"] = {
        "jobs": len(rows), "done": len(done),
        "failed": sum(r["status"] == "FAILED" for r in rows),
        "throughput_jobs_per_hour": round(len(done) / (args.minutes / 60), 1),
        "latency_s": {k: {"median": statistics.median([r["latency_s"] for r in v if r["latency_s"] is not None] or [0]),
                          "max": max([r["latency_s"] or 0 for r in v])} for k, v in by_kind.items()},
        "tok_per_s_median": {m: statistics.median([r["tok_per_s"] for r in done if r["model"] == m and r["tok_per_s"]] or [0])
                             for m in models},
        "rows": rows,
    }
    base_rate = ((receipt.get("art_baseline") or {}).get("relay_deliveries") or {}).get("observed_deliveries_per_hour")
    mixed_rate = ((mixed.get("relay_deliveries") or {}) if mixed else {}).get("observed_deliveries_per_hour")
    receipt["art_comparison"] = {"baseline_deliveries_per_hour": base_rate,
                                 "mixed_deliveries_per_hour": mixed_rate}
    checks["art_rates_measured"] = base_rate is not None and mixed_rate is not None
    checks["art_delivered_in_both_windows"] = bool(base_rate and mixed_rate)
    # Diagnostic runs may omit restart or Todo preview, but cannot be mistaken
    # for full acceptance. Passive sampling alone never proves GPU exclusivity.
    receipt["acceptance_coverage"] = {
        "restart_requested": args.restart_relay,
        "todo_preview_requested": bool(args.todo_project),
        "both_default_models": {"qwen3:4b", "qwen3:8b"}.issubset(models),
    }
    receipt["checks_passed"] = all(v is True for v in checks.values())
    receipt["full_acceptance_candidate"] = receipt["checks_passed"] and all(receipt["acceptance_coverage"].values())
    out = Path(args.receipt_dir) / f"t021-mixed-{stamp}.json"
    out.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps({"receipt": str(out), "checks": checks, "text": {k: v for k, v in receipt["text"].items() if k != "rows"},
                      "art_comparison": receipt["art_comparison"], "gpu_state_polls": gpu_states}, indent=2))
    hard = [k for k, v in checks.items() if v is not True]
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
