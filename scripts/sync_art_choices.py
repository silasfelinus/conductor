#!/usr/bin/env python3
"""sync_art_choices.py -- a render chosen in Kind Robots' Art Slots gets delivered into its game.

WHY THIS EXISTS. Silas, 2026-12-04 PT, on finding /admin/art-slots: "is this still useful and
being tracked? Will my clicking these things do something?" Mostly it did not.
sync_art_candidates.py sends every render to Kind Robots as a candidate and nothing read the
choices back, so outside Space Couch and Advert Studio a choice was saved and never shown. Told
that, he said: "Yes on the conductor step that reads my choices". This is that step.

Each run reads every chosen slot (GET /api/art/slots/choices, kind_robots#6540) and sorts it:

  in use    the game already shows the chosen render (evidence below).
  pending   a person approved it and the game does not show it yet. Written to
            ops/art-choices.yaml for the art-medic rotation, with a kind:
              swap     kind_robots names another render of the slot where it should name this one
              request  the art-prompts.yaml request still records another job
              deliver  kind_robots names no render of the slot: the game takes the file by its key
  held      not delivered, on purpose: nobody approved it (a machine or agent selection), a
            newer render reopened the slot for review, or the chosen render was recycled or
            rejected afterwards.

A person's choice on the Art Slots page is one click and is the whole decision: it selects the
render and approves it together (Silas, 2026-12-04 PT: "one choice, one decision, that's all
that's needed"; kind_robots#6553). So "approved" means a person chose it. A selection without
approval is a machine's default: the candidate sync selects a request's recorded job when a slot
is empty, and a later redo must not be overwritten by that older default. Kind Robots keeps such
a slot in the review queue until a person chooses.

Evidence that a render is in use, strongest first:
  1. a delivery receipt in ops/art-choices-delivered/<project>.yaml naming that ArtImage;
  2. its request in art-prompts.yaml recording that ArtJob;
  3. its ArtImage id written in the kind_robots checkout, or its ArtJob id written there beside
     the word "job" (Space Couch wires jobs; old ArtImage ids share the job number range, so a
     bare number is not proof).
A file that names another render of the slot without naming the chosen one still wires the other
render: that is a swap. A file listing every render of the slot proves nothing either way, and
neither does a test: tests pin and list renders (Space Couch's verifier lists the jobs it
rejected) without showing any, so a test is named only beside the file whose wiring it pins.

    python scripts/sync_art_choices.py --kind-robots ../kind_robots          # dry run: prints the sort
    python scripts/sync_art_choices.py --apply --kind-robots ../kind_robots  # also writes the report
    python scripts/sync_art_choices.py --check                               # offline: what an agent must do

Env: KR_API_TOKEN, KR_BASE_URL. Exit 0 ok / nothing pending, 1 pending work (--check), 2 could not
read Kind Robots, endpoint not deployed, or no report yet.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import consume_art_queue_core as core  # noqa: E402
import reconcile_unrecorded_art as rec  # noqa: E402
from sync_art_candidates import unavailable  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "ops" / "art-choices.yaml"
RECEIPTS_DIR = ROOT / "ops" / "art-choices-delivered"
PAGE = 1000
MAX_PAGES = 200
MAX_WHERE = 3
REPORT_STALE_HOURS = 6
UNAVAILABLE_GRACE_HOURS = 48
REQUEST_REF = "art-prompts.yaml#"
# Left out of the search: generated or vendored text whose numbers are not art wiring, and prose,
# which records where a render came from but shows nothing to a player.
EVIDENCE_PATHS = (".", ":!package-lock.json", ":!prisma/generated", ":!stats.html", ":!artifacts", ":!*.md")
KINDS = ("swap", "request", "deliver")
HELD = ("unapproved", "awaiting_review", "unavailable")
REPORT_HEADER = (
    "# Written by scripts/sync_art_choices.py: renders a person chose in Kind Robots' Art Slots that\n"
    "# their game does not show yet. Do not hand-edit. How to deliver each kind:\n"
    "# docs/agents/roles/art-medic.md \"Chosen renders\". Receipts go in ops/art-choices-delivered/.\n"
)


# --------------------------------------------------------------------------- Kind Robots


def fetch_choices(get=None) -> tuple[str, list[dict]]:
    """('ok'|'unavailable'|'error', rows) from every page of GET /api/art/slots/choices."""
    get = get or (lambda path: rec.http("GET", f"{core.KR_BASE_URL}{path}", timeout=120))
    rows: list[dict] = []
    after = None
    for _ in range(MAX_PAGES):
        query = f"?limit={PAGE}" + (f"&after={urllib.parse.quote(str(after), safe='')}" if after else "")
        status, resp = get(f"/api/art/slots/choices{query}")
        if unavailable(status, resp):
            return "unavailable", rows
        if status != 200 or not isinstance(resp, dict) or not resp.get("success"):
            message = resp.get("message") if isinstance(resp, dict) else resp
            print(f"  choices page after {after!r}: HTTP {status} {message}", file=sys.stderr)
            return "error", rows
        data = resp.get("data") or {}
        rows.extend(row for row in data.get("slots") or [] if isinstance(row, dict) and row.get("slotKey"))
        after = data.get("nextAfter")
        if not after:
            return "ok", rows
    print(f"  choices: more than {MAX_PAGES} pages; stopped", file=sys.stderr)
    return "error", rows


# --------------------------------------------------------------------------- evidence


def positive(value) -> int | None:
    return value if type(value) is int and value > 0 else None


def find_references(repo: Path | None, numbers: set[int]) -> dict[int, list[dict]]:
    """{number: [{where: 'path:line', path, job, image}]} for whole-word hits in the repo's text.

    ``job`` / ``image`` say whether that line or its file name reads as ArtJob or ArtImage wiring.
    """
    found: dict[int, list[dict]] = {}
    if not numbers or repo is None or not (repo / ".git").exists():
        return found
    with tempfile.NamedTemporaryFile("w", suffix=".txt") as patterns:
        patterns.write("\n".join(str(n) for n in sorted(numbers)) + "\n")
        patterns.flush()
        result = subprocess.run(
            ["git", "-C", str(repo), "grep", "-I", "-n", "-w", "-F", "-f", patterns.name, "--", *EVIDENCE_PATHS],
            capture_output=True, text=True, errors="replace", check=False,
        )
    for line in result.stdout.splitlines():
        match = re.match(r"^(.*?):(\d+):(.*)$", line)
        if not match:
            continue
        path, lineno, text = match.groups()
        context = f"{path} {text}".lower()
        job, image = "job" in context, "image" in context
        for number in {int(n) for n in re.findall(r"(?<!\w)\d{4,7}(?!\w)", text)} & numbers:
            found.setdefault(number, []).append({"where": f"{path}:{lineno}", "path": path, "job": job, "image": image})
    return found


TEST_FILE = re.compile(r"(^|/)(tests?|__tests__|e2e)/|\.(test|spec)\.[a-z]+$")


def is_test_file(path: str) -> bool:
    """A test pins or lists renders (Space Couch's verifier lists its rejected jobs); it wires none."""
    return bool(TEST_FILE.search(path))


def render_files(render: dict, refs: dict[int, list[dict]]) -> dict[str, str]:
    """{path: first 'path:line'} of the files that wire this render (see the evidence rules above)."""
    files: dict[str, str] = {}
    image, job = positive(render.get("artImageId")), positive(render.get("artJobId"))
    for ref in refs.get(image, []) if image else []:
        if ref["job"] and not ref["image"]:
            continue  # a job map: this number is some other render's ArtJob
        files.setdefault(ref["path"], ref["where"])
    for ref in refs.get(job, []) if job else []:
        if ref["job"]:
            files.setdefault(ref["path"], ref["where"])
    return files


def load_requests(path: Path = rec.ART_PROMPTS) -> dict[str, dict]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text()) or {}
    return {str(entry["id"]): entry for entry in data.get("requests") or [] if isinstance(entry, dict) and entry.get("id")}


