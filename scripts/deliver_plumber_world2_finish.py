"""Export the six reviewed Lighthouse Hush, Moonpool Locks and Tidal Drydock cues.

Covers the last World 2 (Tideglass Marina) course art without a delivery path:
Lighthouse Hush 2-h interior and Fresnel lens, Moonpool Locks 2-4 masonry and valve
wheel, Tidal Drydock 2-castle hull timbers and Hull Roll chamber. Kind Robots pins
them in LIGHTHOUSE_/MOONPOOL_/DRYDOCK_DELIVERY_ART and each course draws them from
the media host, falling back to code fills while they 404. Default mode is a
non-mutating export preflight. Write mode requires a recorded krea2 KEEP verdict for
each exact existing source and explicit delivery approval. No new ArtJobs,
overwrites or visibility changes. Shares the Gen-2 backdrop export checks.
"""
from __future__ import annotations

import deliver_plumber_gen2_backdrops as base

LEDGERS = (
    base.ART / "LIGHTHOUSE-HUSH.yaml",
    base.ART / "MOONPOOL-LOCKS.yaml",
    base.ART / "TIDAL-DRYDOCK.yaml",
)
APPROVAL = base.APPROVAL
ENDPOINT = base.ENDPOINT
# key -> (ledger subject key, runtime path, ArtJob id, ArtImage id); mirrors the
# LIGHTHOUSE_, MOONPOOL_ and DRYDOCK_DELIVERY_ART tables in kind_robots
# utils/arcade/games/savePlumberArtDelivery.ts.
COURSES = {
    "lighthouseInterior": ("lighthouse-hush-interior", "props/lighthouse-hush-interior", 81552, 286963),
    "lighthouseLens": ("lighthouse-fresnel-lens", "props/lighthouse-fresnel-lens", 81553, 286964),
    "moonpoolMasonry": ("moonpool-lock-masonry", "tiles/moonpool-lock-masonry", 81554, 286965),
    "moonpoolWheel": ("moonpool-lock-wheel", "props/moonpool-lock-wheel", 81555, 286966),
    "drydockHull": ("drydock-hull-timbers", "tiles/drydock-hull-timbers", 81594, 286971),
    "drydockRoll": ("drydock-hull-roll-interior", "props/drydock-hull-roll-interior", 81595, 286972),
}


def runtime_path(key):
    return base.runtime_path(key, COURSES)


def checked_keys(ledgers=LEDGERS, write=False, approval=""):
    return base.checked_keys(ledgers, write, approval, COURSES)


def export_receipts(write, approval, ledgers=LEDGERS, **kwargs):
    return base.export_receipts(write, approval, ledgers, table=COURSES, **kwargs)


def main(argv=None):
    return base.main(argv, table=COURSES, ledgers=LEDGERS, description=__doc__)


if __name__ == "__main__":
    raise SystemExit(main())
