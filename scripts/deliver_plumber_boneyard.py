"""Export the three reviewed Glassboat Boneyard (2-3) tiles via the pinned API.

Kind Robots pins these keepers in BONEYARD_DELIVERY_ART (kind_robots#6599 for the
hull planks; the nest wicker and ghost hull redos, kept 2026-12-07 PT, land on the
original nest and ghost hull runtime slots). The course draws them from the media
host, falling back to code fills while they 404. The rejected first renders
80991/80992 are never sources.
Default mode is a non-mutating export preflight. Write mode requires a recorded krea2
KEEP verdict for the exact existing source and explicit delivery approval. No new
ArtJobs, overwrites or visibility changes. Shares the Gen-2 backdrop export checks.
"""
from __future__ import annotations

import deliver_plumber_gen2_backdrops as base

LEDGERS = (base.ART / "GLASSBOAT-BONEYARD.yaml",)
APPROVAL = base.APPROVAL
ENDPOINT = base.ENDPOINT
# key -> (ledger subject key, runtime path, ArtJob id, ArtImage id); mirrors
# BONEYARD_DELIVERY_ART in kind_robots utils/arcade/games/savePlumberArtDelivery.ts.
BONEYARD = {
    "boneyardHull": ("boneyard-hull-planks", "tiles/boneyard-hull-planks", 80990, 285736),
    "boneyardNest": ("boneyard-nest-wicker-redo", "tiles/boneyard-nest-wicker", 81362, 286618),
    "boneyardGhostHull": ("boneyard-ghost-hull-redo", "tiles/boneyard-ghost-hull", 81363, 286619),
}


def runtime_path(key):
    return base.runtime_path(key, BONEYARD)


def checked_keys(ledgers=LEDGERS, write=False, approval=""):
    return base.checked_keys(ledgers, write, approval, BONEYARD)


def export_receipts(write, approval, ledgers=LEDGERS, **kwargs):
    return base.export_receipts(write, approval, ledgers, table=BONEYARD, **kwargs)


def main(argv=None):
    return base.main(argv, table=BONEYARD, ledgers=LEDGERS, description=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
