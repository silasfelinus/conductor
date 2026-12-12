"""One text worker for the t-021 drill: the real Conductor TextScheduler +
OllamaExecutor + run_one_text_job against a local Kind Robots dev server.

Faults (injected only into this harness, never into the code under test):
  --drop-complete N           drop the first N `complete` requests unsent
  --lose-complete-response N  send the first N `complete` requests, then
                              report a transport error to the worker
  --gen-timeout S             patch the executor generation deadline
Every GPU lease hold is appended to --lease-log as an interval.
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--conductor", required=True)
ap.add_argument("--token-file", required=True)
ap.add_argument("--id", required=True)
ap.add_argument("--seconds", type=float, default=60)
ap.add_argument("--lease-file", required=True)
ap.add_argument("--lease-log", required=True)
ap.add_argument("--drop-complete", type=int, default=0)
ap.add_argument("--lose-complete-response", type=int, default=0)
ap.add_argument("--gen-timeout", type=float, default=0)
ap.add_argument("--art", action="store_true", help="relay-style loop: art job between turns")
args = ap.parse_args()

sys.path.insert(0, str(Path(args.conductor) / "ops" / "home-server"))
import gpu_scheduler as gs  # noqa: E402
import relay_text_executor as rte  # noqa: E402
from gpu_lease import GpuLease  # noqa: E402

if args.gen_timeout:
    rte.GENERATION_TIMEOUT = args.gen_timeout

TOKEN = Path(args.token_file).read_text().strip()
ENDPOINT = "http://localhost:3111/api/text-jobs/worker"
faults = {"drop": args.drop_complete, "lose": args.lose_complete_response}


def log(msg):
    print(f"{time.strftime('%H:%M:%S')} {args.id}: {msg}", flush=True)


def post(body):
    op = body.get("operation")
    if op == "complete" and faults["drop"] > 0:
        faults["drop"] -= 1
        log(f"FAULT dropped complete for job {body.get('id')} (never sent)")
        return 503, {}
    req = urllib.request.Request(
        ENDPOINT, data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {TOKEN}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            status, payload = resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as error:
        error.close()
        status, payload = error.code, {}
    if op == "complete" and faults["lose"] > 0:
        faults["lose"] -= 1
        log(f"FAULT lost complete response for job {body.get('id')} (server got it: HTTP {status})")
        return 502, {}
    if status != 200:
        log(f"HTTP {status} on {op}")
    if op == "claim" and status == 200:
        job = (payload.get("data") or payload).get("job") if isinstance(payload, dict) else None
        if isinstance(job, dict):
            log(f"claimed job {job.get('id')} attempt {job.get('attempts')}")
    return status, payload


class Host:
    def comfy_idle(self):
        return True

    def comfy_free(self):
        pass

    def gpu_memory(self):
        return (20000, 1000)

    def queue_state(self):
        return {"paused": False}


class LoggedLease(GpuLease):
    @contextmanager
    def hold(self, purpose, timeout_s=0.0, poll_s=5.0, should_stop=None):
        with super().hold(purpose, timeout_s, poll_s, should_stop) as held:
            start = time.time()
            try:
                yield held
            finally:
                if held:
                    with open(args.lease_log, "a") as fh:
                        fh.write(json.dumps({"who": args.id, "purpose": purpose,
                                             "start": start, "end": time.time()}) + "\n")


sched = gs.TextScheduler(
    worker_id=args.id, post=post, executor=rte.OllamaExecutor(), host=Host(),
    lease=LoggedLease(args.id, Path(args.lease_file)),
    policy=gs.Policy.from_env({"KR_TEXT_POLL_SECONDS": "5", "KR_TEXT_BATCH_MAX_JOBS": "4",
                               "KR_TEXT_STARVATION_SECONDS": "60", "KR_TEXT_ESCALATE_SECONDS": "120"}),
    quarantine_path=Path(args.lease_file).with_suffix(f".{args.id}.quarantine"),
    log=log)

import random  # noqa: E402

art_jobs = 0
end = time.monotonic() + args.seconds
while time.monotonic() < end:
    # Same order as relay_agent's main loop: scheduler turn, then one art
    # claim+render under art_lease(), then note_art_job().
    sched.turn(art_idle=not args.art)
    if args.art:
        with sched.art_lease() as ok:
            if ok:
                time.sleep(random.uniform(1, 3))  # simulated render
                art_jobs += 1
        if ok:
            sched.note_art_job()
    time.sleep(0.3)
log(f"exit art_jobs={art_jobs}")
