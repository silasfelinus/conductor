#!/usr/bin/env python3
"""
Build one eligible dated Daily Dream proposal into real kind_robots records.

The current bundle is exact: one PITCH world, one LOCATION Dream, one real
Character, one ITEM Reward, one SKILL Reward, and one Scenario. Daily Dream
proposals do not create narrator Bots, shadow Dreams, or a GENRE Dream row.

Hourly Conductor is the only caller. The transaction records every resulting
ID in proposal built-data, rolls back owned rows after a partial failure, and
queues exactly six stable art requests. Facets and art attachment enrich the
recorded bundle afterward. The daily digest is read-only.

Usage:
  python scripts/build_dream_records.py
  python scripts/build_dream_records.py --dry-run
  python scripts/build_dream_records.py --date YYYY-MM-DD
  python scripts/build_dream_records.py --attach

Environment:
  KR_API_TOKEN   required for live record creation and attachment
  KR_BASE_URL    defaults to https://kindrobots.org
"""

from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
from art_prompt_conditional_check import conditional_instruction_violations  # noqa: E402
from dream_sdxl_checkpoint_art import CHECKPOINT_LANES  # noqa: E402
from daily_dream_v3_contract import validate_v3  # noqa: E402
from daily_dream_v4_contract import validate_v4, is_v4_day  # noqa: E402
from daily_dream_v3_authoring import is_v3_day  # noqa: E402
from dream_art_prompts import (  # noqa: E402
    character_prompt,
    location_prompt,
    reward_prompt,
    scenario_prompt,
    world_prompt,
)

try:
    from zoneinfo import ZoneInfo
    _TZ = ZoneInfo("America/Los_Angeles")
except ImportError:  # pragma: no cover
    _TZ = datetime.timezone(datetime.timedelta(hours=-7))

ROOT = Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "projects" / "dream-cycle" / "backlog"
ART_PROMPTS = ROOT / "projects" / "art-prompts.yaml"

KR_BASE_URL = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")
# Rendered images live on the self-hosted media origin (200); the app origin
# only 307-redirects /images/, so HEAD-check the media origin directly.
KR_MEDIA_ORIGIN = os.environ.get(
    "KR_MEDIA_ORIGIN", "https://media.acrocatranch.com").rstrip("/")
KR_API_TOKEN = os.environ.get("KR_API_TOKEN", "").strip()
DESIGNER = "dream-cycle"
# The dated proposal lane authors dreams autonomously, so its rows are AI, not HUMAN. Override to HYBRID via env when the loop
# builds a Silas-seeded proposal. See specs/SLUG-POLICY.md (creationSource note).
CREATION_SOURCE = os.environ.get("DREAM_CREATION_SOURCE", "AI").strip().upper() or "AI"
PAGE_URL = KR_BASE_URL

# PitchSheet.hook is VARCHAR(512) in kind_robots; an untrimmed location
# art_direction (~620 chars) 500'd the 2026-10-22 build.
SHEET_HOOK_MAX = 512


