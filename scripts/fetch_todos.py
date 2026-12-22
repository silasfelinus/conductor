#!/usr/bin/env python3
"""Fetch agent Todos before roadmap work, including explicitly dispatched Family orders.

KR_API_TOKEN is the existing authenticated Worker account credential.
The legacy account queue remains available during a rolling deployment.
Only the narrow Serendipity Worker endpoint may supply cross-account orders.
No credentials or private titles are printed in diagnostics.
"""
import json
import os
import sys
import urllib.error
import urllib.request

API_URL = "https://kindrobots.org/api/todos"
DISPATCH_URL = "https://kindrobots.org/api/serendipity/worker/todos"
PRIORITY_ORDER = {"HIGH": 0, "NORMAL": 1, "LOW": 2}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never forward the Worker credential through a redirect."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request_json(url, token, *, payload=None):
    req = urllib.request.Request(
        url,
        data=None if payload is None else json.dumps(payload).encode(),
        method="GET" if payload is None else "PATCH",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Cache-Control": "no-store",
        },
    )
    opener = urllib.request.build_opener(NoRedirect())
    with opener.open(req, timeout=10) as resp:
        body = json.loads(resp.read())
    if not isinstance(body, dict) or body.get("success") is not True:
        raise ValueError("API did not confirm success")
    return body.get("data")


def read_queue(url, token, *, dispatched=False):
    try:
        data = request_json(url, token)
        if not isinstance(data, list):
            raise ValueError("Invalid Todo queue")
        result = []
        for row in data:
            if not isinstance(row, dict):
                raise ValueError("Invalid Todo")
            if row.get("status") != "OPEN":
                continue
            if type(row.get("id")) is not int or row["id"] <= 0:
                raise ValueError("Invalid Todo ID")
            if dispatched and (
                type(row.get("userId")) is not int or row["userId"] <= 0
            ):
                raise ValueError("Missing authenticated requester")
            result.append({**row, "dispatchSource": "serendipity" if dispatched else "account"})
        return result
    except urllib.error.HTTPError as exc:
        label = "Serendipity dispatch" if dispatched else "Account Todo queue"
        print(f"{label} returned HTTP {exc.code}; queue unavailable.", file=sys.stderr)
    except Exception:
        label = "Serendipity dispatch" if dispatched else "Account Todo queue"
        print(f"{label} unavailable or invalid.", file=sys.stderr)
    return []


def collect_todos(token):
    account = read_queue(API_URL, token)
    dispatch = read_queue(DISPATCH_URL, token, dispatched=True)
    # Prefer the restricted dispatch receipt for a duplicate ID. The legacy
    # queue may include the administrator's own Serendipity orders.
    by_id = {
        row["id"]: row
        for row in account
        if not str(row.get("serendipityRequestKey") or "").startswith("serendipity:")
    }
    by_id.update({row["id"]: row for row in dispatch})
    return sorted(
        by_id.values(),
        key=lambda row: (PRIORITY_ORDER.get(row.get("priority"), 1), -row["id"]),
    )


def main():
    token = os.environ.get("KR_API_TOKEN", "").strip()
    if not token:
        print("KR_API_TOKEN not set; skipping Todo check.", file=sys.stderr)
        print("[]")
        return
    todos = collect_todos(token)
    print(json.dumps(todos, indent=2))
    print(f"{len(todos)} open agent work order(s) returned.", file=sys.stderr)


if __name__ == "__main__":
    main()
