#!/usr/bin/env python3
"""Export per-style KEEP/REDO counts from the Shifting Desks art rounds (t-052).

Reads every art/ROUND-*.yaml, keeps the latest row per destination (a later round
wins, as ART-READINESS-2026-11-12.md counts them), reads the style from the
target path (styles/<style>/...; anything else is Classic) and counts the rows
whose verdict starts with keep or redo. Rows without a verdict are unreviewed.

kind_robots utils/scripts/verifyShiftingDesksArtStyles.test.ts reads the output
and fails when an available style has more than half its reviewed renders REDO,
or a suspended style has none.

Usage:
  python3 projects/shifting-desks/art/export_style_verdicts.py            # print
  python3 projects/shifting-desks/art/export_style_verdicts.py --write \\
      ../kind_robots/utils/shiftingDesks/artStyleVerdicts.json
"""
import glob
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
STYLE_RE = re.compile(r"styles/([a-z0-9-]+)/")


def round_number(path):
    return int(re.search(r"ROUND-(\d+)", path).group(1))


def verdict_kind(value):
    word = re.match(r"\s*([a-zA-Z]+)", str(value or ""))
    kind = word.group(1).lower() if word else ""
    return kind if kind in ("keep", "redo") else None


def style_counts():
    latest = {}
    for path in sorted(glob.glob(os.path.join(HERE, "ROUND-*.yaml")), key=round_number):
        with open(path) as handle:
            ledger = yaml.safe_load(handle) or {}
        for row in ledger.get("subjects") or []:
            target = row.get("target_path") or row.get("media_url") or ""
            if not target:
                continue
            latest[target] = row.get("verdict")
    counts = {}
    for target, verdict in sorted(latest.items()):
        match = STYLE_RE.search(target)
        style = match.group(1) if match else "classic"
        entry = counts.setdefault(style, {"keep": 0, "redo": 0})
        kind = verdict_kind(verdict)
        if kind:
            entry[kind] += 1
    return counts


def main(argv):
    payload = {
        "source": "conductor projects/shifting-desks/art/ROUND-*.yaml, latest row per destination; "
        "regenerate with projects/shifting-desks/art/export_style_verdicts.py --write",
        "styles": style_counts(),
    }
    text = json.dumps(payload, indent=2) + "\n"
    if len(argv) >= 2 and argv[0] == "--write":
        with open(argv[1], "w") as handle:
            handle.write(text)
        print(f"wrote {argv[1]}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main(sys.argv[1:])