def load_receipts(directory: Path = RECEIPTS_DIR) -> dict[str, int]:
    """{slotKey: delivered ArtImage id} from every ops/art-choices-delivered/*.yaml."""
    receipts: dict[str, int] = {}
    if not directory.is_dir():
        return receipts
    for path in sorted(directory.glob("*.yaml")):
        try:
            data = yaml.safe_load(path.read_text()) or {}
        except yaml.YAMLError as error:
            print(f"  receipts {path.name}: unreadable ({error})", file=sys.stderr)
            continue
        for slot, row in data.items() if isinstance(data, dict) else []:
            image = positive(row.get("art_image_id")) if isinstance(row, dict) else positive(row)
            if image:
                receipts[str(slot)] = image
    return receipts


# --------------------------------------------------------------------------- the sort


def held_reason(row: dict) -> str | None:
    if not row.get("available") or not positive(row.get("artImageId")):
        return "unavailable"
    if not row.get("approved"):
        return "unapproved"
    if row.get("reviewState") == "new-renders":
        return "awaiting_review"
    return None


def classify(row: dict, refs: dict[int, list[dict]], requests: dict[str, dict], receipts: dict[str, int]) -> dict:
    """{'state': 'in_use'|'pending'|<held reason>, ...} for one chosen slot."""
    reason = held_reason(row)
    if reason:
        return {"state": reason}
    image, job = row["artImageId"], positive(row.get("artJobId"))
    if receipts.get(row["slotKey"]) == image:
        return {"state": "in_use", "evidence": "receipt"}
    source_ref = str(row.get("sourceRef") or "")
    if source_ref.startswith(REQUEST_REF):
        request = requests.get(source_ref[len(REQUEST_REF):])
        if request is not None:
            recorded = rec.positive_job_id(request.get("last_art_job_id"))
            if job and recorded == job:
                return {"state": "in_use", "evidence": "request"}
            return {"state": "pending", "kind": "request", "request": str(request["id"]), "recorded_job": recorded}
    chosen_files = render_files(row, refs)
    wired = []
    for other in row.get("others") or []:
        stray = {path: where for path, where in render_files(other, refs).items() if path not in chosen_files}
        live = sorted(where for path, where in stray.items() if not is_test_file(path))
        if live:
            # The tests that pin the old render follow the files that wire it: the swap edits both.
            pins = sorted(where for path, where in stray.items() if is_test_file(path))
            wired.append({"art_image_id": other.get("artImageId"), "where": (live + pins)[:MAX_WHERE]})
    if wired:
        return {"state": "pending", "kind": "swap", "wired": wired}
    live = sorted(where for path, where in chosen_files.items() if not is_test_file(path))
    if live:
        return {"state": "in_use", "evidence": live[0]}
    return {"state": "pending", "kind": "deliver"}


