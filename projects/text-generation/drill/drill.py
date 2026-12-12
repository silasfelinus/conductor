"""t-021 reliability drill against a local Kind Robots stack.

Prereqs: local MariaDB `kindrobots` (root/root), `nuxt dev --port 3111` with
the same DB and JWT secret, an admin JWT in token file, fault_ollama.py on
127.0.0.1:11434. Runs the scenarios, then prints a JSON report with
pass/fail per assertion. Phases: mixed | faults | all.

Usage: python3 drill.py <conductor checkout> <admin token file> [phase]
Logs, lease files and report-<run>.json go to $DRILL_OUT (default: the
current directory); fault_ollama.py must log to $DRILL_OUT/requests.log.
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("DRILL_OUT", ".")).resolve()
CONDUCTOR = sys.argv[1]
TOKEN_FILE = sys.argv[2]
PHASE = sys.argv[3] if len(sys.argv) > 3 else "all"
TOKEN = Path(TOKEN_FILE).read_text().strip()
BASE = "http://localhost:3111"
RUN = datetime.now(timezone.utc).strftime("%H%M%S")
LEASE_FILE = OUT / f"gpu-{RUN}.lease"
LEASE_LOG = OUT / f"lease-{RUN}.jsonl"
checks = []


def check(name, ok, detail=""):
    checks.append({"check": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""), flush=True)


def api(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          "Authorization": f"Bearer {TOKEN}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as error:
        payload = json.loads(error.read() or b"{}")
        error.close()
        return error.code, payload


def sql(query):
    out = subprocess.run(["mariadb", "-uroot", "-proot", "kindrobots", "-N", "-B", "-e", query],
                         capture_output=True, text=True, check=True).stdout
    return [line.split("\t") for line in out.splitlines() if line.strip()]


def enqueue(tag, *, model="qwen3:4b", fmt="text", directives="", due_min=30, max_attempts=3,
            key=None, priority=0):
    deadline = (datetime.now(timezone.utc) + timedelta(minutes=due_min)).isoformat().replace("+00:00", "Z")
    body = {"provider": "ollama", "model": model, "format": fmt, "priority": priority,
            "prompt": f"[job:{tag}] {directives} drill", "deadlineAt": deadline,
            "maxAttempts": max_attempts, "maxTokens": 64}
    if key:
        body["idempotencyKey"] = key
    status, payload = api("POST", "/api/text-jobs", body)
    job = (payload.get("data") or {}).get("job") or {}
    return status, job.get("id"), (payload.get("data") or {}).get("created")


def worker(wid, seconds, **faults):
    cmd = [sys.executable, str(HERE / "drill_worker.py"), "--conductor", CONDUCTOR,
           "--token-file", TOKEN_FILE, "--id", wid, "--seconds", str(seconds),
           "--lease-file", str(LEASE_FILE), "--lease-log", str(LEASE_LOG)]
    for flag, value in faults.items():
        cmd += ["--" + flag.replace("_", "-")] + ([str(value)] if value != "" else [])
    return subprocess.Popen(cmd, stdout=open(OUT / f"{wid}-{RUN}.log", "w"), stderr=subprocess.STDOUT)


def job_rows(ids):
    if not ids:
        return {}
    rows = sql("select id,status,attempts,coalesce(leaseOwner,''),coalesce(error,'') from TextJob "
               f"where id in ({','.join(map(str, ids))})")
    return {int(r[0]): {"status": r[1], "attempts": int(r[2]), "owner": r[3], "error": r[4]} for r in rows}


def wait_terminal(ids, timeout_s):
    end = time.monotonic() + timeout_s
    while time.monotonic() < end:
        rows = job_rows(ids)
        if all(r["status"] in ("DONE", "FAILED", "CANCELLED") for r in rows.values()):
            return rows
        time.sleep(3)
    return job_rows(ids)


def generations(tag_prefix):
    log = OUT / "requests.log"
    if not log.exists():
        return {}
    counts = {}
    for line in log.read_text().splitlines():
        row = json.loads(line)
        job = row.get("job") or ""
        if job.startswith(tag_prefix):
            counts[job] = counts.get(job, 0) + 1
    return counts


def overlaps():
    rows = [json.loads(l) for l in LEASE_LOG.read_text().splitlines()] if LEASE_LOG.exists() else []
    rows.sort(key=lambda r: r["start"])
    bad = [(a["who"], b["who"]) for a, b in zip(rows, rows[1:]) if b["start"] < a["end"] - 1e-3]
    by = {}
    for r in rows:
        by[r["purpose"].split()[0] + ":" + r["who"]] = by.get(r["purpose"].split()[0] + ":" + r["who"], 0) + 1
    return bad, by, len(rows)


def mixed():
    """Sustained mixed load: 2 workers + simulated art on one GPU lease."""
    print("== mixed load", flush=True)
    t0 = time.time()
    ids, tags = [], {}
    for i in range(24):
        model = "qwen3:8b" if i % 3 == 0 else "qwen3:4b"
        fmt = "json" if i % 2 else "text"
        directives = "[slow:0.5]" + (" TODOS" if i % 4 == 1 else "")
        status, jid, _ = enqueue(f"mix-{RUN}-{i}", model=model, fmt=fmt, directives=directives,
                                 priority=(20 if i % 5 == 0 else 0),
                                 due_min=(2 if i % 6 == 0 else 30))
        ids.append(jid)
        tags[jid] = f"mix-{RUN}-{i}"
    check("mixed: 24 jobs enqueued", all(ids) and len(set(ids)) == 24)
    # Two relay-style workers, each always busy with art between turns (art is
    # never idle), sharing one host-wide GPU lease file.
    w1, w2 = worker("drill-a", 330, art=""), worker("drill-b", 330, art="")
    rows = wait_terminal(ids, 340)
    elapsed = time.time() - t0
    for p in (w1, w2):
        p.terminate()
        p.wait()
    art_jobs = sum(1 for l in LEASE_LOG.read_text().splitlines() if '"art job"' in l)
    art_out = json.dumps({"art_renders": art_jobs})
    done = [i for i, r in rows.items() if r["status"] == "DONE"]
    check("mixed: every job DONE", len(done) == 24,
          json.dumps({s: sum(1 for r in rows.values() if r["status"] == s) for s in ("DONE", "FAILED", "PENDING", "CLAIMED")}))
    check("mixed: each job ran exactly one attempt", all(r["attempts"] == 1 for r in rows.values()))
    gens = generations(f"mix-{RUN}-")
    check("mixed: exactly one generation per job (no duplicate execution)",
          len(gens) == 24 and all(v == 1 for v in gens.values()), f"{len(gens)} jobs generated")
    owners = {r["owner"] for r in rows.values()}
    check("mixed: both workers served jobs", {"drill-a", "drill-b"} <= owners, str(sorted(owners)))
    bad, by, holds = overlaps()
    check("mixed: no overlapping GPU lease holds (text vs art vs text)", not bad,
          f"{holds} holds {by}; overlaps={bad[:3]}")
    check("mixed: art kept rendering during text load", "art_renders" in art_out and json.loads(art_out)["art_renders"] > 0, art_out.strip())
    return {"jobs": 24, "elapsedSeconds": round(elapsed, 1),
            "throughputJobsPerMin": round(24 / (elapsed / 60), 1), "leaseHolds": by,
            "art": json.loads(art_out) if art_out.strip() else None}


def cold_load():
    """A cold 8B load outlasts the 15 s stream timeout (t-021 Ferngrotto run).

    The stub blocks 18 s on a non-resident qwen3:8b, as Ollama does. The executor
    must load with its own budget, so the first attempt succeeds.
    """
    _, job, _ = enqueue(f"cold-{RUN}", model="qwen3:8b", due_min=5)
    started = time.monotonic()
    w = worker("drill-cold", 80)
    r = wait_terminal([job], 75)[job]
    w.terminate()
    elapsed = round(time.monotonic() - started, 1)
    check("cold 8B load (18 s, past the 15 s stream timeout): DONE on attempt 1",
          r["status"] == "DONE" and r["attempts"] == 1, json.dumps({**r, "doneInS": elapsed}))


def same_id_restart():
    """kr-relay restarts under its stable worker id (t-021 Ferngrotto receipt).

    Its next claim proves it holds no live job, so the abandoned lease must be
    released at once. Waiting out the 5-minute lease let a 5-minute urgent
    deadline expire first.
    """
    _, job, _ = enqueue(f"same-{RUN}", directives="[slow:6]", due_min=3, priority=50)
    w = worker("drill-same", 60)
    for _ in range(40):
        if job_rows([job])[job]["status"] == "CLAIMED":
            break
        time.sleep(1)
    time.sleep(3)
    w.kill()  # hard restart mid-generation
    w.wait()
    started = time.monotonic()
    w = worker("drill-same", 60)
    r = wait_terminal([job], 45)[job]
    w.terminate()
    elapsed = round(time.monotonic() - started, 1)
    check("same-id restart: abandoned lease released at once, DONE on attempt 2 "
          "well inside the 3-minute deadline",
          r["status"] == "DONE" and r["attempts"] == 2 and elapsed < 45,
          json.dumps({**r, "recoveredInS": elapsed}))


def faults():
    print("== faults", flush=True)
    report = {}
    # Duplicate prevention at enqueue.
    key = f"drill-dup-{RUN}"
    s1, a, c1 = enqueue(f"dup-{RUN}", key=key)
    s2, b, c2 = enqueue(f"dup-{RUN}", key=key)
    check("duplicate enqueue returns the same job", a == b and c1 is True and c2 is False, f"{a} {b} {c1} {c2}")
    # Malformed output, wrong model, timeout: one attempt each -> FAILED, no hang.
    _, mal, _ = enqueue(f"mal-{RUN}", fmt="json", directives="[malformed]", max_attempts=1)
    _, wrong, _ = enqueue(f"wrong-{RUN}", directives="[wrongmodel]", max_attempts=1)
    _, slow, _ = enqueue(f"slow-{RUN}", directives="[slow:6]", max_attempts=1)
    w = worker("drill-t", 60, gen_timeout=3)
    rows = wait_terminal([a, mal, wrong, slow], 70)
    w.terminate()
    check("duplicate job completed once", rows[a]["status"] == "DONE" and generations(f"dup-{RUN}").get(f"dup-{RUN}") == 1)
    for name, jid in (("malformed JSON output", mal), ("wrong-model stream", wrong), ("generation timeout", slow)):
        r = rows[jid]
        check(f"{name} fails closed (FAILED, generic error, no retry storm)",
              r["status"] == "FAILED" and r["attempts"] == 1 and r["error"] == "Local text generation failed", json.dumps(r))
    log = (OUT / f"drill-t-{RUN}.log").read_text()
    check("GPU released after each failure (no quarantine)", "quarantine" not in log.lower(), "")
    # Lost completion (request never arrives): the worker's next poll releases
    # its own abandoned lease, so it re-runs at once. Restart mid-job under a new
    # worker id still recovers only by lease expiry.
    _, lost, _ = enqueue(f"lost-{RUN}")
    w = worker("drill-drop", 25, drop_complete=1)
    time.sleep(27)
    w.terminate()
    _, crash, _ = enqueue(f"crash-{RUN}", directives="[slow:6]")
    w = worker("drill-crash", 120)
    for _ in range(40):
        if job_rows([crash])[crash]["status"] == "CLAIMED":
            break
        time.sleep(1)
    time.sleep(3)
    w.kill()  # hard restart mid-generation
    w.wait()
    rows = job_rows([lost, crash])
    check("lost completion: never falsely DONE on attempt 1; the worker's next poll "
          "releases it and it is DONE on attempt 2",
          rows[lost]["status"] == "DONE" and rows[lost]["attempts"] == 2
          and generations(f"lost-{RUN}").get(f"lost-{RUN}") == 2, json.dumps(rows[lost]))
    check("killed worker leaves its job CLAIMED under lease", rows[crash]["status"] == "CLAIMED", json.dumps(rows[crash]))
    # The OS lock dies with the process: a new holder gets the GPU at once.
    sys.path.insert(0, str(Path(CONDUCTOR) / "ops" / "home-server"))
    from gpu_lease import GpuLease
    probe = GpuLease("probe", LEASE_FILE)
    got = probe.try_acquire("probe")
    if got:
        probe.release()
    check("GPU lease freed by the killed process (no stale lease)", got)
    # Lost response (server got the completion): DONE once, worker does not re-run it.
    _, lostresp, _ = enqueue(f"lostresp-{RUN}")
    w = worker("drill-resp", 25, lose_complete_response=1)
    time.sleep(27)
    w.terminate()
    r = job_rows([lostresp])[lostresp]
    check("lost completion response: job DONE once, single generation",
          r["status"] == "DONE" and r["attempts"] == 1 and generations(f"lostresp-{RUN}").get(f"lostresp-{RUN}") == 1, json.dumps(r))
    # Stale lease token is refused.
    st, body = api("POST", "/api/text-jobs/worker", {"operation": "heartbeat", "id": crash, "leaseToken": "f" * 64})
    check("stale/forged lease token refused", st in (400, 409), f"HTTP {st}")
    same_id_restart()
    cold_load()
    print("   waiting for the 5-minute lease to expire (no clock tricks)...", flush=True)
    time.sleep(5 * 60 + 10)
    w = worker("drill-recover", 90)
    r = wait_terminal([crash], 100)[crash]
    w.terminate()
    check("worker restart under a new id recovers after lease expiry: DONE on attempt 2",
          r["status"] == "DONE" and r["attempts"] == 2 and r["owner"] == "drill-recover", json.dumps(r))
    # Deadline timeout while paused: reaper fails it, it never runs.
    api("POST", "/api/text-jobs/control", {"paused": True, "note": "drill"})
    _, late, _ = enqueue(f"late-{RUN}", due_min=2)
    print("   waiting 2.2 minutes for a paused job to pass its deadline...", flush=True)
    time.sleep(132)
    api("POST", "/api/text-jobs/worker", {"operation": "summary", "workerId": "drill-probe",
                                          "providers": ["ollama"], "models": ["qwen3:4b"]})
    w = worker("drill-late", 10)
    time.sleep(12)
    w.terminate()
    api("POST", "/api/text-jobs/control", {"paused": False})
    r = job_rows([late])[late]
    check("job past its deadline is FAILED by the reaper and never generated",
          r["status"] == "FAILED" and "deadline" in r["error"].lower() and not generations(f"late-{RUN}"), json.dumps(r))
    stuck = sql("select count(*) from TextJob where status='CLAIMED' and leaseExpiresAt < UTC_TIMESTAMP(3)")
    check("no job left stuck in CLAIMED past its lease", stuck[0][0] == "0", stuck[0][0])
    return report


report = {"run": RUN}
if PHASE in ("mixed", "all"):
    report["mixed"] = mixed()
if PHASE in ("faults", "all"):
    report["faults"] = faults()
if PHASE == "restart":  # same-id restart case alone, about a minute
    same_id_restart()
if PHASE == "cold":  # cold 8B load case alone, about a minute
    cold_load()
report["checks"] = checks
report["passed"] = sum(c["ok"] for c in checks)
report["failed"] = sum(not c["ok"] for c in checks)
(OUT / f"report-{RUN}.json").write_text(json.dumps(report, indent=2))
print(json.dumps({k: report[k] for k in ("run", "passed", "failed")} | {"mixed": report.get("mixed")}, indent=2))
sys.exit(1 if report["failed"] else 0)
