"""Install only the nine owner-authorized Lantern Orchard originals.

The approval receipt is specific to these existing job/image pairs. A fresh
read-only preflight must succeed before the existing no-overwrite delivery
endpoint is called. The exporter independently verifies served WebP hashes.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import audit_plumber_lantern_delivery as audit
import deliver_plumber_gen2_backdrops as base

RECEIPT = base.ART / "approvals/2026-12-08-lantern-orchard.json"
EXPECTED = {
    "approved_by": "silasfelinus",
    "approved_at": "2026-12-08 PT",
    "approval": base.APPROVAL,
    "source": "ChatGPT Save the Plumber conversation: owner replied 'Yes, approved. keep going' to explicit installation question for ArtJobs 81945-81953.",
    "scope": "Install exactly nine existing Lantern Orchard originals; no overwrite, new renders, ArtImage privacy changes or public launch.",
    "review_basis": "Owner selected exact existing candidates for delivery after trusted-main original canvas acceptance 48224640461 (27 captures); not a claim of human visual inspection.",
    "assets": [
        {"key": key, "job": job, "image": image,
         "path": base.runtime_path(key, audit.COURSES)}
        for key, (_, _, job, image) in audit.COURSES.items()
    ],
}


def check_receipt(path=RECEIPT):
    if json.loads(Path(path).read_text(encoding="utf-8")) != EXPECTED:
        raise ValueError("Owner approval does not match the exact nine originals.")
    base.checked_keys(audit.LEDGERS, True, base.APPROVAL, audit.COURSES)


def install(path=RECEIPT, **kwargs):
    check_receipt(path)
    preflight = audit.preflight(**kwargs)
    if not preflight["preflightOk"]:
        return preflight
    if preflight["complete"]:
        return preflight
    return base.export_receipts(
        True, base.APPROVAL, audit.LEDGERS, table=audit.COURSES, **kwargs
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    if args.check:
        check_receipt()
        return 0
    if not args.report or not os.environ.get("KR_API_TOKEN"):
        parser.error("A report path and existing delivery credential are required.")
    report = install()
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True))
    return 0 if report["complete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
