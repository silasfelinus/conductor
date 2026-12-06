# Space Couch: review and delivery of 86 existing renders

The frozen roster in `art-review-t048.json` comes from six source ledgers.
It covers 57 consequence outcomes, 25 casino slots, two standard endings
and two wild-break redos. It is not an acceptance list.

From a trusted environment with the existing Kind Robots art credential,
use the existing exporter contact-sheet mode on each ledger (keep private
sheets in scratch, not git). Use the roster to identify the relevant subject
keys and ArtImage IDs. Inspect each actual image, then record explicit
keep/reject decisions in its original ledger. A new replacement image ID
must be reconciled in the roster; a DONE receipt alone never authorizes wiring.

```sh
python scripts/space_couch_art_review.py
python scripts/space_couch_art_review.py --approved-only
python -m unittest discover -s tests -p test_space_couch_art_review.py
```

The approved plan prints map additions for the three runtime dictionaries
under `utils/gameOfCaptains/` and separate static-ending export inputs.
Keep the existing viewer-access filter. Export static endings using
`scripts/export_round_art.py` with `--require-keep`, update the manifest
and flip the corresponding contract tests only after the approved assets
are actually delivered. Rejects must be rerolled or explicitly retired.

No private pixels or private URLs are included here. This inventory alone
does not close t-048 or count as visual curation.
