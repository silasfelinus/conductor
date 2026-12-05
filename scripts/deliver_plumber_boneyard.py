"""Export the reviewed Glassboat Boneyard (2-3) hull planks tile via the pinned API.

Kind Robots pins this keeper in BONEYARD_DELIVERY_ART (kind_robots#6599) and the
course draws it from the media host, falling back to a code fill while it 404s. Only
the hull planks were kept; the nest wicker and ghost hull redos stay unpinned.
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
