# Outcome retakes curation receipt (t-055, 2026-12-10 PT)

Ledger: `OUTCOME-RETAKES-2026-12-04.yaml` (ArtJobs 81163-81180, krea2, two takes per outcome).
Every take was downloaded full size and looked at, with zoomed crops of every background
figure. Bar: an animal face on every visible face, no lettering on any surface, and coherent
with the ROUND-12 keepers in kind_robots `public/shifting-lands/outcomes`.

Kept takes were exported with `scripts/export_shifting_lands_cards.py` (1344x768 webp) to
`public/shifting-lands/outcomes/<outcome>.webp` and added to `BESPOKE_OUTCOMES` in
`utils/shiftingLands/sceneArt.ts` (kind_robots PR #7082).

| Outcome (success) | Kept | Rejected and why |
| --- | --- | --- |
| a-padlock-on-the-well-lid / break-the-lid-open | 286275 | 286276: the donkey father came back a bearded human man |
| one-too-many-aboard / question-the-pilots-count | none | 286277: bearded human on the bench, human legs behind; 286278: human figures behind the bench |
| six-tally-sticks / point-out-the-false-notches | none | 286279, 286280: the bull foreman came back a bearded human man |
| the-creditors-ledger / stare-him-down | 286282 | 286281: fine, but the other take has the clearer beaver face |
| the-noon-water-line / look-at-the-ox | none | 286283, 286284: the tortoise keeper came back an old human man wearing a shell |
| the-notice-on-the-post / ask-the-ferry-hand-why | 286286 | 286285: a human man at the right edge |
| the-notice-on-the-post / tear-down-the-notice | none | 286287, 286288: bearded humans on the ferry and on the bank |
| the-short-ration-line / check-the-ledger-against-the-pot | none | 286289: shadowy human-faced men among the tents; 286290: grey snoutless human-shaped faces under hats among the tents |
| trial-cave / scout | 286291 | 286292: near-identical; 286291 frames the gap more clearly |

Note on trial-cave / scout: the ape guardian named in the prompt is absent in both takes. The
plate shows the glowing gap between the two plain stones, the fallen ropes and the three crow
judges, which carries the success text ("use that gap to break the binding without drawing a
blade"), so it is kept rather than risk a fourth human-drift round on a primate.

## Rerolls (`OUTCOME-REROLLS-2026-12-10.yaml`)

The five outcomes with no keeper were rerolled the same day (ArtJobs 82164-82173, then
82180-82181 for a second tally-stick pair). Every prompt now counts its figures and says the
background is empty, the bull is pulled back with a whole bovine head spelled out, and the
tortoise is described as a reptile. All five now have a keeper, exported to kind_robots and
listed in `BESPOKE_OUTCOMES` on the same PR.

| Outcome (success) | Kept | Rejected and why |
| --- | --- | --- |
| one-too-many-aboard / question-the-pilots-count | 288462 | 288463: fine, but the kept take's load stripe reads lower on the hull |
| six-tally-sticks / point-out-the-false-notches | 288473 | 288464, 288465: a human man in the foreground; 288472: clean, but the foreman lost his horns and reads as a bear |
| the-noon-water-line / look-at-the-ox | 288467 | 288466: hatching on the corner rock reads as the letters LL |
| the-notice-on-the-post / tear-down-the-notice | 288468 | 288469: a telegraph pole on the skyline, an extra seated figure and no kit |
| the-short-ration-line / check-the-ledger-against-the-pot | 288471 | 288470: fine, but the kept take has the three rabbits and the goat as briefed |

All nine retaken success outcomes now ship their own painting.
