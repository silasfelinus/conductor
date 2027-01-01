# Timeline of Everything: listing integrity assessment (2027-01-01 PT)

Owner request: assess the project and systematically check every listing for errors. This is a
post-playtest quality pass, not expansion or launch. Earlier t-008/t-016 certified structural
checks and a second Wikipedia read; their third-read sample of 120 found 4 contradictions
and 18 entries needing some change. Do not interpret those earlier receipts as zero defects.

## Snapshot and actual checks

Read all 13 JSON fixtures imported by `utils/timelineOfEverything/events.ts` at
kind_robots commit [0fa04e45](https://github.com/silasfelinus/kind_robots/tree/0fa04e45e09ff2196ad1d4a243b787cb663cf63f/utils/timelineOfEverything/fixtures)
(dataset 2.20.0). Every file parsed as JSON; 5,034 real records; no fake events included.
Compared all records programmatically by the fields below, not a sample. This is **not**
a third Wikipedia reading, a live browser audit, a URL reachability test or a visual image check.

| Fixture | Real records | Viewed image status | Unresolved image status |
| --- | ---: | ---: | ---: |
| animals-v1.json | 350 | 349 | 1 |
| borders-v1.json | 100 | 100 | 0 |
| conflicts-v1.json | 350 | 350 | 0 |
| countries-v1.json | 206 | 206 | 0 |
| culture-v1.json | 457 | 455 | 2 |
| deep-time-v1.json | 162 | 162 | 0 |
| disasters-v1.json | 292 | 292 | 0 |
| discoveries-v1.json | 401 | 401 | 0 |
| migration-v1.json | 295 | 295 | 0 |
| people-v1.json | 928 | 918 | 10 |
| pilot-v1.json | 35 | 32 | 3 |
| society-v1.json | 138 | 138 | 0 |
| states-v1.json | 1320 | 1318 | 2 |
| Total | 5034 | 5016 | 18 |

- 0 exact duplicate IDs, title strings (case/whitespace normalized), title/time/place
  fingerprints, summary strings or caption strings. Semantic duplication is not ruled out.
- 0 reversed ranges or future start/end values; 0 out-of-range point, representative-point
  or supplied geometry coordinates; 0 point records without a point or geometry. Actual place
  accuracy and historical outlines remain source-dependent.
- 0 missing core text, category, region or place labels; all 5,034 have positive integer
  Wikipedia revision IDs on every source and more-info matching one listed source URL.
  0 revision IDs associated with different article URLs in this snapshot. This verifies
  metadata, not that the revision exists or supports the claims.
- 0 debated/contested confidence records missing a dispute note; 1,426 records have dispute
  notes. Review metadata says no pending decisions, but does not show per-claim evidence.
- 1,413 ISO date fields examined; no invalid calendar date and no day/month-precision
  start mismatch greater than half a day. 1,616 simple day labels compared with sort keys;
  two differ by six/eight days because the stored original date is Julian, while the sort
  key is proleptic Gregorian (SN 1054 and Ibn Khaldun). The card currently prints the
  date without a calendar label. 315 day-precision records omit a single ISO date,
  including intervals; investigate rather than automatically manufacturing one.
- 1,391 simple year labels compared to sort year, no mismatch. 0 viewed-image records
  missing the expected recorded credit, alt, subject note, page or applicable license URL.
  145 groups reuse a Commons file (296 records); reuse may be legitimate but must be
  checked for subject fit. 18 image records not marked viewed (16 missing, one rejected,
  one rights unresolved); status alone says nothing about render success.
- Coverage: Asia 1,686; Europe 1,419; North America 779; Africa 736; South America 356;
  Oceania 321; Antarctica 28. Regions overlap, so these counts are not additive.
  Previous report's gaps (including 119 missing Cliopatria names) remain separate from
  correctness of existing listings.

## Confirmed findings and risk queue

1. Ibn Khaldun's birth card reads as though his principal work will be written six months
   after his birth. Wikipedia puts the work in 1377, decades later. Fix the ambiguous
   phrasing and date-anchor the later accomplishment; see
   [Ibn Khaldun](https://en.wikipedia.org/wiki/Ibn_Khaldun) and
   [Muqaddimah](https://en.wikipedia.org/wiki/Muqaddimah). Hachiko's sampled date range
   and waiting claim agree with its live Wikipedia article. The exact historical revisions
   were not retrieved in this initial spot check.
2. Two historical-calendar labels need explicit calendar context, not a change to the
   internally correct Gregorian sort keys. The UI's card exposes the live article but
   not the exact recorded revision. Add a usable checked-revision link without replacing the
   live more-info link.
3. Image exceptions by stable ID (not necessarily factual errors):
   - `toe-marjan-lion` (missing)
   - `toe-rabinal-achi` (missing)
   - `toe-dance-of-the-forty-one` (missing)
   - `toe-maria-trinidad-sanchez` (missing)
   - `toe-jean-rhys-born` (missing)
   - `toe-serafina-davalos` (missing)
   - `toe-mary-golda-ross-born` (missing)
   - `toe-louise-bennett-coverley-born` (missing)
   - `toe-emahoy-tsege-mariam-gebru-born` (missing)
   - `toe-alice-lenshina` (missing)
   - `toe-ros-serey-sothea` (missing)
   - `toe-w-arthur-lewis` (missing)
   - `toe-emily-kame-kngwarreye` (missing)
   - `toe-great-oxidation` (missing)
   - `toe-cascadia` (rejected)
   - `toe-adwa` (rights-unresolved)
   - `toe-taifa-of-tejada` (missing)
   - `toe-awas-tingni` (missing)
4. Prioritize review of all 1,244 captions containing first/only/never/every/all/oldest/
   largest/greatest/last, and 50 containing quotation marks; these are flags, not confirmed
   defects. Verify captions as well as summaries; humor doesn't excuse contradictions.
5. Current image card can omit art entirely on failure. Verify a truthful, accessible
   fallback and check actual Commons thumbnail/full delivery and local archive existence.
   No misleading replacement art; any unresolved license stays unserved.

## Per-ID review protocol and finish criteria

- Freeze the scope by stable ID at the snapshot above; if main changes, reconcile additions,
  deletions and aliases explicitly before closing. Treat fake-news data separately.
- For each real ID, a reviewer reads the exact cited English Wikipedia revision (verify
  article/revision pairing and redirects; inspect live article for later corrections), comparing
  title, summary, caption, date/time, uncertainty, location/pin/route, categories and region.
  Record ID, reviewed revision(s), date, claim-specific evidence location, disposition (pass,
  corrected, disputed-with-neutral-context, unresolved), and correction PR when applicable.
  Correct unsupported or misleading claims rather than merely adding a generic checked label.
  Where a revision cannot be read or evidence is insufficient, record unresolved, not pass;
  resolve or report the remaining uncertainty explicitly. No owner fact-checking assignment.
- Work in disjoint deterministic batches of at most 100 stable IDs, writing review receipts
  in compact machine-readable form, never just a percentage; finish a batch only after
  every listed ID has a disposition and eligible corrections merge. Maintain cumulative
  coverage and error counts, distinguish formatting flags from verified contradictions.
- For media, verify actual thumbnail/full rendering or archived preview, image subject and
  date/context, license/credit, alt, and provenance. Check appropriate alternatives, rather
  than falsely representing a modern image as historical. Preserve rights restrictions.
- Re-run the existing `scripts/timeline_gap_report.ts` and schema checks; independently
  verify the listing/selection and map presentation across date ranges and viewport sizes.
  A final stratified recheck must report its sample size, actual error count, and unresolved
  ledger. No assertion of perfect historic truth or public release without approval.

## Workstream division

Six source-review tasks cover exactly 547 + 1,626 + 928 + 642 + 858 + 433 = 5,034
snapshot IDs. A separate image task spans those IDs, an immediate remediation task handles
the confirmed findings, and final reconciliation checks coverage and actual application display.
No paid generation, production writes, or deployment.
