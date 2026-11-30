#!/usr/bin/env python3
"""Audit and repair user-facing prose in already-built Daily Dream bundles.

This lane is intentionally narrower than a creative reset.  It changes only the prose
fields rendered directly on world/location/scenario cards, patches those fields onto the
existing Kind Robots rows and PitchSheets, and leaves titles, slugs, Facet seeds, entity
IDs, art prompts, and current art untouched.

A production request is a small JSON file, normally under
``projects/dream-cycle/prose-repairs/``::

    {
      "scope": "all-built",
      "reason": "catalog prose quality repair",
      "send_digest": false
    }

The script authors *all* repairs first and validates the complete batch before performing
any production PATCH.  This keeps a flaky model response from leaving a half-authored
catalog.
"""
from __future__ import annotations

import argparse
import copy
import datetime
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import author_dream_proposal as author  # noqa: E402
import build_dream_proposal as proposals  # noqa: E402
import build_dream_records as records  # noqa: E402
import dream_prose_quality as prose  # noqa: E402
import apply_dream_revision as revision  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "projects" / "dream-cycle" / "backlog"

# A bundle that fails per-bundle atomicity (see _apply_batch) is left untouched
# and simply retried next run -- the right behavior for a transient flake. But
# nothing distinguished that from a bundle whose own content reliably triggers
# an empty/invalid completion (e.g. a content-policy edge case in its own
# proposal text): such a bundle would retry silently forever, once per
# scheduled run, with nobody ever told (dream-cycle/t-025). CHRONIC_FAILURE_THRESHOLD
# consecutive failed runs for the same bundle stops the automatic retry and
# surfaces it explicitly instead.
CHRONIC_FAILURE_THRESHOLD = 3

# A reward's index is not fixed by the schema (only "exactly one ITEM and one
# SKILL" is), so reward paths address the row by type and resolve to an index at
# access time. Keys must match the labels dream_prose_quality.complaints() emits,
# because _complaint_fields() maps complaint -> field through this table.
ITEM = {"reward_type": "ITEM"}
SKILL = {"reward_type": "SKILL"}

FIELD_PATHS = {
    "idea": ("idea",),
    "vibe.line": ("vibe", "line"),
    "locations[0].known_for": ("locations", 0, "known_for"),
    "locations[0].local_rule": ("locations", 0, "local_rule"),
    "locations[0].best_scene": ("locations", 0, "best_scene"),
    "characters[0].role_drive": ("characters", 0, "role_drive"),
    "characters[0].carries": ("characters", 0, "carries"),
    "characters[0].complication": ("characters", 0, "complication"),
    "rewards[item].grants": ("rewards", ITEM, "grants"),
    "rewards[item].best_used_when": ("rewards", ITEM, "best_used_when"),
    "rewards[item].catch": ("rewards", ITEM, "catch"),
    "rewards[skill].grants": ("rewards", SKILL, "grants"),
    "rewards[skill].best_used_when": ("rewards", SKILL, "best_used_when"),
    "rewards[skill].catch": ("rewards", SKILL, "catch"),
    "scenarios[0].setup": ("scenarios", 0, "setup"),
}
RESPONSE_KEYS = {
    "idea": "idea",
    "vibe.line": "vibe_line",
    "locations[0].known_for": "known_for",
    "locations[0].local_rule": "local_rule",
    "locations[0].best_scene": "best_scene",
    "characters[0].role_drive": "character_role_drive",
    "characters[0].carries": "character_carries",
    "characters[0].complication": "character_complication",
    "rewards[item].grants": "item_grants",
    "rewards[item].best_used_when": "item_best_used_when",
    "rewards[item].catch": "item_catch",
    "rewards[skill].grants": "skill_grants",
    "rewards[skill].best_used_when": "skill_best_used_when",
    "rewards[skill].catch": "skill_catch",
    "scenarios[0].setup": "scenario_setup",
}


def _resolve_key(container: Any, key: Any) -> Any:
    """Resolve a reward-type selector to a concrete list index."""
    if not isinstance(key, dict):
        return key
    wanted = str(key["reward_type"]).upper()
    for index, row in enumerate(container):
        if isinstance(row, dict) and str(row.get("reward_type") or "").upper() == wanted:
            return index
    raise KeyError(f"no reward with reward_type={wanted}")


def _get(value: Any, path: tuple[Any, ...]) -> Any:
    current = value
    for key in path:
        current = current[_resolve_key(current, key)]
    return current


def _set(value: Any, path: tuple[Any, ...], new_value: Any) -> None:
    current = value
    for key in path[:-1]:
        current = current[_resolve_key(current, key)]
    current[_resolve_key(current, path[-1])] = new_value


def _failure_state_path() -> Path:
    # Resolved at call time against the current ROOT (never frozen as a default
    # argument or a module-level constant computed at import), same reasoning as
    # _load_built_catalog's own comment: a test redirecting ROOT must actually
    # redirect this path too, not silently write through it.
    return ROOT / "projects" / "dream-cycle" / "prose-repairs" / "chronic-failures.json"


