# Memory Dungeon: post-render reconciliation (2026-12-03 PT)

This is the acceptance index for the existing roadmap, not a new task queue. It supersedes the stale "only art remains" estimate in HANDOFF-2026-11-20.md. Preserve the original 12-world scope and all stable task IDs. The user asked to reconcile, not to cut content. Master issue [#4136](https://github.com/silasfelinus/kind_robots/issues/4136) is open again. See [audit comment](https://github.com/silasfelinus/kind_robots/issues/4136#issuecomment-7404082957).

## Source-backed completed implementation

- PRs kind_robots#5405–5408: 12 authored 64-site overworlds (768 sites), 12 linked dungeons, six-panel opening, 32 core ending texts and reachable routes, later scene/choice/room/ending plate paths and runtime fallback. The November 20 handoff records passing Memory tests, including LateDungeons and FinaleCollision; no fresh execution claimed here.
- PR #5253: e08 earned exit and cross-world consequence; both council branches and three Furnace endings. #5406: e09 remaining 42 sites authored with Rowan as lead, Pip companion.
- Parts 4–7 contain 678 + 1215 + 360 + 834 = 3,087 distinct request/job/destination triples, all request statuses done; **submission only**, no attached ArtImage receipt implied. Seven formerly pending Furnace jobs now have IDs. Runtime attempts scene plates without the old delivered manifest; that manifest still has 89 paths (2026-11-20 07:47 UTC).
- Prior 752-job audit is not the full-batch audit. Do not re-enqueue already submitted work.

## Finite remaining work, in independent lanes

| Lane / existing task | Concrete acceptance and current evidence |
| --- | --- |
| **t-033, t-045: collectible realm decks** | Missing runtime: kind_robots `utils/memoryDungeon/realmGallery.ts` only defines WORLD_ONE_GALLERY; `stores/helpers/memoryDungeonDeckSource.ts` rejects realmId !== 1; `stores/memoryWorldStore.ts` unlocks/checks only 1; `components/memory-dungeon/deck-selector.vue` only offers Briar. Implement 12 registries of 30 distinct local + 2 linked faces, earned unlocks, persistent selection, replay and accessibility. Reuse appropriate distinct generated faces from old ledgers and delivered scene plates where they meet the gallery contract, then commission only uncovered faces. 352 later-realm registry slots outstanding, not 352 proven missing renders. Verify all 384 face bindings and earned unlocks. Independent of post-render audit. |
| **t-068: main-game standard** | Reading comfort already merged (increment recorded in t-068); current launcher still says browser-local saves and does not offer complete title/settings/scrapbook controls. Finish original audio/music/SFX and volume, reset confirmation, title/in-game settings access, unified persistent scrapbook (endings, characters, art, run histories). Check 12+ achievements and generated icons against completed t-069 rather than recreate. t-081 is the explicitly nonblocking shared save/quest iteration; do not add a second adoption task. Fixed Rowan identity is established canon: do not rewrite the protagonist for generic customization; identify any applicable light customization requirement without breaking story. |
| **t-023, t-064, t-037: narrative state** | Confirmed missing: chronicle.ts COLLECTIBLE_PHOTO_IDS excludes e09–e12 even though overworldEventCatalog.ts attaches photo IDs to later sites; the collision journal sync functions only recover campaign progress. Implement the eight missing finale photo pickups, replay-validated restore, and spoiler gates for all 24 active beats. Verify current-version saves, optional Earth letter/Last Train runtime bindings and cross-world consequences. `earthLetterBinding.ts` projects two already-playable decisions; this is not proof of Last Train end-to-end binding. Repair only demonstrated missing paths. Preserve Char/Scylla fallback, Rowan/Vesper POV and finale consequences. e10 stage still says “Morrow needs Pip's completed forest crossing”; fix stale lead-facing copy within this pass. |
| **t-029, t-007, t-008, t-010, t-051: gameplay quality** | Audit live enemy/item/unlock economy, companion progression, rescue objective/board mutation/larger combat, authored puzzles and Briar pacing. Existing spatial combat and house/dungeon routes are real; finish concrete unmet requirements, do not build a second procedural three-floor campaign. Test current version of the intended overworld game. |
| **t-075, t-076, t-013, t-030, t-035, t-040: rendered art** | Verify exact job identity and attached ArtImage IDs for Parts 4–7; repair failed/missing required renders, not blanket resubmit. Earlier House maps, card backs, photos, portraits, enemies and gallery faces are separate coverage families; check receipts/bindings. Refresh deliveredEventArt.json via existing command where accessible; missing manual URL/visual inspection alone is nonblocking under Nov 26–27 standard if concrete render receipts and bindings exist and no affirmative defect. |
| **t-031, t-036, t-046, t-063, t-080: acceptance/closeout** | Run current automated campaign, gallery, save/reload, finale, art and layout contracts; full-route adversarial tests across all 12 worlds, Classic regressions, early and late dungeons, all 32 endings. Fix high/material defects. Actual rendered phone/tablet/desktop/XL checks and representative art spot checks when accessible; unavailable live observations recorded as handoff notes, not human tasks. Then close each original scope with receipts and set playtest/normal; flag and close #4136. |

## Reconciliation of every previously nonterminal task (46)

Do not dispatch these as independent rebuilds of the same game. Close only when evidence satisfies the original applicable scope; preserve history. No task is marked done solely from this review.

| IDs | Disposition |
| --- | --- |
| t-001, t-004, t-005, t-011, t-012 | Superseded three-floor architecture: inspect current authored-world runtime, retain applicable seeded replay, intro/Classic, room variety and save/defeat acceptance in t-031 and t-068. No second legacy procedural campaign. Verify remaining requirements before retiring these IDs. |
| t-007, t-008, t-010, t-029, t-051 | Actual gameplay/economy/puzzle/pacing audit; see lane above. |
| t-014, t-015, t-019 | Existing automated and visual acceptance; five concept studies already authored, no new mockups unless a concrete runtime defect. Retire duplicate QA after evidence in t-031/t-080. |
| t-009, t-024, t-025, t-026, t-027, t-037, t-038, t-064 | Current 12-world campaign implemented, not old four-act or 16-world pitch. Check original still-applicable story, companion, choice and consequence requirements against actual registry and routes. Consolidate proof in t-031/t-037; t-064 is the specific remaining binding check. |
| t-023 | 24 playable photo beats, chronological/spoiler-safe journal; verify pickup coverage, not legacy 32 active beats. |
| t-028, t-047, t-057, t-077, t-078, t-079 | Source implementation shipped Nov 20; only remaining applicable art/QA per handoff. Do not re-author e09–e12, dungeons, prologue or endings. Keep until render/coverage/automated QA receipt links satisfy each original scope. |
| t-044, t-055 | e08 map, POV and earned exit are implemented (#4989/#5112/#5114/#5253). Remaining artwork, gallery and end-to-end QA in t-045/t-076/t-046. |
| t-013, t-030, t-035, t-040, t-075, t-076 | Original art coverage. Evidence in t-080 and associated ledgers; retain specific portrait, map, card and outcome requirements. |
| t-033, t-045 | Later realm collectible faces and playable unlock/deck integration are genuinely missing. |
| t-031, t-036, t-046, t-063 | Use one full-game automated acceptance pass, retain distinct world/interaction requirements; no manual-only gate. |
| t-039 | Historical Playbook Forge backlog: re-run relevant prompt checks against actual 12-world game. Do not expand toward obsolete 16-world/1600-encounter planning quota; existing 12-world intended content remains the production bar. |
| t-068 | Main-game standard, concrete remaining features listed above. |
| t-080 | Reconciliation, full-batch receipts, final checks and handoff; stays open until genuine finite work done. |
| t-081 | Explicit nonblocking playtest iteration: shared saves and daily/weekly/evergreen quests. |

## Evidence limitations

The local runtime has no KR_API_TOKEN and DNS to kindrobots.org failed. The GitHub connector verified source and ledger text, not live renders or the deployed game. The read-only Actions full-batch audit will count exact ArtJob identity and concrete ArtImage receipts separately from delivery. It never creates jobs or modifies production. Manual visual/live checks alone are not grounds to delay closure when the November 27 standard is otherwise met.