def clip_to_column(text: str, limit: int = SHEET_HOOK_MAX) -> str:
    """Fit prose into a fixed-width column, ending on a sentence when one fits."""
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    head = text[:limit]
    end = max(head.rfind(". "), head.rfind("! "), head.rfind("? "))
    if end > limit // 2:
        return head[: end + 1]
    return head[: limit - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


CARD_SIZE = "512x768"  # pitch-card portrait, matches the site's card asset standard
NOTES_PLACEHOLDER = "(leave notes here"
VALID_RARITIES = {"COMMON", "UNCOMMON", "RARE", "EPIC", "LEGENDARY"}

# Retired 2026-08-08. This tail ended every dream prompt with the literal phrase
# "cohesive Kind Robots visual style", which the Kind Robots enqueue path
# rewrote into a house block containing an unconditional "cast characters
# naturally across many species, ages, body sizes..." instruction. Krea 2 reads
# that as subject matter, not as guidance, so inanimate subjects rendered as
# crowds of people (item-tidefortune-ladle, skill-nanite-seasoning, and 22 more).
# Prompts are now built per element kind in scripts/dream_art_prompts.py, which
# writes the style out explicitly and only asks for a cast when there is one.


# ── HTTP (house pattern: consume_art_queue.http_json) ───────────────────────

def http_json(method: str, url: str, body: Any = None, timeout: int = 60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    if KR_API_TOKEN:
        req.add_header("Authorization", f"Bearer {KR_API_TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode() or "null")
    except urllib.error.HTTPError as e:
        try:
            payload = json.loads(e.read().decode() or "null")
        except (ValueError, OSError):
            payload = None
        return e.code, payload
    except Exception as e:  # noqa: BLE001 - network failures surface as (0, msg)
        return 0, {"error": str(e)}


def head_ok(url: str, timeout: int = 20) -> bool:
    req = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return 200 <= resp.status < 300
    except Exception:  # noqa: BLE001
        return False


# ── Proposal discovery / parsing ─────────────────────────────────────────

def _frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    import yaml
    try:
        return yaml.safe_load(m.group(1)) or {}
    except Exception:  # noqa: BLE001
        return {}


def _data_block(text: str, name: str) -> Optional[dict]:
    m = re.search(rf"<!--\s*{name}\s*\n(.*?)\n-->", text, re.DOTALL)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError:
        return None


REQUIRED_SEED_ASSETS = {"vibe", "location", "character", "reward_item", "reward_skill", "scenario"}


def _canonical_proposal_errors(proposal: Optional[dict]) -> list[str]:
    """Return violations of the exact version-2 six-asset input contract."""
    if not isinstance(proposal, dict):
        return ["missing or invalid proposal-data block"]
    if proposal.get("bundle_version") == 4:
        return validate_v4(proposal)
    if proposal.get("bundle_version") == 3:
        # Historical 14-object v3 remains readable; the scheduler rejects it.
        return validate_v3(proposal)
    if proposal.get("zuzu_assets"):
        return ["unversioned Zuzu assets are forbidden; bundle_version 3 is required"]
    errors: list[str] = []
    facets = proposal.get("seed_facets")
    if not isinstance(facets, dict) or int(facets.get("version") or 0) < 2:
        errors.append("seed_facets.version must be at least 2")
    elements = facets.get("elements") if isinstance(facets, dict) else None
    if not isinstance(elements, dict) or not REQUIRED_SEED_ASSETS.issubset(elements):
        errors.append("seed_facets.elements must cover all six assets")
    vibe = proposal.get("vibe")
    if not isinstance(vibe, dict) or not vibe.get("title") or not vibe.get("line"):
        errors.append("one complete vibe is required")
    for field, expected in (("locations", 1), ("characters", 1), ("rewards", 2), ("scenarios", 1)):
        value = proposal.get(field)
        actual = len(value) if isinstance(value, list) else 0
        if actual != expected:
            errors.append(f"{field} has {actual}; expected exactly {expected}")
    rewards = proposal.get("rewards") if isinstance(proposal.get("rewards"), list) else []
    reward_types = {
        str(row.get("reward_type", "")).upper()
        for row in rewards if isinstance(row, dict)
    }
    if reward_types != {"ITEM", "SKILL"}:
        errors.append("rewards must contain exactly one ITEM and one SKILL")
    if proposal.get("narrator"):
        errors.append("Daily Dream proposals must not contain a narrator")
    return errors


def _outcome(status: str, message: str, **details: Any) -> dict[str, Any]:
    """Return the small, serializable contract consumed by the hourly report.

    ``failed`` is deliberately distinct from ``idle``.  Before this contract the
    scheduler could roll back a broken build, print an error, and still finish green;
    neither GitHub nor the next digest retained evidence that creation had failed.
    """
    return {"status": status, "message": message, **details}


def has_silas_notes(text: str) -> bool:
    """True if the Notes from Silas section holds anything beyond the placeholder."""
    m = re.search(r"^##\s+Notes from Silas\s*\n(.*?)(?=^##\s|\Z)", text, re.DOTALL | re.MULTILINE)
    if not m:
        return False
    for line in m.group(1).splitlines():
        stripped = line.strip().lstrip("-").strip()
        if stripped and NOTES_PLACEHOLDER not in stripped:
            return True
    return False


def find_proposals() -> list[tuple[Path, dict, str]]:
    out = []
    for path in sorted(glob.glob(str(BACKLOG / "*.md"))):
        p = Path(path)
        if p.name.startswith("_") or p.name == "README.md":
            continue
        text = p.read_text(encoding="utf-8")
        fm = _frontmatter(text)
        if fm.get("proposal"):
            out.append((p, fm, text))
    return out


def eligible_proposal(date_override: Optional[str]) -> tuple[Optional[Path], str]:
    """Choose the proposal to build: the oldest one past its steering day.

    A proposal whose previous attempt failed stays at the head of the line until it
    succeeds.  Otherwise a new calendar day could strand yesterday's creation simply
    because a newer proposal now exists — which is exactly what newest-first
    selection did here until 2026-08-31 (see run_daily_dream_build's module
    docstring for the five proposals it orphaned).
    """
    today = datetime.datetime.now(_TZ).date().isoformat()
    best: Optional[tuple[str, Path]] = None
    retry: Optional[tuple[str, Path]] = None
    reason = "no unbuilt proposal ready (none past its steering day)"
    for p, fm, text in find_proposals():
        pdate = str(fm.get("proposal_date") or fm.get("created") or "")
        status = str(fm.get("status") or "outline")
        if date_override:
            if pdate != date_override:
                continue
        elif not (pdate and pdate < today):
            continue  # still in its steering day
        if status in ("parked", "vetoed", "built", "building"):
            continue
        proposal = _data_block(text, "proposal-data")
        if (is_v4_day(pdate) and isinstance(proposal, dict)
                and proposal.get("bundle_version") != 4):
            reason = f"{p.name}: a v4 ten-object catalog proposal is required"
            continue
        if (is_v3_day(pdate) and not is_v4_day(pdate)
                and isinstance(proposal, dict) and proposal.get("bundle_version") != 3):
            reason = (f"{p.name}: old buffered six-asset draft retained as idea inventory; "
                      "a new independent 14-asset proposal is required after cutover")
            continue
        contract_errors = _canonical_proposal_errors(proposal)
        if contract_errors:
            reason = f"{p.name}: invalid canonical proposal — " + "; ".join(contract_errors)
            continue
        if _data_block(text, "built-data"):
            continue  # already built
        if has_silas_notes(text):
            reason = f"{p.name}: has Notes from Silas — agent must fold them in before building"
            continue
        attempt = _data_block(text, "build-attempt-data")
        if isinstance(attempt, dict) and attempt.get("status") == "retry":
            if retry is None or pdate < retry[0]:
                retry = (pdate, p)
            continue
        if best is None or pdate < best[0]:
            best = (pdate, p)
    if retry:
        return retry[1], ""
    if best:
        return best[1], ""
    return None, reason


_LEADING_ARTICLES = ("the-", "a-", "an-")


def slugify(text: str) -> str:
    """kebab-case a title per specs/SLUG-POLICY.md. Drops a leading article
    (the-/a-/an-) unless doing so would leave a single bare word (so genuine
    two-word proper names like `the-marrow` / `the-tangle` survive; multi-word
    `the-comet-market` becomes `comet-market`)."""
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    for art in _LEADING_ARTICLES:
        if s.startswith(art):
            rest = s[len(art):]
            if rest and "-" in rest:  # still ≥2 words after strip → drop article
                s = rest
            break
    return s or "element"


# ── Art queueing (append to art-prompts.yaml requests:, comment-preserving) ──

def _yq(value: str) -> str:
    """Single-quote a YAML scalar."""
    return "'" + str(value).replace("'", "''") + "'"


def art_request_entry(slug: str, element_slug: str, label: str, prompt: str) -> tuple[str, str, str]:
    """Return (request_id, image_path, yaml_text) for one element's card art."""
    req_id = f"dream-cycle-{slug}-{element_slug}"
    image_path = f"public/images/dreams/{slug}/{element_slug}-card.webp"
    yaml_text = (
        f"- id: {req_id}\n"
        f"  source: dream-cycle\n"
        f"  status: pending\n"
        f"  target_repo: silasfelinus/kind_robots\n"
        f"  image_path: {image_path}\n"
        f"  source_url: /images/dreams/{slug}/{element_slug}-card.webp\n"
        f"  page_url: {PAGE_URL}\n"
        f"  variant: card\n"
        f"  size: {CARD_SIZE}\n"
        f"  label: {_yq(label)}\n"
        f"  prompt: {_yq(' '.join(prompt.split()))}\n"
    )
    return req_id, image_path, yaml_text


def _art_request_id(entry: str) -> Optional[str]:
    """Extract one request ID from a comment-preserving YAML fragment."""
    match = re.search(r"(?m)^-\s+id:\s*(['\"]?)([^'\"\n]+)\1\s*$", entry)
    return match.group(2).strip() if match else None


def append_art_requests(entries: list[str], dry_run: bool) -> None:
    if not entries:
        return
    text = ART_PROMPTS.read_text(encoding="utf-8")
    if "\nrequests:" not in text and not text.startswith("requests:"):
        text += "\nrequests:\n"

    # Only inspect the requests collection. Other top-level collections can
    # legitimately contain unrelated id fields.
    request_header = re.search(r"(?m)^requests:\s*$", text)
    if request_header is None:
        raise ValueError("art prompt queue has no requests section")
    request_start = request_header.end()
    next_section = re.search(
        r"(?m)^[A-Za-z][A-Za-z0-9_-]*:\s*$",
        text[request_start:],
    )
    insertion = request_start + next_section.start() if next_section else len(text)
    request_id_pattern = re.compile(
        r"(?m)^-\s+id:\s*(['\"]?)([^'\"\n]+)\1\s*$"
    )
    existing_ids = {
        match.group(2).strip()
        for match in request_id_pattern.finditer(text[request_start:insertion])
    }

    unique_entries: list[str] = []
    seen_ids = set(existing_ids)
    skipped = 0
    for entry in entries:
        request_id = _art_request_id(entry)
        if request_id and request_id in seen_ids:
            skipped += 1
            continue
        if request_id:
            seen_ids.add(request_id)
        unique_entries.append(entry)

    if not unique_entries:
        print(f"  skipped {skipped} already-queued art request(s)")
        return

    request_yaml = "".join(unique_entries)
    if next_section:
        before = text[:insertion].rstrip() + "\n"
        after = text[insertion:].lstrip("\n")
        text = before + request_yaml + "\n" + after
    else:
        if not text.endswith("\n"):
            text += "\n"
        text += request_yaml
    if dry_run:
        print(
            f"  [dry-run] would append {len(unique_entries)} art request(s) "
            f"and skip {skipped} duplicate(s)"
        )
        return
    ART_PROMPTS.write_text(text, encoding="utf-8")
    print(
        f"  appended {len(unique_entries)} art request(s) "
        f"and skipped {skipped} duplicate(s)"
    )

# ── Backlog file bookkeeping ───────────────────────────────────────────

def record_built(path: Path, built: dict, dry_run: bool) -> None:
    """Flip status→built, append Build log line, embed built-data JSON."""
    text = path.read_text(encoding="utf-8")
    today = datetime.datetime.now(_TZ).date().isoformat()
    text = re.sub(r"^status:\s*.+$", "status: built", text, count=1, flags=re.MULTILINE)
    text = re.sub(
        r"\n?<!--\s*build-attempt-data\s*\n.*?\n-->\n?",
        "\n",
        text,
        count=1,
        flags=re.DOTALL,
    )
    n_records = sum(len(v) if isinstance(v, list) else 1
                    for v in built.get("records", {}).values())
    log_line = (f"- {today} | records | created {n_records} kind_robots rows + "
                f"{len(built.get('art', []))} art requests | auto (build_dream_records.py)")
    text = re.sub(r"(^## Build log\s*\n)", rf"\1{log_line}\n", text, count=1, flags=re.MULTILINE)
    block = f"\n<!-- built-data\n{json.dumps(built, ensure_ascii=False)}\n-->\n"
    text = text.rstrip() + "\n" + block
    if dry_run:
        print(f"  [dry-run] would mark {path.name} built with built-data "
              f"({n_records} records, {len(built.get('art', []))} art)")
        return
    path.write_text(text, encoding="utf-8")
    print(f"  marked {path.name} built (+built-data)")


def _existing_attempt(path: Path) -> dict[str, Any] | None:
    """Read this proposal's current build-attempt-data block, if any."""
    if not path.exists():
        return None
    return _data_block(path.read_text(encoding="utf-8"), "build-attempt-data")


def record_build_failure(path: Path, failure: dict[str, Any], dry_run: bool) -> None:
    """Persist a retry marker without pretending that any object was created.

    Carries an `attempt_count` forward across consecutive retries of the same
    pinned proposal so a later reader (human or agent) can see how long it has
    been stuck, distinct from a first-time failure. Resets to 1 whenever the
    proposal wasn't already pinned at `status: retry` going into this attempt.
    """
    if dry_run:
        return
    existing = _existing_attempt(path)
    prior_count = existing.get("attempt_count") if isinstance(existing, dict) else None
    failure = {**failure, "attempt_count": int(prior_count) + 1 if isinstance(prior_count, int) else 1}
    text = path.read_text(encoding="utf-8")
    block = f"<!-- build-attempt-data\n{json.dumps(failure, ensure_ascii=False)}\n-->"
    text, count = re.subn(
        r"<!--\s*build-attempt-data\s*\n.*?\n-->",
        block,
        text,
        count=1,
        flags=re.DOTALL,
    )
    if not count:
        text = text.rstrip() + "\n\n" + block + "\n"
    path.write_text(text, encoding="utf-8")


def _fail_and_pin(path: Path, message: str, dry_run: bool, *, already_pinned: bool,
                   failure_extra: dict[str, Any] | None = None,
                   outcome_extra: dict[str, Any] | None = None) -> dict[str, Any]:
    """Persist a retry marker and report the outcome the hourly sweep consumes.

    Kaizen from conductor/t-102/t-104 (2026-08-08): a scheduled sidecar that
    re-derives pass/fail from a persisted item's status, with no distinction
    between a freshly-broken item and one that was already known-broken in a
    prior run, silently poisons every future run's exit code forever. This
    repo's build_dream_records.eligible_proposal() intentionally keeps a
    failed proposal "at the head of the line" until it succeeds -- exactly the
    already-failed-forever shape, since every consecutive hourly sweep would
    otherwise re-report `status: failed` for the identical, already-alerted
    problem. Report `status: failed` only the first time this proposal fails
    (fresh signal, worth an hourly-conductor.yml failure); once it's already
    pinned at `status: retry` entering this attempt, report `retry-persisting`
    instead so the exit code and the conductor summary stop re-alerting on a
    known, unresolved issue every single hour -- the ledger's `attempt_count`
    still tracks how long it has been stuck for whoever eventually looks.
    """
    failure = {
        "status": "retry",
        "attempted_at": datetime.datetime.now(_TZ).isoformat(),
        "message": message,
        **(failure_extra or {}),
    }
    record_build_failure(path, failure, dry_run)
    print(message, file=sys.stderr)
    status = "retry-persisting" if already_pinned else "failed"
    if already_pinned:
        print(f"{path.name}: still unresolved from a prior run -- not re-failing "
              "this run's exit code", file=sys.stderr)
    return _outcome(status, message, proposal=path.name, retry=True, **(outcome_extra or {}))


def update_built_data(path: Path, built: dict) -> None:
    text = path.read_text(encoding="utf-8")
    new_block = f"<!-- built-data\n{json.dumps(built, ensure_ascii=False)}\n-->"
    text, n = re.subn(r"<!--\s*built-data\s*\n.*?\n-->", new_block, text, count=1, flags=re.DOTALL)
    if n:
        path.write_text(text, encoding="utf-8")


# ── Record creation (kind_robots REST) ─────────────────────────────────────
# Contracts verified against kind_robots server/api/* (2026-08-02):
#   * response envelope {success, message, data, statusCode}; new id at data.id
#   * POST /api/dreams, /api/characters: requireApiUser (Bearer beta-admin ok)
#   * POST /api/rewards, /api/scenarios: validateApiKey (Bearer beta-admin ok)
#   * POST /api/sheets is BROKEN — use POST /api/sheets/by-dream/{dreamId}
#     (idempotent: returns the existing sheet with 200 if one exists)
#   * PATCH /api/sheets/{id} accepts imagePath (whitelist: sanitizePitchSheetPayload)

def _delete_base(endpoint: str) -> str:
    """The DELETE collection path for a row created via `endpoint`. Every POST
    endpoint is its own collection base except sheets, whose create is
    POST /api/sheets/by-dream/{dreamId} but whose delete is DELETE /api/sheets/{id}."""
    if endpoint.startswith("/api/sheets"):
        return "/api/sheets"
    return endpoint


def rollback_created(results: list, dry_run: bool = False) -> int:
    """DELETE every row created this run (newest first), best-effort. Used to keep a
    build ATOMIC: if any call fails (e.g. an intermittent DB 503 mid-sequence) we undo
    the rows that did land so the proposal can be retried clean — no orphans, no
    duplicates on the next sweep. Returns the number of rows deleted."""
    created = [(r["delete_base"], r["id"]) for r in results
               if r.get("ok") and r.get("created") and r.get("id")]
    if dry_run or not created:
        return 0
    deleted = 0
    for base, rid in reversed(created):
        status, _ = http_json("DELETE", f"{KR_BASE_URL}{base}/{rid}")
        if status in (200, 204):
            deleted += 1
            print(f"  rolled back: DELETE {base}/{rid}")
        else:
            print(f"  WARN rollback failed: DELETE {base}/{rid} -> {status}",
                  file=sys.stderr)
    return deleted


def _matching_existing(endpoint: str, identity: dict[str, Any]) -> Optional[dict]:
    """Return one exact live row after a create conflict, or None.

    A retry may encounter rows created by an earlier attempt whose ledger commit
    was lost.  Adoption is intentionally stricter than the API's uniqueness rule:
    every supplied identity field must equal the live value.  A same-name row with
    different content remains a failure and is never silently claimed.
    """
    params: dict[str, str] = {}
    if endpoint == "/api/dreams":
        params = {
            "search": str(identity.get("title") or ""),
            "mine": "true",
            "includeInactive": "true",
            "includeMature": "true",
            "take": "200",
        }
    elif endpoint == "/api/bots":
        params = {"pageSize": "1000"}
    query = f"?{urllib.parse.urlencode(params)}" if params else ""
    status, resp = http_json("GET", f"{KR_BASE_URL}{endpoint}{query}")
    if status != 200 or not isinstance(resp, dict):
        return None
    rows = resp.get("data")
    if isinstance(rows, dict):
        rows = rows.get("rows") or rows.get("items") or rows.get("bot")
    if isinstance(rows, dict):
        rows = [rows]
    if not isinstance(rows, list):
        return None
    matches = [
        row for row in rows
        if isinstance(row, dict)
        and all(row.get(key) == value for key, value in identity.items())
    ]
    return matches[0] if len(matches) == 1 else None


def kr_call(method: str, endpoint: str, body: dict, dry_run: bool,
            results: list, label: str = "",
            conflict_identity: Optional[dict[str, Any]] = None) -> Optional[dict]:
    """One API call; returns the record dict from data (with id) or None.

    Each result carries `id` + `delete_base` so a failed build can roll back the rows
    it already created (see rollback_created)."""
    if dry_run:
        print(f"  [dry-run] {method} {endpoint}: {label}")
        results.append({"endpoint": endpoint, "status": 0, "ok": True, "label": label,
                        "id": None, "delete_base": _delete_base(endpoint),
                        "created": False})
        return {"id": 0}
    status, resp = http_json(method, f"{KR_BASE_URL}{endpoint}", body)
    record = None
    if isinstance(resp, dict):
        data = resp.get("data")
        if isinstance(data, dict) and "id" in data:
            record = data
        elif isinstance(data, dict) and isinstance(data.get("created"), list) \
                and data["created"] and isinstance(data["created"][0], dict):
            record = data["created"][0]  # scenarios array-mode envelope
        elif "id" in resp:
            record = resp
    adopted = False
    if status == 409 and conflict_identity:
        record = _matching_existing(endpoint, conflict_identity)
        adopted = record is not None
        if adopted:
            print(f"  adopted existing: {label} (ID {record.get('id')})")
    ok = (status in (200, 201, 207) and record is not None) or adopted
    # DreamRelation POST is an upsert but always returns 201, including when the
    # edge already existed. Treat it as non-owned: deleting a newly-created Dream
    # cascades its edge during rollback, while deleting an adopted edge would damage
    # the interrupted build we are recovering.
    created = (
        ok and not adopted and status in (201, 207)
        and endpoint != "/api/dream-relations"
    )
    failure_message = None
    if not ok:
        if isinstance(resp, dict):
            failure_message = str(resp.get("message") or resp.get("error") or resp)
        else:
            failure_message = str(resp)
    results.append({"endpoint": endpoint, "status": status, "ok": ok, "label": label,
                    "id": record.get("id") if (ok and isinstance(record, dict)) else None,
                    "delete_base": _delete_base(endpoint),
                    "created": created,
                    "adopted": adopted,
                    "message": failure_message})
    if not ok:
        print(f"  FAIL {status} {method} {endpoint} ({label}): {str(resp)[:200]}",
              file=sys.stderr)
        return None
    return record


def build_records(proposal: dict, slug: str, pdate: str, dry_run: bool) -> tuple[dict, list, list[str]]:
    """Create rows + sheets; original six plus optional versioned Zuzu extras."""
    if proposal.get("bundle_version") in (3, 4):
        version = proposal["bundle_version"]
        errors = validate_v4(proposal) if version == 4 else validate_v3(proposal)
        if errors:
            raise ValueError(f"invalid v{version} bundle before any writes: " + "; ".join(errors))
    results: list = []
    art_entries: list[str] = []
    built: dict[str, Any] = {
        "built_at": datetime.datetime.now(_TZ).isoformat(),
        "designer": DESIGNER,
        "page": PAGE_URL,
        "records": {},
        "sheets": {},
        "art": [],
    }
    if proposal.get("bundle_version") in (3, 4):
        built["bundle_version"] = proposal["bundle_version"]
    title = proposal.get("title", slug)
    vibe = proposal.get("vibe", {})
    vibe_line = vibe.get("line", "")
    extra_base = {"dreamCycle": slug, "proposalDate": pdate}

    # Dream slugs are globally unique in kind_robots; two same-titled elements
    # (e.g. a world and a location both named "The Comet Market") would collide
    # (409). Pass an explicit slug per dream, de-duplicated within this build.
    used_slugs: set[str] = set()
    # Art request IDs and paths have the same collision risk. Keep the world on
    # the canonical slug, then suffix a colliding child with its semantic kind
    # (Lantern Post world + LOCATION becomes lantern-post-location).
    used_art_slugs: set[str] = set()

    def uniq_slug(base: str) -> str:
        s = slugify(base) or "dream"
        out, n = s, 2
        while out in used_slugs:
            out, n = f"{s}-{n}", n + 1
        used_slugs.add(out)
        return out

    def uniq_art_slug(base: str, kind: str) -> str:
        s = slugify(base) or "element"
        out = s
        if out in used_art_slugs:
            suffix = slugify(kind) or "element"
            out = f"{s}-{suffix}"
            n = 2
            while out in used_art_slugs:
                out = f"{s}-{suffix}-{n}"
                n += 1
        used_art_slugs.add(out)
        return out

    def queue_art(element_slug: str, element_kind: str, label: str, art_prompt: str,
                  target_endpoint: str, target_id: Optional[int], *,
                  project_target: Optional[str] = None,
                  checkpoint_family: Optional[str] = None) -> None:
        # dream-cycle/t-028: catch a conditional-instruction prompt here, at
        # build time, instead of letting it reach kind_robots' own contract
        # (server/utils/artPromptContract.ts) and 422 at ArtJob submission —
        # by then it is stuck in art-prompts.yaml re-failing every scheduled
        # run until a human notices. Recorded as an ordinary failed API call
        # so it flows through the existing partial-failure rollback path
        # (never a half-built bundle, never a queued request that can't work).
        violations = conditional_instruction_violations(art_prompt)
        if violations:
            message = (
                f"art_prompt for {label!r} ({element_slug}) fails the "
                f"conditional-instruction contract: {'; '.join(violations)}"
            )
            print(f"  FAIL 0 QUEUE {target_endpoint} ({label}): {message}",
                  file=sys.stderr)
            results.append({"endpoint": target_endpoint, "status": 0, "ok": False,
                            "label": f"art_prompt contract: {label}", "id": None,
                            "delete_base": None, "created": False, "adopted": False,
                            "message": message})
            return

        # Art attaches to the created entity's own imagePath (a Dream for the
        # world/locations, or the real Character/Bot/Reward/Scenario row) — not
        # to a shadow dream's PitchSheet. The durable request carries the target
        # entity metadata so Kind Robots can attach the ArtImage atomically when
        # the ArtJob completes; attach_art remains a legacy/static-path fallback.
        resolved_art_slug = uniq_art_slug(element_slug, element_kind)
        req_id, image_path, yaml_text = art_request_entry(
            slug, resolved_art_slug, label, art_prompt
        )
        entity_type = {
            "/api/dreams": "dream",
            "/api/characters": "character",
            "/api/bots": "bot",
            "/api/rewards": "reward",
            "/api/scenarios": "scenario",
        }.get(target_endpoint)
        if entity_type and target_id is not None:
            yaml_text += (
                f"  entity_type: {entity_type}\n"
                f"  entity_id: {int(target_id)}\n"
                f"  entity_field: imagePath\n"
            )
        if project_target:
            if project_target not in ("zuzu-gamebook", "emperor-of-dust") or checkpoint_family not in CHECKPOINT_LANES:
                raise ValueError("Zuzu art must name a valid project and checkpoint family")
            yaml_text += (
                "  engine: sdxl-checkpoint\n"
                f"  project_target: {project_target}\n"
                f"  checkpoint_family: {checkpoint_family}\n"
            )
        art_entries.append(yaml_text)
        built["art"].append({"request_id": req_id, "image_path": image_path,
                             "public_path": "/" + image_path.removeprefix("public/"),
                             "attached": False, "element": resolved_art_slug,
                             "entity_type": entity_type, "entity_id": target_id,
                             "entity_field": "imagePath",
                             "target_endpoint": target_endpoint, "target_id": target_id,
                             **({"project_target": project_target, "checkpoint_family": checkpoint_family}
                                if project_target else {})})

    def card_dream(dream_type: str, dtitle: str, description: str, flavor: str,
                   art_prompt: str, icon: str, element_slug: str,
                   sheet_overrides: dict, dream_slug: Optional[str] = None,
                   project_target: Optional[str] = None) -> Optional[dict]:
        """Create a card Dream + its PitchSheet (via by-dream). Returns the dream.

        `dream_slug` pins an explicit, policy-clean slug (used for the world card,
        which must own the proposal's canonical slug so it never collides with a
        same-titled LOCATION — the old bug behind `comet-market` + `the-comet-market-2`).
        Callers that omit it get a de-duplicated slugify of the title. See
        specs/SLUG-POLICY.md."""
        resolved_slug = dream_slug or uniq_slug(dtitle)
        private_candidate = bool(project_target and proposal.get("bundle_version") == 4)
        designer = f"{DESIGNER}:{project_target}" if private_candidate else DESIGNER
        dream_body = {
            "title": dtitle, "slug": resolved_slug,
            "dreamType": dream_type, "designer": designer, "creationSource": CREATION_SOURCE,
            "isPublic": not private_candidate, "allowReviews": not private_candidate,
            "description": description,
            "flavorText": flavor[:500] if flavor else None,
            "artPrompt": art_prompt or None, "icon": icon,
        }
        dream = kr_call(
            "POST", "/api/dreams", dream_body, dry_run, results,
            f"{dream_type} dream: {dtitle}",
            conflict_identity={
                "title": dtitle,
                "slug": resolved_slug,
                "dreamType": dream_type,
                "designer": designer,
                "description": description,
            },
        )
        if not dream:
            return None
        sheet_body = {
            "designer": designer, "isPublic": not private_candidate,
            # extraData is a String @db.LongText column — send JSON as a string,
            # not a raw object (an object 400s with a Prisma-invalid error).
            "extraData": json.dumps({**extra_base, "elementType": dream_type,
                                     "element": element_slug,
                                     **({"projectTarget": project_target} if project_target else {})}),
            **sheet_overrides,
        }
        if sheet_body.get("hook"):
            sheet_body["hook"] = clip_to_column(sheet_body["hook"])
        sheet = kr_call("POST", f"/api/sheets/by-dream/{dream['id']}", sheet_body,
                        dry_run, results, f"sheet: {dtitle}")
        if sheet:
            built["sheets"][element_slug] = sheet.get("id")
        return dream

    def trio(labels_values: list[tuple[str, str]]) -> dict:
        body: dict[str, Any] = {}
        for i, (lab, val) in enumerate(labels_values[:3], start=1):
            body[f"highlight{i}Label"] = lab
            body[f"highlight{i}Value"] = (val or "")[:500]
        return body

    # 1. The world card (PITCH Dream) — the header card for the page + digest.
    #    It OWNS the proposal's canonical slug (registered first) so a same-titled
    #    LOCATION can never steal it and get a `-2`/`the-` collision slug instead
    #    (specs/SLUG-POLICY.md rule 4).
    world_slug = slugify(slug)
    used_slugs.add(world_slug)
    world_art = world_prompt(title, proposal.get("idea", ""), vibe_line,
                             vibe.get("art_direction", ""))
    world = card_dream(
        "PITCH", title, proposal.get("idea", ""), vibe_line,
        world_art,
        "kind-icon:moon", slug,
        {"title": title, "hook": vibe.get("title", ""), "pitch": proposal.get("idea", ""),
         **trio([("Promise", vibe_line),
                 ("Builds Into", "one location, one character, two rewards, one scenario"),
                 ("Status", f"proposed {pdate}, built by dream-cycle")])},
        dream_slug=world_slug,
    )
    if world:
        built["records"]["world"] = {"model": "Dream", "id": world.get("id"), "title": title}
        queue_art(slug, "world", title, world_art, "/api/dreams", world.get("id"))
    world_id = world.get("id") if world else None

    # 2. The authored vibe describes the world. Reusable genre/style/theme data
    #    lives in Facets now; apply_daily_dream_facets.py attaches the proposal's
    #    persisted seed Facets after these records are created. Do not recreate the
    #    retired GENRE Dream type as a shadow row.

    # 3. Locations (LOCATION Dreams + cards)
    built["records"]["locations"] = []
    location_ids: list[int] = []
    for loc in proposal.get("locations", []):
        el = slugify(loc.get("title", "location"))
        # These three fields are complete sentences under the card-copy contract
        # (dream_prose_quality), so they are joined as prose. Prepending "Known
        # for "/"Local rule: " stems here produced the capital-mid-sentence and
        # unpunctuated run-on copy that had to be hand-repaired on 2026-08-30.
        desc = " ".join(
            str(part).strip()
            for part in (loc.get("known_for", ""), loc.get("local_rule", ""),
                         loc.get("best_scene", ""))
            if str(part).strip()
        )
        loc_art = location_prompt(
            loc.get("title", "Location"), loc.get("art_direction", ""),
            loc.get("known_for", ""), loc.get("best_scene", ""), title, vibe_line)
        dream = card_dream(
            "LOCATION", loc.get("title", "Location"), desc, loc.get("local_rule", ""),
            loc_art, "kind-icon:map-pin", el,
            {"title": loc.get("title", ""), "subtitle": "Location",
             "hook": loc.get("art_direction", ""),
             **trio([("Known For", loc.get("known_for", "")),
                     ("Local Rule", loc.get("local_rule", "")),
                     ("Best Scene", loc.get("best_scene", ""))])},
        )
        if dream:
            built["records"]["locations"].append(
                {"model": "Dream", "id": dream.get("id"), "title": loc.get("title")})
            location_ids.append(dream.get("id"))
            loc_id = dream.get("id")
            if world_id and loc_id:
                kr_call("POST", "/api/dream-relations",
                        {"fromDreamId": world_id, "toDreamId": loc_id, "relationType": "CONTAINS"},
                        dry_run, results, f"relation: {title} -> {loc.get('title')} (CONTAINS)")
        queue_art(el, "location", loc.get("title", "Location"), loc_art,
                  "/api/dreams", dream.get("id") if dream else None)

    # 4. Characters (real Character rows linked to the world Dream — no
    #    shadow CHARACTER dream; art attaches to the Character's own imagePath).
    built["records"]["characters"] = []
    link_ids = [world_id] if world_id else []
    for ch in proposal.get("characters", []):
        el = slugify(ch.get("name", "character"))
        ch_art = character_prompt(
            ch.get("name", "Character"), ch.get("look", ""), ch.get("role_drive", ""),
            ch.get("carries", ""), title, vibe_line)
        character_body = {
            "name": ch.get("name", "Character"), "designer": DESIGNER, "isPublic": True,
            "drive": ch.get("role_drive", ""),
            "quirks": ch.get("complication", ""),
            "backstory": " ".join(
                str(part).strip()
                for part in (ch.get("carries", ""), ch.get("complication", ""))
                if str(part).strip()
            ),
            "artPrompt": ch_art,
            "genre": vibe.get("title", ""),
            "dreamIds": link_ids,
        }
        rec = kr_call(
            "POST", "/api/characters", character_body, dry_run, results,
            f"Character: {ch.get('name')}",
            conflict_identity={key: character_body[key] for key in
                               ("name", "designer", "drive", "artPrompt")},
        )
        if rec:
            built["records"]["characters"].append(
                {"model": "Character", "id": rec.get("id"), "name": ch.get("name")})
        queue_art(el, "character", ch.get("name", "Character"), ch_art,
                  "/api/characters", rec.get("id") if rec else None)

    # 5. Rewards (one SKILL and one ITEM; art attaches to each real Reward)
    built["records"]["rewards"] = []
    for rw in proposal.get("rewards", []):
        el = slugify(rw.get("name", "reward"))
        rtype = str(rw.get("reward_type", "ITEM")).upper()
        rarity = str(rw.get("rarity", "COMMON")).upper()
        if rarity not in VALID_RARITIES:
            rarity = "COMMON"
        link_ids = [world_id] if world_id else []
        rw_art = reward_prompt(
            rw.get("name", "Reward"), rtype, rw.get("look", ""), rw.get("grants", ""),
            rarity, title, vibe_line)
        reward_body = {
            "name": rw.get("name", "Reward"), "isPublic": True,
            "description": rw.get("grants", ""),
            "flavorText": (rw.get("catch", "") or "")[:500],
            "effect": rw.get("grants", ""),
            "icon": "kind-icon:gift",
            "rarity": rarity,
            "rewardType": rtype if rtype in ("SKILL", "ITEM") else "ITEM",
            "artPrompt": rw_art,
            "dreamIds": link_ids,
        }
        rec = kr_call(
            "POST", "/api/rewards", reward_body, dry_run, results,
            f"Reward: {rw.get('name')}",
            conflict_identity={key: reward_body[key] for key in
                               ("name", "description", "rewardType", "artPrompt")},
        )
        if rec:
            built["records"]["rewards"].append(
                {"model": "Reward", "id": rec.get("id"), "name": rw.get("name"),
                 "reward_type": rtype})
        queue_art(el, "reward", rw.get("name", "Reward"), rw_art,
                  "/api/rewards", rec.get("id") if rec else None)

    # 6. Scenario (one real Scenario linked to the world and location)
    built["records"]["scenarios"] = []
    loc_titles = ", ".join(l.get("title", "") for l in proposal.get("locations", []))
    scenario_links = [i for i in [world_id, *location_ids] if i]
    for sc in proposal.get("scenarios", []):
        el = slugify(sc.get("title", "scenario")) + "-scenario"
        setup = sc.get("setup", "")
        scenario_body = {
            "title": (sc.get("title", "Scenario"))[:190], "isPublic": True,
            "description": setup,
            "intros": setup,
            "locations": loc_titles,
            "genres": vibe.get("title", ""),
            "dreamIds": scenario_links,
        }
        rec = kr_call(
            "POST", "/api/scenarios", scenario_body, dry_run, results,
            f"Scenario: {sc.get('title')}",
            conflict_identity={
                "title": scenario_body["title"],
                "description": scenario_body["description"],
                # The API normalizes a plain intro string to a JSON-array string.
                "intros": json.dumps([setup], ensure_ascii=False),
                "locations": scenario_body["locations"],
            },
        )
        if rec:
            built["records"]["scenarios"].append(
                {"model": "Scenario", "id": rec.get("id"), "title": sc.get("title")})
        queue_art(el, "scenario", sc.get("title", "Scenario"),
                  scenario_prompt(sc.get("title", "Scenario"), setup, loc_titles,
                                  title, vibe_line),
                  "/api/scenarios", rec.get("id") if rec else None)

    # v3: eight historical extras. v4: only FOUR PRIVATE setting and character
    # models. Both use the same transaction, rollback and durable ArtJob ledger.
    if proposal.get("bundle_version") in (3, 4):
        extras = proposal["zuzu_assets"]
        created = {"locations": [], "characters": []}
        if proposal.get("bundle_version") == 3:
            created.update({"rewards": [], "scenarios": []})
        zuzu_location_ids: dict[str, int] = {}
        zuzu_location_titles: dict[str, str] = {}
        built["records"]["zuzu"] = created

        def zuzu_art_direction(text: str) -> str:
            """Drop a leading medium/palette label ("Edo woodblock line work
            with Weird West ink wash: ..."). The checkpoint lane owns the
            medium, and the label otherwise leads the prompt and fights it."""
            head, sep, rest = str(text).partition(": ")
            return rest if sep and len(head) <= 80 and rest.strip() else str(text)

        def zuzu_style(row: dict[str, Any]) -> tuple[str, str, str, str]:
            project = row["project_target"]
            family = str(row["checkpoint_family"]).lower()
            lane = CHECKPOINT_LANES[family]
            scene_world = (
                "Zuzu Koala Assassin, a samurai wanderer in the Weird West"
                if project == "zuzu-gamebook"
                else "Emperor of Dust, pre-Zuzu kingdom of ash and brass"
            )
            tone = (
                "anthropomorphic animal folk, Edo samurai and Weird West, strange landscapes"
                if project == "zuzu-gamebook"
                else "ragged banners, salvage, patched leather, ash-gray skies, brass lanterns"
            )
            return project, family, scene_world, tone

        for loc in extras["locations"]:
            project, family, scene_world, tone = zuzu_style(loc)
            el = "zuzu-" + project + "-" + slugify(loc["title"])
            description = " ".join(str(loc[k]).strip() for k in (
                "known_for", "local_rule", "best_scene"
            ))
            art_prompt = location_prompt(
                loc["title"], zuzu_art_direction(loc["art_direction"]),
                loc["known_for"], loc["best_scene"],
                scene_world, tone, style=CHECKPOINT_LANES[family]["style"],
            )
            rec = card_dream(
                "LOCATION", loc["title"], description, loc["local_rule"],
                art_prompt, "kind-icon:map-pin", el,
                {"title": loc["title"],
                 "subtitle": ("Private proposed setting for " + project
                              if proposal.get("bundle_version") == 4 else "Zuzu location"),
                 "hook": loc["art_direction"],
                 **trio([("Known For", loc["known_for"]),
                         ("Local Rule", loc["local_rule"]),
                         ("Best Scene", loc["best_scene"])])},
                project_target=project,
            )
            if rec:
                created["locations"].append({
                    "model": "Dream", "id": rec.get("id"),
                    "title": loc["title"], "project_target": project,
                })
                zuzu_location_ids[project] = rec.get("id")
                zuzu_location_titles[project] = loc["title"]
            # Intentionally NO Dream relation from the random daily world.
            queue_art(el, "zuzu-location", loc["title"], art_prompt,
                      "/api/dreams", rec.get("id") if rec else None,
                      project_target=project, checkpoint_family=family)

        for ch in extras["characters"]:
            project, family, scene_world, tone = zuzu_style(ch)
            el = "zuzu-" + project + "-" + slugify(ch["name"])
            art_prompt = character_prompt(
                ch["name"], ch["look"], ch["role_drive"], ch["carries"],
                scene_world, tone, style=CHECKPOINT_LANES[family]["style"],
            )
            candidate = proposal.get("bundle_version") == 4
            body = {
                "name": ch["name"],
                "designer": f"{DESIGNER}:{project}" if candidate else DESIGNER,
                "isPublic": not candidate, "allowReviews": not candidate,
                **({"role": "Proposed character model"} if candidate else {}),
                "drive": ch["role_drive"], "quirks": ch["complication"],
                "backstory": " ".join((ch["carries"], ch["complication"])),
                "artPrompt": art_prompt,
                "genre": scene_world,
                "dreamIds": [],  # No accidental connection to today's unrelated vibe.
            }
            rec = kr_call(
                "POST", "/api/characters", body, dry_run, results,
                f"Zuzu character: {ch['name']}",
                conflict_identity={key: body[key] for key in
                                   ("name", "designer", "drive", "artPrompt")},
            )
            if rec:
                created["characters"].append({
                    "model": "Character", "id": rec.get("id"),
                    "name": ch["name"], "project_target": project,
                })
            queue_art(el, "zuzu-character", ch["name"], art_prompt,
                      "/api/characters", rec.get("id") if rec else None,
                      project_target=project, checkpoint_family=family)

        for rw in extras.get("rewards", []):
            project, family, scene_world, tone = zuzu_style(rw)
            el = "zuzu-" + project + "-" + slugify(rw["name"])
            kind = str(rw["reward_type"]).upper()
            rarity = str(rw["rarity"]).upper()
            art_prompt = reward_prompt(
                rw["name"], kind, rw["look"], rw["grants"],
                rarity, scene_world, tone, style=CHECKPOINT_LANES[family]["style"],
                crop_skill=False,
            )
            body = {
                "name": rw["name"], "isPublic": True,
                "description": rw["grants"], "flavorText": rw["catch"][:500],
                "effect": rw["grants"], "icon": "kind-icon:gift",
                "rarity": rarity, "rewardType": kind,
                "artPrompt": art_prompt, "dreamIds": [],
            }
            rec = kr_call(
                "POST", "/api/rewards", body, dry_run, results,
                f"Zuzu reward: {rw['name']}",
                conflict_identity={key: body[key] for key in
                                   ("name", "description", "rewardType", "artPrompt")},
            )
            if rec:
                created["rewards"].append({
                    "model": "Reward", "id": rec.get("id"),
                    "name": rw["name"], "reward_type": kind, "project_target": project,
                })
            queue_art(el, "zuzu-reward", rw["name"], art_prompt,
                      "/api/rewards", rec.get("id") if rec else None,
                      project_target=project, checkpoint_family=family)

        for sc in extras.get("scenarios", []):
            project, family, scene_world, tone = zuzu_style(sc)
            el = "zuzu-" + project + "-" + slugify(sc["title"]) + "-scenario"
            location_title = zuzu_location_titles.get(project, "")
            # Consequential choices are kept in the prose without inventing
            # unsupported Kind Robots Scenario columns. Durable metadata below
            # retains the structured choices for downstream gamebook/dispatch use.
            choice_text = " ".join(
                f"{choice['label']}: {choice['tradeoff']} "
                f"{choice['immediate_consequence']} {choice['later_consequence']}"
                for choice in sc["choices"]
            )
            setup = sc["setup"]
            body = {
                "title": sc["title"][:190], "isPublic": True,
                "description": setup + "\n\nChoices: " + choice_text,
                "intros": setup,
                "locations": location_title,
                "genres": scene_world,
                "dreamIds": [
                    zuzu_location_ids[project]
                ] if zuzu_location_ids.get(project) else [],
            }
            rec = kr_call(
                "POST", "/api/scenarios", body, dry_run, results,
                f"Zuzu scenario: {sc['title']}",
                conflict_identity={
                    "title": body["title"], "description": body["description"],
                    "intros": json.dumps([setup], ensure_ascii=False),
                    "locations": location_title,
                },
            )
            if rec:
                created["scenarios"].append({
                    "model": "Scenario", "id": rec.get("id"), "title": sc["title"],
                    "project_target": project, "choices": sc["choices"],
                })
            # Stage the art at the day's Zuzu location only when the setup is
            # actually set there. "The Clay Guest Will Not Leave" (a potter's
            # kiln) rendered "staged at Venomglass Orchard" on 2026-10-17.
            staged_at = (
                location_title
                if location_title and location_title.casefold() in setup.casefold()
                else ""
            )
            art_prompt = scenario_prompt(
                sc["title"], setup, staged_at, scene_world, tone,
                style=CHECKPOINT_LANES[family]["style"],
            )
            queue_art(el, "zuzu-scenario", sc["title"], art_prompt,
                      "/api/scenarios", rec.get("id") if rec else None,
                      project_target=project, checkpoint_family=family)

    return built, results, art_entries


# ── Attach pass: patch sheets once art is live ───────────────────────────────

def attach_art(dry_run: bool) -> int:
    """For built proposals, HEAD-check pending art; patch sheet imagePath when live."""
    attached = 0
    for p, fm, text in find_proposals():
        built = _data_block(text, "built-data")
        if not built:
            continue
        changed = False
        for art in built.get("art", []):
            if art.get("attached"):
                continue
            public_path = art.get("public_path", "")
            if not public_path or not head_ok(KR_MEDIA_ORIGIN + public_path):
                continue
            # Attach to the created entity's own imagePath (Dream / Character /
            # Bot / Reward / Scenario). Fall back to the legacy sheet target for
            # any art queued before this pipeline change.
            endpoint = art.get("target_endpoint")
            target_id = art.get("target_id")
            if not (endpoint and target_id):
                sheet_id = (built.get("sheets") or {}).get(art.get("element"))
                if sheet_id:
                    endpoint, target_id = "/api/sheets", sheet_id
            if not (endpoint and target_id):
                continue
            if not dry_run:
                status, resp = http_json("PATCH", f"{KR_BASE_URL}{endpoint}/{target_id}",
                                         {"imagePath": public_path})
                if status not in (200, 201):
                    print(f"  attach FAIL {status} {endpoint}/{target_id} ← {public_path}: "
                          f"{str(resp)[:120]}", file=sys.stderr)
                    continue
            art["attached"] = True
            attached += 1
            changed = True
            print(f"  attached {public_path} → {endpoint}/{target_id}")
        if changed and not dry_run:
            update_built_data(p, built)
    if attached == 0:
        print("  no new art to attach")
    return attached


# ── Entry point ──────────────────────────────────────────────────────────

def preflight_v3_scenario_art(proposal: dict[str, Any]) -> list[str]:
    """Validate constructed supplemental scenario prompts before any live writes.

    Previously the conditional-prompt guard lived inside queue_art(), after
    18+ successful REST creations. A single prose phrase could then force a
    full rollback and pin the oldest proposal indefinitely.
    """
    if proposal.get("bundle_version") != 3:
        return []
    extras = proposal["zuzu_assets"]
    locations = {
        row["project_target"]: row["title"]
        for row in extras["locations"]
    }
    errors: list[str] = []
    for scene in extras["scenarios"]:
        project = scene["project_target"]
        family = str(scene["checkpoint_family"]).lower()
        location = locations.get(project, "")
        setup = scene["setup"]
        staged_at = location if location and location.casefold() in setup.casefold() else ""
        world = (
            "Zuzu Koala Assassin, a samurai wanderer in the Weird West"
            if project == "zuzu-gamebook"
            else "Emperor of Dust, pre-Zuzu kingdom of ash and brass"
        )
        tone = (
            "anthropomorphic animal folk, Edo samurai and Weird West, strange landscapes"
            if project == "zuzu-gamebook"
            else "ragged banners, salvage, patched leather, ash-gray skies, brass lanterns"
        )
        prompt = scenario_prompt(
            scene["title"], setup, staged_at, world, tone,
            style=CHECKPOINT_LANES[family]["style"],
        )
        violations = conditional_instruction_violations(prompt)
        if violations:
            errors.append(f"{scene['title']}: {'; '.join(violations)}")
    return errors


def run_build(date_override: Optional[str], dry_run: bool) -> dict[str, Any]:
    path, reason = eligible_proposal(date_override)
    if path is None:
        print(f"Nothing to build: {reason}")
        return _outcome("idle", reason)
    # Captured once, before this attempt can mutate it: eligible_proposal() keeps a
    # failed proposal pinned at the head of the line until it succeeds, so on every
    # sweep after the first this is the SAME already-failing proposal coming back
    # around. Distinguishing that from a genuinely fresh failure is what keeps a
    # single stuck proposal from re-failing the hourly sweep's exit code forever
    # (see _fail_and_pin's docstring).
    existing_attempt = _existing_attempt(path)
    already_pinned = isinstance(existing_attempt, dict) and existing_attempt.get("status") == "retry"
    if not KR_API_TOKEN and not dry_run:
        message = "KR_API_TOKEN not set — daily objects cannot be created."
        return _fail_and_pin(path, message, dry_run, already_pinned=already_pinned)
    text = path.read_text(encoding="utf-8")
    fm = _frontmatter(text)
    proposal = _data_block(text, "proposal-data")
    pdate = str(fm.get("proposal_date") or fm.get("created") or "")
    if (is_v4_day(pdate) and isinstance(proposal, dict)
            and proposal.get("bundle_version") != 4):
        message = (f"{path.name}: a v4 ten-object private catalog proposal "
                   "is required instead of the older fourteen-object batch")
        return _fail_and_pin(path, message, dry_run, already_pinned=already_pinned)
    if (is_v3_day(pdate) and not is_v4_day(pdate)
            and isinstance(proposal, dict)
            and proposal.get("bundle_version") != 3):
        message = (f"{path.name}: six-asset legacy draft is preserved but requires "
                   "the historical v3 proposal")
        return _fail_and_pin(path, message, dry_run, already_pinned=already_pinned)
    contract_errors = _canonical_proposal_errors(proposal)
    if contract_errors:
        message = f"{path.name}: invalid canonical proposal — " + "; ".join(contract_errors)
        return _fail_and_pin(path, message, dry_run, already_pinned=already_pinned)
    art_errors = preflight_v3_scenario_art(proposal)
    if art_errors:
        message = (
            f"{path.name}: supplemental art prompt preflight failed BEFORE DB writes: "
            + "; ".join(art_errors)
        )
        return _fail_and_pin(path, message, dry_run, already_pinned=already_pinned)
    if proposal.get("bundle_version") in (3, 4) and not dry_run:
        # Resolve BOTH real checkpoint resources before creating any DB objects.
        # A missing resource cannot become a silently substituted Krea job;
        # failures pin the proposal for explicit correction/retry.
        try:
            from consume_art_queue_core import _load_resource_index
            from dream_sdxl_checkpoint_art import resolve_registered_checkpoint
            catalog = _load_resource_index()
            families = {
                str(row.get("checkpoint_family") or "").lower()
                for kind in (
                    ("locations", "characters")
                    if proposal.get("bundle_version") == 4
                    else ("locations", "characters", "rewards", "scenarios")
                )
                for row in proposal["zuzu_assets"][kind]
            }
            for family in families:
                resolve_registered_checkpoint(family, catalog)
        except Exception as error:  # noqa: BLE001 - preflight, zero mutations
            return _fail_and_pin(
                path, f"Zuzu checkpoint preflight failed BEFORE DB writes: {error}",
                dry_run, already_pinned=already_pinned,
            )
    slug = str(fm.get("slug") or slugify(proposal.get("title", "dream")))
    pdate = str(fm.get("proposal_date") or fm.get("created") or "")
    print(f"Building {path.name} (slug={slug}, proposal_date={pdate})"
          f"{' [dry-run]' if dry_run else ''}")

    try:
        built, results, art_entries = build_records(proposal, slug, pdate, dry_run)
    except Exception as error:  # noqa: BLE001 - persist the retry before surfacing it
        message = f"{slug}: object creation crashed before the bundle could be recorded: {error}"
        return _fail_and_pin(path, message, dry_run, already_pinned=already_pinned)
    expected_requests = {3: 14, 4: 10}.get(proposal.get("bundle_version"), 6)
    if len(art_entries) != expected_requests or len({
        _art_request_id(entry) for entry in art_entries
    }) != expected_requests or len(built.get("art") or []) != expected_requests:
        results.append({
            "endpoint": "art-ledger", "status": 0, "ok": False,
            "label": "complete Daily Dream art inventory",
            "message": f"expected {expected_requests} distinct art requests, got {len(art_entries)}",
            "created": False, "id": None, "delete_base": None,
        })
    failures = [r for r in results if not r["ok"]]
    if not dry_run and failures:
        # Atomic build: never mark a partially-built proposal `built`. Roll back any
        # rows that DID land (e.g. an intermittent DB 503 mid-sequence) so the next
        # sweep retries clean — no orphans, no duplicate dreams. Previously this only
        # bailed when EVERY call failed, so a partial failure shipped an incomplete
        # dream flagged built and never retried.
        n_deleted = rollback_created(results)
        print(f"Build failed: {len(failures)}/{len(results)} call(s) failed; "
              f"rolled back {n_deleted} created row(s); {slug} left UNBUILT for the "
              "next sweep.", file=sys.stderr)
        statuses = sorted({int(row.get("status") or 0) for row in failures})
        message = (
            f"{slug}: {len(failures)}/{len(results)} API calls failed "
            f"(HTTP {', '.join(map(str, statuses))}); rolled back {n_deleted} rows."
        )
        return _fail_and_pin(
            path, message, dry_run,
            already_pinned=already_pinned,
            failure_extra={
                "failed_calls": [
                    {
                        "endpoint": row.get("endpoint"),
                        "status": row.get("status"),
                        "label": row.get("label"),
                        "message": row.get("message"),
                    }
                    for row in failures
                ],
                "rolled_back": n_deleted,
            },
            outcome_extra={"failed_calls": len(failures), "rolled_back": n_deleted},
        )

    append_art_requests(art_entries, dry_run)
    record_built(path, built, dry_run)
    ok_n = sum(1 for r in results if r["ok"])
    print(f"Done: {ok_n}/{len(results)} API calls ok, {len(art_entries)} art requests queued.")
    return _outcome(
        "dry-run" if dry_run else "built",
        f"{slug}: created and recorded the bundle; queued {len(art_entries)} art requests.",
        proposal=path.name,
        built_at=built.get("built_at"),
        api_calls=ok_n,
        art_requests=len(art_entries),
    )


def ensure_records(dry_run: bool = False) -> dict[str, Any]:
    """Sweep entry point: build the eligible proposal (if any), then attach art.

    Guarded + soft-failing: safe to call every hourly sweep."""
    try:
        outcome = run_build(None, dry_run)
    except Exception as e:  # noqa: BLE001
        message = f"Daily-dream build crashed before it could record a bundle: {e}"
        print(message, file=sys.stderr)
        outcome = _outcome("failed", message, retry=True)
    try:
        outcome["art_attached"] = attach_art(dry_run)
    except Exception as e:  # noqa: BLE001
        print(f"art attach skipped: {e}", file=sys.stderr)
        outcome["art_attach_error"] = str(e)
    return outcome


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true", help="print actions, write nothing")
    ap.add_argument("--date", default=None, help="build the proposal with this proposal_date")
    ap.add_argument("--attach", action="store_true",
                    help="only run the art-attach pass for built proposals")
    args = ap.parse_args()
    if args.attach:
        attach_art(args.dry_run)
        return 0
    outcome = run_build(args.date, args.dry_run)
    attach_art(args.dry_run)
    if (os.environ.get("DAILY_DREAM_SCHEDULED") == "1"
            and not args.dry_run and outcome.get("status") == "idle"):
        print(f"::error::Daily Dream produced no new bundle: {outcome['message']}")
        return 1
    return 1 if outcome.get("status") == "failed" else 0


if __name__ == "__main__":
    raise SystemExit(main())
