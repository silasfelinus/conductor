"""Daily committed roadmap snapshots; no credit for claims, comments or PR attempts."""
from datetime import datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import json
import subprocess
import sys
import urllib.request

import yaml

PT = ZoneInfo("America/Los_Angeles")
ROOT = Path(__file__).resolve().parents[1]
# The index also contains infrastructure, creative studios and non-game tools.
NON_GAME_MASTERS = {
    "animation-manager", "dead-air", "dream-cycle", "interface-vision",
    "kind-economy", "playbook-kit",
}


def git(root, *args):
    return subprocess.run(
        ["git", *args], cwd=root, capture_output=True, text=True, check=True,
    ).stdout.strip()


def task_counts(roadmap):
    tasks = [
        task for task in roadmap.get("tasks", [])
        if not task.get("recurring") and task.get("status") != "cancelled"
    ]
    return {"done": sum(t.get("status") == "done" for t in tasks), "total": len(tasks)}


def task_completion_percent(tasks):
    """Same eligible-task denominator as the rolling roadmap history."""
    counts = task_counts({"tasks": tasks})
    return round(100 * counts["done"] / counts["total"], 1) if counts["total"] else 0.0


def open_game_masters(root=ROOT):
    index = yaml.safe_load((root / "docs/agents/master-issues.yaml").read_text())["master_issues"]
    # One public, paginated search of open indexed master issues.
    numbers = set()
    for page in range(1, 11):
        url = (
            "https://api.github.com/repos/silasfelinus/kind_robots/issues"
            f"?state=open&labels=conductor%3Askip&per_page=100&page={page}"
        )
        with urllib.request.urlopen(url, timeout=12) as response:
            issues = json.load(response)
        numbers.update(issue["number"] for issue in issues if "pull_request" not in issue)
        if len(issues) < 100:
            break
    else:
        raise RuntimeError("Master issue pagination limit exceeded")
    return select_game_masters(root, index, numbers)


def select_game_masters(root, index, open_numbers):
    """Keep unfinished active and playtest projects visible after issue closure."""
    overrides = yaml.safe_load((root / "project-overrides.yaml").read_text())["overrides"]
    tracked = {
        entry["slug"] for entry in overrides
        if entry.get("status") in {"active", "playtest"}
    }
    masters = {}
    for slug, url in index.items():
        if slug in NON_GAME_MASTERS:
            continue
        if int(url.rsplit("/", 1)[1]) in open_numbers:
            masters[slug] = url
        elif slug in tracked:
            path = root / "projects" / slug / "roadmap.yaml"
            try:
                counts = task_counts(yaml.safe_load(path.read_text()) or {})
                unfinished = counts["done"] < counts["total"]
            except (OSError, ValueError, TypeError, AttributeError, yaml.YAMLError):
                unfinished = True
            if unfinished:
                print(f"Warning: unfinished tracked project {slug} has a closed or unlisted master issue",
                      file=sys.stderr)
                masters[slug] = url
    return masters


def rolling_cutoffs(now, days=14):
    """Exactly 24 elapsed hours between points, even across Pacific DST."""
    if now.tzinfo is None:
        raise ValueError("Rolling history requires an aware datetime")
    anchor = now.astimezone(timezone.utc)
    return [anchor - timedelta(hours=24 * i) for i in reversed(range(days + 1))]


def history(root=ROOT, days=14, now=None, slugs=None, rolling=False):
    """Committed snapshots; rolling mode uses exact elapsed 24-hour cutoffs."""
    now = now or datetime.now(PT)
    dates = (rolling_cutoffs(now, days) if rolling else
             [now.date() - timedelta(days=i) for i in reversed(range(days + 1))])
    paths = {
        path.parent.name: str(path.relative_to(root))
        for path in (root / "projects").glob("*/roadmap.yaml")
        if path.parent.name != "_template" and (slugs is None or path.parent.name in slugs)
    }
    series = {slug: [] for slug in paths}
    counts_by_blob = {}
    source = git(root, "rev-parse", "HEAD")
    for day in dates:
        if rolling:
            sha = git(root, "rev-list", "--first-parent", "-1", f"--before={day.isoformat()}", source)
        elif day == now.date():
            sha = source
        else:
            cutoff = datetime.combine(day + timedelta(days=1), time.min, PT) - timedelta(seconds=1)
            sha = git(root, "rev-list", "--first-parent", "-1", f"--before={cutoff.isoformat()}", source)
        blobs = {}
        if sha and paths:
            for line in git(root, "ls-tree", "-r", sha, "--", *paths.values()).splitlines():
                metadata, path = line.split("\t", 1)
                blobs[path] = metadata.split()[2]
        for slug, path in paths.items():
            blob = blobs.get(path)
            if blob and blob not in counts_by_blob:
                try:
                    counts_by_blob[blob] = task_counts(
                        yaml.safe_load(git(root, "cat-file", "blob", blob)) or {}
                    )
                except (yaml.YAMLError, TypeError, AttributeError, ValueError) as exc:
                    # A broken historical roadmap is not a zero, and must not
                    # erase the other projects or dates in the report.
                    print(f"Warning: invalid roadmap {path} at {sha} (blob {blob}): {exc}",
                          file=sys.stderr)
                    counts_by_blob[blob] = None
            series[slug].append(counts_by_blob.get(blob))
    payload = {"sourceCommitSha": source, "dates": [day.isoformat() for day in dates], "series": series}
    if rolling:
        payload["generatedAt"] = dates[-1].isoformat()
        payload["intervalHours"] = 24
    return payload


def digest_history(root=ROOT, full=None):
    try:
        masters = open_game_masters(root)
        if full is None:
            payload = history(root, slugs=masters)
        else:
            payload = {
                "dates": full["dates"][-15:],
                "series": {
                    slug: points[-15:]
                    for slug, points in full["series"].items() if slug in masters
                },
            }
        return {**payload, "masters": masters, "status": "ready"}
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.CalledProcessError, yaml.YAMLError):
        return {"status": "unavailable", "dates": [], "series": {}, "masters": {}}


def write_journal_snapshots(root=ROOT, rolling_only=False):
    """Refresh legacy website projection and the separate rolling journal data."""
    now = datetime.now(timezone.utc)
    full = None if rolling_only else history(root, days=90, now=now.astimezone(PT))
    rolling = history(root, now=now, rolling=True)
    try:
        masters = open_game_masters(root)
    except (OSError, ValueError, KeyError, RuntimeError, yaml.YAMLError):
        rolling["status"] = "master-filter-unavailable"
    else:
        rolling["masters"] = masters
        rolling["series"] = {
            slug: points for slug, points in rolling["series"].items() if slug in masters
        }
        rolling["status"] = "ready"
    if full is not None:
        (root / "project-progress-history.json").write_text(json.dumps(full, separators=(",", ":")) + "\n")
    # A failed master lookup is not grounds to replace verified historical cells.
    path = root / "project-progress-rolling.json"
    if rolling["status"] != "ready" and path.exists():
        print("Warning: retaining previous rolling cache after master lookup failure", file=sys.stderr)
        return
    path.write_text(json.dumps(rolling, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    write_journal_snapshots(rolling_only='--rolling-only' in sys.argv[1:])
