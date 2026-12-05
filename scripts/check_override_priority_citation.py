#!/usr/bin/env python3
"""check_override_priority_citation.py — a priority change must cite Silas's direction.

conductor/t-219: `priority` in project-overrides.yaml is Silas's steering lever. conductor#7598
moved chessweeper from normal to high while the PR body only said "Silas's explicit
high-priority full art direction": no quote, no date, no link, and the stanza comment still
dated from two days earlier. Nothing caught it.

This check compares every override's `priority` in the PR head against the base branch. For
each slug whose priority changed, the PR must cite the direction in one of two places:

* a comment line added to (or changed in) that slug's stanza in this PR, or
* the PR body, in text that names the slug (``chessweeper`` or ``Chessweeper``).

A citation is either a quoted phrase together with a date (``2026-11-19``), or a link to a
GitHub issue, pull request or comment (``https://github.com/.../issues/12#issuecomment-34``,
``owner/repo#12``). Comment text that already existed on the base branch never counts, so a
stale note cannot vouch for a new change.

New slugs and removed slugs are not priority changes and are not checked. Pure text and git
inputs; no network access.

Usage:
    python scripts/check_override_priority_citation.py --base-ref origin/main --body-file body.md
    python scripts/check_override_priority_citation.py --base-file old.yaml --head-file new.yaml

Exit 0 when every changed priority is cited, 1 otherwise, 2 on usage or input errors.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OVERRIDES = "project-overrides.yaml"

SLUG_LINE_RE = re.compile(r"^\s*-\s*slug:\s*['\"]?([A-Za-z0-9_.-]+)")
DATE_RE = re.compile(r"\b20\d\d-[01]\d-[0-3]\d\b")
QUOTE_RE = re.compile(r"\"[^\"\n]{3,}\"|“[^”\n]{3,}”|'[^'\n]{8,}'")
LINK_RE = re.compile(
    r"https?://github\.com/[\w.-]+/[\w.-]+/(?:issues|pull|discussions)/\d+"
    r"|\b[\w.-]+/[\w.-]+#\d+\b"
)


@dataclass(frozen=True)
class Change:
    slug: str
    before: str
    after: str


def load_priorities(text: str) -> dict[str, str]:
    data = yaml.safe_load(text) or {}
    result: dict[str, str] = {}
    for entry in data.get("overrides") or []:
        if isinstance(entry, dict) and entry.get("slug"):
            result[str(entry["slug"])] = str(entry.get("priority") or "")
    return result


def priority_changes(base_text: str, head_text: str) -> list[Change]:
    base = load_priorities(base_text)
    head = load_priorities(head_text)
    return [
        Change(slug, base[slug], head[slug])
        for slug in head
        if slug in base and base[slug] != head[slug]
    ]


def stanza_comments(text: str) -> dict[str, list[str]]:
    """Comment text (inline or whole-line) inside each slug's stanza."""
    stanzas: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        match = SLUG_LINE_RE.match(line)
        if match:
            current = match.group(1)
            stanzas.setdefault(current, [])
        if current is None or "#" not in line:
            continue
        stripped = line.lstrip()
        if stripped.startswith("#"):
            comment = stripped[1:].strip()
        else:
            # Inline comment: a '#' preceded by whitespace, outside the value.
            inline = re.search(r"\s#\s?(.*)$", line)
            if not inline:
                continue
            comment = inline.group(1).strip()
        if comment:
            stanzas[current].append(comment)
    return stanzas


def is_citation(text: str) -> bool:
    if LINK_RE.search(text):
        return True
    return bool(QUOTE_RE.search(text) and DATE_RE.search(text))


def new_stanza_text(slug: str, base_text: str, head_text: str) -> str:
    old = set(stanza_comments(base_text).get(slug, []))
    added = [c for c in stanza_comments(head_text).get(slug, []) if c not in old]
    return "\n".join(added)


def body_mentions(body: str, slug: str) -> bool:
    lowered = body.lower()
    return slug.lower() in lowered or slug.replace("-", " ").lower() in lowered


def body_paragraphs_for(body: str, slug: str) -> str:
    """Paragraphs (blank-line separated) of the PR body that name the slug."""
    paragraphs = re.split(r"\n\s*\n", body)
    return "\n\n".join(p for p in paragraphs if body_mentions(p, slug))


def uncited(base_text: str, head_text: str, body: str) -> list[Change]:
    missing: list[Change] = []
    for change in priority_changes(base_text, head_text):
        if is_citation(new_stanza_text(change.slug, base_text, head_text)):
            continue
        if is_citation(body_paragraphs_for(body, change.slug)):
            continue
        missing.append(change)
    return missing


def report(missing: list[Change]) -> str:
    lines = ["project-overrides.yaml priority changes without a cited Silas direction:"]
    for change in missing:
        lines.append(f"  - {change.slug}: {change.before or '(unset)'} -> {change.after or '(unset)'}")
    lines.append(
        "Cite the direction in that slug's stanza comment or in a PR-body paragraph naming the "
        'slug: a verbatim quote plus date (e.g. "make it high" 2026-11-19 PT), or a link to the '
        "issue, PR or comment where Silas said it."
    )
    return "\n".join(lines)


def git_show(ref: str, path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{ref}:{path}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    base = parser.add_mutually_exclusive_group(required=True)
    base.add_argument("--base-ref", help="git ref holding the base project-overrides.yaml")
    base.add_argument("--base-file", type=Path)
    parser.add_argument("--head-file", type=Path, default=ROOT / OVERRIDES)
    body = parser.add_mutually_exclusive_group()
    body.add_argument("--body-file", type=Path)
    body.add_argument("--body", default=None)
    args = parser.parse_args(argv)

    try:
        base_text = git_show(args.base_ref, OVERRIDES) if args.base_ref else args.base_file.read_text()
        head_text = args.head_file.read_text()
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Could not read overrides: {exc}", file=sys.stderr)
        return 2
    if args.body_file:
        body_text = args.body_file.read_text()
    elif args.body is not None:
        body_text = args.body
    else:
        body_text = "" if sys.stdin.isatty() else sys.stdin.read()

    missing = uncited(base_text, head_text, body_text)
    if missing:
        print(report(missing))
        return 1
    changed = priority_changes(base_text, head_text)
    print(f"{len(changed)} priority change(s); all cited.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
