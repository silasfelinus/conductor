"""Audit or install the five exact reviewed Parade Street originals.

Automatic execution is read-only. Installation requires explicit delivery
approval, recorded KEEP verdicts, and a fresh safe preflight. The shared
exporter never replaces an existing different file.
"""
from pathlib import Path

import deliver_plumber_gen2_backdrops as base

LEDGER = base.ROOT / "projects/save-the-plumber/art/PARADE-STREET.yaml"
COURSES = {
    "paradeFloatHull": ("parade-float-hull", "props/parade-float-hull", 82858, 289113),
    "paradeBandstandHull": ("parade-bandstand-hull", "props/parade-bandstand-hull", 82859, 289114),
    "paradeBalloonHull": ("parade-balloon-hull", "props/parade-balloon-hull", 82860, 289115),
    "paradeStiltUpper": ("parade-stilt-walker-upper", "props/parade-stilt-walker-upper", 82861, 289116),
    "paradeInterior": ("parade-interior-panel", "props/parade-interior-panel", 82862, 289117),
}


def deliver(write, approval, ledger=LEDGER, **kwargs):
    if write:
        base.checked_keys([ledger], True, approval, COURSES)
    report = base.export_receipts(False, "", [ledger], table=COURSES, **kwargs)
    if not write or not report["preflightOk"] or report["complete"]:
        return report
    return base.export_receipts(True, approval, [ledger], table=COURSES, **kwargs)


def main():
    import argparse
    import json
    import os

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()
    if not os.environ.get("KR_API_TOKEN"):
        print("Art delivery credential unavailable.")
        return 2
    report = deliver(args.write, os.environ.get("DELIVERY_APPROVAL", ""))
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True))
    return 0 if report["complete" if args.write else "preflightOk"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