def evidence_numbers(rows: list[dict]) -> set[int]:
    numbers: set[int] = set()
    for row in rows:
        if held_reason(row):
            continue
        for render in [row, *(row.get("others") or [])]:
            numbers.update(n for n in (positive(render.get("artImageId")), positive(render.get("artJobId"))) if n)
    return numbers


def build_report(rows: list[dict], refs, requests, receipts, previous: dict | None = None, now: datetime | None = None) -> dict:
    now = now or rec.now_utc()
    first_seen = {
        (entry.get("slot"), entry.get("art_image_id")): entry.get("first_seen")
        for entries in ((previous or {}).get("pending") or {}).values()
        for entry in entries or []
        if isinstance(entry, dict)
    }
    totals = {"chosen": len(rows), "in_use": 0, "pending": 0, **{reason: 0 for reason in HELD}}
    pending: dict[str, list[dict]] = {}
    for row in sorted(rows, key=lambda r: str(r["slotKey"])):
        verdict = classify(row, refs, requests, receipts)
        state = verdict.pop("state")
        totals[state] += 1
        if state != "pending":
            continue
        entry = {
            "slot": row["slotKey"],
            "label": row.get("label") or None,
            "art_image_id": row["artImageId"],
            "art_job_id": positive(row.get("artJobId")),
            "chosen_at": row.get("selectedAt"),
            "source": row.get("sourceRef") or None,
            **verdict,
            "first_seen": first_seen.get((row["slotKey"], row["artImageId"])) or now.strftime("%Y-%m-%d"),
        }
        pending.setdefault(str(row.get("projectSlug") or "unknown"), []).append(
            {key: value for key, value in entry.items() if value is not None}
        )
    return {
        "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "endpoint": "ok",
        "totals": totals,
        "pending": dict(sorted(pending.items())),
    }


# --------------------------------------------------------------------------- report


def load_report(path: Path = REPORT) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text()) or {}


def save_report(report: dict, path: Path = REPORT) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(REPORT_HEADER + yaml.safe_dump(report, sort_keys=False, width=110, allow_unicode=True))


