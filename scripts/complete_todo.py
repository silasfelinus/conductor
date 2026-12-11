#!/usr/bin/env python3
"""Mark an agent work order DONE after handling it.

Usage: python scripts/complete_todo.py <id> [--serendipity]
Use --serendipity for dispatchSource=serendipity from fetch_todos.py.
For older callers, an explicit legacy 404 permits a narrow dispatch fallback.
Never fall back on an ambiguous failure or retry a failed write automatically.
"""
import argparse
import os
import sys
import urllib.error

from fetch_todos import API_URL, DISPATCH_URL, request_json

# Retain the public compatibility constant; the shared caller owns the
# canonical https://kindrobots.org origin for both queue operations.
API_BASE = API_URL


def complete(todo_id, token, *, dispatched=False):
    if type(todo_id) is not int or todo_id <= 0:
        raise ValueError("Invalid Todo ID")
    base = DISPATCH_URL if dispatched else API_BASE
    try:
        data = request_json(f"{base}/{todo_id}", token, payload={"status": "DONE"})
    except urllib.error.HTTPError as exc:
        if dispatched or exc.code != 404:
            raise
        # A legacy owner-scoped 404 may identify a Family dispatch. The
        # fallback route itself permits ONLY tagged orders and admin JWTs.
        data = request_json(f"{DISPATCH_URL}/{todo_id}", token, payload={"status": "DONE"})
    if not isinstance(data, dict) or data.get("id") != todo_id or data.get("status") != "DONE":
        raise ValueError("Missing matching completion receipt")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("todo_id", type=int)
    parser.add_argument("--serendipity", action="store_true")
    args = parser.parse_args()
    token = os.environ.get("KR_API_TOKEN", "").strip()
    if not token:
        print("KR_API_TOKEN not set.", file=sys.stderr)
        return 1
    try:
        complete(args.todo_id, token, dispatched=args.serendipity)
    except urllib.error.HTTPError as exc:
        print(f"Completion not confirmed (HTTP {exc.code}).", file=sys.stderr)
        return 1
    except Exception:
        print("Completion not confirmed. Check the queue before retrying.", file=sys.stderr)
        return 1
    print(f"Todo #{args.todo_id} marked DONE.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
