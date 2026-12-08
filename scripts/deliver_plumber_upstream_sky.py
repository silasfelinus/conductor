"""Export the reviewed Upstream Sky special-zone plate via the pinned API.

Kind Robots paints the secret Upstream Sky overworld map (the zone 2-h's lantern
roof spouts into) from UPSTREAM_SKY_DELIVERY_ART.upstreamSky, but the plate was
never written to the media host, so the map 404s and falls back to a code-drawn
sky. Default mode is a non-mutating export preflight. Write mode requires the
recorded krea2 KEEP verdict for the exact existing source and explicit delivery
approval. No new ArtJobs, overwrites or visibility changes. Shares the Gen-2
backdrop export checks.
"""
from __future__ import annotations

import deliver_plumber_gen2_backdrops as base

LEDGERS = (base.ART / "GEN2-ROUND-1.yaml",)
APPROVAL = base.APPROVAL
ENDPOINT = base.ENDPOINT
# key -> (ledger subject key, runtime path, ArtJob id, ArtImage id); mirrors
# UPSTREAM_SKY_DELIVERY_ART in kind_robots utils/arcade/games/savePlumberArtDelivery.ts.
PLATES = {
    "upstreamSky": ("gen2-type-upstream-sky", "level-types/upstream-sky", 43441, 251350),
}


def runtime_path(key):
    return base.runtime_path(key, PLATES)


def checked_keys(ledgers=LEDGERS, write=False, approval=""):
    return base.checked_keys(ledgers, write, approval, PLATES)


def export_receipts(write, approval, ledgers=LEDGERS, **kwargs):
    return base.export_receipts(write, approval, ledgers, table=PLATES, **kwargs)


def main(argv=None):
    return base.main(argv, table=PLATES, ledgers=LEDGERS, description=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
