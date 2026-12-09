"""Read-only preflight of the nine pinned Lantern Orchard delivery candidates.

No production writes, new ArtJobs, curation decisions or visibility changes.
A would-write receipt is not delivery. Only matching live WebP hashes prove
installation.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import deliver_plumber_gen2_backdrops as base

LEDGERS = (base.ART / "LANTERN-ORCHARD-ROUND-1.yaml",)
COURSES = {
    "ciderHouseInterior": ("cider-house-interior", "props/cider-house-interior", 81945, 288164),
    "pressroomInterior": ("pressroom-keep-interior", "props/pressroom-keep-interior", 81946, 288165),
    "pulpjawIdle": ("old-pulpjaw-idle", "bosses/old-pulpjaw-idle", 81947, 288166),
    "pulpjawTell": ("old-pulpjaw-tell", "bosses/old-pulpjaw-tell", 81948, 288167),
    "windfallStorm": ("windfall-ridge-storm", "props/windfall-ridge-storm", 81949, 288168),
    "windfallCart": ("windfall-fruit-cart", "props/windfall-fruit-cart", 81950, 288169),
    "carryLantern": ("carry-lantern", "props/carry-lantern", 81951, 288170),
    "rootcellarRoots": ("rootcellar-roots", "tiles/rootcellar-roots", 81952, 288171),
    "canopyPlanks": ("canopy-treehouse-planks", "tiles/canopy-treehouse-planks", 81953, 288172),
}


def preflight(ledgers=LEDGERS, **kwargs):
    return base.export_receipts(False, "", ledgers, table=COURSES, **kwargs)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args(argv)
    if not os.environ.get("KR_API_TOKEN"):
        print("Art delivery credential unavailable.")
        return 2
    try:
        report = preflight()
    except ValueError as exc:
        print(str(exc))
        return 2
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True))
    return 0 if report["preflightOk"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