def mark_unavailable(previous: dict, now: datetime | None = None) -> dict:
    """The last report, kept as it was, with the time the endpoint first failed to answer."""
    now = now or rec.now_utc()
    report = dict(previous or {})
    report.setdefault("totals", {})
    report.setdefault("pending", {})
    report["generated_at"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    report["endpoint"] = "unavailable"
    report.setdefault("endpoint_unavailable_since", report["generated_at"])
    return report


def actionable(report: dict, now: datetime | None = None) -> list[str]:
    """What an art-medic agent must do, from the committed report alone."""
    if not report:
        return []
    now = now or rec.now_utc()
    items = []
    for project, entries in (report.get("pending") or {}).items():
        entries = [entry for entry in entries or [] if isinstance(entry, dict)]
        if not entries:
            continue
        kinds = ", ".join(
            f"{count} {kind}" for kind in KINDS if (count := sum(1 for entry in entries if entry.get("kind") == kind))
        )
        items.append(f"deliver {len(entries)} chosen render(s) for {project} ({kinds})")
    generated = rec.parse_time(report.get("generated_at"))
    if generated and now - generated > timedelta(hours=REPORT_STALE_HOURS):
        items.append(
            f"ops/art-choices.yaml is {int((now - generated).total_seconds() // 3600)}h old: "
            "the Reconcile Unrecorded Art workflow has stopped syncing choices"
        )
    since = rec.parse_time(report.get("endpoint_unavailable_since"))
    if report.get("endpoint") == "unavailable" and since and now - since > timedelta(hours=UNAVAILABLE_GRACE_HOURS):
        items.append("GET /api/art/slots/choices has been unavailable for over 48h (kind_robots#6540 not deployed?)")
    return items


def summary(report: dict) -> str:
    totals = report.get("totals") or {}
    return (
        f"art choices: last run {report.get('generated_at')}, endpoint {report.get('endpoint')}, "
        f"{totals.get('chosen', 0)} chosen slot(s): {totals.get('in_use', 0)} in use, "
        f"{totals.get('pending', 0)} to deliver, {totals.get('awaiting_review', 0)} back in review, "
        f"{totals.get('unapproved', 0)} not approved by a person, {totals.get('unavailable', 0)} recycled"
    )


def check(report_path: Path = REPORT) -> int:
    report = load_report(report_path)
    if not report:
        print("art choices: no report yet (ops/art-choices.yaml); the choices sync has not run")
        return 2
    print(summary(report))
    items = actionable(report)
    for item in items:
        print(f"  - {item}")
    return 1 if items else 0


# --------------------------------------------------------------------------- main


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--apply", action="store_true", help="write the report (default: print the sort only)")
    parser.add_argument("--check", action="store_true", help="offline: list what an agent must do, from the report")
    parser.add_argument("--report", type=Path, default=REPORT)
    parser.add_argument("--kind-robots", type=Path, default=None, help="kind_robots checkout searched for wired ids")
    args = parser.parse_args(argv)
    if args.check:
        return check(args.report)
    if args.kind_robots is None and (ROOT.parent / "kind_robots" / ".git").exists():
        args.kind_robots = ROOT.parent / "kind_robots"
    if not core.KR_API_TOKEN:
        print("KR_API_TOKEN is required.", file=sys.stderr)
        return 2
    if args.kind_robots is None or not (args.kind_robots / ".git").exists():
        # Without the checkout every id-wired choice would read as undelivered.
        print("A kind_robots checkout is required (--kind-robots).", file=sys.stderr)
        return 2

    previous = load_report(args.report)
    outcome, rows = fetch_choices()
    if outcome != "ok":
        if outcome == "unavailable":
            print("Kind Robots has no /api/art/slots/choices yet (kind_robots#6540 not deployed).", file=sys.stderr)
            if args.apply:
                save_report(mark_unavailable(previous), args.report)
        return 2

    refs = find_references(args.kind_robots, evidence_numbers(rows))
    report = build_report(rows, refs, load_requests(), load_receipts(), previous)
    print(summary(report))
    for item in actionable(report):
        print(f"  - {item}")
    if args.apply:
        save_report(report, args.report)
    else:
        print("dry run: report not written (--apply writes ops/art-choices.yaml)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
