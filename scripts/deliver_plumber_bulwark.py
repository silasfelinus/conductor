"""Export the four reviewed Barnacle Bulwark (2-f) painted cues via the pinned API.

Kind Robots pins these keepers in BULWARK_DELIVERY_ART (kind_robots#6676) and the
course draws them from the media host, falling back to code fills while they 404.
Default mode is a non-mutating export preflight. Write mode requires a recorded krea2
KEEP verdict for each exact existing source and explicit delivery approval. No new
ArtJobs, overwrites or visibility changes. Shares the Gen-2 backdrop export checks.
"""
from __future__ import annotations

import deliver_plumber_gen2_backdrops as base

LEDGERS = (base.ART / "BARNACLE-BULWARK.yaml",)
APPROVAL = base.APPROVAL
ENDPOINT = base.ENDPOINT
# key -> (ledger subject key, runtime path, ArtJob id, ArtImage id); mirrors
# BULWARK_DELIVERY_ART in kind_robots utils/arcade/games/savePlumberArtDelivery.ts.
BULWARK = {
    "bulwarkInterior": ("bulwark-interior", "props/bulwark-interior", 81556, 286967),
    "bulwarkBarnacleHolds": ("bulwark-barnacle-holds", "props/bulwark-barnacle-holds", 81557, 286968),
    "bosunBrineIdle": ("bosun-brine-idle", "bosses/bosun-brine-idle", 81558, 286969),
    "bosunBrineTell": ("bosun-brine-tell", "bosses/bosun-brine-tell", 81559, 286970),
}


def runtime_path(key):
    return base.runtime_path(key, BULWARK)


def checked_keys(ledgers=LEDGERS, write=False, approval=""):
    return base.checked_keys(ledgers, write, approval, BULWARK)


def export_receipts(write, approval, ledgers=LEDGERS, **kwargs):
    return base.export_receipts(write, approval, ledgers, table=BULWARK, **kwargs)


def main(argv=None):
    return base.main(argv, table=BULWARK, ledgers=LEDGERS, description=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
