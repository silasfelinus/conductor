#!/usr/bin/env python3
"""Push a raw, commit-stamped Conductor snapshot into Kind Robots.

Conductor owns coordination state. Kind Robots stores this payload as a
materialized read model and normalizes it with its own parser. The script never
reads from Kind Robots before writing and never imports presentation metadata
back into Conductor.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_API_BASE = "https://kindrobots.org"
MAX_PAYLOAD_BYTES = 4_000_000

# The self-hosted Kind Robots endpoint occasionally resets large POST bodies at
# the TLS layer (observed as ssl.SSLEOFError / "EOF occurred in violation of
# protocol") from some network paths, even though the same request succeeds
# moments later or from a different path. This is indistinguishable from a
# genuine outage without a retry, so a short bounded retry absorbs the
# transient case before this surfaces as a workflow failure. A real outage or
# a rejected (4xx) request still fails after exhausting the retries.
SYNC_RETRY_ATTEMPTS = 3
SYNC_RETRY_BACKOFF_SECONDS = (2, 5)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def source_commit_sha() -> str:
    github_sha = os.environ.get("GITHUB_SHA", "").strip()
    if github_sha:
        return github_sha
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def text_map(directory: Path, pattern: str) -> dict[str, str]:
    if not directory.exists():
        return {}
    return {
        path.name: read_text(path)
        for path in sorted(directory.glob(pattern))
        if path.is_file()
    }


# Kind Robots reads only these roadmap fields (server/utils/conductorRoadmap.ts:
# parseRoadmapYaml / toMilestone / toTask). Everything else in a roadmap --
# claimed_by, implementation_pr, retry_context, history pointers -- is Conductor
# bookkeeping the board never shows, so the projection leaves it out (t-222).
# Add a key here in the same change that teaches Kind Robots to read it.
PROJECTED_ROADMAP_KEYS = ("project", "kind", "goal", "milestones", "tasks", "notes_from_silas", "notesFromSilas")
PROJECTED_MILESTONE_KEYS = ("id", "title", "weight", "status")
PROJECTED_TASK_KEYS = (
    "id", "milestone", "title", "status", "owner", "passes", "stakes",
    "gate_human", "gateHuman", "gate_reason", "gateReason", "recurring",
    "playtest_iteration", "playtestIteration", "soft_gate", "softGate", "note",
    "depends_on", "dependsOn", "approved_by_human", "approvedByHuman", "updated",
)
# The board clamps a task note to three lines, so a longer note is never seen
# there. Tasks waiting on Silas keep the whole note: Kind Robots' taskmaster
# quests show a needs-human note as the checkpoint detail. The full text of
# every note stays in the roadmap in this repo.
PROJECTED_NOTE_MAX_CHARS = 1000
PROJECTED_NOTE_SUFFIX = " … (full note in Conductor)"


class _Yaml12Loader(yaml.SafeLoader):
    """SafeLoader with YAML 1.2 core-schema scalars, as Kind Robots' `yaml` parses them.

    PyYAML's 1.1 resolvers turn `2026-11-24` into a date, `yes`/`on` into booleans and
    `1:20` into 80. Re-dumping those would change what Kind Robots reads, so only
    true/false, null, decimal/hex/octal ints and plain floats resolve; every other plain
    scalar stays the exact string Kind Robots would have seen in the raw file.
    """


_Yaml12Loader.yaml_implicit_resolvers = {}
for _tag, _pattern, _first in (
    ("tag:yaml.org,2002:bool", r"^(?:true|True|TRUE|false|False|FALSE)$", list("tTfF")),
    ("tag:yaml.org,2002:null", r"^(?:~|null|Null|NULL|)$", ["~", "n", "N", ""]),
    ("tag:yaml.org,2002:int", r"^(?:[-+]?[0-9]+|0o[0-7]+|0x[0-9a-fA-F]+)$", list("-+0123456789")),
    (
        "tag:yaml.org,2002:float",
        r"^(?:[-+]?(?:\.[0-9]+|[0-9]+(?:\.[0-9]*)?)(?:[eE][-+]?[0-9]+)?|[-+]?\.(?:inf|Inf|INF)|\.(?:nan|NaN|NAN))$",
        list("-+.0123456789"),
    ),
):
    _Yaml12Loader.add_implicit_resolver(_tag, re.compile(_pattern), _first)


def _int_12(loader: yaml.SafeLoader, node: yaml.Node) -> int:
    value = loader.construct_scalar(node)
    if value.startswith("0o"):
        return int(value[2:], 8)
    if value.startswith("0x"):
        return int(value[2:], 16)
    return int(value, 10)


_Yaml12Loader.add_constructor("tag:yaml.org,2002:int", _int_12)


def _picked(source: Any, keys: tuple[str, ...]) -> Any:
    if not isinstance(source, dict):
        return source
    return {key: source[key] for key in keys if key in source}


def _projected_task(task: Any) -> Any:
    task = _picked(task, PROJECTED_TASK_KEYS)
    if not isinstance(task, dict):
        return task
    note = task.get("note")
    waiting_on_silas = task.get("status") == "needs-human" or task.get("gate_human") is True or task.get("gateHuman") is True
    if isinstance(note, str) and len(note) > PROJECTED_NOTE_MAX_CHARS and not waiting_on_silas:
        task["note"] = note[:PROJECTED_NOTE_MAX_CHARS].rstrip() + PROJECTED_NOTE_SUFFIX
    return task


def projected_roadmap(text: str) -> str:
    """Return the slice of a roadmap Kind Robots parses, as YAML.

    A roadmap this cannot read as a mapping is sent unchanged, so Kind Robots
    keeps its own malformed-roadmap handling.
    """
    try:
        doc = yaml.load(text, Loader=_Yaml12Loader)  # noqa: S506 - SafeLoader subclass
    except yaml.YAMLError:
        return text
    if not isinstance(doc, dict):
        return text
    out = _picked(doc, PROJECTED_ROADMAP_KEYS)
    if isinstance(out.get("milestones"), list):
        out["milestones"] = [_picked(entry, PROJECTED_MILESTONE_KEYS) for entry in out["milestones"]]
    if isinstance(out.get("tasks"), list):
        out["tasks"] = [_projected_task(entry) for entry in out["tasks"]]
    return yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=10**9)


def roadmap_map() -> dict[str, str]:
    projects_dir = ROOT / "projects"
    roadmaps: dict[str, str] = {}
    for path in sorted(projects_dir.glob("*/roadmap.yaml")):
        if path.parent.name == "_template":
            continue
        roadmaps[path.parent.name] = projected_roadmap(read_text(path))
    return roadmaps


def image_versions() -> dict[str, str]:
    images_dir = ROOT / "projects" / "images"
    if not images_dir.exists():
        return {}
    versions: dict[str, str] = {}
    for path in sorted(images_dir.iterdir()):
        if not path.is_file():
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        versions[path.name] = digest
    return versions


def build_snapshot() -> dict[str, Any]:
    snapshot = {
        "version": 1,
        "sourceRepo": "silasfelinus/conductor",
        "sourceRef": "main",
        "sourceCommitSha": source_commit_sha(),
        "generatedAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "registryYaml": read_text(ROOT / "project-overrides.yaml"),
        "roadmaps": roadmap_map(),
        "pitches": text_map(ROOT / "pitches", "*.md"),
        "imageVersions": image_versions(),
    }
    history_path = ROOT / "project-progress-history.json"
    if history_path.exists():
        snapshot["version"] = 2
        snapshot["progressHistory"] = json.loads(read_text(history_path))
    return snapshot


def encoded_snapshot(snapshot: dict[str, Any]) -> bytes:
    payload = json.dumps(snapshot, separators=(",", ":"), ensure_ascii=False).encode(
        "utf-8"
    )
    if len(payload) > MAX_PAYLOAD_BYTES:
        raise RuntimeError(
            f"projection payload is {len(payload)} bytes; limit is {MAX_PAYLOAD_BYTES}"
        )
    return payload


def post_snapshot(api_base: str, token: str, payload: bytes) -> dict[str, Any]:
    # A stale KR_API_BASE environment override must not silently post production
    # coordination data to the retired Vercel deployment.
    hostname = (urlsplit(api_base).hostname or "").lower()
    if hostname == "vercel.app" or hostname.endswith(".vercel.app"):
        raise ValueError("Kind Robots projection cannot use a retired Vercel hostname")
    endpoint = f"{api_base.rstrip('/')}/api/conductor/sync"
    request = urllib.request.Request(
        endpoint,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "conductor-projection-sync/1.0",
        },
    )

    last_error: Exception | None = None
    for attempt in range(1, SYNC_RETRY_ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                body = response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            body = error.read().decode("utf-8", errors="replace")
            # A real rejection (bad auth, bad payload, validation error) will
            # not be fixed by retrying — fail immediately with the response.
            raise RuntimeError(
                f"Kind Robots sync failed: HTTP {error.code}: {body}"
            ) from error
        except urllib.error.URLError as error:
            # Connection-level failure (timeout, reset, TLS EOF) — plausibly
            # transient. Retry with a short backoff before giving up.
            last_error = error
            if attempt < SYNC_RETRY_ATTEMPTS:
                time.sleep(SYNC_RETRY_BACKOFF_SECONDS[min(attempt - 1, len(SYNC_RETRY_BACKOFF_SECONDS) - 1)])
                continue
            raise RuntimeError(
                f"Kind Robots sync failed after {SYNC_RETRY_ATTEMPTS} attempts: {error.reason}"
            ) from error
        else:
            break
    else:  # pragma: no cover - defensive, loop always returns/raises above
        raise RuntimeError(
            f"Kind Robots sync failed after {SYNC_RETRY_ATTEMPTS} attempts: {last_error}"
        )

    parsed = json.loads(body)
    if not parsed.get("success"):
        raise RuntimeError(f"Kind Robots rejected projection: {body}")
    return parsed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="Build and validate the snapshot without sending it.",
    )
    parser.add_argument(
        "--api-base",
        default=os.environ.get("KR_API_BASE", DEFAULT_API_BASE),
    )
    args = parser.parse_args()

    snapshot = build_snapshot()
    payload = encoded_snapshot(snapshot)
    summary = {
        "sourceCommitSha": snapshot["sourceCommitSha"],
        "roadmaps": len(snapshot["roadmaps"]),
        "pitches": len(snapshot["pitches"]),
        "images": len(snapshot["imageVersions"]),
        "payloadBytes": len(payload),
    }

    if args.check:
        print(json.dumps(summary, indent=2))
        return 0

    token = os.environ.get("KR_API_TOKEN", "").strip()
    if not token:
        print("KR_API_TOKEN is not set; skipping Kind Robots projection sync")
        return 0

    try:
        result = post_snapshot(args.api_base, token, payload)
    except RuntimeError as error:
        # Older deployed receivers explicitly reject v2. Preserve the canonical
        # coordination projection while the compatible receiver rolls out.
        if snapshot["version"] != 2 or "HTTP 400" not in str(error) or "version must be 1" not in str(error):
            raise
        print("Receiver still uses projection v1; history waits for app deployment.")
        legacy = {key: value for key, value in snapshot.items() if key != "progressHistory"}
        legacy["version"] = 1
        result = post_snapshot(args.api_base, token, encoded_snapshot(legacy))
    print(json.dumps({**summary, "result": result.get("data")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