def _bundle_key(day: Any, title: Any) -> str:
    return f"{day}::{title}"


def _load_failure_state() -> dict[str, int]:
    path = _failure_state_path()
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {str(key): int(value) for key, value in data.items() if isinstance(value, int)}


def _save_failure_state(state: dict[str, int]) -> None:
    path = _failure_state_path()
    if not state:
        if path.exists():
            path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _complaint_fields(proposal: dict[str, Any]) -> list[str]:
    fields: list[str] = []
    for complaint in prose.complaints(proposal):
        label = complaint.split(" ", 1)[0]
        if label in FIELD_PATHS and label not in fields:
            fields.append(label)
    return fields


def _load_built_catalog(backlog: Path | None = None) -> list[dict[str, Any]]:
    # Resolved at call time, never frozen as a default: a default argument binds
    # BACKLOG at import, so redirecting the module attribute silently had no
    # effect and a test once wrote to the real catalog through this path.
    backlog = BACKLOG if backlog is None else backlog
    bundles: list[dict[str, Any]] = []
    for path in sorted(backlog.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        proposal = revision._data_block(text, "proposal-data")
        built = revision._data_block(text, "built-data")
        if not proposal or not built:
            continue
        day = revision._frontmatter_value(text, "proposal_date") or revision._frontmatter_value(
            text, "created"
        )
        bundles.append({"path": path, "text": text, "proposal": proposal, "built": built, "day": day})
    return bundles


def audit(backlog: Path | None = None) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for bundle in _load_built_catalog(backlog):
        proposal = bundle["proposal"]
        complaints = prose.complaints(proposal)
        if not complaints:
            continue
        rows.append(
            {
                "path": str(bundle["path"].relative_to(ROOT)) if bundle["path"].is_relative_to(ROOT) else str(bundle["path"]),
                "day": bundle["day"],
                "title": proposal.get("title"),
                "fields": _complaint_fields(proposal),
                "complaints": complaints,
                "current": {
                    RESPONSE_KEYS[label]: _get(proposal, FIELD_PATHS[label])
                    for label in _complaint_fields(proposal)
                },
            }
        )
    return rows


def _prompt(
    proposal: dict[str, Any],
    fields: list[str],
    complaints: list[str],
    notes: dict[str, str] | None = None,
) -> str:
    requested = {RESPONSE_KEYS[label]: _get(proposal, FIELD_PATHS[label]) for label in fields}
    context = {
        "title": proposal.get("title"),
        "idea": proposal.get("idea"),
        "vibe": proposal.get("vibe"),
        "location": (proposal.get("locations") or [{}])[0],
        "character": (proposal.get("characters") or [{}])[0],
        "rewards": proposal.get("rewards") or [],
        "scenario": (proposal.get("scenarios") or [{}])[0],
    }
    return f"""Repair only the weak user-facing prose fields in this Daily Dream.

The story, names, world logic, and factual meaning are already approved. Do NOT invent a
new premise, rename anything, alter continuity, or add unrelated lore. Expand fragments
just enough that each field explains itself when shown alone on a card. Use complete,
properly capitalized sentences with terminal punctuation. Prefer one vivid substantial
sentence per field. Preserve the voice and concrete imagery already present.

Do NOT write a field as a grammatical continuation of its own name. The card already
prints a label, so `known_for` must not be phrased to follow "known for", `carries` must
not be phrased to follow "carries", and `best_used_when` must not be phrased to follow
"best used when". Each value has to stand on its own as a sentence.

`best_used_when` names a CIRCUMSTANCE and nothing else. Never claim the reward is useful
anywhere in it -- not at the front ("It proves most valuable when ...", "The shawl earns
its keep in ...") and not at the end ("... is exactly the moment this ladle earns its
keep", "... is when this treaty proves most valuable"). Moving the claim to the end is
not a fix; delete it. Do not open with "When" and do not write an instruction to the
reader ("Study the bloom ..."). Write the situation as a plain declarative sentence:
"The loudest person in the room is not the injured one." "Everyone agrees on what
happened but not on when it happened." "There is nowhere flat for a hundred kilometres."

Reward and location copy must never name this bundle's character. Every asset is meant
to be liftable into a different story on its own, and a reward that reads "It lets
Bramble draft and stamp ..." is welded to one person. Describe the bearer generically
("its holder", "a clerk", "whoever carries it"). Scenario copy is exempt -- a scenario is
a synthesis piece and may name the vibe, location, character, and rewards freely.

Never name our own schema in copy a reader sees: no "the vibe", "this facet", "the
proposal", "the bundle". This bans the schema NOUN, not the titles. A scenario setup
must STILL contain the vibe title, the location title, and the character name verbatim --
that is a structural requirement, and dropping any of them fails validation outright. The
catalog convention is simply to open "In <Vibe Title>, ..." with no schema noun in front,
which 30 of 34 built scenarios already do. So "Under the dream vibe Sincerely, Wrongly
Remembered, Theodora Kade receives ..." becomes "In Sincerely, Wrongly Remembered,
Theodora Kade receives ...".

Fields that failed the current quality contract:
{json.dumps(complaints, ensure_ascii=False, indent=2)}
{_editorial_notes(notes)}
Full local context:
{json.dumps(context, ensure_ascii=False, indent=2)}

Rewrite exactly these keys and no others:
{json.dumps(requested, ensure_ascii=False, indent=2)}

Return one JSON object containing exactly these keys: {', '.join(requested)}.
"""


def _editorial_notes(notes: dict[str, str] | None) -> str:
    """Render hand-picked editorial targets as instructions the model can act on.

    An `extra_fields` entry with no note delivers the field but not the reason,
    and the model -- told to preserve approved meaning -- returns it verbatim.
    That is exactly what run 33464442851 did with both 2026-08-07 targets: the
    values came back byte-identical, and nothing caught it because a hand-picked
    field has no complaint to re-check. A note is what makes the field
    actionable, and _author_patch now requires a noted field to actually change.
    """
    if not notes:
        return ""
    lines = "\n".join(
        f"  - {RESPONSE_KEYS.get(label, label)}: {note}" for label, note in sorted(notes.items())
    )
    return (
        "\nAn editor also flagged these by hand. They pass the automated contract, so "
        "the defect is the one described here and you must actually change the text:\n"
        f"{lines}\n"
    )


# An empty completion is not a bad answer, it is no answer -- there is nothing
# in it to correct, so spending a correction attempt on it is wasted. Run
# 33485900585 lost a whole 16-bundle batch that way: five bundles authored
# cleanly, the sixth came back empty twice, and the all-or-nothing batch
# discarded every one of them. Transport failures get their own budget.
TRANSPORT_RETRIES = 3


def _call_with_transport_retries(prompt: str, api_key: str) -> str:
    system = "You are a precise fiction editor. Return JSON only."
    last: Exception | None = None
    for attempt in range(1, TRANSPORT_RETRIES + 1):
        try:
            return author.call_claude(prompt, system, api_key)
        except RuntimeError as error:
            # Only no-answer conditions retry here. A response that arrived and
            # was wrong is a correction problem, and belongs to the caller's loop.
            if "empty completion" not in str(error).casefold():
                raise
            last = error
            if attempt < TRANSPORT_RETRIES:
                time.sleep(2 ** attempt)
    raise last if last else RuntimeError("call_claude failed without an error")


def _author_patch(
    proposal: dict[str, Any],
    fields: list[str],
    api_key: str,
    notes: dict[str, str] | None = None,
) -> tuple[dict[str, str], dict[str, Any]]:
    expected = {RESPONSE_KEYS[label] for label in fields}
    complaints = prose.complaints(proposal)
    last_error = ""
    for attempt in range(1, 3):
        try:
            raw = _call_with_transport_retries(
                _prompt(proposal, fields, complaints, notes),
                api_key,
            )
            patch = author.parse_json_object(raw)
            if set(patch) != expected:
                raise ValueError(f"expected keys {sorted(expected)}, got {sorted(patch)}")
            if not all(isinstance(value, str) and value.strip() for value in patch.values()):
                raise ValueError("every repaired field must be a non-empty string")
            unchanged = [
                label for label in (notes or {})
                if patch[RESPONSE_KEYS[label]].strip() == str(_get(proposal, FIELD_PATHS[label])).strip()
            ]
            if unchanged:
                raise ValueError(
                    "hand-picked editorial field(s) returned unchanged: " + ", ".join(sorted(unchanged))
                )
            candidate = copy.deepcopy(proposal)
            for label in fields:
                _set(candidate, FIELD_PATHS[label], patch[RESPONSE_KEYS[label]].strip())
            structural = proposals.validate_proposal(proposals.normalize(copy.deepcopy(candidate), set()))
            remaining = prose.complaints(candidate)
            if structural or remaining:
                raise ValueError("; ".join(structural + remaining))
            return {key: str(value).strip() for key, value in patch.items()}, candidate
        except (RuntimeError, ValueError, json.JSONDecodeError) as error:
            last_error = str(error)
            if attempt == 2:
                break
    raise RuntimeError(f"could not author a valid prose repair after 2 attempts: {last_error}")


def _record_id(row: Any) -> int:
    return revision._record_id(row)


def _patch_live(old: dict[str, Any], new: dict[str, Any], built: dict[str, Any], fields: list[str]) -> None:
    if not records.KR_API_TOKEN:
        raise RuntimeError("KR_API_TOKEN is required to repair built Daily Dream prose")
    built_records = built.get("records") or {}
    world = built_records.get("world") or {}
    locations = built_records.get("locations") or []
    scenarios = built_records.get("scenarios") or []
    characters = built_records.get("characters") or []
    reward_rows = built_records.get("rewards") or []
    if not world or len(locations) != 1 or len(scenarios) != 1:
        raise ValueError("prose repair requires a canonical built world/location/scenario ledger")

    field_set = set(fields)
    if field_set & {"idea", "vibe.line"}:
        body: dict[str, Any] = {}
        if "idea" in field_set:
            body["description"] = new["idea"]
        if "vibe.line" in field_set:
            body["flavorText"] = new["vibe"]["line"]
        revision._patch("/api/dreams", _record_id(world), body)

    location_fields = {
        "locations[0].known_for",
        "locations[0].local_rule",
        "locations[0].best_scene",
    }
    if field_set & location_fields:
        loc = new["locations"][0]
        # Same shape build_dream_records writes for a fresh build: three complete
        # sentences joined as prose, no "Known for:"/"Local rule:" stems. The
        # labelled breakdown lives on the PitchSheet highlights below.
        description = " ".join(
            str(loc[key]).strip()
            for key in ("known_for", "local_rule", "best_scene")
            if str(loc.get(key) or "").strip()
        )
        revision._patch(
            "/api/dreams",
            _record_id(locations[0]),
            {"description": description, "flavorText": loc["local_rule"]},
        )

    character_fields = {
        "characters[0].role_drive",
        "characters[0].carries",
        "characters[0].complication",
    }
    if field_set & character_fields:
        if len(characters) != 1:
            raise ValueError("prose repair requires exactly one built character row")
        ch = new["characters"][0]
        revision._patch(
            "/api/characters",
            _record_id(characters[0]),
            {
                "drive": ch["role_drive"],
                "quirks": ch["complication"],
                "backstory": " ".join(
                    str(ch[key]).strip()
                    for key in ("carries", "complication")
                    if str(ch.get(key) or "").strip()
                ),
            },
        )

    # `best_used_when` is deliberately absent: build_dream_records never writes it
    # to a Reward row, so it is repaired in the source proposal only.
    for kind in ("ITEM", "SKILL"):
        label = kind.lower()
        if not field_set & {f"rewards[{label}].grants", f"rewards[{label}].catch",
                            f"rewards[{label}].best_used_when"}:
            continue
        row = next(
            (r for r in reward_rows
             if str(r.get("reward_type") or "").upper() == kind), None)
        reward = next(
            (r for r in new.get("rewards", [])
             if str(r.get("reward_type") or "").upper() == kind), None)
        if row is None or reward is None:
            raise ValueError(f"prose repair requires a built {kind} reward row")
        body: dict[str, Any] = {}
        if f"rewards[{label}].grants" in field_set:
            body["description"] = reward["grants"]
            body["effect"] = reward["grants"]
        if f"rewards[{label}].catch" in field_set:
            body["flavorText"] = str(reward["catch"])[:500]
        if body:
            revision._patch("/api/rewards", _record_id(row), body)

    if "scenarios[0].setup" in field_set:
        setup = new["scenarios"][0]["setup"]
        revision._patch(
            "/api/scenarios",
            _record_id(scenarios[0]),
            {"description": setup, "intros": setup},
        )

    sheets = built.get("sheets") or {}
    world_sheet = sheets.get(str(old.get("slug") or ""))
    old_loc_slug = records.slugify(old["locations"][0]["title"])
    location_sheet = sheets.get(old_loc_slug)
    if world_sheet and field_set & {"idea", "vibe.line"}:
        body = {}
        if "idea" in field_set:
            body["pitch"] = new["idea"]
        if "vibe.line" in field_set:
            body["highlight1Value"] = new["vibe"]["line"]
        revision._patch("/api/sheets", _record_id(world_sheet), body)
    if location_sheet and field_set & location_fields:
        loc = new["locations"][0]
        revision._patch(
            "/api/sheets",
            _record_id(location_sheet),
            {
                "highlight1Value": loc["known_for"],
                "highlight2Value": loc["local_rule"],
                "highlight3Value": loc["best_scene"],
            },
        )


def _render_source(proposal: dict[str, Any], day: str, built: dict[str, Any]) -> str:
    rendered = proposals.render_markdown(proposal, day)
    rendered = re.sub(r"(?m)^status:\s*outline\s*$", "status: built", rendered, count=1)
    built_at = str(built.get("built_at") or "")[:10] or day
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    log = (
        "## Build log\n"
        f"- {today} | prose-repair | user-facing prose repaired in source and live rows; art and entity identity unchanged\n"
        f"- {built_at} | records | existing canonical six-row bundle retained in place\n"
        f"- {day} | proposed | deterministic Facet-seeded six-asset bundle\n"
    )
    rendered = re.sub(
        r"## Build log\n.*?(?=\n<!-- proposal-data)",
        log.rstrip(),
        rendered,
        count=1,
        flags=re.DOTALL,
    )
    return rendered.rstrip() + "\n\n<!-- built-data\n" + json.dumps(
        built, ensure_ascii=False, sort_keys=True
    ) + "\n-->\n"


def typography_findings(backlog: Path | None = None) -> list[dict[str, Any]]:
    """Built bundles whose card copy needs the deterministic typography pass.

    `backlog` resolves at call time rather than as a default argument, so the
    module-level BACKLOG is not frozen at import and callers (and tests) can
    redirect it.
    """
    rows: list[dict[str, Any]] = []
    for bundle in _load_built_catalog(BACKLOG if backlog is None else backlog):
        proposal = bundle["proposal"]
        fields = [
            label for label in FIELD_PATHS
            if _get_or_none(proposal, label) is not None
            and proposals.normalize_typography(_get_or_none(proposal, label))
            != _get_or_none(proposal, label)
        ]
        if fields:
            rows.append({**bundle, "fields": fields})
    return rows


def _get_or_none(proposal: dict[str, Any], label: str) -> Any:
    try:
        return _get(proposal, FIELD_PATHS[label])
    except (KeyError, IndexError, TypeError):
        return None


def _composed_live_fields(proposal: dict[str, Any]) -> dict[str, str]:
    """What build_dream_records would write today for the deterministic fields.

    Character `backstory` and location `desc` are not authored -- they are joined
    from fields that are. So they can be recomputed and compared, which is the
    only way a builder change reaches rows that were built before it.
    """
    character = (proposal.get("characters") or [{}])[0]
    location = (proposal.get("locations") or [{}])[0]
    return {
        # drive and quirks are straight copies, so they reconcile the same way a
        # joined field does -- and they are how a hand-authored repair, or any
        # source edit the model could not make, reaches production.
        "drive": str(character.get("role_drive") or "").strip(),
        "quirks": str(character.get("complication") or "").strip(),
        "backstory": " ".join(
            str(part).strip()
            for part in (character.get("carries", ""), character.get("complication", ""))
            if str(part).strip()
        ),
        "desc": " ".join(
            str(part).strip()
            for part in (location.get("known_for", ""), location.get("local_rule", ""),
                         location.get("best_scene", ""))
            if str(part).strip()
        ),
    }


def recomposition_findings(backlog: Path | None = None) -> list[dict[str, Any]]:
    """Live rows whose composed fields no longer match what the builder writes.

    The 2026-08-31 de-stemming fix corrected the builder and every row built
    after it, and silently left the rows built before. Two live characters still
    read "Carries She carries a coil of dragon-scale rope worn smooth at the
    grip.." -- a dropped label stem, the value's own subject behind it, and a
    doubled period. Nothing looked at them again because the repair lane only
    rewrites `backstory` when it rewrites `carries`, and those bundles never
    needed a prose repair.
    """
    if not records.KR_API_TOKEN:
        raise RuntimeError("KR_API_TOKEN is required to compare live records")
    rows: list[dict[str, Any]] = []
    for bundle in _load_built_catalog(backlog):
        want = _composed_live_fields(bundle["proposal"])
        built_records = (bundle["built"].get("records") or {})
        for kind, endpoint, fields in (("characters", "/api/characters",
                                        ("drive", "quirks", "backstory")),
                                       ("locations", "/api/locations", ("desc",))):
            for row in built_records.get(kind, []) or []:
                record_id = _record_id(row)
                status, data = records.http_json(
                    "GET", f"{records.KR_BASE_URL}{endpoint}/{record_id}"
                )
                if not 200 <= status < 300 or not isinstance(data, dict):
                    raise RuntimeError(
                        f"cannot verify {kind[:-1]} {record_id} ({bundle['day']}): "
                        f"HTTP {status}, missing or invalid record response"
                    )
                live = data.get(kind[:-1]) or data.get("data") or data
                if not isinstance(live, dict):
                    raise RuntimeError(
                        f"cannot verify {kind[:-1]} {record_id} ({bundle['day']}): "
                        "invalid record payload"
                    )
                for field in fields:
                    got = str(live.get(field) or "")
                    if got and got != want[field]:
                        rows.append({
                            "day": bundle["day"], "kind": kind, "endpoint": endpoint,
                            "record_id": record_id, "field": field,
                            "live": got, "expected": want[field],
                        })
    return rows


def _apply_recomposition(request_path: Path, request: dict[str, Any]) -> list[dict[str, Any]]:
    """Deterministic, model-free repair of composed live fields.

    Source is already correct here -- only the live row is stale -- so there is
    nothing to persist before touching production and the two-phase ordering
    does not apply.
    """
    findings = recomposition_findings()
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for row in findings:
        revision._patch(row["endpoint"], row["record_id"], {row["field"]: row["expected"]})
        print(f"recomposed {row['kind'][:-1]} {row['record_id']} ({row['day']})")
    receipt = dict(request)
    receipt.update({"status": "applied", "applied_at": now,
                    "repaired_bundles": len(findings), "results": findings,
                    "remaining": recomposition_findings()})
    receipt_path = request_path.with_name(request_path.name.replace("-request.json", "-applied.json"))
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    request_path.unlink()
    if receipt["remaining"]:
        raise RuntimeError("live rows still differ from the builder after recomposition")
    return findings


def _apply_typography(request_path: Path, request: dict[str, Any]) -> list[dict[str, Any]]:
    """Deterministic, model-free presentational pass over built card copy.

    Kept separate from the authored repair because nothing here is a judgement
    call: no ANTHROPIC_API_KEY is needed, no wording changes, and the diff is
    reproducible. Only fields that actually change are patched live.
    """
    results: list[dict[str, Any]] = []
    reason = str(request.get("reason") or "card-copy typography normalisation")
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for bundle in typography_findings():
        old = bundle["proposal"]
        new = copy.deepcopy(old)
        for label in bundle["fields"]:
            _set(new, FIELD_PATHS[label], proposals.normalize_typography(_get(old, FIELD_PATHS[label])))
        structural = proposals.validate_proposal(proposals.normalize(copy.deepcopy(new), set()))
        remaining = prose.complaints(new)
        if structural or remaining:
            raise RuntimeError(
                f"{bundle['path'].name}: typography pass would break the contract: "
                + "; ".join(structural + remaining)
            )
        built = bundle["built"]
        _patch_live(old, new, built, bundle["fields"])
        built.setdefault("prose_repairs", []).append(
            {"repaired_at": now, "reason": reason, "fields": list(bundle["fields"]),
             "art_unchanged": True, "deterministic": True}
        )
        bundle["path"].write_text(_render_source(new, bundle["day"], built), encoding="utf-8")
        results.append({
            "path": str(bundle["path"].relative_to(ROOT)),
            "day": bundle["day"],
            "title": new.get("title"),
            "fields": bundle["fields"],
            "before": {RESPONSE_KEYS[x]: _get(old, FIELD_PATHS[x]) for x in bundle["fields"]},
            "after": {RESPONSE_KEYS[x]: _get(new, FIELD_PATHS[x]) for x in bundle["fields"]},
        })
        print(f"normalised typography: {new.get('title')} ({', '.join(bundle['fields'])})")

    receipt = dict(request)
    receipt.update({"status": "applied", "applied_at": now,
                    "repaired_bundles": len(results), "results": results,
                    "remaining_typography": [r["day"] for r in typography_findings()]})
    receipt_path = request_path.with_name(request_path.name.replace("-request.json", "-applied.json"))
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    request_path.unlink()
    if receipt["remaining_typography"]:
        raise RuntimeError("catalog still has typography findings after the pass")
    return results


def _apply_batch(request_path: Path, request: dict[str, Any]) -> list[dict[str, Any]]:
    if str(request.get("mode") or "") == "typography":
        return _apply_typography(request_path, request)
    if str(request.get("mode") or "") == "recompose":
        return _apply_recomposition(request_path, request)
    if request.get("scope") != "all-built":
        raise ValueError("only scope='all-built' is supported")
    api_key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is required to author prose repairs")

    bundles = _load_built_catalog()
    # Hand-picked editorial targets, keyed by proposal date. The contract catches
    # defect *classes*; this is the lane for the one-off sentence an editor can
    # see is weak but that no honest regex generalizes -- a local_rule whose
    # second clause restates its first, a definite reference to something never
    # introduced. Without it the only way to repair a sentence you can read is
    # wrong is to invent a detector for its entire class.
    # Two shapes per day: a bare list of field labels, or a mapping of label ->
    # why it is weak. Prefer the mapping. A field handed over without a reason is
    # a field the model has no basis to change, and it will return it verbatim.
    extra_fields = {
        str(day): (dict.fromkeys(entry, "") if isinstance(entry, list) else dict(entry))
        for day, entry in (request.get("extra_fields") or {}).items()
    }
    unknown = [label for entry in extra_fields.values() for label in entry
               if label not in FIELD_PATHS]
    if unknown:
        raise ValueError(f"extra_fields names unknown field(s): {sorted(set(unknown))}")

    failure_state = _load_failure_state()
    authored: list[dict[str, Any]] = []
    failed: list[dict[str, Any]] = []
    chronic: list[dict[str, Any]] = []
    for bundle in bundles:
        proposal = bundle["proposal"]
        fields = _complaint_fields(proposal)
        notes = {k: v for k, v in extra_fields.get(str(bundle["day"]), {}).items() if v}
        for label in extra_fields.get(str(bundle["day"]), {}):
            if label not in fields:
                fields.append(label)
        if not fields:
            continue
        key = _bundle_key(bundle["day"], proposal.get("title"))
        streak = failure_state.get(key, 0)
        # A bundle whose content reliably triggers a failure (not a passing
        # flake) would otherwise retry silently forever, once per scheduled
        # run, with nobody told. Stop once it crosses the threshold -- unless
        # this run carries an explicit editorial note for it (extra_fields),
        # which is a deliberate human-directed retry, not the automatic kind
        # this guard exists to cut off.
        if streak >= CHRONIC_FAILURE_THRESHOLD and not notes:
            chronic.append({"day": bundle["day"], "title": proposal.get("title"),
                            "fields": fields, "consecutive_failures": streak})
            print(
                f"CHRONIC FAILURE, not retrying: {proposal.get('title')} "
                f"({streak} consecutive failed runs) -- needs human review",
                file=sys.stderr,
            )
            continue
        try:
            patch, candidate = _author_patch(proposal, fields, api_key, notes)
        except RuntimeError as error:
            # Atomicity that matters is PER BUNDLE, not per batch: a bundle is
            # either fully repaired and validated or untouched. Failing the whole
            # batch buys nothing beyond that and costs everything -- three
            # batches in a row were discarded because one bundle came back empty,
            # taking 13 good repairs with them each time. A bundle that fails
            # stays exactly as it was and stays flagged in the audit, so nothing
            # is lost or silently hidden; it is simply retried next run.
            failure_state[key] = streak + 1
            failed.append({"day": bundle["day"], "title": proposal.get("title"),
                           "fields": fields, "error": str(error),
                           "consecutive_failures": failure_state[key]})
            print(f"FAILED, left untouched: {proposal.get('title')} -- {error} "
                  f"({failure_state[key]} consecutive failed run(s))", file=sys.stderr)
            continue
        failure_state.pop(key, None)
        authored.append({**bundle, "fields": fields, "patch": patch, "candidate": candidate})
        print(f"authored prose repair: {proposal.get('title')} ({', '.join(fields)})")
    _save_failure_state(failure_state)

    # All model work and validation happens above.  No production mutation occurs before
    # the complete batch has a valid candidate.
    #
    # Source is written here but production is NOT touched: the live PATCH is a
    # second phase (`--publish`), run only after the workflow has pushed this
    # source to main. Run 33450722225 did it the other way round -- patched 16
    # bundles' live rows, then had its evidence push rejected by GitHub three
    # times -- and left live ahead of source with the repaired `best_used_when`
    # values existing nowhere but a discarded runner working tree. Ordering the
    # durable write first makes that outcome impossible: a failed push now costs
    # a re-run, not a divergence.
    results: list[dict[str, Any]] = []
    reason = str(request.get("reason") or "catalog prose quality repair")
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for bundle in authored:
        old = bundle["proposal"]
        new = bundle["candidate"]
        built = bundle["built"]
        built.setdefault("prose_repairs", []).append(
            {
                "repaired_at": now,
                "reason": reason,
                "fields": list(bundle["fields"]),
                "art_unchanged": True,
                "live_pending": True,
            }
        )
        bundle["path"].write_text(_render_source(new, bundle["day"], built), encoding="utf-8")
        results.append(
            {
                "path": str(bundle["path"].relative_to(ROOT)),
                "day": bundle["day"],
                "title": new.get("title"),
                "fields": bundle["fields"],
                "before": {RESPONSE_KEYS[label]: _get(old, FIELD_PATHS[label]) for label in bundle["fields"]},
                "after": bundle["patch"],
            }
        )
        print(f"applied prose repair: {new.get('title')}")

    receipt = dict(request)
    receipt.update(
        {
            "status": "source-written",
            "applied_at": now,
            "repaired_bundles": len(results),
            "results": results,
            "remaining_complaints": audit(),
            "failed_bundles": failed,
            # Bundles whose own content has failed CHRONIC_FAILURE_THRESHOLD
            # consecutive runs in a row -- not attempted this run, so they carry
            # no "error" from this pass, just the streak that stopped it.
            "chronic_failures": chronic,
            # Consumed by `--publish` after this source is pushed. Each entry is
            # re-resolved from the committed file, so publishing never depends on
            # runner state that a failed push would discard.
            "pending_live": [
                {"path": r["path"], "fields": r["fields"]} for r in results
            ],
        }
    )
    receipt_path = request_path.with_name(request_path.name.replace("-request.json", "-applied.json"))
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    request_path.unlink()
    if not results and failed:
        raise RuntimeError(
            "no bundle could be repaired: "
            + "; ".join(f"{row['title']}: {row['error']}" for row in failed[:3])
        )
    if failed:
        print(
            f"{len(failed)} bundle(s) left untouched and still flagged; they retry next run",
            file=sys.stderr,
        )
    if chronic:
        print(
            f"{len(chronic)} bundle(s) skipped as chronic failures "
            f"(>= {CHRONIC_FAILURE_THRESHOLD} consecutive) -- needs human review",
            file=sys.stderr,
        )
    return results


def publish_live(receipt_path: Path) -> int:
    """Phase two: patch live rows from source that is already committed.

    Split out from the authoring phase so production is only ever touched after
    the repaired source is durable. Re-runnable: a bundle whose `live_pending`
    marker is already cleared is skipped, so a partial run finishes cleanly.
    """
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    pending = receipt.get("pending_live") or []
    if not pending:
        print("No pending live patches in this receipt.")
        return 0
    published: list[str] = []
    for entry in pending:
        path = ROOT / entry["path"]
        text = path.read_text(encoding="utf-8")
        proposal = revision._data_block(text, "proposal-data")
        built = revision._data_block(text, "built-data")
        if not proposal or not built:
            raise RuntimeError(f"{path.name}: cannot publish without proposal and built data")
        repairs = [r for r in (built.get("prose_repairs") or []) if r.get("live_pending")]
        if not repairs:
            print(f"already published: {proposal.get('title')}")
            continue
        # Titles are never repaired, so the committed proposal serves as both
        # sides of the patch; only the repaired fields differ from live.
        _patch_live(proposal, proposal, built, entry["fields"])
        for record in repairs:
            record.pop("live_pending", None)
        day = (revision._frontmatter_value(text, "proposal_date")
               or revision._frontmatter_value(text, "created"))
        path.write_text(_render_source(proposal, day, built), encoding="utf-8")
        published.append(str(proposal.get("title")))
        print(f"published to live: {proposal.get('title')}")
    receipt["status"] = "applied"
    receipt["published_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    receipt["pending_live"] = []
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"published {len(published)} bundle(s) to live")
    return 0


def stranded_receipt(directory: Path | None = None) -> Path | None:
    """Return a receipt whose live publish never finished, if one exists.

    The two-phase split guarantees source is durable before production is
    touched, but it left the second phase unreachable once the request file was
    consumed: run 33477217234 wrote all 17 bundles to main, then died partway
    through publishing on a Kind Robots timeout, and no later run could pick the
    receipt up. Source-ahead-of-live is the safe direction, but only if
    something can still close the gap. Publishing is idempotent by content, so
    resuming re-patches already-patched rows harmlessly.
    """
    folder = (ROOT / "projects" / "dream-cycle" / "prose-repairs") if directory is None else directory
    for path in sorted(folder.glob("*-applied.json")):
        try:
            receipt = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if receipt.get("pending_live"):
            return path
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("request", nargs="?", type=Path)
    parser.add_argument("--audit", action="store_true", help="print current built-catalog prose complaints")
    parser.add_argument("--strict", action="store_true", help="return nonzero when audit finds complaints")
    parser.add_argument("--publish", type=Path, metavar="RECEIPT",
                        help="phase two: patch live rows from an already-committed receipt")
    parser.add_argument("--verify-live", action="store_true",
                        help="report live rows whose composed fields no longer match the builder")
    parser.add_argument("--resume-pending", action="store_true",
                        help="publish any receipt whose live phase never finished")
    args = parser.parse_args(argv)

    if args.verify_live:
        try:
            drift = recomposition_findings()
        except (OSError, RuntimeError, ValueError) as error:
            print(f"Daily Dream live verification failed: {error}", file=sys.stderr)
            return 2
        print(json.dumps({"drifted": len(drift), "rows": drift}, indent=2, ensure_ascii=False))
        return 1 if (drift and args.strict) else 0

    if args.resume_pending:
        receipt_path = stranded_receipt()
        if receipt_path is None:
            print("No prose-repair receipt is waiting on a live publish.")
            return 0
        print(f"Resuming live publish for {receipt_path.name}")
        try:
            return publish_live(receipt_path)
        except (OSError, KeyError, TypeError, ValueError, RuntimeError, json.JSONDecodeError) as error:
            print(f"Daily Dream live publish failed: {error}", file=sys.stderr)
            return 1

    if args.publish:
        try:
            return publish_live(args.publish)
        except (OSError, KeyError, TypeError, ValueError, RuntimeError, json.JSONDecodeError) as error:
            print(f"Daily Dream live publish failed: {error}", file=sys.stderr)
            return 1
    if args.audit:
        rows = audit()
        print(json.dumps({"flagged": len(rows), "bundles": rows}, indent=2, ensure_ascii=False))
        return 1 if args.strict and rows else 0
    if args.request is None:
        parser.error("request path is required unless --audit is used")
    try:
        request = json.loads(args.request.read_text(encoding="utf-8"))
        results = _apply_batch(args.request, request)
        print(f"repaired {len(results)} built Daily Dream bundle(s)")
        return 0
    except (OSError, KeyError, TypeError, ValueError, RuntimeError, json.JSONDecodeError) as error:
        print(f"Daily Dream prose repair failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
