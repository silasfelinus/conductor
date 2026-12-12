"""End-to-end local-only TextJob smoke test (text-generation/t-018, t-021).

Enqueues one tiny TextJob through the same admin API the console uses, then
polls it until the shared GPU scheduler (KR_TEXT_JOBS_ENABLED=1 on kr-relay)
finishes it on the local GPU. Prints status, result and provenance. The relay
token is read from the environment (or the Windows user environment) and is
never printed.

    C:\\Python312\\python.exe text_lane_smoke.py --model qwen3:4b

Exit 0 only for a DONE job whose provenance names a local provider.
"""

import argparse
from datetime import datetime, timedelta, timezone
import json
import os
import sys
import time
import urllib.error
import urllib.request

LOCAL_PROVIDERS = ("ollama", "comfy")


def relay_token():
    token = os.environ.get("KR_RELAY_TOKEN", "").strip()
    if token:
        return token
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
            value, _ = winreg.QueryValueEx(key, "KR_RELAY_TOKEN")
        return (value or "").strip()
    except (ImportError, OSError):
        return ""


def api(base, token, method, path, body=None, timeout=30):
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(base + path, data=data, method=method, headers={
        "Content-Type": "application/json", "Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, json.loads(response.read(2 * 1024 * 1024) or b"null") or {}
    except urllib.error.HTTPError as error:
        try:
            payload = json.loads(error.read(64 * 1024) or b"null") or {}
        except ValueError:
            payload = {}
        error.close()
        return error.code, {"success": False, "message": str(payload.get("message") or "")[:200]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--model", default="qwen3:4b")
    parser.add_argument("--due-minutes", type=int, default=15)
    parser.add_argument("--timeout-minutes", type=int, default=20)
    parser.add_argument("--prompt", default="Reply with exactly one word: ready")
    args = parser.parse_args(argv)
    if not 2 <= args.due_minutes <= 5 * 24 * 60:
        parser.error("--due-minutes must be between 2 and 7200")

    base = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")
    token = relay_token()
    if not token:
        print("KR_RELAY_TOKEN is not set (process or user environment).")
        return 2

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    deadline = datetime.now(timezone.utc) + timedelta(minutes=args.due_minutes)
    status, body = api(base, token, "POST", "/api/text-jobs", {
        "provider": "ollama", "model": args.model, "prompt": args.prompt,
        "format": "text", "maxTokens": 32, "temperature": 0, "priority": 10,
        "deadlineAt": deadline.isoformat().replace("+00:00", "Z"),
        "idempotencyKey": f"smoke-{stamp}",
    })
    job = (body.get("data") or {}).get("job") if isinstance(body, dict) else None
    if status not in (200, 201) or not isinstance(job, dict):
        print(f"enqueue failed: HTTP {status} {body.get('message', '')}")
        return 1
    job_id = job["id"]
    print(f"[{stamp}] enqueued TextJob #{job_id} ({args.model}, due in {args.due_minutes} min)")

    until = time.monotonic() + args.timeout_minutes * 60
    last = None
    while time.monotonic() < until:
        status, body = api(base, token, "GET", f"/api/text-jobs/{job_id}")
        job = (body.get("data") or {}).get("job") if status == 200 else None
        if isinstance(job, dict):
            state = (job.get("status"), job.get("leaseOwner"), job.get("attempts"))
            if state != last:
                now = datetime.now(timezone.utc).strftime("%H:%M:%SZ")
                print(f"[{now}] #{job_id} {state[0]} attempt {state[2]}"
                      + (f" on {state[1]}" if state[1] else ""))
                last = state
            if job.get("status") in ("DONE", "FAILED", "CANCELLED"):
                break
        time.sleep(5)
    else:
        print(f"#{job_id} did not finish within {args.timeout_minutes} min "
              "(is KR_TEXT_JOBS_ENABLED=1 on kr-relay, and the text lane resumed?)")
        return 1

    result = job.get("result") or {}
    provenance = job.get("provenance") or {}
    print(json.dumps({
        "id": job_id, "status": job.get("status"), "error": job.get("error"),
        "text": (result.get("text") or "")[:500],
        "finishReason": result.get("finishReason"), "usage": result.get("usage"),
        "durationMs": result.get("durationMs"),
        "provenance": provenance,
    }, indent=2))
    local = provenance.get("provider") in LOCAL_PROVIDERS if isinstance(provenance, dict) else False
    return 0 if job.get("status") == "DONE" and local else 1


if __name__ == "__main__":
    sys.exit(main())
