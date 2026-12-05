"""Export the three reviewed Kelpglass Shallows (2-2) painted cues via the pinned API.

Kind Robots pins these keepers in KELPGLASS_DELIVERY_ART (kind_robots#6601) and the
course draws them from the media host, falling back to code fills while they 404.
Default mode is a non-mutating export preflight. Write mode requires a recorded krea2
KEEP verdict for each exact existing source and explicit delivery approval. No new
ArtJobs, overwrites or visibility changes. Shares the Gen-2 backdrop export checks.
"""
from __future__ import annotations

import deliver_plumber_gen2_backdrops as base

LEDGERS = (base.ART / "KELPGLASS-SHALLOWS.yaml",)
APPROVAL = base.APPROVAL
ENDPOINT = base.ENDPOINT
# key -> (ledger subject key, runtime path, ArtJob id, ArtImage id); mirrors
# KELPGLASS_DELIVERY_ART in kind_robots utils/arcade/games/savePlumberArtDelivery.ts.
KELPGLASS = {
    "kelpglassKelp": ("kelpglass-glass-kelp", "tiles/kelpglass-glass-kelp", 80947, 285239),
    "kelpglassWreckPlanks": ("kelpglass-wreck-planks", "tiles/kelpglass-wreck-planks", 80948, 285240),
    "kelpglassAirBell": ("kelpglass-air-bell", "props/kelpglass-air-bell", 80949, 285241),
}


def runtime_path(key):
    return base.runtime_path(key, KELPGLASS)


def checked_keys(ledgers=LEDGERS, write=False, approval=""):
    return base.checked_keys(ledgers, write, approval, KELPGLASS)


def export_receipts(write, approval, ledgers=LEDGERS, **kwargs):
    return base.export_receipts(write, approval, ledgers, table=KELPGLASS, **kwargs)


def main(argv=None):
    return base.main(argv, table=KELPGLASS, ledgers=LEDGERS, description=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
