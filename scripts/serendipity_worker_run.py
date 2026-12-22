#!/usr/bin/env python3
"""Report one explicitly selected Serendipity Worker's start or outcome."""

import argparse
import os
import sys
import urllib.error
import uuid

from fetch_todos import DISPATCH_URL, request_json


STATES = {"start": "STARTED", "done": "DONE", "failed": "FAILED"}


def report(todo_id, user_id, action, attempt, token):
    """Do not infer work from a fetch or retry through another endpoint."""
    if type(todo_id) is not int or todo_id <= 0:
        raise ValueError("Invalid Todo ID")
    if type(user_id) is not int or user_id <= 0:
        raise ValueError("Invalid requester ID")
    if action not in STATES:
        raise ValueError("Invalid Worker action")
    if not isinstance(attempt, str) or str(uuid.UUID(attempt, version=4)) != attempt:
        raise ValueError("Invalid attempt")
    data = request_json(
        f"{DISPATCH_URL}/{todo_id}/run",
        token,
        payload={"userId": user_id, "action": action, "attempt": attempt},
    )
    if (
        not isinstance(data, dict)
        or type(data.get("id")) is not int
        or data["id"] != todo_id
        or type(data.get("userId")) is not int
        or data["userId"] != user_id
        or data.get("state") != STATES[action]
        or not isinstance(data.get("at"), str)
        or not data["at"]
    ):
        raise ValueError("Invalid Worker receipt")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=STATES)
    parser.add_argument("todo_id", type=int)
    parser.add_argument("user_id", type=int)
    args = parser.parse_args()
    token = os.environ.get("KR_API_TOKEN", "").strip()
    attempt = os.environ.get("KR_SERENDIPITY_ATTEMPT", "").strip()
    if not token or not attempt:
        print("Worker authentication and attempt are required.", file=sys.stderr)
        return 1
    try:
        report(args.todo_id, args.user_id, args.action, attempt, token)
    except urllib.error.HTTPError as exc:
        print(f"Worker receipt not confirmed (HTTP {exc.code}).", file=sys.stderr)
        return 1
    except (OSError, ValueError):
        print("Worker receipt not confirmed. Reuse the same attempt to check.", file=sys.stderr)
        return 1
    print(f"Todo #{args.todo_id}: Worker {STATES[args.action]}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
