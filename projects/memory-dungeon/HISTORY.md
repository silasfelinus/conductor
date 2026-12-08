# memory-dungeon — task history archive

Full `note:` prose for completed memory-dungeon tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Optional scope feedback on story and complexity

<!-- note:begin t-002 -->
FOR SILAS: nonblocking opportunity to steer The Forgotten Depths' setting, recurring cast and weapon geometry. Continue reversible work immediately; do not require approval as a prerequisite. This is not production deploy/public release approval.
2026-11-21 PT gate-triage re-check: this optional, non-blocking request for story/complexity steering has been answered by Silas's later standing direction in CONTROL.md (2026-10-23 PT 16-overworld canon and build order; 2026-10-30 PT twelve- overworld production cap, e07/e08 Vesper/horror direction and reimaginer/Char canon). No outstanding human question remains, so the gate is closed as answered rather than re- stamped. Any future steering arrives through CONTROL.md; approved_by_human left unset.
<!-- note:end t-002 -->

## t-006 — Spatial weapon combat specification and shape-playtest prototype

<!-- note:begin t-006 -->
Use COMBAT-PATTERNS.md. Test targetable two-cell vertical sword, three-cell diagonal hammer, cross and precision tools on 4x4, 4x6 and 6x6 boards. Define reveal-vs-match-vs-damage, cooldown and Focus costs, edge clipping/rotation, enemy intent and accessibility. Validate that a wider reveal isn't always optimal and that memory placement remains the deciding skill. Build pure engine plus adversarial tests before visual polish.

Pure engine and adversarial contract merged in kind_robots#4047 (utils/memoryDungeon/combat.ts, verifyMemoryDungeonCombat.test.ts, wired into contract shard 4). Twinblade, Hammer, Spear, Staff, Lantern and Rapier masks with rotation, bullseyes and no silent clipping; Focus, cooldowns, 2-pair strike cap, Guard, stagger, telegraphed tempo and redeal. 200-seed simulations on 4x4/4x6/6x6: memory wins 100%, 60% memory 86-100%, blind 0-6%, wide-shape spray 37%/6%/0%; aiming shapes at remembered pairs is fastest. Twinblade no-pair Guard broke the economy and is now earned by a hit. Results and the accessibility contract for t-007 are in COMBAT-PATTERNS.md.
<!-- note:end t-006 -->

## t-016 — Build bullseye sweet spots and solver-verified minefield challenge floors

<!-- note:begin t-016 -->
Implement visible sweet-spot cell(s) per weapon mask: a correctly remembered match at the bullseye earns crit/stun/guard effect, not automatic matching. Prototype rare 8x8/10x10 Minesweeper-like challenge rooms with clue numbers, flags, hazard-safe route goals, zoomable bounded grid, and exact disarm footprints. Require an algorithmic no-mandatory-guess solvability check across seeds, fair recoverable failure, and full keyboard/screen-reader support. See COMBAT-PATTERNS.md. Integrate after spatial rules proven.

Engine half merged in kind_robots#4050 (guess-free 8x8/10x10 floors, provenCells hints, exact disarms); bullseye crits live in combat.ts. Floor UI next.

Engine merged in kind_robots#4050 (utils/memoryDungeon/minefield.ts): seeded 8x8/10x10 floors kept only when a deduction solver clears them with no forced guess (40-46% of draws redrawn), recoverable missteps, exact one-cell disarms, provenCells hints from visible state, leak-free screen-reader text. Bullseye crits are live in combat.ts (+2 on a sweet-spot pair). Remaining for done: the floor UI (zoomable bounded grid, keyboard map) and a site on the map that opens it.

Built the playable Minefield Archive UI as an optional side chamber of Briar Three Quiet Stones (2,7), unlocked after solving the existing leaf-leaf-sun puzzle. Includes the proven guess-free engine's 8x8 and later 10x10 floors, exact-cell disarms, clue-preserving flags, paid non-leaking lantern hints, zoomable one-screen game-board, touch and keyboard navigation, deterministic replay/safe save migration, once-only rewards and new tests. Kind Robots PR follows; hold for CI, merge and final review. Artwork render acceptance stays separate.

Completed and merged playable minefield archive t-016 in Kind Robots PR #4197 at squash commit 9a1c0a09224443dd6dfff306a79e4c88befc55f1; all 14 required workflows green, including TypeScript, full contract tests and changed-file Prettier. Three Quiet Stones at 2,7 now opens 8x8 and later 10x10 solver-verified no-mandatory-guess archive floors, with touch/keyboard tools, zoom, exact cell disarms, non-leaking lantern hints, recoverable failure, versioned move-replay save/resume and once-only progression rewards. Existing rune quest, Briar save IDs, main exploration, Dark Briar and Classic remain intact. Browser device-width visual checks and image delivery still require separate acceptance; final game release and human gate remain closed.
<!-- note:end t-016 -->

## t-017 — Define fixed fantasy overworld coordinate contract and modular lore boundaries

<!-- note:begin t-017 -->
WORLD-AND-EXPLORATION.md is authoritative over initial linear-rooms pitch. Define geographically stable coordinates, terrain and fog, discoverable site IDs, portal ancestry, terrain-rune sequence rules, overworld-vs-combat state machine, geography-safe procedural expansions, and future worldbuilder interoperability. World name/cosmology/cast are deliberately not fixed: this is a special dungeon in a not-yet-created original comic fantasy universe.

Completed fixed starter-region geography and world/character/run/Chronicle design deliverable in projects/memory-dungeon/STARTER-REGION-DESIGN.md. Includes 11x11 map with reachable roads, authored landmarks, gated paths, thematic puzzle families, reset thresholds, find-the-difference, five earned tools, anchored procedural chambers and future art shot list. Submitted as a scoped Conductor document PR; no concept art requested yet.

Merged silasfelinus/conductor#6499 as the first-region implementable design. Draft covers the fixed 11x11 overworld, themed sublevels, geometric combat, reset and difference rooms, progression tools, durable save layers and future art-direction inventory. All PR checks passed, including full 2,939+ test suite. No app or art implementation happened in this document-only task.
<!-- note:end t-017 -->

## t-018 — Build playable overworld reveal/explore and nested encounter transition

<!-- note:begin t-018 -->
On the EXISTING /play/memory stage, ship the first small static world with terrain revelation, named anchor sites and stateful return. Opening an encounter switches the same game camera into match combat, treasure/puzzle or dialogue; on resolution the player returns to exactly the same world position. Include a paired terrain-sequence secret and one procedural dungeon instance anchored to the map. Autosave world and run state across reload.

First Briar Camp vertical slice implemented on Kind Robots worker branch: fixed 8x8 authored map, progressive 1-2-square frontier, merchant, chests, clue/puzzle, optional duels, two gallery-image match rooms in Rootbound Vault, one-run total two-card attempt counter, Bramble Chime and eastern gate payoff, and versioned browser save/resume. Preserved existing /play/memory Classic Match. Art is clean SVG underlay without baked cards or hero. Submitted for PR CI; no production deployment or Page 02 promised.

kind_robots#4044 merged 2026-10-23T00:39Z (merge recorded under silasfelinus): Briar Camp 8x8 overworld with progressive reveal, named sites, Rootbound Vault gallery-image match rooms, Bramble Chime and east-gate payoff, versioned browser save/resume, and one shared deck launcher for Classic Match and the RPG. Classic Match preserved; verifyMemoryWorld.test.ts in contract CI. No production deploy claimed.
<!-- note:end t-018 -->

## t-020 — Finish playable prologue and current twelve-world start flow

<!-- note:begin t-020 -->
2026-11-13 PT ALPHA RESET: Silas confirms zero players. Stop legacy e13-e16 save migration, archival preservation and backwards-compatibility test work; resetting admin/test saves is acceptable. Focus on playable cinematic prologue, character choice, first meaningful action, current-version save/resume and Classic isolation. Do not erase production data without separate approval.
2026-11-11 PT remaining: Verify intro/prologue and legacy e13–e16 archival saves, never treat old 16-world routing as current. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-020 row).
Source: SIXTEEN-REALM-PRODUCTION.md. Replace former provisional Forgotten Depths opening with a modern Earth data-researcher life exchange with Morrow. Preserve Classic, BRIAR_START, gallery choices, existing 13 scenes and save keys or migrate them deliberately. Intro is skippable, cinematic and androgynous; first choice inside 90 seconds. Add verified character canon for mermaid twins Scylla/Char and Oren the permanently hooded headsman/logistics expert. Implement a playable opening on /play/memory, test save/Classic preservation, and create ArtJob requests or honest art placeholders.
First playable modern-world Morrow prologue and Scylla/Char/Oren early scenes on kind_robots worker branch. Compatibility and restoration tests included. Full t-020 character/art work is staged to continue after this scoped slice.
Kind Robots PR 4089 merged at 7c29e269 with a playable Morrow prologue, persisted origin choice, and Scylla/Char/Oren encounter callbacks. All 14 PR workflows passed. Remaining full character visuals, new ArtJobs and device QA are not done.
Partial compatibility/adversarial increment: original House save restoration now requires earned Rootbound Warden clearance before accepting HD-33; regression tests cover forged connected visits, valid petitions, disconnected victories, and the independent HD-26 testimony shortcut. Kind Robots PR and exact-head CI follow. Character art, full t-020 canon visuals, and rendered acceptance remain outstanding.
Merged Kind Robots PR #4433 (squash 7140e91432d009a1b33c9c3530395a9014582805): House save restoration now rejects HD-32 to HD-33 visits without Warden clearance, while preserving valid petitions and the independent HD-26 testimony bypass. Five scoped files changed. Exact head 309a29e9e2c1e14691fb592ccc63c4e7d3965124: all 14 Actions workflows succeeded, including four contract shards, TypeScript, formatting and Memory Dungeon browser interruption. Initial fixtures were repaired to encode legitimate earned Warden victories. No new ArtJobs or deployment. t-020 remains active: complete character art/portrait delivery, remaining compatibility inventory and 390/768/1440 rendered device acceptance.
Scoped Dark Briar save-provenance repair prepared: mirrored scene choices now require visited sites, not merely revealed tiles. Regression tests cover forged witness, shortcut and courier choices and legitimate checkpoint restoration. Await exact-head CI and merge; character art and rendered acceptance remain open.
2026-10-29 6:01 AM PT: Merged kind_robots PR #4434 (f5a1eaf2dfaba5a96648aff738564f08929fc0b1) fixing mirrored Dark Briar save restoration that accepted scene choices from revealed but never visited sites. [...]
[Earlier history (4,470 chars) archived verbatim to projects/memory-dungeon/T020-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Scoped v1 Earth/sea save migration now preserves the recorded order of player decisions, validates replayed flags and resource totals, and retains all revealed side passages and final position. Focused Kind Robots PR and exact-head CI follow; character art and rendered device acceptance remain open.
2026-10-31 PT: Merged Kind Robots PR #4571 (squash 426c459e74e6db74be424b6eccd66d10bb34f3d8) after all 14 exact-head workflows passed on 0715a51201ed64624214840a8fc2f0830837b807, including Contract Tests #41266874630 (four shards plus verifier), TypeScript #41266874631, changed-file formatting #41266874699 and Memory browser interruption #41266874668. Legacy v1 e03-e06 migration now replays decisions in original order rather than DFS map order, preserves all revealed branches/final position, and rejects changed flags or supplies/trust/evidence/danger. Four-reality adversarial tests cover reordered choices and tampered totals. No new ArtJobs, schema changes, deployment or rendered-device acceptance. Return READY for remaining character art, save compatibility inventory and 390/768/1440 acceptance; Memory Dungeon remains ACTIVE, master #4136 open.
Focused legacy v1 Earth import integrity patch: reject snapshots whose normalization would discard saved coordinates, decisions, flags or resource totals, with chapter-local reset notice and four-reality adversarial regressions. Kind Robots worker PR and exact-head CI follow; character art and device QA remain open.
2026-10-31 PT: Merged Kind Robots PR #4573 (squash 3c35faa549d265f055cede06654e6f2d8a4a8e48) after all 15 exact-head workflows passed on 4c7773796498d00fd1b96f9d144f72bc66a4d63e, including Contract Tests #41270496320 (all shards/verifier; verifyMemoryEarthAct executed), TypeScript #41270496310, formatting #41270496312 and Memory browser #41270496490. Legacy e03/e04 v1 snapshot validation now rejects normalization that would silently discard revealed coordinates, decisions, flags or resources, with chapter-local reset notice. Four-reality adversarial regressions added. Master issue #4136 updated (comment 6553091216). No new ArtJobs, deployment or visual acceptance. Return READY for character art, broader compatibility and rendered-device QA; project remains ACTIVE.
2026-11-04 PT cleanup pass: released an expired claim (no activity since the claim, no open PR found for it); back to ready.

Authored a twelve-world legacy-save compatibility matrix with nine executable acceptance cases, explicit e13-e16 archival retention, Rowan/Pip identity distinctions, Char causal lead selection, and Classic/Chronicle preservation. Conductor PR pending; runtime migration, artwork and browser QA remain unfinished.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

2026-11-20 PT remaining met: the twelve-world start flow is complete. kind_robots#5406
adds the six-panel illustrated opening before the prologue choice; e01 to e12 are
reachable in order, and e11/e12 open from the overworld (#5405). Verified on production
at 390/820/1440 (HANDOFF-2026-11-20.md). Opening plates are queued in PART-4.
<!-- note:end t-020 -->

## t-021 — Implement Briar Marches 64-square authored map and reachable graph

<!-- note:begin t-021 -->
Convert all 64 stable 1..8 coordinates in BRIAR-MARCHES-FIRST-WORLD.md to distinct interactive authored scene/site records. Expand BRIAR_LINKS only with adjacent, bidirectionally reachable routes while preserving current fixed sites, choice states and saved progression. Each tile must reward interacting, have unique atmosphere/art contract and a consequence or discovered fact; remove generic no-op squares. Deliver in tested batches (16 cells per PR acceptable), with scene tests for availability, no duplicate resources or softlocks.

First scoped batch authors 16 reachable and formerly generic Briar encounter sites with two persistent choices each, callbacks, art prompts, and save/reachability regression tests. The remaining 64-location map work is not complete.

First sixteen additional authored Briar scenes merged in kind_robots PR 4091 at 9b0cd4ed7801484ccec61404adb7fbd86b0f3c72, with persistent branch choices, linked callbacks and reachable tile tests. All 12 PR workflows passed including TypeScript, formatting and full contract tests. t-021 remains incomplete: 64 locations still need full authored interaction and every coordinate must become reachable, save-safe and visually checked.

Second scoped Briar map installment on a Kind Robots worker branch: all 64 fixed coordinates connected by legal map paths, 16 additional decision-bearing scenes bringing authored count to 47, and named map markers for story-only sites. Contains save/graph/reaction tests. Full 64-site narrative completion remains outstanding.

Second map batch merged in Kind Robots PR 4098 at 7ae63c06a9e5a4be470e60a0d3911b579fd4d87f. The fixed 8x8 Briar graph now has 64 legal reachable coordinates with at most two new routes per source. Added 16 more authored scene choices, conditional consequences, visual briefs and visible scene map names, bringing the total to 47 scripted sites. All 14 GitHub workflows passed. This remains an incomplete map milestone: 17 locations need additional authored encounters or integration, four cross-world sigils remain intentionally outside the Briar reveal waves, and real art delivery and rendered mobile/tablet/desktop QA are not verified. Continue next with remaining 17 sites and save-safe cross-world unlocks.

Final 17 authored site and sigil locations, two choice outcomes each, persistent fourth-wave regional sigil inspections, and chronological first-world Earth photo Chronicle. All 64 stable coordinates have unique scene writing and illustration briefs. The four cross-world partner seals remain intentionally unresolved until their paired future realms exist. PR validation still required.

Completed 64/64 authored Briar locations, map paths, unique decisions and art prompts with reserved region-sigil inspections, first two chronological Earth photos, save-roundtrip/graph tests, and existing special-site reward compatibility. Merged Kind Robots PR #4121, commit 7a9ac01e4dad24a8a083749a7d79c5e2fd5bf146, with all 14 workflows green. Future-region sigil counterparts and rendered art delivery intentionally await later tasks. Proceed with 36-room House t-022.
<!-- note:end t-021 -->

## t-022 — Build the House That Remembers 36-room dungeon and alternate resolutions

<!-- note:begin t-022 -->
Expand fixed 6,2 Rootbound Vault site to a 6x6, 36-room graph using House design in BRIAR-MARCHES-FIRST-WORLD.md; preserve existing vault-1/vault-2 save IDs, include shortcuts, four exits/ safe loops, clue logic, 2-card matching combat, Warden's optional nonlethal resolution, informed-consent dilemmas and at least three distinct end states. Seed replay, complete graph reachability, failure continuations and save/reload tests required.

First complete playable House prototype on a Kind Robots worker branch: all 36 named rooms with original art briefs, branching room graph, safe loops and conditional shortcuts, persistent choices and loot, optional matching Echo Chamber and fair duels, proof-based Warden negotiation or combat, three documented consent consequences, and once-only Bramble Chime reward. Legacy vault-1/vault-2 save IDs remain accepted. Await CI, merge and rendered visual QA.

Kind Robots PR 4126 merged to main at 25bea52c02ed05d0c2472f2381db6441d4469db9 after all 14 workflows passed. The 36 authored House rooms, conditional shortcuts, save-safe state, fair matching combat, Warden alternatives and three ending consequences are merged. A genuine bug exposing the HD-06 shortcut before discovery was repaired and regression-tested; new files fully formatted. Room ArtJob prompts are not proof of delivered artwork and rendered 390/768/1440 QA or production deployment is not yet verified; keep those in separate art/visual delivery tasks.
<!-- note:end t-022 -->

## t-032 — Add a per-realm manifest validator (duplicate coordinates, unreachable tiles, missing choice outcomes, unmet art needs)

<!-- note:begin t-032 -->
Kaizen from conductor#6561. Parse BRIAR-MARCHES-FIRST-WORLD.md style registries and fail CI on duplicate coordinates, tiles unreachable from the start, sites without a persistent consequence, or art requirements with no ArtJob/placeholder, so later realm PRs stay honest.

Added a reusable runtime realm-manifest validator and CI contract for all 64 Briar sites and 36 House rooms, with malformed graph, choice, persistence and art fixtures. Implementation PR pending tests and review.

Completed reusable runtime content-manifest validation for all 64 Briar locations and 36 House rooms, covering duplicate coordinates/sites, unreachable nodes, choices and persistent outcome keys, scene-specific art briefs and honest pending/queued/delivered ArtJob claims. Broken-manifest regression fixtures are part of the required CI shard. Merged Kind Robots PR #4215 at e680afb0f7749fa7fa282bfa0115b0b11415174f; all 12 PR workflows, including four contract shards, TypeScript and Prettier, completed successfully. This uses executable Kind Robots registries instead of duplicating Conductor's editorial Markdown registry; editorial drift is a separate follow-up. No actual image delivery, visual QA or production deployment was verified.
<!-- note:end t-032 -->

## t-034 — Polish World One as a complete one-screen console with save slots

<!-- note:begin t-034 -->
2026-11-11 PT remaining: Confirm rendered single-screen 390/768/1440 UI, save slots and end-to-end World One acceptance. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-034 row). Play all four reveal waves through the 64 fixed-location forest and 36-room House while building a cinematic, responsive, art-led single-screen front end. Preserve Classic and existing saves. Add explicit new/save/load slots with guarded overwrite, first-play intro, accessible dialogue portrait stage, non-generic backgrounds, scene-to-fight transitions and stage navigation. Validate refresh during card turns, battles and branching outcomes. User must experience game screens, never nested webapp panels.
Scoped interrupted-flip reload repair: recover one face-up card or settle a completed matching pair from a valid saved animation frame; close mismatches and reject malformed exposed faces. Three-file Kind Robots PR pending CI. World One save slots, visual acceptance and full campaign remain open.
2026-10-27 PT: Kind Robots PR #4293 merged at 01439146cb408fce151608be47ca271e9a0f6e03 after all 13 workflows and 18 exact-head checks passed (head 18ec04636cec662bff43afa085aa24f54400e09f). Valid single map flips and already successful two-card reveals now survive browser reload; mismatches and malformed saves reset safely, without duplicate attempts. Tests cover replay, corrupted faces and wave completion. Master issue #4136 comment 6436707958 has evidence. No ArtJobs or deployment. Return READY: guarded save/load slots, browser animation/device tests and visual art acceptance remain. Not For Human Gate.
Focused three-slot checkpoint implementation on worker/memory-dungeon-t-034-manual-checkpoints-f7d2c: versioned whole-expedition snapshots, overwrite/load confirmation, corruption rejection and source-backed regression tests. PR/CI pending; t-034 remains incomplete.
2026-10-27 PT: Kind Robots PR #4294 merged at b4fbcb97fb80e406a24dd71f7ac4f11934596c4e after 18/18 exact-head check runs succeeded (head 230dec7c60d4c2a79ef37d04cb308600e975fdd9; contract shard 1 executed verifyMemoryWorld.test.ts, TypeScript and Prettier green). Three manual, versioned, guarded expedition slots now snapshot original/mirrored Briar, Houses, campaign and cross-map seals; Chronicle/gallery unlocks remain persistent. Initial formatting failure fixed and complete final-head checks passed. No new ArtJobs or deploy. [...]
[Earlier history (3,639 chars) archived verbatim to projects/memory-dungeon/T034-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Scoped adversarial save-restoration hardening: reject inherited JavaScript prototype keys masquerading as original/mirrored House rooms. Both restore paths, room lookup and regression tests updated. Kind Robots PR and exact-head CI pending.
2026-10-28 PT: Merged Kind Robots PR #4419 (82bd84f8457d98f1e15b4c79ad43175c574f3b8b) after all 14 exact-head workflows passed on 4ccdde8d011d657cd349de0cead7d3f6f9c01a1b. Both House save restorers and room lookup now reject inherited prototype-key fake room IDs; adversarial tests cover constructor, toString and __proto__, fake decisions and mirrored challenges. Master issue #4136 comment 6484865403 has evidence. Branch deleted. No new ArtJobs or deployment. Return READY for graph-aware traversal, House atlas delivery and rendered console QA; not For Human Gate.
Focused graph-aware House save-restoration increment prepared in Kind Robots: original and mirrored chambers must connect through authored passages from HD-01; Scylla's earned service shortcut is preserved. Forged distant Hearth and mirrored verdicts are stripped, while adjacent legacy current rooms survive. Focused PR and exact-head CI verification follow. Full rendered device QA, painted House atlas delivery, and campaign acceptance remain open.
2026-11-05 PT game-sprint: an adversarial World One store playtest found and fixed a save-loss bug. Players answer the four cross-world seal scenes (1,1 / 5,2 / 8,1 / 8,8) from the round-four sigil inspector, but restoreBriarSave dropped those answers on every reload or checkpoint load, because those squares are never revealed or visited. New utils/scripts/verifyMemoryWorldOnePlaytest.test.mjs drives the real Pinia store through every UI-reachable World One action with five seeded personas (20 runs, about 37k actions, about 2.4k reloads and checkpoint swaps). It found no softlocks and no negative or NaN resources; Briar and House saves restore unchanged; every speedrunner opens the gate; all three Hearth endings are reached. The Kind Robots patch (base 00cdc524) has gone to the coordinator, who will push it as branch worker/memory-dungeon-t-034-world- one-playtest-gs and open the PR. Still open for t-034: rendered phone/tablet/desktop console QA and acceptance of the painted House atlas. Next: run the t-036 personas on this harness once the t-035 art lands, or extend the harness to Dark Briar and the Dark House now.
2026-11-04 PT: seal-answer save fix and World One adversarial store playtest merged as kind_robots #4776 (squash 8d1e8ed). Still in review pending rendered phone/tablet/desktop QA.
2026-11-20 PT remaining met: single-screen World One console rendered at 390/820/1440 on production with no page scroll; manual save slots and reload -> Continue verified in the browser; npm run test:memory-world-one-playtest passes (20 seeded runs, 0 softlocks).
<!-- note:end t-034 -->

## t-041 — Hoshimori e07 warm folklore: playable 16-site proof, Pip youth thread and first oven rooms

<!-- note:begin t-041 -->
Implement the first tested slice in HOSHIMORI-YOKAI-PAIR.md using existing hearth/e07 machine IDs and current earth-protagonist POV. Provide 16 geographically connected individually authored map sites, a consequential encounter introducing Pip's youth apprenticeship (proposed backstory, verify continuity first), a real offering/lantern puzzle and first reachable oven rooms. Keep e07 photos fixed at 2,3 and 7,5 and retain original alias for saved data. Test fresh game, no-blind-guess route, choice restoration, scene uniqueness and Classic preservation. This is a 16-site increment, NOT a 64-site / 36-room completed world or verified art.

Scoped Hoshimori e07 engine increment: authored a connected 16-site warm village with 32 distinct decisions, seeded three-clue lantern puzzle, alternative bakery passage, three first-oven rooms, Pip apprenticeship testimony, replay-validated save state and 96-seed adversarial contract. Implementation PR and exact-head CI follow. This is a pure engine/authoring proof, not yet connected to /play/memory; full playable UI, 64 sites, 36 rooms, art, Chronicle pickup and final QA remain.

2026-10-30 PT: PR kind_robots#4476 merged at 34e13505633108438fe1da73da06a68b5d5882fe; exact head b70f44e00bcc30871d1c48cf345beaff0ad1778c passed all 14 workflows (Contract #41016983410 including Hoshimori 96-seed verifier, TypeScript #41016983397, formatting #41016983306, Memory browser #41016983326). Sixteen connected authored e07 sites, 32 outcomes, three-clue lantern puzzle, bakery alternate Oven passage, first three Oven rooms, Pip testimony and replay-safe state now merged. No new ArtJobs or deployment. Return READY because this is engine/data only: /play/memory integration, 64 sites/36 rooms, e07 Chronicle pickup, 30+2 art and responsive acceptance remain. Not For Human Gate.

Scoped e07 /play/memory console integration in worker/memory-dungeon-t-041-hoshimori-console-8f72: separate replay-validated browser save, 8x8 exploration grid, authored choices, clue-gated lantern puzzle, three Oven rooms and return controls. e07 entry remains spoiler-gated behind completion of e06, so the current unfinished campaign cannot yet reach it naturally. Focused PR and exact-head CI pending; no new art jobs or deployment.

2026-10-30 12:57 AM PT: Merged kind_robots PR #4477 at squash commit 8e6f33583837fd5ccbd5f290fb1d0ab9d8e2edc0. Exact checked head 360f26f9cf0bde50c1846604998932f3b6cfab23 passed all 15 workflows, including TypeScript #41022519585, four Contract Tests shards #41022519528, Memory Dungeon browser #41022519395, layout #41022519417 and formatting #41022519457. e07 now has a bounded sixteen-site 8x8 console stage inside /play/memory, legal adjacent movement, authored outcomes, replay-validated dedicated browser save, lantern clue sequence and three Red Oven rooms with choice consequence feedback. Route is gated behind earned e06 completion to avoid premature middle-campaign spoilers. No new ArtJobs, no deploy, no rendered visual acceptance. Return READY: e03-e06 are not yet playable, e07's two fixed Chronicle photos are not integrated, and the remaining 48 sites, 33 rooms, 30+2 gallery, real scene art and cross-width QA remain. Do not mark For Human Gate.

Scoped Hoshimori e07 Oven hearing: eight authored consequence-backed pantry/ember/hearing outcomes, each reflecting Pip's trace/privacy/absent witness state (24 distinct endings). Added 24 legal-route replay/forged-verdict regression cases. Kind Robots focused PR and exact-head CI follow. Remaining 48 sites, 33 Oven rooms, two Earth-photo pickups, gallery, production art and rendered acceptance are unfinished.

2026-10-30 PT: Merged Kind Robots PR #4480 at 0bb30884e8fe5d1b64cf3097327f7990d38ebc3e after all 14 exact-head workflows passed on 7d5a3f4c76687d3511d98dc0ba9e26ea3438a5eb. Contract Tests #41035724240 (four shards; dedicated Hoshimori warm verifier passed), TypeScript #41035724153, formatting #41035724225, Memory browser #41035724270 and layout #41035724191 succeeded. Eight authored Oven hearing outcomes now combine pantry, ember and hearing decisions with three earned Pip testimony states: 24 distinct replay-validated conclusions. Forged verdict restoration is rejected. No ArtJobs, deployment or visual acceptance. Return READY because e07 still needs two fixed Earth-photo pickups, 48 sites, 33 Oven rooms, 30+2 gallery, production art and device QA. Not For Human Gate.

2026-10-30 PT: Ridge witness increment prepared on Kind Robots worker/memory-dungeon-t-041-ridge-witness-c7e9: eight reachable e07 mountain sites (28 total), sixteen choices, an eight-outcome testimony ledger, and 96-seed/tamper/branch regressions. Await exact-head PR CI before counting as delivered. No art jobs or deployment. t-041's first 16-site proof is met; close after implementation merges and unblock t-042 for the remaining sites, Oven rooms and gallery.

2026-10-30 PT: Merged Kind Robots PR #4503 (f85fc6b91a9092d42e1e373c96991fd6aa3f04f7). Eight new e07 mountain sites bring Hoshimori to 28 reachable authored sites and 56 unique choices. The Ridge Assembly has eight earned, three-decision witness accounts with action-replay restoration and forged-choice rejection. All 21 exact-head checks passed on 51c542d31efa8cd86c802111999ab6bae2675d44, including four Contract Tests shards, TypeScript, formatting, layout and Memory Dungeon browser interruption. Coordination PR #6834 merged (e4ab4415c27413053be1eff822acd418d32e95a8) with 24 successful checks and 2 skips. No new ArtJobs, production deployment or rendered visual acceptance. Keep t-041 READY because the art-led first-stage proof still lacks delivered concept assets and e07 remains naturally gated behind unfinished e03-e06. The remaining 36 sites, 33 Oven rooms, 30+2 gallery and full device QA belong to later milestones.

Scoped Hoshimori e07 adversarial long-run repair: raised the replay-validated action-journal ceiling from 256 to 2048 without changing v1 save IDs, route/choice semantics or photograph gates. Added a 600-move endurance route that then earns both fixed Earth photographs, tests full restoration, tamper rejection and oversized-journal refusal. Kind Robots PR exact-head CI pending. Remaining Hoshimori authored sites, Oven rooms, art delivery, e03-e06 campaign reachability and rendered QA remain open.

2026-10-30 7:09 AM PT: Merged Kind Robots PR #4511 (squash 6753254bf42385beb114c02c0dc1f19a0aafd016) after all 14 exact-head Actions workflows and 19 checks passed on 7812c16e5843df02d2fb42d6824d67f12f338595. Repaired Hoshimori e07's silent action-journal freeze at 256 events by raising the bounded replay-validated ceiling to 2048 without changing v1 save keys or choice/route semantics. New adversarial 600-move route then earns both fixed e07 Earth photographs, verifies restoration, no ration farming, forged-balance rejection and oversized-journal refusal. Contract Tests #41067862636 (four shards and verifier), TypeScript #41067862674, formatting #41067862692, Memory browser #41067862688 and layout #41067862620 passed. No ArtJobs or deployment. Return READY: concept art delivery, e03-e06 reachability, 36 missing e07 sites, 33 Oven rooms, 30+2 gallery and rendered 390/768/1440 QA remain; not For Human Gate.

2026-10-30 PT: Scoped lower-river e07 follow-up on worker/memory-dungeon-t-041-lowlands-b7c83e: eight flood-region sites (36/64), sixteen distinct choices, eight earned lowland council accounts, 96-seed reachability and forged-save checks. Kind Robots PR exact-head CI and merge pending. No ArtJobs, deployment or rendered visual acceptance. Leave the game ACTIVE and the task eligible for remaining concept-art proof after the slice merges.

2026-10-30 8:04 AM PT: Merged Kind Robots PR #4514 at 6cde9da05dbed34850741e608929510b5371617d after 16/16 exact-head workflows passed on 801fd5355931bb3d74b538ea715f7df15c3244c2. Eight lowland scenes bring Hoshimori to 36/64 authored sites and 72 unique outcomes; eight council accounts are earned from three earlier choices with replay/tamper tests. Conductor PR #6845 merged the review transition. Master issue #4136 comment 6525967608 has evidence. No new ArtJobs or deployment. Return READY for first-stage concept art, 28 remaining sites, 33 Oven rooms, 30+2 gallery and rendered acceptance; not For Human Gate.

2026-10-30 PT: Six optional Red Oven ash-wing rooms (OV-04..OV-09) and 64 earned account combinations implemented on worker/memory-dungeon-t-041-ovenwing-f7c2. Existing three-room first hearing and v1 saves remain intact; retreat/reentry and forgery regressions added. Exact-head PR CI and merge still pending. No new ArtJobs, no deployment. Warm e07 still has 36/64 map sites, 9/36 Oven rooms, and no verified 30+2 gallery or style art.

2026-10-30 PT: Merged Kind Robots PR #4515 at 4e5f161c411d7cc9a6e41ed079e59332f7569570. Added six optional Ash Wing rooms OV-04..OV-09, each with two consequence-backed choices and 64 distinct earned account combinations; the first hearing, e07 photo sites, v1 saves and Classic remain intact. Exact head 2ef0f40e33b7e3522d210abb1613e2c9acc41f3e passed all 16 GitHub Actions workflows (Contract #41085096770 all four shards and verifiers, TypeScript #41085096814, formatting #41085096959, Memory browser #41085096694, layout #41085096969). No new ArtJobs, deployment or rendered visual acceptance. Return READY because t-041's concept-art style proof remains unfulfilled; e07 still has 36/64 sites, 9/36 Oven rooms, 30+2 gallery pending and e03-e06 campaign gate unfinished. Not For Human Gate.

Scoped e07 Hoshimori first-stage art proof: eight private Krea2 requests (warm 8x8 map, 6x6 Oven concept atlas, Pip and baker portraits, two yokai, lantern supper scene, Borrowed Hearth collectible sample), with distinct direct-media destinations, receipt audit, regression tests, and early ArtJob-ID checkpoint before long rendering. Production submission, exact-head CI, ArtImage/media delivery and visual acceptance remain to verify.

2026-10-30 9:55 AM PT: Merged Conductor PR #6846 (df61b116cfb7c24640345e737dbf1278ad12405b) after 22 successful and two intentionally skipped exact-head checks on b1ba0223aaf06bef9dd913d5b6106edbc368e487 (Worker CI #41093450555). Auto Art Generate #41093935020 submitted and checkpointed eight distinct private Hoshimori e07 Krea2 style ArtJobs: 52108 map, 52109 Oven atlas, 52110 Pip, 52111 baker, 52112 kitsune, 52113 tanuki, 52114 lantern supper and 52115 Borrowed Hearth card sample. Submission, checkpoint and eight-ID receipt audit steps passed. Issue kind_robots#4136 comment 6528402585 records evidence. These remain pending: ArtImage delivery, media URL HEAD and visual geometry/cast acceptance are unverified; no art attached, no deployment or human gate. Return READY for delivery QA; e07 still has 36/64 sites, 9/36 Oven rooms, 30+2 gallery missing and e03-e06 natural progression blocked.

Scoped Hoshimori e07 live ArtJob/ArtImage/media delivery audit and durable status checkpoint prepared. Eight existing job IDs preserved; exact-head CI and merge pending. This does not establish visual QA or completion of the remaining village, Oven and gallery.

2026-10-30 11:45 AM PT: Reviewed and merged Conductor PR #6847 (squash 137e8bbcff30c793faad6b6eeeb2b3b782312708) after all four exact-head workflows succeeded on 5dc343a9b970bc2b386a3684ced6e42dd213bab3 (Worker CI #41102496433, Security #41102496458, handoff #41102496473, task-events #41102496542). Hoshimori e07 now has a live read-only audit for eight existing ArtJobs 52108-52115, ArtImage associations and fresh media HEAD, plus early durable JSON checkpoint. Auto Art Generate #41109429247 started on the merge. No duplicate jobs, production deploy or art acceptance claimed. Return READY for actual delivery/visual QA and e07 remaining 28 village sites, 27 Oven rooms, 30+2 gallery and e03-e06 campaign reachability. Not For Human Gate.

Windward district e07 scoped increment implemented on worker/memory-dungeon-t-041-windward-4b91f: eight connected authored locations, sixteen persistent decisions, eight earned Windward Council accounts, 96-seed traversal and replay/tamper regression additions. Focused Kind Robots PR and exact-head CI to follow. Existing 8 Hoshimori ArtJobs 52108-52115 remain pending delivery; no new art jobs, deployment or human gate.

2026-10-30 1:01 PM PT: Merged Kind Robots PR #4516 (squash b4e2dcc863aaa97147e9e74cdbb164ec0a6b09f1) after all 21 exact-head checks and 16 workflows passed on 46aea0df1d8bea4a7e011fae653f91ed1ee1cb05 (Contract Tests #41119161832 including Hoshimori 96-seed, eight earned windward accounts, replay/forgery tests; TypeScript #41119161767; Formatting #41119161659; Memory browser #41119161671). Eight new windward sites bring e07 to 44/64 village sites, 88 distinct site decisions and eight new earned council accounts, displayed in the existing bounded console. Red Oven stays 9/36. No new ArtJobs; existing 52108-52115 remain 0/8 delivered in latest status JSON despite successful Auto Art Generate #41109429247. Master issue kind_robots#4136 comment 6532338311 records evidence. Return READY for 20 missing village sites, 27 Oven rooms, 30+2 gallery, rendered art/device QA and unfinished e03-e06 campaign reachability. No deploy or human gate.

Scoped Hoshimori e07 64-site completion branch: twenty new southeastern authored scenes and forty decisions, southern Pip assembly callbacks, browser-stage consequence panel and eight-route adversarial replay tests. Kind Robots focused PR/CI forthcoming. The earlier 16-site vertical slice and Earth Chronicle are merged; 36 Oven rooms, final real art and visual device acceptance remain separate work.

Completed t-041 warm Hoshimori proof and its first-world expansion: Kind Robots PR #4519 merged at f3b069b8bc1bdc592d3db279c663db3ed4c2c746 after all 16 exact-head workflows and 21 checks passed, including all four contract shards, TypeScript, changed-file Prettier and Memory browser. Added twenty southeastern and southern authored locations, bringing e07 to 64 unique connected sites and 128 distinct outcomes. Added Pip's River Archive, Guestbook and southern assembly earned eight-way account, browser panel, save/forgery/once-only tests. Earlier 16-site console, lantern and first nine Oven rooms and two Earth photos remain operational in source. Do not claim the 36-room Oven, painted art, e08 horror mirror, natural e03-e06 campaign traversal or rendered device acceptance. Unlock t-042 and t-043 as separate next work; public deploy remains gated.
<!-- note:end t-041 -->

## t-042 — Hoshimori e07: finish 64 authored sites, 36-room oven, and distinct outcomes

<!-- note:begin t-042 -->
Extend warm e07 proof to all 64 reachable stable coordinates, 36 navigable Red Oven rooms, 3 materially different guardian resolutions, authored consequences and 30+2 scene-grounded gallery briefs. Keep Earth photos, route prerequisites, companion agency and spoiler-safe Chronicle intact; validate exact graph, seed replay, refusal and save reload. ArtJob submission and final rendered verification remain in t-045.

Scoped Ember Wing implementation on worker/memory-dungeon-t042-emberwing-c9e7: OV-10..OV-15 with twelve distinct decisions, three earned guardian dispositions, 64 outcome combinations, save-compatible entry, retreat/reentry and adversarial replay tests. Await exact-head PR CI and merge. Existing ArtJobs 52108-52115 unchanged; no deploy or final art acceptance.

2026-10-30 PT: Merged Kind Robots PR #4525 (46db7d53ef85df2843f630f9c102ebe4a7f0ae40) after all 16 exact-head GitHub Actions workflows succeeded on 0b651b208ff56c90ae3c9d4447a5ebcc9c1d11ef, including all four Contract Test shards, TypeScript, formatting, layout and Memory browser interruption. Added six optional Red Oven Ember Wing rooms OV-10..OV-15, 12 unique choices, 64 earned accounts and three provisional guardian dispositions; maintained old OV-03/OV-09 terminal save journals, retreat/resume, forgery and once-only guards. Hoshimori e07 now has 64/64 authored village sites and 15/36 Oven rooms. Return READY for 21 remaining rooms, final guardian consequences and 30+2 gallery briefs. ArtJobs 52108-52115 remain 0/8 delivered in latest committed audit, no new jobs, no deployment or rendered acceptance. Memory Dungeon remains ACTIVE; not For Human Gate.

Scoped Cinder Wing OV-16..OV-21, earned restitution accounts and replay regression implemented on worker/memory-dungeon-t042-cinderwing-k7f3. Kind Robots PR and exact-head CI to follow; preserve prior OV-15 terminal saves.

2026-10-30 2:55 PM PT: Merged Kind Robots PR #4526 (squash 4c6f29a784e9428f2fc744ad57a8424689efaf0f) after all 21 exact-head checks across 16 workflows passed on 457a4dc861a92b60aca2516a99e0537c05bc26de (Contract Tests #41133786533, TypeScript #41133786619, formatting #41133786673, Memory browser #41133786624). Six Cinder Wing rooms OV-16..OV-21, twelve choices, 64 earned restitution accounts, save-compatible OV-15 terminal and replay/forgery/retreat tests. Issue kind_robots#4136 comment 6534327461 documents evidence. Return READY for 15 remaining Red Oven rooms, final aftermath and 30+2 gallery. Existing ArtJobs 52108-52115 not rechecked; no new jobs, deploy or rendered visual acceptance. Memory Dungeon stays ACTIVE.

Hoshimori e07 Vesper character-center correction, while retaining all 64 authored site keys, original choice/flag IDs, 21 current Oven rooms, two fixed Earth photos, Pip's independently earned ledger/Oven subplot, and e06 entry gate. The first bridge, orchard, sold road, paper theatre, oathboat and southern assembly now resolve Vesper's childhood map-making, rescue, betrayal, confidential restitution or public accountability. Prior Briar earned Vesper rookery evidence appears only if the player made the prerequisite choices. Sixteen Vesper payoff combinations are covered by map-replay tests. Conductor gains updated CONTROL, the Hoshimori plan override and detailed original ink-body-horror World Eight mirror design with sixteen coordinate-anchored briefs. This is partial t-042 progress; the remaining 15 Oven rooms, full e08 playable map, generated art and visual acceptance remain outstanding.

2026-11-01 9:43 PM PT: Reconciled stale REVIEW from the 2026-10-30 merged Oven work. Kind Robots #4525 and #4526 are merged; no open t-042 PR or worker branch remains. Fifteen Oven rooms OV-22..OV-36 are still unfinished, so return READY for another scoped room batch, not DONE.

2026-11-01 PT: Authored Red Oven Saffron Wing OV-22..OV-27 with twelve distinct Vesper-centered outcomes, an earned fifth testimony account, replay-safe entry/retreat and 64 adversarial choice/save combinations. Focused Kind Robots PR and exact-head CI follow. Nine Oven rooms OV-28..OV-36, e08 full horror mirror, production ArtJobs and visual acceptance remain; no deployment or human gate.

2026-11-01 PT: Merged Kind Robots PR #4627 (squash 86413bcdf8c8802a19682f84b82ee21d90ec7755) after all eight exact-head workflows passed on 829609f791d4c8e0c62dd854dd3dc6e782fea27f, including Contract Tests, TypeScript, formatting and Memory Dungeon browser interruption. Saffron Wing OV-22..OV-27 adds 12 earned choices and 64 replay-validated accounts; Hoshimori now has 27/36 Oven rooms and 64/64 warm sites. Nine rooms OV-28..OV-36, earned guardian aftermath, 30+2 gallery briefs, actual art delivery and device QA remain. No new ArtJobs, deploy or human gate. Return READY for the remaining nine rooms.

Authored playable Hoshimori Glass Wing OV-28..OV-33 with 12 distinct choices, earned sixth consequence account, replay-safe entry and retreat, legacy OV-27 compatibility, and 64 seeded route/forgery tests. Focused Kind Robots PR and exact-head CI follow. Three final Red Oven rooms OV-34..OV-36, e08 earned exit, gallery art delivery and device QA remain; no new ArtJobs or deployment.

2026-11-02 1:09 AM PT: Kind Robots PR #4632 merged as 439a90682e5bd1be135550e6edc35f7b29323681 after 8/8 exact-head Actions workflows passed on 84d52b4d234413bc37a86e99c211ddc2024cd5be. Glass Wing OV-28..OV-33 delivers twelve decisions and replay-safe sixth testimony; 33/36 Red Oven rooms. Return READY for final three rooms OV-34..OV-36 and earned guardian resolution. ArtJobs 0; art delivery, e08 gate, device QA and final acceptance remain unfinished.

2026-11-02 1:58 AM PT: Final Red Oven OV-34..OV-36 authored with six consequential choices, a replay-earned seventh account, and three distinct guardian aftermaths respecting earlier consent/quench choices. Added legacy Glass save, retreat/reentry, forgery and 24 guardian-route regression cases. Focused Kind Robots PR pending exact-head CI; 30+2 gallery, art delivery, e08 gate and device QA remain.

2026-11-02 3:46 AM PT: Merged Kind Robots PR #4640 (squash 9a90681b63b9d1c928c3fb42cb9e05f00f1cfd9e) after all eight exact-head Actions workflows passed on 34aafd1371ed47ffa8f460c51d25037f287dcdd5, including Contract Tests, formatting, TypeScript, Memory Dungeon browser interruption, layout and schema parity. Hoshimori now has 64/64 authored village sites and 36/36 Red Oven rooms, with 24 seeded final guardian/choice routes, three distinct guardian dispositions and legacy save restoration. Return READY for outstanding 30+2 scene-grounded gallery briefs; art delivery and rendered QA belong to t-045, e08 earned gate is unfinished. New ArtJobs 0, deployment none, human gate not appropriate.

2026-11-02 4:50 AM PT: Existing 30+2 e07 gallery briefs verified against all 64 Hoshimori source sites (32/32 exact source-title matches). Added a separate source-backed 32-card earning/reveal handoff with 6+7+8+9 local waves, two collaboration gates, earned-photo guards, and contract tests. World Seven 64/64 warm sites and 36/36 Red Oven rooms already merged in kind_robots #4640. This is planning/validation, not art delivery or runtime gallery integration (t-045/t-033). Focused Conductor PR and CI follow; no deployment or human gate.

2026-11-02 PT: Closed e07 Hoshimori 64/64 warm sites, 36/36 Red Oven rooms and source-verified 30+2 gallery briefs after Kind Robots #4640 and Conductor #6961 merged. Conductor #6961 exact-head 7d9347cb passed Worker PR CI, Security Audit, handoff and task-event workflows (41448223490/41448223460/41448223470/41448223474). Gallery runtime persistence and production art remain separate t-033/t-045 tasks; e08 t-044 should unblock. No deploy or human gate.
<!-- note:end t-042 -->

## t-043 — Hoshimori e08 horror mirror: first 16 sites, Scylla POV and yōkai night procession

<!-- note:begin t-043 -->
Build the first 16 connected mirrored e08 sites on e07's actual fixed village geography, preserve Scylla viewpoint, reveal Pip's unresolved debt, and make unbind/testify mechanics and fair route alternatives playable. Distinguish visual grammar and protect Char/Oren agency. Keep photos at e08 1,4 and 6,7, same machine IDs, original title alias and save keys. Include seeded contract tests and real choices; do not count a metadata change or 16 art prompts as a playable full realm.

First e08 horror proof implemented on Kind Robots worker/memory-dungeon-t-043-night-procession-8fd21: sixteen coordinate-matched authored sites, Scylla and Vesper/Char/Oren/Pip witness choices, a fair alternate crossing and earned three-sign Nurikabe unbinding, independent replay-validated browser save, bounded console stage and eight council accounts. Exact-head CI and PR merge pending. e07 must be earned before this preview unlocks; e03-e06 remain incomplete. No new ArtJobs, rendered art, deployment, final e08 dungeon or human acceptance.

2026-10-30 PT: Merged Kind Robots PR #4532 (squash 1a8440687b71bf4165d6199d56cfa3bd73b16bd2) after all 21 exact-head checks passed on 8c7b3f18ec481052fc09ef65e40083bb6a9d1e78. Sixteen individually authored coordinate-matched e08 night-procession sites, 32 outcomes, Scylla/Vesper/Char/Oren/Pip agency, seed-derived three-sign Nurikabe unbinding, surveillance bargain and fair shrine bypass, eight earned council accounts, independent replay-validated v1 saves, bounded console stage and campaign-gated entry. Dedicated 96-seed night verifier passed in Contract shard 1/4 of workflow #41141905288; TypeScript, formatting, layout and browser checks also passed. Corrected e08 photo 1,4 to existing Chronicle canon, but actual photo pickup and 6,7 remain unimplemented. This completes only the t-043 first-sixteen-site proof, not the full e08 realm: 48 more sites, 36-room twisted Oven, 30+2 gallery, real art, e07 finish, e03-e06 natural access and rendered 390/768/1440 visual QA remain. No new ArtJobs, deployment or final human gate.
<!-- note:end t-043 -->

## t-048 — Polish Briar overworld fog and centered exploration beacons

<!-- note:begin t-048 -->
Silas's 2026-11-02 PT screenshot feedback: keep the right-hand scene panel, replace clinical unrevealed map-cell tiles with cohesive illustrated fog, remove generic explored-story diamond, center and enlarge 3D actionable exploration icons. Preserve map progression, story/location icons, reduced-motion and accessibility. Implement and validate independently of queued ArtJobs.

Scoped illustrated-fog, center-beacon and hidden-story-diamond changes prepared on worker/memory-dungeon-t-048-fog-beacons-c42a91. Source contract checks added; exact-head GitHub PR CI and visual acceptance still to be checked. Right-hand encounter pane and save logic unchanged.

2026-11-02 11:50 AM PT: Reviewer merged Kind Robots PR #4642 (squash 73f7f8004e69e24c66f863730c81a175d718a836) after seven completed exact-head green workflows on 37c06b07890e1ca90c5973617a0bd73c01b01ee7. Fog is a cohesive coordinate-aligned SVG fallback, action beacons are larger and centered, story diamonds removed, reduced motion retained; 390/768/1440px post-deploy pixel QA and production-painted map art remain in t-046/t-045. No ArtJobs or deployment.
<!-- note:end t-048 -->

## t-049 — Memory Dungeon character match deck erroneously reports zero images

<!-- note:begin t-049 -->
2026-11-11 PT remaining: Verify character with existing art displays actual matches in live UI, including no-art fallback and saved deck. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-049 row).
FROM GITHUB ISSUE silasfelinus/kind_robots#4682 (https://github.com/silasfelinus/kind_robots/issues/4682), opened by @silasfelinus on 2026-11-02. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#4682`) so it closes on merge; the bridge closes it otherwise once this task is done.

User reproduced in `/play/memory` with Kind Robots > Characters and Non-mature: round 3 needs eight art faces but says zero despite populated Character artwork. Root source: `resolveMemoryDungeonDeck()` consumes `characterStore.characters` (small by-ID detail cache) instead of `browseCharacters` (full list). Its ArtImage verification also assumes every linked image is present in the artStore's partial/local image cache, silently excluding otherwise usable records. Fix both, preserve mature/private restrictions, validate browser loading, add regression tests. User screenshots from 2026-11-02 PT. Scope: reversible internal bug fix, not publication.

Follow-up fixes a remaining zero-image path when an eligible Character has a linked ArtImage but no usable entity imagePath. Scoped Kind Robots branch changes resolver to prefer the eligible linked image URL and adds regression assertion; PR and exact-head CI to follow. No browser verification or ArtJobs.

PR #4777 merged as 16dfea93909ef9fcc500e8df144792c462d2fbc8 after all six exact-head CI workflows passed on 388ba06ef6266cc680a64f52b1129ec7625734ff. The resolver now uses a visibility-checked linked ArtImage URL for Characters with missing primary image paths. Browser reproduction of round-three Character/Non-mature deck and later floors remains unverified; returning to ready for authenticated UI validation, not marking task done.

2026-11-06 PT: Rechecked #4682 and current deck resolver. Earlier #4777 fix remains in main. The existing Chromium memory-world test stubs resolveMemoryDungeonDeck entirely, so its passing browser runs cannot validate the actual Characters / Non-mature round-three art fetch. No authenticated UI reproduction or new code delivered this session; return ready for a genuine browser/API fixture, not done.

Partial Character deck hardening: isolate failed linked ArtImage lookups per candidate while preserving visibility checks; added source regression. Browser authenticated round-three validation and full art availability remain open. Kind Robots worker branch prepared for PR and CI.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

2026-11-20 PT remaining met: on production, the Kind Robots > Character non-mature deck
dealt real Character portraits into the Briar overworld with 0 broken images, no alert
and no page errors. Signed-in mature decks were not rechecked.
<!-- note:end t-049 -->

## t-050 — Make Oren's House rest shortcut traversable and save-safe

<!-- note:begin t-050 -->
Silas-directed World One pacing work (Kind Robots #4721). Choosing Oren's route in HD-06 should unlock a two-way passage to HD-18 Quiet Bedchamber, with the alternative decision still blocking it. Preserve 36 stable room IDs and restoreHouseProgress reachability. Add automated locked/open/save-resume regression coverage.

Implemented HD-06 to HD-18 two-way route, stock-choice lock and save restoration support in kind_robots commit 2c8ad007. Added regression assertions for locked, unlocked and restored House navigation. Awaiting implementation PR CI and safe merge.

2026-11-04 PT cleanup pass: merged as kind_robots #4729 (9905878, 'make Oren's rest
passage playable and save-safe'); the HD-06 to HD-18 two-way route, stock-choice lock
and save restoration are the whole task. Done.
<!-- note:end t-050 -->

## t-052 — e03 Morrow's Shift: replace template recipe sites with 64 authored sites in the live Earth stage

<!-- note:begin t-052 -->
Silas-directed 2026-11-05 PT (CONTROL.md "TWELVE-OVERWORLD STRUCTURE RESTATED"): World One is the quality bar; develop the other ten worlds in play order. e03 today serves district x device template text from overworldEventRecipes.json ("At Lost Transit Pass, return the pass..."). Ship 64 authored e03 sites in kind_robots (utils/memoryDungeon/morrowShift/) through overworldEventCatalog: recurring Earth cast that e10 already relies on (Mara, Dr Sen, Nurse Imani, Sal), the instant-discovery/puzzle/hazard pacing mix from t-051, choice echoes that make later sites remember earlier decisions, and an 8,8 finale that seeds e04's arriving magic. Keep save compatibility: legacy care/risk ids replay, both Chronicle photograph sites (1,3 / 6,4) and their choices are untouched. Also align the campaign viewpoint contract with one lead per pair (e01/e02 Pip, e07/e08 Vesper) and the storyline-dependent e11 lead. Out of scope, next tasks: the e03 dungeon behind 6,2 Sublevel B, e04 authored revisit, painted art.

2026-11-05 PT: kind_robots#4778 serves 64 authored e03 sites
(utils/memoryDungeon/morrowShift/) in the live Earth stage: 18 instant discoveries,
puzzles, hazards, 53 choice echoes, recurring cast for e10, an 8,8 finale that seeds e04
magic, and legacy care/risk saves that still replay. The PR also sets one lead per pair
(e01/e02 Pip, e07/e08 Vesper) and adds memoryLeadFor (e11 is Scylla when Char was lost).
All verifyMemory* tests, the World One playtest and vue-tsc passed locally. Next: t-053
e03 Sublevel B dungeon, t-054 e04 authored revisit, t-055 e08 Vesper-POV rewrite, t-056
e01/e02 Pip camera reconciliation.

2026-11-05 PT: kind_robots#4778 merged (1df7185) with 13/13 checks green; close-out
conductor#7041 merged. Done. Next in play order: t-053 e03 dungeon (waiting -> ready now
that t-052 is done), t-054 e04, t-055 e08 Vesper POV; t-056 waits on Silas.
<!-- note:end t-052 -->

## t-053 — e03 dungeon: the Sublevel B after-hours archive behind 6,2

<!-- note:begin t-053 -->
Silas 2026-11-05 PT: every overworld has its own dungeon. e03's 6,2 Sublevel B threshold (authored in t-052, kind dungeon; care = signed key log with Walt, risk = borrowed Lena Kowalczyk badge) opens the locked archive under the Research Annex where the researcher's unfinished project (the sleep thread at 2,7/3,7) is stored. Build a 6x6 36-room dungeon on the House That Remembers pattern: justified room routes, treasure, rest/hazard/puzzle variety, a guardian, and alternate resolutions that read the key-log vs badge choice. Mundane Earth: no working magic. 3,6 Flats basement cages is a second threshold to decide (side wing or e04 hook).

2026-11-05 PT: kind_robots PR (claude/memory-t053-sublevel-b) ships Sublevel B with 36
authored rooms (utils/memoryDungeon/sublevelB/). Entry depends on the 6,2 escort or
badge choice. Hollis is a conversation guardian, with three endings
(return/finish/confess), two earned shortcuts, a torch-battery resource, 50 echoes and
replay-based restore. A new store and stage are entered from e03 6,2. All verifyMemory*
tests and vue-tsc pass, and real-app screenshots were taken at 390/768/1440. Follow-ups:
painted art, and e04/e10 reading the Sublevel B ending.

2026-11-05 PT: kind_robots#4794 merged (98ba734, 13/13 checks green after a one-scroll-
region layout-contract fix); review close-out conductor#7062 merged. Done. Next in play
order: t-054 e04 authored revisit.
<!-- note:end t-053 -->

## t-054 — e04 The Unbelieving City: authored revisit of e03's 64 places

<!-- note:begin t-054 -->
Replace e04's template recipe sites with authored ones on the same e03 places (same `place` names and coordinates), now haunted by arrived magic: the horror-register even world. Read e03 flags (8,8 risk = Morrow spoke the working; 3,3 Jun's letter; 4,6 Sal truth/bluff; 5,7 Imani; 8,6 Tilly's fountain). Keep photo sites 2,2 / 7,6 and the 8,8 tide-gate choice ids (open/seal/divert) unchanged: it is the e03/e04 pair's major storyline choice. Include e04's dungeon.

2026-11-05 PT: kind_robots PR (claude/memory-t054-e04) adds 64 authored e04 sites
(utils/memoryDungeon/unbelievingCity/) on e03's exact places, with 18 instants and 139
echoes that reach e03 and the Sublevel B ending. Photo sites and the 8,8 tide gate keep
their choices and flags; Char and Scylla come on screen at the gate. The catalog now has
an AUTHORED_WORLDS table. All verifyMemory* tests, vue-tsc and layout-contract pass.
Follow-ups: e04 dungeon behind 6,2, painted art.

2026-11-05 PT: kind_robots#4795 merged (13/13 checks green); review close-out
conductor#7064 merged. I checked the real app at 390/1440: e04 Mara's roll call renders
with echoes and cards. Done. Next in play order: t-055 e08 Vesper-POV rewrite (ready),
then e05/e06 authored sea, e04's dungeon.
<!-- note:end t-054 -->

## t-056 — Name the researcher (Rowan) as the e01/e02 and e09 lead; Pip stays a supporting NPC

<!-- note:begin t-056 -->
FOR SILAS: You said each of the first eight overworlds keeps one protagonist for both rounds, and the finale replays "the same four" (Pip, Morrow, Char-for-Scylla, Vesper), so e01/e02's lead is Pip. But shipped World One is told through the displaced Earth researcher who traded lives with Morrow (prologue, Chronicle photos, House endings), and Pip is a secondary character there. Kind Robots now records Pip as the e01/e02 viewpoint in the campaign contract only; no Briar text or save was changed. Decide one: (A, recommended) keep the researcher as the World One player character and make Pip the in-story lead/companion whose choices the researcher shares, so no shipped scene is rewritten; (B) rewrite World One's camera to Pip, a large rewrite touching the prologue and House endings; (C) the researcher is the true fourth protagonist and e09's finale lead becomes the researcher. Reversible; under the 2026-09-30 rule, A is adopted after 7 days unanswered.

DECIDED by Silas 2026-11-05 PT (CONTROL.md "RESEARCHER IS THE e01/e02 AND e09 LEAD"): the main character is the researcher, he/him, with an androgynous name (agent-chosen: Rowan). Not option A/B/C as written. Implement: a single name constant, the campaign viewpoint contract (e01/e02/e09 = researcher, drop the pip perspective), name him in the prologue and in e03 where Earth people address Morrow, he/his for the researcher. Pip stays the goblin courier NPC. e09 scene rewrite is t-057.

2026-11-05 PT: kind_robots PR (claude/memory-rowan-researcher) adds
MEMORY_RESEARCHER_NAME = 'Rowan'. It makes e01/e02/e09 the researcher's viewpoint (drops
pip), names him in the prologue, and has e03 call Morrow Rowan, with he/his for Rowan.
All verifyMemory* tests, the World One playtest and vue-tsc passed. Pip stays a goblin
NPC; e09 scene rewrite is t-057.

2026-11-05 PT: kind_robots#4779 merged (7b82a5b, 13/13 checks green); review close-out
conductor#7050 merged. Done. Next: t-057 e09 Rowan-led rewrite.
<!-- note:end t-056 -->

## t-058 — e05 Scylla's Shore: replace template recipe sites with 64 authored sites

<!-- note:begin t-058 -->
Silas 2026-11-05 PT (CONTROL.md "TWELVE-OVERWORLD STRUCTURE RESTATED"): develop the remaining worlds in play order at the World One bar. e05 is Scylla's lead: real time travel into her younger self in the sea palace, days before she and Char first ran away, with the e04 tide-gate outcome remembered (memoryCharFate: lost / alive). Follow the e03/e04 pattern: utils/memoryDungeon/<world>/ row modules wired through AUTHORED_WORLDS in overworldEventCatalog.ts, pacing mix, echoes of e04 8,8 and e03/e04 anchors, legacy care/risk saves, and fixed sites that keep their choices: Chronicle photos and 8,8 run-again / stay / tell-char (the departure choice). One 8x8 underwater palace geography (childhood/court, craft and servants, waterways, exit and shore) that e06 will revisit.

2026-11-05 PT: kind_robots PR (claude/memory-t058-e05) adds 64 authored e05 sites
(utils/memoryDungeon/scyllasShore/) with 19 instants and 94 echoes, and remembers all
three e04 tide-gate outcomes. The 4,6 Glass Throat is the dungeon threshold. Photo and
8,8 departure choices are unchanged. Sea openings now combine the campaign line with the
authored opening and its echoes. All verifyMemory* tests, vue-tsc and layout-contract
pass. Follow-ups: e05 dungeon, t-059 e06.

2026-11-05 PT: kind_robots#4796 merged (13/13 checks green); review close-out
conductor#7066 merged. Done. resolve_deps unblocks t-059 (e06).
<!-- note:end t-058 -->

## t-059 — e06 Undertide Crown: authored horror revisit of e05's palace

<!-- note:begin t-059 -->
Even world, horror register: the same e05 places, warped (rewritten testimony, coercive repetition, looping corridors that still admit a fair route). Keep 7,7 Char-agency choices (MEMORY_CHAR_AGENCY_CHOICES) and 8,8 publish-twin-testimony / protect-private-memory exactly; Chronicle photos fixed. Never silently undo a witnessed e04 death. Pattern: e04 (unbelievingCity) on e03.

2026-11-05 PT: kind_robots PR (claude/memory-t059-e06) adds 64 authored e06 sites
(utils/memoryDungeon/undertideCrown/) on e05's exact places, with 17 instants and 200
echoes. Every e05 departure and e04 gate outcome is remembered. Photos, 7,7 Char-agency
and 8,8 witness-bell choices are unchanged. The dead SEA_KEY_SCENES table is removed, so
seaNarrative now returns campaign lines only. All verifyMemory* tests, vue-tsc and
layout-contract pass.

2026-11-05 PT: kind_robots#4803 merged (13/13 checks green); review close-out
conductor#7070 merged. Done. e03 through e06 and the e03 dungeon are now authored. Next
ready: t-060 e04 dungeon, t-055 e08 Vesper POV, t-057 e09 Rowan lead.
<!-- note:end t-059 -->

## t-060 — e04 dungeon: the flooding archive behind 6,2

<!-- note:begin t-060 -->
Every overworld has its own dungeon (Silas 2026-11-05). e04's 6,2 threshold is Sublevel B flooding with seawater. Build it on the Sublevel B engine (utils/memoryDungeon/sublevelB/): ideally extract a shared authored-dungeon reducer (graph, shortcuts, gates, replay restore) first, then author 36 horror-register rooms that remember the e03 Sublevel B ending (SB-35 return/finish/confess) and the e03 6,2 entry. Wire like memory-dungeon-sublevel.vue from the e04 stage.

2026-11-05 PT: kind_robots PR (claude/memory-t060-dungeon-engine) extracts the shared
authored-dungeon engine (utils/memoryDungeon/authoredDungeon/) and store helper
(stores/helpers/authoredDungeonStore.ts), with Sublevel B rebound and behavior
unchanged. It adds the Drowned Archive: 36 flooded rooms on Sublevel B's plan, 141
echoes (34 rooms remember their dry twin), the sea's-ledger guardian, and
salvage/rescue/testify endings, entered from e04 6,2. All verifyMemory* tests, vue-tsc
and layout-contract pass.

2026-11-05 PT: kind_robots#4827 merged (13/13 checks green); review close-out
conductor#7084 merged. Done. The shared authored-dungeon engine is on main, so the
e05/e06 dungeons behind 4,6 are now content plus a binding.
<!-- note:end t-060 -->

## t-061 — e05 dungeon: the Glass Throat service tunnels under the sea palace

<!-- note:begin t-061 -->
Silas 2026-11-05 PT: every overworld has its own dungeon. e05's 4,6 Glass Throat (an intake shaft at the Tide Observatory) drops into the palace's old service tunnels, where the whole sea-works breathes. Build 36 hand-written rooms on the shared authored-dungeon engine (utils/memoryDungeon/authoredDungeon/ + stores/helpers/authoredDungeonStore.ts), like Sublevel B: warm-register, Scylla's lead, younger Char and Oren, the third-night escape timeline. Entry variants from the e05 4,6 choice; a conversation guardian; three endings that later worlds can read; echoes of e04 tide-gate flags and e05 anchors. Mount from the e05 stage at 4,6.

Breathing Works (e05 dungeon) on the shared engine; PR kind_robots#4833.

Merged kind_robots#4833 (66fb270).
<!-- note:end t-061 -->

## t-062 — e06 dungeon: the warped service tunnels under the Undertide Crown

<!-- note:begin t-062 -->
e06's 4,6 is the same Glass Throat, warped. Build the horror twin of t-061's tunnels on the same plan (as the Drowned Archive is to Sublevel B): every room remembers its e05 twin and the t-061 ending, plus e05 departure flags and e04 tide-gate flags. Coercion, repetition and erasure as dread; Char's agency first.

Choking Works (e06 dungeon), the Breathing Works warped on the same plan; PR
kind_robots#4835. Also restores Fenn Dunlin's canon name in the Breathing Works.

Merged kind_robots#4835 (30cf426).
<!-- note:end t-062 -->

## t-065 — Audit merged PRs for each task released in the 2026-11-10 twelve-world reset and close only proven-complete scope

<!-- note:begin t-065 -->
Kaizen from the twelve-world roadmap reset review (worker/memory-dungeon-twelve-world-roadmap-20261110): 21 claimed/review tasks went back to ready in one commit. For each, list its merged implementation PRs against the TWELVE-WORLD-DELIVERY-ROADMAP.md acceptance cells, record the evidence in the per-world verification ledger, and either close the proven slice (split remaining scope into a new task) or leave it ready with a one-line "remaining:" summary. Do not reimplement shipped code.

Audited all 24 stale reset tasks against merged PR evidence; published RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md on worker branch. No task falsely marked done; per-task remaining acceptance and twelve-world matrix documented. PR pending CI.

2026-11-10 PT Reviewer: merged conductor PR #7221 (squash 15f497d5) after all 25 checks
passed; handoff check failed on first open (missing template headings) and passed after
the Reviewer restructured the body. Audit ledger RESET-TASK-EVIDENCE-
AUDIT-2026-11-10.md: 0 of 24 tasks proven complete, all left ready; spot-checked
#4957/#4959 merges in kind_robots main. Kaizen t-066 copies each task's remaining-
acceptance line into its note.
<!-- note:end t-065 -->

## t-066 — Copy each reset task's remaining-acceptance line from RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md into its task note

<!-- note:begin t-066 -->
Kaizen from the t-065 review (conductor PR #7221). The audit ledger lists remaining acceptance for 24 ready tasks but none of their notes point at it, so claimers re-derive the gap. Append one dated "remaining:" line per task (via close_task.py --append-note or task-events, no status change) that links the ledger row and names the next executable check. Documentation only; do not close any task.

Added dated remaining-acceptance evidence pointers and next executable checks to all 24 reset task notes. Conductor PR forthcoming; do not close unfinished gameplay tasks.

2026-11-11 PT Reviewer: squash-merged conductor #7257 (a752515d) after all checks green
on d6db6ab3. All 24 reset tasks now carry a dated remaining-acceptance line linking the
ledger row; no status changed. Kaizen t-067.
<!-- note:end t-066 -->

## t-067 — Add a sweep check that flags any memory-dungeon task closed done while its note's latest 'remaining:' line is not marked met

<!-- note:begin t-067 -->
Kaizen from the t-066 review (conductor PR #7257). The 24 reset tasks now carry dated "remaining:" acceptance lines, but nothing stops a later close-out from marking one done on a partial slice — the exact "done is not acceptance" failure the reset fixed. Add a small check (script + test) that fails when a done memory-dungeon task's note has a "remaining:" line without a later "remaining met:" / evidence line. Reversible, CI-tested; no task status changes.

Added a done-task latest-remaining acceptance guard, regression tests, and session-sweep integration; implementation PR pending exact-head CI.

2026-11-12 PT Reviewer: squash-merged conductor#7294 (f6405e8a) after all checks passed
on head ee807690; check reports OK on main and runs in session_sweep as
memory_dungeon_acceptance. Kaizen: t-070.
<!-- note:end t-067 -->

## t-069 — Memory Dungeon achievement upgrade: 12 or more live achievements

<!-- note:begin t-069 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 0 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5044 (0b547b4), all checks green: 20 live achievements from medal diffs in syncAchievements, reality completions e01-e06, minefield escape and the Warden win; hydrate/loadCheckpoint never award; site-level memory-master unchanged. Catalog seed run succeeded. Left: medals earned before this shipped are not back-filled; realities e07+ not mapped (Hoshimori covered by medals).
<!-- note:end t-069 -->

## t-070 — Run the memory-dungeon acceptance guard in the roadmap-validation CI job so a done-without-evidence close-out fails before merge

<!-- note:begin t-070 -->
Kaizen from the t-067 review (conductor PR #7294). scripts/check_memory_dungeon_acceptance.py currently runs only in session_sweep.py, so a close-out PR that marks a task done while its latest "remaining:" line is unmet still merges and is caught only by a later sweep. Add the check to the CI job that validates roadmap YAML (path-filtered to projects/memory-dungeon/roadmap.yaml is fine), with a test or smoke step proving it fails on a seeded bad roadmap. Reversible, CI-only; no task status changes.

CI validation now invokes scripts/check_memory_dungeon_acceptance.py and runs a seeded negative/positive smoke against a temporary roadmap; PR pending checks.

2026-11-12 PT review: rejected conductor#7326 at head 0bff092 (pass 1, quality). Details
in the PR comment and retry_context.

2026-11-12 PT review: merged conductor#7326 at head d7008837 (squash 18438ab7) after the retry fixed the workflow YAML. All 26 checks green including Validate roadmap YAML and Python test suite; guard and smoke also run locally. The roadmap-validation job now runs check_memory_dungeon_acceptance.py and a seeded bad/good smoke. Kaizen: t-071.
<!-- note:end t-070 -->

## t-071 — Parse every .github/workflows/*.yml from a workflow other than ci.yml so an unparseable CI file shows as a red check

<!-- note:begin t-071 -->
Kaizen from the t-070 review (conductor#7326). Head 0bff092 made .github/workflows/ci.yml unparseable; GitHub then ran none of its jobs and the PR showed 16 green checks instead of 26, so nothing was red. Add a step to the Static checks workflow (or any workflow that is not ci.yml) that yaml.safe_loads every file under .github/workflows/ and fails on the first parse error, with a pytest that seeds one bad file. Reversible, CI-only; lives in this roadmap because the conductor project is finished and takes no new tasks.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

2026-11-24 PT: done. scripts/check_workflow_yaml.py yaml.safe_loads every
.github/workflows/*.yml|*.yaml and fails on a parse error, a non-mapping root or a
missing `jobs` mapping. It runs as the "Every workflow file parses" step of the Static
checks job in security-audit.yml (not ci.yml). tests/test_check_workflow_yaml.py seeds
a mis-indented ci.yml and asserts exit 1; all 72 current workflow files parse.
<!-- note:end t-071 -->

## t-072 — Add a .github/pull_request_template.md that mirrors the AGENTS.md Worker handoff headings so connector-opened worker PRs start from the template

<!-- note:begin t-072 -->
Kaizen from the t-029 review (conductor#7451). This is the sixth `Validate Worker PR handoff` miss on this project; #7453 (t-025) is the seventh. LEARNING-REPORT flags the same pattern for connector-only Workers. The GitHub MCP server tells agents to look for a pull_request_template.md before calling create_pull_request, and conductor doesn't have one. Add one that lists exactly the six headings `scripts/check_pr_handoff_template.py` requires, plus the optional Flags section. Add a pytest that asserts the template satisfies `missing_sections()` == []. Reversible and docs/CI-only. It lives in this roadmap because the conductor project takes no new tasks.

2026-11-15 PT: added .github/pull_request_template.md with the six required handoff
headings plus optional Flags, and a pytest pinning it to REQUIRED_SECTIONS. The
validator accepts the template. PR pending.

2026-11-15 PT: merged conductor#7455 (3584055) on green CI. The template now ships, and
a pytest pins it to the validator.
<!-- note:end t-072 -->

## t-073 — Define one typed witnessed-encounter evidence ledger shared by the Night Shift scenes and the t-029 economy reducer, before either binds outcome state

<!-- note:begin t-073 -->
Reviewer kaizen from the merge of conductor#7459 (t-025 Night Shift dialogue beats),
2026-11-15 PT; the Worker's own suggestion, raised twice now. The beats doc commits
evidence (`uniform-name`, `attendant-account`, `visiting-hours`, ...) "from the witnessed
scene event, not a free-floating inventory flag". Add the shared event type, a pure
commit-once reducer and save/restore tests in kind_robots so t-025's runtime binding and
t-029 both consume it instead of parallel booleans. No art, no UI.

Implemented typed witnessed-event ledger and adversarial save/replay tests in kind_robots branch worker/memory-dungeon-t-073-witness-ledger-6f1c9. Runtime binding remains separate follow-on work; exact-head CI pending.

Merged kind_robots PR #5231 at 0ee7f1c1acd98a15d9c0753c6f9ad159b1f5edfc after all eight exact-head GitHub Actions workflow runs completed successfully on e66724b65a5543ac7c79d13023e9330a2c37155c. Typed commit-once ledger and adversarial restore tests shipped. Runtime binding remains follow-on work.
<!-- note:end t-073 -->

## t-074 — Display delivered event art: catalog art status is hard-coded 'placeholder', so e03-e10 scene plates never show

<!-- note:begin t-074 -->
2026-11-20 assessment: overworldEventCatalog.ts art() always returns status 'placeholder'; the e03-e10 stages render scene art only when status === 'delivered', so every site shows 'Illustration pending'. Add a generated, committed manifest of delivered event-art paths (verified by ranged GET; the media host 404s HEAD), read it in the catalog, and add a contract test. Then re-key or re-commission choice art whose paths moved when e03-e06 sites were rewritten (current paths: e03 4/127, e04 7/127, e05 7/131, e06 9/139 choice images present).
2026-11-20 PT remaining met: kind_robots#5405 (merged c3ec947a) derives catalog art status from a committed delivered-art manifest (npm run memory:delivered-art, ranged GET probe); scene and choice plates now display when served. Contract in verifyMemoryOverworldEvents. Moved choice paths are re-commissioned in EVENT-OUTCOME- REQUESTS-PART-5.
<!-- note:end t-074 -->

## t-075 — Verify e03-e12 scene and choice render receipts and runtime plate coverage

<!-- note:begin t-075 -->
2026-12-03 PT reconciliation: implementation and request submission are recorded; render receipts and applicable automated acceptance remain. Do not rebuild delivered code or duplicate submitted jobs. See RECONCILIATION-2026-12-03.md.
2026-11-20 assessment: no establishing-scene image exists at any e03-e12 catalog path (ranged GET, 0/640). Queue one plate per authored site through the art ledger, verify delivery, and surface it via t-074's manifest. e11/e12 plates follow their authored sites (t-047).
2026-11-20 PT: every e03-e12 scene and choice plate that the media host does not serve is requested: EVENT-OUTCOME-REQUESTS-PART-4 (scenes, priority 60) and PART-5 (choices, 40), generated by kind_robots utils/scripts/exportMemoryArtRequests.ts; all prompts pass the server prompt contract. Remaining: renders, delivery, then npm run memory:delivered- art.

Remaining met: kind_robots#5407 and #5408 merged, 9/9 and 7/7 exact-head workflows successful respectively; 640 scene and 1,302 choice paths covered by the original 3,174-path request contract (87 preexisting paths verified at export), with all 3,087 missing paths rendered and attached in conductor Actions run 47299057694. Runtime loads plates directly; stale status-only manifest is tracked in t-080, not a runtime blocker. Live URL spot checks transfer to playtest per current standard.
<!-- note:end t-075 -->

## t-076 — Verify Hoshimori and ten later dungeon room and choice render receipts

<!-- note:begin t-076 -->
2026-12-03 PT reconciliation: implementation and request submission are recorded; render receipts and applicable automated acceptance remain. Do not rebuild delivered code or duplicate submitted jobs. See RECONCILIATION-2026-12-03.md.
2026-11-20 assessment: memory-dungeon-hoshimori.vue, memory-dungeon-hoshimori-night.vue and memory-dungeon-sublevel.vue (Sublevel B, Drowned Archive, Breathing Works, Choking Works, Furnace of Names) render no images at all. Wire existing delivered Hoshimori art where it fits, commission room and choice plates for the rest, and add display contracts.
2026-11-20 PT: kind_robots#5407 wires room and choice plates into all ten dungeons (Red Oven included) and scene/choice plates into the Hoshimori stages; requests in PART-6 (rooms, 30) and PART-7 (dungeon choices, 20). Remaining: renders and delivery.

Remaining met: kind_robots#5407 merged with 9/9 successful exact-head workflows; all 360 room and 834 dungeon choice render receipts checked and attached in conductor Actions run 47299057694 (also Hoshimori scenes/choices). Runtime bindings and art request contract shipped. Manual URL/visual checks unavailable and nonblocking under current standard.
<!-- note:end t-076 -->

## t-077 — Accept the four implemented e09-e12 dungeons after art and automated QA

<!-- note:begin t-077 -->
2026-12-03 PT reconciliation: implementation and request submission are recorded; render receipts and applicable automated acceptance remain. Do not rebuild delivered code or duplicate submitted jobs. See RECONCILIATION-2026-12-03.md.
2026-11-20 assessment: e01-e08 each have a playable dungeon; e09, e10, e11 and e12 have none. Author and build one dungeon per collision world on the authoredDungeon engine, with an earned exit, consequences and art, linked from its overworld.
2026-11-20 PT: kind_robots#5406 (merged) built the four late dungeons on the authored- dungeon engine: e09 Memory Vault (BV), e10 Specimen Stacks (SP), e11 Well of Records (WR), e12 Brine Tunnel (BT); 36 rooms, two entries, guardian, three endings each; verifyMemoryLateDungeons plays both entries to every ending. Remaining: room and choice plates (PART-6/7).

Remaining met: kind_robots#5406 merged with 9/9 successful exact-head workflows, four 36-room dungeons with both entrances and all three endings tested by verifyMemoryLateDungeons; #5407 wired plates and its nine workflows passed. All Parts 6/7 render receipts attached in conductor Actions run 47299057694. Final cross-campaign QA stays t-031/t-080.
<!-- note:end t-077 -->

## t-079 — Verify the implemented six-panel opening art and presentation

<!-- note:begin t-079 -->
2026-12-03 PT reconciliation: implementation and request submission are recorded; render receipts and applicable automated acceptance remain. Do not rebuild delivered code or duplicate submitted jobs. See RECONCILIATION-2026-12-03.md.
2026-11-20 assessment: the prologue is one background image, four paragraphs and one choice. Build a short illustrated intro (Rowan's life, Morrow's trade, arrival in Briar) with commissioned plates, skippable, saved, and accessible, leading into the existing prologue choice.
2026-11-20 PT: kind_robots#5406 (merged) added the six-panel illustrated opening before the prologue choice (Back/Next/Skip). Panel plates requested in EVENT-OUTCOME-REQUESTS- PART-4. Remaining: plate delivery and device check.

Remaining met: kind_robots#5406 merged, all nine exact-head workflows successful including Contract Tests, browser interruption and layout. Six-panel Back/Next/Skip intro is implemented; all six plates have successful attached render receipts in conductor Actions run 47299057694. Post-render manual device check is a nonblocking handoff observation under Nov 27 standard; final automated QA remains t-080.
<!-- note:end t-079 -->

## t-028 — Build e09-e12 collision finale and ~32 consequence-backed core endings

<!-- note:begin t-028 -->
Worlds 13-16: Thorned Crown, Paper Kingdom, Between Sea, Unwritten Country. Final children revelation must reframe the player's desire to reclaim their rightful body. Produce 3 endings × 4 distinct relationship epilogues with unique artwork, consent and no perfect reset, plus 256 map locations and 144 dungeon rooms. Tests cover endings reachable without spoilers.
2026-11-20 PT: e11/e12 built and authored (#5405, #5406). The e12 Last Door takes the e12 verdict and the final choice; verifyMemoryFinaleCollision proves all 32 core endings reachable through real routes, and the ending screen renders title, closing and epilogue. Remaining: 32 ending plates (PART-4) and device acceptance.

Remaining met: current-canon e09-e12 collision finale (not superseded 16-world pitch) implemented in kind_robots#5405/#5406, both merged and exact-head tests passed. verifyMemoryFinaleCollision reaches all 32 core endings; verifyMemoryLateDungeons covers all four dungeons, legal exits and all branch endings; all 32 ending plates (jobs 71226–71257) rendered with ArtImage attachments, verified run 47299057694. Nov 20 handoff records production e11/e12 device checks. Persistent scrapbook/ending gallery is separate t-078/t-068; no new campaign construction needed.
<!-- note:end t-028 -->

## t-040 — Memory Dungeon: deliver painted 6×6 House dungeon floorplans, not just the 8×8 overworld maps

<!-- note:begin t-040 -->
2026-11-11 PT remaining: Gameplay geometry is not painted art; require delivered 6×6 floorplan images and visual acceptance. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-040 row). FROM GITHUB ISSUE silasfelinus/kind_robots#4380 (https://github.com/silasfelinus/kind_robots/issues/4380), opened by @silasfelinus on 2026-10-28. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#4380`) so it closes on merge; the bridge closes it otherwise once this task is done.
### Gap confirmed October 27, 2026 PT The **original Briar / Dark Briar 8×8 overworld** already has rendered, delivered map assets (ArtJobs 46117 and 45570). PR #4379 fixes UI hardcoding that kept showing `briar-camp.svg`.
The **House That Remembers and Unremembered House 6×6 dungeon maps** remain interactive colored number grids, not painted floorplans. The existing `house-interior.webp` render is a room backdrop, not a coherent 36-room overhead atlas. No verified dedicated House atlas ArtJob was found in the Memory Dungeon art ledgers. Do not mark this House-map requirement complete on the strength of the 752/752 *other* delivered requests.
### Acceptance 1. Author **two original 6×6 top-down painterly maps**, one House and one mirrored House, each matching the existing immutable HD-01–HD-36 layout and paths/door orientations. Coordinate guide against `utils/memoryDungeon/house.ts` and `darkHouse.ts`. Render through normal durable Krea2 ArtJobs, record IDs, prompt, engine, image destination. 2. Deliver to predictable runtime media paths and verify actual image URLs via unauthenticated HEAD plus appropriate status, not just the request or `DONE`. 3. Integrate into `components/memory-dungeon/house-stage.vue` and `dark-house-stage.vue` beneath still-legible 6×6 clickable overlays; retain room orientation, disabled-state boundaries, reactivated 3D markers, keyboard focus, and SVG/design fallback on failed media. 4. Validate 390/768/1440-width one-screen layout, painted-map/room coordinate alignment, map visibility on first paint, save/resume compatibility and reduced-motion preference. No public-release human gate until art and adversarial QA complete.
Related: [Memory Dungeon master roadmap #4136](https://github.com/silasfelinus/kind_robots/issues/4136), [UI repair PR #4379](https://github.com/silasfelinus/kind_robots/pull/4379), [direct-media audit](https://github.com/silasfelinus/conductor/actions/runs/40429786760).
Scoped House atlas increment in review: immutable 6x6 row-major overlay and two Krea2 production requests. Do not close issue #4380 until both ArtJob IDs, delivered media, painted topology and rendered device acceptance are verified.
[Earlier history (2,600 chars) archived verbatim to projects/memory-dungeon/T040-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Partial House atlas acceptance: corrected original and mirrored map overlay geometry (zero grid gap and padding, square hitboxes) and reduced visited/available tint opacity so eventual painted 6x6 images remain visible. Added source contract assertions. ArtJobs 50365 and 50366 still have no verified delivered ArtImages; keep issue #4380 open.
Partial House atlas alignment increment merged as kind_robots PR #4423, squash f10f47dec14383c0564f0532bae3f6d51f5b1c6e. Removed grid padding/gaps, squared the 36 clickable hitboxes, lowered painted-map obscuration and kept outer-edge keyboard focus outlines inside both original and mirrored maps. New contract assertions; all 14 exact-head Actions workflows passed on fe7ca13be02052687576653140aa674dbd15fcff (Contract Tests #40814820167, TypeScript #40814820204, Layout #40814820212, Formatting #40814820236). No new ArtJobs. Existing Krea2 atlas ArtJobs #50365 and #50366 remain PENDING with 0/2 delivered and null ArtImage IDs in latest committed HOUSE-ATLAS-STATUS.json; fresh media HEAD could not run in this sandbox (DNS resolution failure). Remaining: verify delivered image URLs, painted six-by-six room topology, rendered 390/768/1440 layout, keyboard, reduced-motion and save/resume. Issue kind_robots#4380 stays open; project ACTIVE, no deployment or human gate.
Partial House atlas delivery increment: implemented a deterministic illustrated SVG architectural fallback beneath both pending Krea2 atlases, with six-by-six row-major registration, genuine adjacent doors only, and regression checks for geometry and source wiring. Existing ArtJobs 50365 and 50366 remain pending (0/2 delivered at Auto Art Generate #40823293659); painted topology and rendered device acceptance remain open. Focused Kind Robots PR and exact-head CI follow; do not close issue #4380 or mark human gate.
2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice landed (or was superseded) and the note itself lists remaining scope, so back to ready for the next slice rather than done.
Added six regression checks for committed House atlas delivery receipts, image IDs, destinations and aggregate counts. Both Krea2 jobs 50365/50366 now have delivered checkpoint entries with ArtImages 257966/257967. Live independent HEAD and rendered six-by-six topology/device QA remain outstanding; do not close issue #4380.
2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely the only agent working on this project currently, so any claimed roadmap items are likely stale"). Playtest-ready means the complete twelve-world game; see ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: committed art/HOUSE-ATLAS-STATUS.json verifies both painted 6x6 maps delivered: jobs 50365/50366, ArtImages 257966/257967, exact original/mirrored atlas paths. Current houseAtlas.ts and six-by-six House stage bindings plus merged #4423 geometry contract establish implementation. Independent live media/device inspection unavailable; current standard treats concrete successful assets with bindings and no affirmative defect as sufficient, and transfers visual observations to t-080. Existing source issue #4380 may now close through normal projection.
<!-- note:end t-040 -->

## t-044 — Hoshimori e08: complete 64-site yokai horror map, 36 rooms and cross-pair consequences

<!-- note:begin t-044 -->
2026-11-11 PT remaining: Verify 64 distinct authored e08 sites, 36-room dungeon, consequences, Vesper POV, full route. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-044 row).
Finish the 64 e08 mirrored geographic sites and 36-room night-procession oven with 3 materially different guardian resolutions. Persist bounded Pip/Scylla/Char/Oren responses and cross-realm facts, ensure hostile spirits have identifiable motivations and meaningful nonlethal paths, and test same-landmark/different-state gameplay, alternate routes, refunds, death, seeds, save/restore and no earlier-realm regressions.

2026-11-02 PT: Implemented e08 Windward night mirror (5,1..8,2), eight authored sites, sixteen irreversible choices, earned southern-council gate, three-decision eight-way Windward account, console progress and save replay/forgery/retreat regression coverage on worker/memory-dungeon-t044-night-windward-20261102-c8f1. Focused Kind Robots PR and exact-head CI follow. Remaining 40 night sites, 36 Oven rooms, e08 final earned exit, gallery art and rendered acceptance. No ArtJobs or deploy.

2026-11-02 PT: Merged Kind Robots PR #4665 at eda7b6514ea526e98433a7f72b24ab234b69a5a2 after all eight exact-head workflows succeeded on a7752353205b90f930e5c42c94daecafd474d322 (runs 41467242772, 41467242872, 41467242861, 41467242757, 41467242743, 41467242742, 41467242923, 41467242811). World Eight now has 24 authored nightmare sites and earned Windward Council continuity. Remaining 40 sites, 36 transformed Oven rooms, guardian finale, gallery art/integration and full device QA. No ArtJobs or deployment.

2026-11-02 PT: Authored eight e08 Bellroad nightmare sites (5,3..8,4), 16 consequential choices, earned Windward account prerequisite, three-choice eight-way Bellroad testimony, 64 adversarial seeded routes, replay/forgery/photo guards and 32-site console progress. Focused Kind Robots PR and exact-head CI to follow. Remaining 32 e08 sites, 36 transformed Oven rooms, guardian consequences, art delivery, gallery integration and rendered QA. No ArtJobs or deployment.

2026-11-02 12:47 PM PT: Reviewer merged Kind Robots PR #4667 at 11bb8ae9473d143c23d0785560f43fa29c1aa077 after all eight exact-head GitHub Actions workflows passed on 87f5450ba90141cb30197a1859e8f17754c66a9b (Contract Tests 41504090307, Memory browser 41504091019, formatting 41504090254, TypeScript 41504090234). Bellroad adds eight mirrored night sites, 16 choices, earned Windward gate, eight distinct witness accounts and 64 seeded adversarial cases; e08 now 32/64 authored locations. Return READY for remaining 32 sites, 36 transformed Oven rooms and final consequences. No new ArtJobs, deployment or human gate.

2026-11-02 PT: Authored eight Lowbank nightmare mirror sites (1,5..4,6), 16 distinct decisions, earned Bellroad entry gate, eight flood council accounts and 64 seeded adversarial routes with legacy 32-site saves, forgery, revisit and Earth-photo guards. Kind Robots worker/memory-dungeon-t044-southbank-20261102-k6r4; focused PR and exact-head CI pending. e08 40/64 authored on branch; 24 sites, 36 transformed Oven rooms, guardian finale, production art and device QA remain. No ArtJobs or deployment.

2026-11-02 PT: Reviewer merged Kind Robots PR #4675 at 57cfbe42f85cc7ecca459a920ea98de04ded5373 after all eight exact-head workflows passed on fa7e67f66ee40f23fbbc3661c6bd0d4abc867565. Contract Tests #41540544270 succeeded on rerun (four shards and verifier); TypeScript, formatting, Memory browser, layout, architecture, schema and Playbook passed. Lowbank adds eight e08 sites (40/64 authored), 16 choices, eight flood accounts and 64 seeded routes; restored Red Oven dungeon classification at 4,3. Remaining 24 sites, 36 Oven rooms, guardian consequences, art and device QA. No ArtJobs or deployment.

Authored four Southern Terraces nightmare sites (41-44) with eight exclusive choices, Lowbank-account access gate and seeded save/forgery tests; focused Kind Robots PR pending CI. Remaining 20 sites, transformed Oven, guardian and art/device QA.\n

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

2026-11-05 PT: Furnace of Names, e08's 36-room transformed Red Oven, on the shared
authored-dungeon engine (FN-NN echoes OV-NN; Kogane as registrar at FN-32; three endings
return-names / burn-ledger / vesper-signs), mounted from e08 4,3. PR kind_robots#4839.
This slice closes the '36 Oven rooms and guardian' scope only; remaining e08 sites,
earned exit, art and device QA stay open, so return READY after merge.

2026-11-05 PT: Merged kind_robots#4839 (7df50dc) after exact-head CI green on 8373dab:
Furnace of Names, e08's 36-room transformed Red Oven, with Kogane's guardian room and
three endings. Return READY: remaining e08 sites, e08 earned exit, gallery art and
device QA. No ArtJobs or deployment.

Focused e08 earned-exit increment: campaign completion now requires all 64 replay-valid night sites plus a completed Furnace of Names exit. Both council consequences and all three Furnace endings have adversarial contract coverage. Production art, gallery integration and rendered device acceptance remain.

Merged kind_robots#5253 as 0d5e14d after all eight exact-head workflows passed on c2cd7aa. e08 now completes only after 64 replay-valid night sites, an earned Southern Council consequence and a completed Furnace exit; both council branches and all three Furnace endings are adversarially covered. Remaining: production art delivery and final URL verification, 30+2 gallery integration, and rendered 390/768/1440 night-to-Furnace acceptance.

Remaining met: kind_robots#5253, #4839, #5407 shipped the 64-site e08 map, 36-room Furnace, earned Southern Council/Furnace completion and all room/choice bindings; #5253 exact-head checks all passed. Current verifyMemoryHoshimoriNight and verifyMemoryHoshimoriExit exercise replay, alternate choices, save restoration, both council outcomes and all three Furnace endings. Parts 4–7 all rendered with concrete ArtImage receipts (run 47299057694). Dedicated 30+2 collectible gallery remains t-045/t-033; final device observations t-080/t-046, not an additional map-build blocker.
<!-- note:end t-044 -->

## t-047 — Accept the implemented e09-e12 collision worlds, correct POVs and finale routes

<!-- note:begin t-047 -->
2026-11-11 PT remaining: Prove four *playable* 64-site maps, four dungeons, 8 fragments, 32 reachable core endings; reducer != playable campaign. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-047 row).
Silas 2026-10-30: supersede sixteen standalone experiences. The first four original/twisted paired acts remain e01–e08. The last four e09–e12 are linked collision/reconstruction overworlds revisiting original geographies, rather than four new independent concepts. Controllable Char joins the rotating POV cast, including continuity when original World Four Char died and Scylla time traveled. Mix authored encounter mechanics/monsters/characters across the four earlier places, collect missing cross-map fragments, and reach approximately thirty-two authored ending outcomes through major choices, while keeping the complete decision history and no hidden shortcuts. Reconcile orphan e13–e16 saves in a non-destructive migration. Gameplay, maps, art, device QA and public launch remain separate uncompleted work.

Began Silas's authoritative 12-reality redesign: first four original/twisted pairs e01-e08, then four returning geographical collision maps e09-e12. Finale POV is Earth protagonist, Morrow, controllable Char, Vesper. Defined eight displaced memory-fragment recoveries, conditional World Four Char causality, six durable two-world exit choices plus a last decision; 32 distinct title/closing-text ending contracts from four early hinge axes and final choice. Crossroads and Scylla choice affect separate epilogue. Preserve old e09-e16 claims as archived legacy save history without unlocking the new finale. Conductor canon and CONTROL are updated in companion PR. This is a scoped authored reducer/test increment; the actual four finale maps, full cinematics and art are not shipped. User requested continuing larger implementation afterward.

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

2026-11-20 PT: kind_robots#5405 (merged) made e11 and e12 playable stages (shared finale
console, replay-only fragments, Last Door). kind_robots#5406 (merged 85e4f119) authored
all 64 e11 and 64 e12 sites plus the 96 boilerplate e09/e10 sites; contract: no world
shows recipe boilerplate. Remaining: their art (PART-4/5 ledgers) and device acceptance.

Remaining met: verified merged kind_robots#5405, #5406, #5407, #5408; all their exact-head checks succeeded (recorded in HANDOFF-2026-11-20.md and Dec 4 audit). verifyMemoryOverworldEvents covers 64 authored sites and legal collision choices, verifyMemoryLateDungeons covers all four 36-room dungeons and both entries, verifyMemoryFinaleCollision covers all 32 endings. Parts 4–7 all 3,087 render receipts have attached ArtImages in Actions run 47299057694. Nov 20 handoff records real production e11/e12 390/820/1440 checks; post-render observations are nonblocking under current standard and remain in t-080. No new content or jobs.
<!-- note:end t-047 -->

## t-055 — e08 Hearth of Perfect Safety: rewrite the 16 night sites to Vesper's POV and finish the map

<!-- note:begin t-055 -->
2026-11-11 PT remaining: Audit every authored night site for Vesper's POV, original horror and earned consequences. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-055 row). Silas 2026-11-05 PT: the first eight overworlds keep one protagonist per pair, so e08 is Vesper's, not Scylla's (kind_robots#4778 already moved the viewpoint contract). hoshimoriNight.ts's 16 playable sites and store still describe "a separate Scylla-viewpoint expedition". Rewrite them from Vesper's POV without changing coordinates or choice ids, keep the Junji-Ito-tonal psychological/architectural horror register, then continue toward 64 sites and the dark Oven per t-044. Char's fate branches still apply through campaign flags, not through POV.
Reframed all 48 currently authored e08 Hoshimori night sites from incorrect Scylla protagonist to Vesper, preserving stable choice IDs and Char agency. Remaining: expand to 64, validate runtime and browser, polish Vesper-specific outcomes; PR pending CI.
PR silasfelinus/kind_robots#4981 merged as b11622472e84b427b28b1a9bf282da85179fd523 after eight exact-head workflows passed. Reframed 48 existing e08 sites for Vesper without changing choices or Char agency. Remaining 16 sites and playable traversal/art verification are unfinished; return task to ready, not done.
Added 16 authored e08 southern Hoshimori sites, bringing the map to 64, with two consequential Vesper-led choices per site, updated reachability validator and seeded replay/forgery tests. Focused Kind Robots PR pending CI; art and rendered device QA remain.
[Earlier history (3,470 chars) archived verbatim to projects/memory-dungeon/T055-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
PR silasfelinus/kind_robots#5110 merged as 107ea3037aa918330686866c5e5ade89540c3df4 after all six exact-head workflows passed on b790a13e438c444e18006893d58d50ae144cd8f1. Both e08 Furnace entry choices now run integrated 36-room earned-exit and save-restore tests. Remaining actual rendered button/reload, full campaign ending propagation, production art and responsive QA.
e08 night console now correctly credits Vesper and shows the actual 64-site authored count with the Furnace entry at 4,3. Added source-contract regression assertions for POV, site count and earned entrance. CI pending; real rendered UI, mid-dungeon reload, campaign ending propagation and production art remain.
PR kind_robots#5112 merged as 26bfb792 after all six exact-head checks passed on 2b5ca3a. The e08 night console now shows Vesper, 64 authored sites and the earned Furnace entry. Remaining rendered browser entry/reload, ending propagation, art and device acceptance. Keep active and ready.
Added adversarial Furnace tests for all three Kogane guardian resolutions, both entrance histories, all three endings, and restored-save replay. CI and actual rendered browser verification remain outstanding.
2026-11-13 04:52 PT: PR silasfelinus/kind_robots#5114 merged as 68b524acb73bdbb470549a8b3bd20e732e1211cc after all six exact-head GitHub Actions checks passed on fa098c5611c9e1d65c19de7c12b9312aa74e78fb. Added 18 guardian-entry-ending adversarial paths and replay/save integrity. Task remains ready: rendered e08 Furnace entry, mid-dungeon reload, campaign-ending propagation, production art and viewport QA remain unfinished.
Added interruption/save-restore assertions at FN-12, FN-24, FN-31, guardian and climax for both e08 Furnace entries; climax selection alone must not count as an earned exit. Implementation PR and exact-head CI pending. Real browser reload, art delivery and campaign propagation remain.
2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely the only agent working on this project currently, so any claimed roadmap items are likely stale"). Playtest-ready means the complete twelve-world game; see ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: kind_robots#5112 and #5253 merged, exact-head workflows successful, current HoshimoriNight test asserts Vesper POV, 64 sites, seeded alternate choices and save integrity, HoshimoriExit requires all sites and completed Furnace with both council branches and three endings. All late scene/choice and room plates rendered (run 47299057694). Dedicated gallery and final visual observations tracked by t-045/t-080. Do not reauthor the completed map.
<!-- note:end t-055 -->

## t-057 — e09 Briar collision: Rowan leads, goblin Pip becomes a companion

<!-- note:begin t-057 -->
2026-11-11 PT remaining: Verify playable Rowan-led e09 route, Pip companion, earned memory fragments, ending callbacks. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-057 row).
Silas 2026-11-05 PT: the researcher (Rowan) leads e09, not Pip. briarCollision.ts, briarCollisionRoute.ts, briarCollisionWitness.ts and the e09 stage (components/pages/memory-dungeon-briar-collision.vue) are written with Pip as the acting lead ("Pip spots...", "Pip exposes..."). Rewrite them so Rowan acts and Pip, the goblin courier, is a companion who still contributes courier knowledge. Keep coordinates, choice ids, fragment ids and save keys. Also update conductor story/BRIAR-COLLISION-PIP-QUESTS.json framing.

Rowan now owns e09 witness callbacks for both e02 verdict branches; no choice IDs, flags, or keys changed. Partial t-057 scope; remaining route and stage narration needs rewriting. Kind Robots commit 266c26f.

2026-11-05 PT: Witness callbacks merged in kind_robots#4811 (0529682f; 8/8 exact-head checks green). Remaining t-057: Rowan-led e09 main scenes, route, stage, Conductor quest JSON, and adversarial branch validation. No ArtJobs or deployment.

Focused e09 office scene rewrite in kind_robots: Rowan coordinates evacuation and breaks the clock, while Pip retains courier oath expertise. Remaining route, stage and story JSON need separate passes; keep task active.

2026-11-05 PT: Merged Kind Robots PR #4820 (26ae0ec01cb759370f6230b1c2e1661cdd9dc5bc), exact head 52b5c5d passed all eight workflows. Rowan now directs Briar Office evacuation, witness privacy and clock break; IDs and effects unchanged. Remaining: connecting e09 scenes, stage presentation, Conductor story documentation and adversarial branch tests. No ArtJobs or deployment; keep active.

Focused e09 Rowan-led reception and wolf turnstile rewrite on worker branch; remaining route and stage still need follow-up. No choice IDs or effects changed.

Merged kind_robots PR #4821 (merge 2c46276a) after all eight exact-head checks passed on c9190e87. Rowan now leads reception and wolf turnstile; Pip supports. Remaining e09 stage, rootbound server, Conductor quest JSON and adversarial verdict tests; task is not complete.

Rootbound server e09 scene rewritten for Rowan agency while preserving IDs, flags, effects and Pip's courier expertise. PR and CI verification pending; broader t-057 remains incomplete.

Merged kind_robots PR #4823 (68e5ec06d949366147f3cad81c357b5e5deb6ea5); all eight workflows passed on exact head 2407f7aa. Rootbound server Rowan viewpoint fixed; remaining stage, quest JSON and adversarial verdict coverage require further work. No ArtJobs or deployment.

Writer-only e09 quest packet corrected to Rowan viewpoint across six historical openings and two scene choice sets. Preserve all fragment, choice, flag and route identifiers. Conductor PR pending; stage and executable branch tests remain.

Focused e09 Rowan visual-lead correction in Kind Robots PR #5137: three establishing art subjects and three choice subjects now depict Rowan directing the action with Pip as courier companion; executable source contract added. CI pending, no real ArtJobs or production images. Remaining route, stage, witness, ending and rendered-art acceptance still open.

2026-11-14 PT: Rewrote nine e09 playable console strings to make Rowan the acting researcher and Pip the courier companion, including entry, map accessibility, recorded outcomes and Chronicle. Kind Robots PR #5151, head c1e57139, pending exact-head CI. No IDs or save state changed; route, quest JSON, branch QA and art remain.

2026-11-14 09:46 PT: e09 Rowan-led stage copy PR silasfelinus/kind_robots#5151 merged as 63dfbfed after seven exact-head checks passed on 4ed3051. This is partial t-057 scope. Continue e09 route and Conductor quest JSON reconciliation, adversarial branches, art and rendered UI verification; no deployment.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

2026-11-20 PT: kind_robots#5406 (merged) authored the 42 remaining e09 sites (Rowan
lead, Pip companion); e09 now has no recipe sites. Remaining: plates (PART-4/5) and
device acceptance.

Remaining met: kind_robots#5151 and #5406 merged, exact-head workflows passed. Current e09 stage explicitly names Rowan as acting researcher and Pip as courier, Conductor story/BRIAR-COLLISION-PIP-QUESTS.json viewpoint Rowan, 64 authored sites and legal/replay-safe fragments in verifyMemoryOverworldEvents. Part 4/5 paintings have attached render receipts in run 47299057694. Final device and campaign acceptance stays t-080. No rewrite of already delivered work.
<!-- note:end t-057 -->

## t-030 — Build scene-art production manifest and twelve-world coverage checks

<!-- note:begin t-030 -->
2026-11-11 PT remaining: Twelve-world 30+2 galleries, ArtJob queue IDs and delivered images still need per-world verification. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-030 row). Each of 1,024 overworld tiles and 576 dungeon spaces must have art direction or contextual environmental treatment. High priority unique art: cinematic prologue, NPCs, major choices, 32 Earth photographs, 16 guardians, 64 achievements and 12 ending variants. Queue traceable ArtJobs only via existing durable pipeline; report submitted vs DONE vs delivered IDs truthfully, with fallback coverage while art is pending.
World One source art manifest now specifies 64 Briar sites, 36 House rooms, major portraits, monsters, environments, animation frames, card-back choices and 32 reusable realm cards (30 local, 2 cross-realm). An explicit delivery gate prevents undelivered images from being selectable. PR review and required workflows remain pending; no ArtJobs have been submitted or delivered by this connector session.
Source-backed World One art production and 32-card collectible gallery infrastructure merged in Kind Robots PR #4132 (commit 44baa030ce4aafa0b3dd8269db5700782ba84f10), all PR workflows green. Conductor PR #6603 also merged new sixteen-realm gallery quality gates and 32 pending Flux2 Klein art requests. [...]
[Earlier history (4,588 chars) archived verbatim to projects/memory-dungeon/T030-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Scoped original House art integration: 36 authored room paintings and 73 distinct choice-outcome destinations, with invalid-choice protection, saved-ending selection, and two-stage fallback. Focused Kind Robots PR and exact-head CI pending. Full art visual acceptance, mirrored House, map backgrounds, portraits, gallery and future realities remain unfinished.
2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice landed (or was superseded) and the note itself lists remaining scope, so back to ready for the next slice rather than done.
Added World One manifest coverage assertions for every authored overworld and dungeon choice, all 32 collectible cards and Chronicle photos. Kind Robots PR and CI verification pending; broader 16-realm ArtJob delivery remains open.
2026-11-06 PT: kind_robots PR #4860 merged at e95dea9915b5c7a0075c5a2bb9d0a80b78601b42 after eight exact-head Actions workflows passed on 81fb8a94669d9e4afe815ccad636cb149bdc5a89. World One manifest now checks authored Briar/House choice art, 32 collectible card briefs and Chronicle photos. Remaining t-030: all sixteen realms, durable ArtJobs, delivered image coverage. No ArtJobs or deployment.
Added twelve-playable-world production-art acceptance ledger distinguishing authored, submitted, rendered, delivered and viewport-accepted art; historical 752 ArtJob receipts remain separate from 384 gallery attachments. Conductor PR pending. Next: reconcile live ArtJob/ArtImage IDs and attachment URLs for e01/e02, resubmit only missing work.
2026-11-13 PT: Conductor PR #7341 merged at ca2cf2b9af4c4c32ede00141de4c7a1115028ab4 after Worker PR CI, Security Audit, Process task events, and rerun handoff checks passed on c2321e2. The twelve-world art acceptance ledger is documentation only. Return ready for e01/e02 durable ArtJob-to-ArtImage and live attachment reconciliation; no new art submitted or visual acceptance established.
2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely the only agent working on this project currently, so any claimed roadmap items are likely stale"). Playtest-ready means the complete twelve-world game; see ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: merged #5407 implements full-game exportMemoryArtRequests.ts source-backed production manifest; current exact-head Contract Tests 47315678064 job 144984353593 explicitly verifies 3,174 unique scene, choice, room, opening and ending media paths with contract-safe prompts and runtime bindings, all 12 world graphs, and original Briar/House manifest coverage. 3,087 newly requested images all rendered with attached ArtImages in 47299057694. Independent old receipt reconciliation and dedicated 30+2 collections/photographs remain t-035/t-033/t-023/t-045/t-080; manifest/coverage tooling itself is delivered.
<!-- note:end t-030 -->

## t-009 — Author floor story, recurring cast and consequential decisions

<!-- note:begin t-009 -->
2026-11-11 PT remaining: Audit twelve-world continuity, companion consequences and interstitials. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-009 row). Expand Pip, the Brass Knight, Vesper and the Index into recurring personalities with competing agendas and authored consequences. Three-floor plot, at least three endings, six rare events, callbacks/relationship flags, authored loss continuations, distinct visuals and art prompts for each important beat. Each player choice has an explicit opportunity cost. First Briar Camp scene slice and honest explored/unfinished/cleared overlays are implemented on a target-repo worker branch. This is a partial milestone: the full three-floor story, endings and rare events remain. Reopen t-009 after this scoped PR merges. First World 1 slice merged in kind_robots PR #4086 at 9038d2948adf682a0a718ccf42464c6db3ea5d23, with 13 authored Briar Camp scenes, persistent story decisions and distinct tile markers for revealed-but-unvisited, unresolved and fully cleared squares. All 19 reported CI checks passed on the PR head. Continue t-009 with three-floor story, rare scenes, authored losses and meaningful endings; this was only the first installment. UI rendering could not be visually checked pre-merge because self-hosted Kind Robots has no PR preview. Production deployment not attempted. Sixteen-realm plan and first-world 64-tile and 36-room authoring pass complete as a scoped initial deliverable. Remaining t-009 story and scene implementation is not yet finished. Production plan merged as conductor PR 6561. Remaining scene implementations and branching endings are not done. Scoped World One courier-thread narrative repair on worker/memory-dungeon-t-009-courier-closures-6f2c: three distinct endings for copy, confront, and warn choices, with deterministic save-backed resolution and forged-choice rejection. Focused Kind Robots PR and exact-head CI follow. Larger floor-story and production-art requirements remain active. 2026-10-27 4:58 PM PT: Merged Kind Robots PR #4354 at 8a1ab5255d5884bacd40292a8245481f0c98b1f7 after all 18 exact-head checks and 13 workflows passed on 2c0a3e9e6b48f3c71bb690ad136107438783dd46 (Contract Tests #40604802342, TypeScript #40604802135, formatting #40604802085). The Every Letter Delivered quest now has three authored, choice-specific alternate endings: lantern/address, Grandmother's excluded children, and warning the House about the destruction order. Invalid scene-choice IDs no longer fabricate closed quests. All branch/save and multi-closure tests pass. No new ArtJobs, deploy or visual layout changes. [...]
[Earlier history (16,056 chars) archived verbatim to projects/memory-dungeon/T009-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Scoped eight-quest rare-interlude coverage: added orchard supper and missing-name testimony convergences, four cost-bearing outcomes, and source-choice/save-roundtrip regressions. Focused Kind Robots PR and exact-head CI follow. Full campaign, art and visual acceptance remain open.
2026-10-29 6:15 PM PT: Merged Kind Robots PR #4464 (squash 7fbaf0ede048fce39a143682dec0f854bae05ba9) after 19/19 exact-head checks and 14/14 Actions workflows passed on 4d48eecfeb10e7e35699e9ccb85166bc795501bc. Added two earned cross-thread rare events for orchard hunger/ownership and missing-name consent, with four distinct cost-bearing outcomes. Every one of the eight World One side quests now has a four-decision rare convergence (16 total outcomes). Authored choice validation, actual House routes, forged/missing branches and serialized save regressions passed. Contract Tests #40984236983, TypeScript #40984237048, formatting #40984236867, Memory browser #40984236863. No new ArtJobs, UI files or deployment. Conductor review/ready task events were queued, but shared process-task-events validation was blocked by a duplicate updated key in comet-city-academy/roadmap.yaml; recheck after coordinator repair. Return READY for remaining three-floor writing, later realities, art and rendered campaign acceptance; not For Human Gate.
Four authored witness-bell outcomes connect the original Vault's copied/protected names with the mirrored House's consent/records decisions. Live scene, revisit, earned House epilogues and save/forgery tests prepared on the scoped Kind Robots branch; exact-head CI and merge remain pending. This is partial t-009.
2026-10-29 PT: Merged Kind Robots PR #4468 (squash d873d13386af700b8b2740a99e7266d5a325666b) after all 15 exact-head Actions workflows passed on d069d1f4dfb1cf038f7f5ccdf27a28809f675349. Four earned Vault-name / mirrored witness-bell outcomes now distinguish copied/protected records from voluntary testimony versus sealed bell maps, each with explicit cost, immediate and revisit dialogue and nonduplicated House epilogues. Source-backed second-wave/first-wave traversal, real choices, forgery, save restoration, once-only behavior and spoiler regressions passed. Contract Tests #40988150951 (four shards), TypeScript #40988151066, formatting #40988150925 and Memory browser #40988150926 succeeded. No new ArtJobs or deployment. House atlas ArtJobs 50365/50366 remain pending (0/2 delivered in latest committed status). Return READY for remaining three-floor narrative, later realities, production art and rendered device QA; not For Human Gate.
Scoped early House story PR adds twelve source-choice-dependent HD-03/04/08 narrative accounts, including earned apology testimony from the pantry and wolf latch. Forged choices and save restoration are covered by focused regression cases. Remaining three-floor story, art delivery and campaign acceptance stay open.
2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice landed (or was superseded) and the note itself lists remaining scope, so back to ready for the next slice rather than done.
2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely the only agent working on this project currently, so any claimed roadmap items are likely stale"). Playtest-ready means the complete twelve-world game; see ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: current 12-world authored campaign replaces the three-floor draft. Exact-head Contract Tests 47315678064 job 144984353593 confirms 768 sites, 12 graphs, House floor story 76 authored threshold/testimony/companion/verdict branches, eight Briar side quests plus eight rare interludes and sixteen outcomes, all 12 House epilogues reachable in 1500 seeded journeys, 54 Scylla fate/agency histories and 32 core finale outcomes. Runtime stages and art bindings already merged #5405/#5406/#5407; 3,087 render receipts verified 47299057694. Separate companion/economy and gallery tasks remain, not a new story rewrite.
<!-- note:end t-009 -->

## t-011 — Build first 24 room records, 3 guardians, endings and validator

<!-- note:begin t-011 -->
Eight encounter, eight monster and eight treasure records plus six rare story scenes; authored consequences and conditional dialogue; validator for reachable actions, seeded deck variety, prompt coverage and first three floor bosses; failures stay interesting rather than immediate locked doors.

Remaining met: superseding authored overworld/dungeon design exceeds first 24 room records and three guardians: existing 12 maps and 12 dungeons, 36 rooms each. Exact-head Contract Tests 47315678064 job 144984353593 verifies original/mirrored House 36-room graphs, earned witness gates, 12 House epilogues, 8 rare Briar interludes, eight other dungeon entrance/guardian/ending contracts, plus four late dungeons. Current runtime stage bindings and art exporter merged #5405/#5406/#5407; rendered receipt coverage 47299057694. No procedural floor rebuild.
<!-- note:end t-011 -->

## t-025 — Author and build the other three Act I overworlds and dungeons

<!-- note:begin t-025 -->
2026-11-11 PT remaining: Cross-check each of e01/e02 64 authored sites, linked dungeons, transitions and tests before closeout. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-025 row).
Worlds 2-4: Hearth & Hunger, Glass Orchard and Undertide Crown. Each has a distinct 64-cell map and 36-room dungeon, 2 Earth photographs, its own NPC conflicts, 4 regular enemies, elite, guardian, and one cross-realm connection. Break into scoped reviewed PRs per world. Test walkable geography, alternatives and progression into Act II.

Scoped e03 Morrow Earth first district: 16 connected authored modern-Earth sites, 32 distinct consequential decisions, two fixed photograph sites, eight source-validated failed-magic accounts, replay-safe saved state and 96-seed adversarial tests. Implementation PR and exact-head CI follow. This is an engine/content slice, not yet wired into /play/memory, not an e03 clear, not an art delivery, and not a complete 64-site/36-room experience.

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

Authored four optional linked e03/e04 Earth encounters with 12 unique choice IDs, conditional callbacks, 108-state reachability specification, save replay/forgery contract and runtime acceptance checklist. Conductor PR follows. This is a content packet only; binding, executable tests, ArtJobs and UI QA remain. Return to ready after merge for further t-025 scope.

2026-11-07 PT reviewer: merged #7162 (squash 100bdf693), Earth letter encounter packet;
back to ready for runtime binding, tests, art, QA.

Authored four linked optional e03/e04 Last Train scenes with 12 stable choices, persistent state rules, one-time reward safeguards and eight acceptance categories. Writer packet only; runtime binding, tests, production ArtJobs and browser QA remain. PR pending.

2026-11-08 PT reviewer: merged #7168 (squash b5f927554), Last Train e03/e04 writer packet; back to ready for runtime binding, tests, art, QA.

Added deterministic regression assertions for twelve playable stages, four original/reflection pairs, 30+2 art deck budgets and legacy e13-e16 exclusion. This is a narrow campaign progression contract slice, not completion of the remaining maps or dungeons. Kind Robots PR pending; CI verification required.

Scoped e03 Morrow narrative continuity: honest and bluffing responses to Mara at 2,1 both now echo at the 8,8 finale; regression asserts both. Kind Robots PR pending exact-head CI. Remaining e03-e12 content, art and device acceptance still open.

Scoped e03 Morrow finale consequence slice merged in kind_robots PR #5133 at 5013d9eb339c4e0120505ad5af19312b9d463a45. Eight required PR checks passed on exact head 9289cdaa39bdefd11d28d30e7a0da2a659e6d8a0. Mara honesty/bluff and fountain approach choices persist through save/restore and affect exclusive finale echoes. t-025 remains incomplete: additional overworld/dungeon content, art and acceptance outstanding. Released for future scoped work.

Authored four optional e03/e04 Night Shift scenes with twelve stable choices, witnessed-evidence gates, replay-safe outcome rules, and seeded implementation acceptance matrix. Conductor PR pending; not executable or art-delivered. Return ready after merging for implementation.

2026-11-15 PT reviewer: merged conductor#7453 (c7cd41f) after the handoff body was
reformatted. The Night Shift packet is docs-only; back to ready for map-cell binding,
outcome state, tests, rendered choices and art.

Authored exact dialogue, immediate responses, delayed callbacks, locked-choice reasons and ten adversarial state cases for the four existing e03/e04 Night Shift encounters. Documentation-only partial scope in Conductor PR; runtime integration, tests, art and map cells remain. Return ready after merge.

Reviewer 2026-11-15 PT: merged conductor#7459 (squash 51d64c2), docs-only Night Shift
dialogue beats. Earlier red was main's transient duplicate claim keys, cleared by a
branch update; all checks green on 5c6a297. Back to ready: map-cell binding, typed
outcome state, reducer/save tests, rendered choices and art remain.

Scoped e03/e04 witness-ledger integration fix: scene completion keys now include world ID, permitting reused scene slugs across overworlds without enabling repeat rewards within one world. Added cross-world save/restore and anti-farming regression assertions. Focused Kind Robots PR pending CI; broader t-025 scope remains unfinished.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: original Act I build scope is superseded by the owner-approved twelve-world canon, not an instruction to recreate Hearth & Hunger/Glass Orchard. Current e01–e04 playable maps and four 36-room dungeons are implemented and verified. Exact-head Contract Tests 47315678064 (job 144984353593) explicitly confirms Briar/House, Dark Briar/House, 128 Earth sites, four photos, Sublevel B and Drowned Archive both entries/all three endings, and cross-world gates. Existing scene/choice art and dungeon binding plus Parts 4–7 receipts verified in run 47299057694. Optional writer packets tracked in t-064; final art/playtest acceptance in t-080.
<!-- note:end t-025 -->

## t-026 — Author and build Act II: Stories We Inherit

<!-- note:begin t-026 -->
Worlds 5-8: Cinder Borough, Candle Fen, Carnival of Debts, Ironroot Mountain. Four maps × 64, four dungeons × 36; ethics of class, growing up, promises and collective ecology; 8 Earth photos covering a better job and friendships. Branch into four reviewable realm deliveries.

Remaining met: under the owner-approved twelve-world canon, e05–e08 replace the obsolete Cinder Borough/Candle Fen/Carnival/Ironroot pitch. Existing four 64-site maps and four 36-room dungeons are fully implemented. Contract Tests 47315678064 job 144984353593 confirms Scylla 128 sites and 54 histories, Breathing/Choking Works both entries and three endings, Hoshimori warm 64 sites/36 rooms/24 guardian routes and night 64 sites with earned Furnace exits. Four dungeons and campaign gates have replay/forgery tests. Art receipt run 47299057694. Remaining independent gallery art and final device review t-033/045/080.
<!-- note:end t-026 -->

## t-027 — Author and build Act III: The Better Life

<!-- note:begin t-027 -->
Worlds 9-12: Winterglass Reach, Bellspire City, Red Hunt and Looking Lake. Four 64-site maps plus four 36-room dungeons. Introduce identity/body trade rules and Morrow's honest romance. Preserve multiple fair solutions, encounter variation and gallery art per narrative milestone.

Remaining met: owner-approved 12-world canon supersedes the Winterglass/Bellspire/Red Hunt/Looking Lake pitch. The four collision worlds e09-e12 are fully authored and playable with 256 sites, 144 dungeon rooms, eight displaced fragments and 32 endings (merged kind_robots#5405/#5406/#6504). Contract Tests 47315678064 job 144984353593 verifies all 12 graphs, both entries and all three endings of each late dungeon, and 32/32 finale outcomes. Eight late photo pickups integrated #6504; photo art/collection acceptance tracked t-023. All new scene/choice/dungeon render receipts verified 47299057694; no duplicate construction.
<!-- note:end t-027 -->

## t-036 — Adversarially playtest and review complete World One loop

<!-- note:begin t-036 -->
Run repeatable seeds and full-run player personas: new mobile player, fast reader, map completionist, contrarian pacifist, tactician, accessibility player, interrupted save, selfish vs generous traveler, and replay deck collector. Check reachability, reward repetition, consequence visibility, pacing, UI affordance and ability to complete House alternate endings. Produce mock critical reviews with cited examples and triage refinements; visually inspect phone, tablet and desktop. Silas verdict and external release are separate human gates.

Remaining met: exact-head Memory Dungeon browser interruption workflow 47315678319 job 144982208141 ran 20 World One seeded runs with 36,692 actions, 2,425 reloads, all three Hearth endings and zero softlocks/save drifts, and nine Chromium interruption tests. Contract run 47315678064 job 144984353593 confirms 1,500 seeded House epilogue journeys reach all 12 variants, four fresh Briar-to-House runs, 144 resolved rooms and one-time rewards. Painted atlas receipts now verified t-040. Separate art delivery/visual observations remain t-035/t-080; subjective human feedback is playtest, not this completed automated loop.
<!-- note:end t-036 -->

## t-001 — Seeded expedition reducer, room schema and Classic adapter

<!-- note:begin t-001 -->
2026-11-11 PT remaining: Verify complete reducer, Classic adapter and all save/restore flows; simulator alone is insufficient. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-001 row).
Inspect existing memoryStore.ts and memory-dungeon.vue, preserve its current matching/scoring/reward paths; design typed versioned run state, seeded draws, event log, room outcomes and deterministic 3-floor text simulator. Include regression tests for existing Classic mode. Scope to a first testable implementation in kind_robots, PR and merge on complete green checks.

Scoped seeded-run foundation hardening: original and mirrored House save restoration now refuse HD-36 visits before an earned Hearth verdict, even when a forged visited array contains a graph-connected path. Existing earned original legacy and mirrored endings remain restorable. Four focused code/test files on Kind Robots branch; exact-head CI and merge follow. Full seeded expedition reducer and three-floor simulator remain outstanding; return READY after partial merge.

2026-10-28 PT: Scoped House save-integrity increment merged in kind_robots PR #4426 at 779546b12c169a3c7113e381ea694fdf835bf7cf. Exact final head dfe12124649add93bea9b8bac801360365db4da4 passed all 14 workflows: Contract Tests #40831551803, TypeScript #40831551837, formatting #40831551821, browser interruption #40831551850. Original and mirrored HD-36 visits now require a Hearth verdict during save restoration; forged final-room decisions and contradictory endings cannot bypass the exit. Legacy earned endings preserved. Master issue #4136 comment 6490108647. No new ArtJobs, deploy or public release. Return READY: full seeded expedition reducer, deterministic three-floor simulator, and Classic adapter remain unimplemented. Warden passage gate and rendered device acceptance remain further work. Not For Human Gate.

Scoped Warden-passage restore validation prepared for original and mirrored House. Prevent HD-33+ visits without guardian clearance, preserve legitimate Hearth routes and legacy earned saves, and add adversarial regressions. Exact-head CI and merge pending; seeded expedition reducer and three-floor simulator remain open.

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

2026-11-04 PT: Added a seeded Dark Briar (e02) and mirrored-House playtest to the
simulator harness (base 16e1a4d5a9783209dd741d8827de13eeb7950466).
utils/scripts/verifyMemoryDarkRealmPlaytest.test.mjs bundles the real Pinia
memoryWorldStore and runs six personas through every action the Dark Briar and House
stages offer: card rounds, roads, 60 encounters, 4 seals, 3 bouts, 36 chambers with
trials, recalls, puzzles and clues, both Hearth verdicts and the HD-36 exit. The
personas interrupt timers, reload and swap checkpoints. After every step it checks for
softlocks, resource bounds and save round-trips, and a goal-directed rescuer must still
be able to finish every run's last save. Totals: 36 runs, about 18.9k actions, 1.7k
reloads, 0 findings, about 70 s. It is wired into the memory-world-browser workflow and
`npm run test:memory-dark-realm-playtest`. The esbuild and fake-tab helpers moved into
the shared memoryWorldPlaytestKit.mjs; the World One playtest still passes. Defect fixed
with a pinned regression: a Dark Briar bout lost while the Briar traveller was in the
original House, then reloaded before the retreat timer, put the traveller on the Briar
map and left a stale duelReturn. hydrate() and loadCheckpoint() now return them to the
House. Still open: the seeded expedition reducer and Classic adapter, a pure
deterministic three-floor simulator independent of the store, extending the harness to
e03+ (Morrow's Earth, Sublevel B) and minefield or Classic-room interplay with Dark
bouts, and rendered device acceptance. The Chromium browser interruption test was not
run locally and is left to CI.  Merged as kind_robots #4801; back to ready for the
remaining scope.

Added a pure seeded three-floor six-room-per-floor simulator with versioned saves, deterministic unique room identities, immutable idempotent outcomes and adversarial Node regression tests. Partial t-001 only; Classic adapter and real gameplay integration remain. Kind Robots PR pending CI.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: superseding authored 12-world campaign uses real seeded Pinia expedition reducers, versioned room/choice state and checkpoint recovery; Classic is retained as distinct mode sharing deck selection in memory-dungeon-launcher.vue. Merged #4801 seeded simulator and later runtime #5405/#5406. Exact-head Contract Tests 47320124915 verifies all 768 cells/12 graphs, replay and forged-save rejection; browser run 47320124819 exercised 56 real-store persona runs, 55,563 actions and 4,166 reloads with zero softlocks or save drifts. No obsolete procedural simulator rebuild needed.
<!-- note:end t-001 -->

## t-010 — Ship riddle and logic minigame framework plus authored puzzle pack

<!-- note:begin t-010 -->
Challenges beyond memory: sequence deduction, constrained path, pattern logic, liar/truth testimony, spatial rotations, visual clue assembly. Six authored, uniquely solvable puzzles with reasonable accessibility and fair failure continuations; callbacks to existing Kind Robots minigames only via their *own original shared mechanics*, without awkward page swaps.

Remaining met: current authored campaign implements 5 Dark House deduction puzzles plus six evidence-match trials and a distinct guess-free Minefield vault (160 seeded 8x8/10x10 floors). Exact-head Contract Tests 47320124915 jobs 144997178731/144997178615 verify unique valid answers, resource hints, guardian gates, recovery, screen-reader clues without information leaks and exact disarms. Current dark-house-stage.vue exposes puzzle/trial controls. Broader authored worlds add choice-based riddles; no external minigame swaps or additional procedural puzzles required.
<!-- note:end t-010 -->

## t-012 — Save/resume, defeat/extract and cross-run Chronicle

<!-- note:begin t-012 -->
Versioned deterministic event log and room-boundary save/resume; chronicled decisions/secrets/relationships; failed run still unlocks information and opening variants; replay cannot farm the same reward without consuming a decision or reroll seed.

Remaining met: versioned real Pinia local saves and manual checkpoints, replay-validated room decisions, defeat recovery and once-only rewards. Exact-head browser run 47320124819 verified 56 seeded store runs, 4,166 reloads and zero save drifts/softlocks, nine Chromium interruption cases and three Choking Works viewport restore cases; Contract Tests 47320124915 verified all late dungeon saves/forgery rejection, fixed photos, no duplicate rewards, Dark House verdicts and Classic/expedition contracts. Independent remaining dedicated photograph art/collection t-023, unified scrapbook t-068 and cross-device shared save t-081; do not reimplement the obsolete procedural extract loop.
<!-- note:end t-012 -->

## t-019 — Produce game-screen concept mockups for five scene families

<!-- note:begin t-019 -->
2026-11-11 PT remaining: Locate actual five scene-family mockups and compare with implemented UI. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-019 row).
Produce polished visual compositions for explorable overworld, nested memory combat with shape/bullseye, cinematic treasure/choice, minesweeper-like clue vault, and avatar creation. Mood: original wacky high fantasy with tactile UI and fantastic landscapes. The art/gameplay stage fills the screen, not a website grid with dashboards. Document concept status versus actual generated assets. Compare each to viewport-first standard.
2026-11-04 PT cleanup pass: released an expired claim (no activity since the claim, no open PR found for it); back to ready.

Authored five responsive interactive console screen composition studies (overworld, shaped memory combat, treasure, logic vault, avatar). HTML design proof only, not production illustrations or runtime integration. Review 390/768/1440px geometry and replace concept symbols with commissioned art before closing.

Remaining met: located actual five-screen composition studies at projects/memory-dungeon/docs/five-screen-composition-studies.html (five interactive tabs: overworld, combat, treasure, vault, avatar), and CONCEPT-SCREENS.md explicitly labels them concept only. Shipped painted overworld/choice/dungeon art and authored opening replace blockout concepts; #5405/#5406/#5407 and 3,087 render receipts verified in run 47299057694, source/layout and exact-head browser/contract runs 47320124819/47320124915. The avatar concept is not shipped as custom character creator; separate t-004 governs current protagonist design and settings. Do not replace mockup symbols with production art inside the historical concept file or claim fresh visual review.
<!-- note:end t-019 -->

## t-014 — Run adversarial multi-seed balance and player-story tests

<!-- note:begin t-014 -->
Test all difficulty/depth combinations with expert, novice, greedy, pacifist and adversarial strategies. Check information gain for 2-cell and 3-cell reveal tools, pattern edge clipping, resource loops, unwinnable puzzles, room repetition, threats, fair short runs, useful defeat rewards and distinguishable story endings. Document metrics and fix critical regressions.

Remaining met: exact-head Contract Tests 47320124915 jobs 144997178731/144997178615 cover five combat player models × three board sizes × 200 seeds, 160 guess-free minefields with recoverable missteps, 1,500 seeded House epilogue journeys reaching 12/12, 54 Scylla histories and 32/32 finale endings. Browser run 47320124819 exercises 56 seeded real Pinia persona runs with 55,563 actions and 4,166 reloads, zero softlocks/save drifts. Current authored campaign supersedes obsolete depth-selector combinations. Additional device observation t-080, remaining distinct combat mechanic gaps t-007.
<!-- note:end t-014 -->

## t-031 — Adversarial balance, continuity and cross-world reachability suite

<!-- note:begin t-031 -->
Test 16×64 map uniqueness/reachability and 16×36 room graphs; all difficulty/depth combinations, multiple world/Chronicle versions, four ethical ending trajectories, companion conflicts and wrong-order photographs. Run expert, casual, pacifist, completionist, greedy and speedrun simulations with failure continuations. Preserve Classic behavior, prove no no-op tiles, save duplication or unresolvable story locks. Phone/tablet/ desktop one-screen art-first review is agent-owned QA. Silas's verdict follows handoff and is not a completion dependency.

Remaining met: current twelve-world canon, 768 unique authored cells and 12 connected graphs, all 12 36-room dungeons, replay-gated eight finale fragments, 32/32 endings reachable, old save migration and fixed photographs verified by exact-head Contract Tests 47320124915 (jobs 144997178731/144997178615). Includes 54 Scylla histories, 64-site Hoshimori branches, all late dungeon entries/three endings and forge rejection, 1,500 House epilogue journeys and combat/minefield seed sweeps. Browser run 47320124819 verified 56 persona runs, 4,166 reloads, no softlocks or save drifts. Final integrated device observations and art audit remain t-080; no repeat of retired 16-world tests.
<!-- note:end t-031 -->

## t-004 — Create character, set difficulty/depth and play authored intro

<!-- note:begin t-004 -->
Add optional avatar/origin/name, three starter disciplines, independent Short/Full/Endless depth, meaningful authored opening, immediate decision and clear Classic/RPG mode selection within current page and one-screen accessible stage.

Remaining met: current owner-directed twelve-world narrative replaces generic custom character/depth runs with fixed Rowan/Morrow/Scylla/Vesper and conditional Char viewpoint; completed t-020 prologue and merged #5405 six-panel cinematic opening, t-079 opening art receipt closure. Current memory-dungeon-launcher.vue offers separate Classic Match difficulty and Explore mode with shared cosmetic deck/card-back selection. The optional generic avatar, origin and Short/Full/Endless expedition depth belonged to the superseded roguelite design, not the authored campaign. Do not change the narrative identity; any applicable light cosmetic customization remains in t-068 standard audit. Contract Tests 47320124915 verified campaign gates, character POV, save restoration and Classic contracts.
<!-- note:end t-004 -->

## t-005 — Procedural room director for three encounter piles and floor forks

<!-- note:begin t-005 -->
Seeded, weighted and cooldown-controlled encounter, wandering monster, treasure piles plus authored injections; risk/Danger telegraph, meaningful fork/choice and rest/extract at exits; reachability invariants and multi-seed simulation tests.

Remaining met: owner-directed authored, persistent 8x8 geography and 6x6 nested rooms supersede random three encounter piles/floor forks. Existing t-018/t-022, t-025–027 implementations cover all twelve worlds, meaningful fixed authored choices, varied combat/puzzle/treasure/rest and safe route forks. Contract Tests 47320124915 verifies 768 cells, 12 graphs, original and mirrored House routes, all later dungeons with replayable gates/shortcuts, both entries/three endings and forged-save rejection; 56 seeded real-store persona runs 47320124819 verify recovery and zero softlocks. No second procedural director or rerandomization of stable encounter IDs.
<!-- note:end t-005 -->

## t-013 — Deliver character, room, weapon and ending art pipeline

<!-- note:begin t-013 -->
2026-11-11 PT remaining: No verified durable ArtJob IDs, delivered ArtImages or per-world coverage in this audit; require delivery evidence. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-013 row).
Use ART-PROMPTS.md new project icon/card/hero prompts and generate presentation-quality game-scene mockups: overworld explorer, battle-match board, treasure cut-in, minefield vault and character creator. Avoid a generic web app surface. Draft modular fantasy-biome concept art and positive physical-subject first art requests for character portraits, weapon masks, scene illustrations and endings. Existing memory card images remain useful. Record output provenance and ArtJob IDs when available; do not claim generated images exist because prompts were written.

Scoped Kind Robots map/art presentation PR: show original and mirrored delivered map URLs with fallback, readable quest and choice typography modeled on Shifting Desks, and reduced-motion 3D action markers that follow unresolved scene state. Verified audited 752/752 Memory Dungeon art request delivery from Conductor workflow #40429786760; runtime rendering and exact-head PR CI still pending.

Merged scoped Kind Robots PR #4379 at 9c970fb325fba84752144e771bb51bc8cc3d5257 after all 14 exact-head workflows passed, including four contract shards, TypeScript, changed-file formatting, layout and art safety. Replaced unconditional Briar and Dark Briar SVG underlays with verified delivered painted-map media paths and safe SVG fallback; enlarged quest and choice typography; added reduced-motion-aware 3D action markers to both overworld and both 36-room House maps. Conductor audit run #40429786760 documented 752/752 first-two-reality media deliveries (Briar ArtJob 46117 and Dark Briar 45570 included). Master issue kind_robots#4136 updated, separate unpainted 6x6 House floorplan gap tracked in kind_robots#4380. This is partial t-013 art pipeline work, not complete game-art/visual acceptance. No new ArtJobs, production deployment or rendered device screenshots verified.

Scoped first-four Earth Chronicle production art handoff: durable direct-media Krea2 requests for the four playable photographs, separate from the 752 historical receipts and House atlases; workflow submits and checkpoints IDs, strict identity audit and regressions added. PR exact-head checks and actual ArtJob receipts pending. Wider character/room/weapon/ending art, media HEAD and rendered acceptance remain open.

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: actual reusable production pipeline delivered, not merely art prompts. ART-ROUND-1.yaml records 184 DONE cells with concrete ArtImage IDs (concept screens, portraits, weapons, scenes, card backs), ART-ROUND-2.yaml 23 DONE cells; authenticated audit 47327242132 job 145021450664 confirms all 752 legacy, 777 early choice, 3,087 finale/opening/room/choice and four original dedicated photo requests rendered with exact identities and attached ArtImages. Merged #5407/#5408 bind scene/room/choice/ending images and exporter; Contract Tests 47320124915 verifies 3,174 unique request paths. Distinct remaining photograph, realm collection, final URL/device acceptance are separately tracked t-023/t-033/t-035/t-045/t-080; no redundant render work.
<!-- note:end t-013 -->

## t-037 — Build bounded cross-realm consequence ledger

<!-- note:begin t-037 -->
Bounded replay-backed consequence ledger: retain all choices in Chronicle but promote only compact resolution, relationship, portable discovery and collaboration facts into future-world conditions; real dialogue/route/reward/ending effects, retire debts, avoid softlocks, test incompatible or forged decisions and restoration. Reuse interpreter across twelve playable worlds. #5205 c1e56e93 (six green workflows) added six original/mirrored House serialized restoration cases. Further forgery tests were recorded as pending; verify live code, then complete later-world ledger and adversarial acceptance. See RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md and ASSESSMENT-2026-11-20.md. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-037.

Remaining met: firstTwoConsequences.ts implements a compact thirteen-field crossRealmConsequenceLedger with earned source/partner accords, one-time clue effects and conditional epilogues. Later world pairs use replay-validated journals, bounded pair decisions, flags, anchors, Char fate/agency and eight earned fragments in reimaginerCampaign.ts, campaignPersistence.ts, earthJournal.ts and world-specific replay reducers, not arbitrary saved flags. Exact-head Contract Tests 47320124915 job 144997178731 runs verifyMemoryFirstTwoConsequences (144 resolved House rooms, eight earned clues, four source combinations and both endings survive round-trips), 54 Scylla histories, Hoshimori earned council exits, 32/32 ending reachability, later dungeon forge rejection and no duplicate rewards. Existing optional writer packets t-064 remain distinct; no new parallel ledger needed.
<!-- note:end t-037 -->

## t-038 — Memory Dungeon master bible: 8 original/twisted worlds, 4 collision finales, 12 total

<!-- note:begin t-038 -->
2026-11-11 PT remaining: Reconcile narrative bible against 12-world canon, final POV and Char causality. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-038 row). FROM GITHUB ISSUE silasfelinus/kind_robots#4136 (https://github.com/silasfelinus/kind_robots/issues/4136), opened by @silasfelinus on 2026-10-25. Imported by scripts/sync_github_issues.py. Reference the canonical roadmap in implementation PRs with `Refs silasfelinus/kind_robots#4136`, never `Closes`. Keep #4136 open throughout finite build, art and QA work. Only the verified playtest handoff workflow may prefix `[FLAGGED FOR HUMAN TESTING]` and close the single master issue after Conductor lifecycle, priority and verified finite production evidence are confirmed (no subjective verdict required); closing the issue is not human approval or permission to publish. # Memory Dungeon: complete branching-campaign production and quality contract > **Status: design / master tracking issue, not a statement that 16 worlds or their art are shipped.** > **Owner:** Memory Dungeon. **Existing game:** `/play/memory`; preserve Classic Match. > **Creative direction:** Silas, October 24, 2026 (PT). **Priority:** World One console-quality vertical slice, then reusable pipeline and authored campaign. The player must NOT be told there are sixteen overworlds. Eight world templates, sixteen experienced incarnations, and a private five-movement rhythm are **internal production structure only**; the final two templates form one consecutive, multi-reality conclusion. ## 1. North star and non-negotiable experience Build an **art-led, single-screen, console-grade dark-fairy-tale RPG** in which remembering visual pairs opens a real geographical world, and selecting a revealed square introduces an individually authored moment: character, monster, treasure, danger, mystery, puzzle, stranger, clue, consequence, or secret. **The overworld is not 64 turns of ordinary Memory Match; a revealed position is a place to visit.** Encounters may invoke a nested tactical two-card matching fight, but dialogue, treasures and revelations must not demand a redundant battle board. Difficulty comes from interesting choices and changed rules, not endless click labor. Players begin as an adult contemporary Earth data researcher tricked into an exchange of lives with **Morrow**, an inquisitive fey changeling who wants a mundane, understandable life. The **Reimaginer** can remake realities from incomplete desires: the player will later inhabit Morrow's Earth-side viewpoint and Scylla's mermaid perspective, discovering the costs and gifts of changing home. We inhabit Morrow's fairy-tale existence; at first glimpses of Earth suggest he is ruining ours. [...]
[Earlier history (7,155 chars) archived verbatim to projects/memory-dungeon/T038-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Scoped e12 Vesper writer packet: two original Hoshimori collision scenes, six cost-bearing outcomes, replay-safe fragment/effect contract and nine-route adversarial contract test. Writer packet only; not integrated into runtime or submitted as ArtJobs. Continue umbrella after PR checks and merge.
2026-11-07 PT: Reviewer merged conductor PR #7145 (8c5487a44): e12 Vesper writer packet (two Hoshimori scenes, six outcomes, nine-route replay/forgery tests). Initial red CI was a roadmap duplicate-key defect already fixed on main plus a PR-body template miss; fixed by branch update and body edit. Writer packet only; runtime integration, ArtJobs and device QA remain. Umbrella stays ready.

Scoped current-canon reconciliation: Rowan e09 playable POV and Pip courier role, Vesper e07/e08 viewpoint, delivery-roadmap acceptance wording. PR follows; the larger master-bible and gameplay acceptance remain unfinished.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Remaining met: conductor#8425 merged 2c24bb83f63d1caed0adf413961dc3c679335e9f after four exact-head workflows passed. Five active writer documents now match shipped twelve maps/dungeons, Vesper e07/e08, Rowan e09 with companion Pip, Char survival / Scylla loss e11. Evidence links to actual CI and rendered receipts; no runtime rewrite.
<!-- note:end t-038 -->

## t-078 — Verify the implemented 32 ending paintings and ending gallery

<!-- note:begin t-078 -->
2026-12-03 PT reconciliation: implementation and request submission are recorded; render receipts and applicable automated acceptance remain. Do not rebuild delivered code or duplicate submitted jobs. See RECONCILIATION-2026-12-03.md.
2026-11-20 assessment: memoryCoreEnding()/memoryEndingConsequences() exist in reimaginerCampaign.ts but no component renders them and nothing reaches them until e12 exists. Build the ending sequence and endings gallery, commission one plate per ending, and test every ending is reachable by seeded route.
2026-11-20 PT: ending screen built in #5405 (title, closing, epilogue); plate display wired in kind_robots#5407; 32 ending plates requested in EVENT-OUTCOME-REQUESTS-PART-4. Remaining: plate delivery.

Remaining met: merged kind_robots#6519 a5f8a2afeceb43d18e62328a0c83e301b69eb139; all ten premerge workflows green on b6c842cab66e8da03c75bda7fdc39bc5d49eedc0; janitor passed. Persistent earned ending gallery accessible at launcher and finale; contract verifies 32 reachable earned paintings, replay-validated collection, round-trip and no duplicates/spoilers. All 32 painting receipts (71226–71257) verified in conductor audit 47327242132. General scrapbook and rendered device QA remain t-068/t-080.
<!-- note:end t-078 -->

## t-063 — Browser-test the Enter the Choking Works button at e06 4,6 at 390, 820 and 1440 widths, including save/restore mid-dungeon

<!-- note:begin t-063 -->
2026-11-11 PT remaining: Actual rendered button click, measured layout at 390/820/1440, mid-dungeon save/restore still required. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-063 row).
Kaizen from t-062 review: CI covers the store and verifier, but nothing exercises the new sea-stage button, the choking mode in memory-dungeon.vue, or the shared stage's dungeon="choking" prop in a real browser. Add a Playwright interruption/layout check mirroring the Breathing Works one, and confirm a reload mid-dungeon restores room and flags.

Partial t-063: added real Chromium Pinia Choking Works entry and mid-dungeon reload regression at 390, 820 and 1440px, wired to memory-world-browser CI. Rendered Vue button/layout coverage still outstanding; PR and CI pending.

2026-11-05 PT: kind_robots PR #4843 merged at 95805208 (exact head f82faf5b: all 7 workflows green). Chromium Pinia e06 Choking Works 4,6 entry and save/reload regression at 390/820/1440 widths shipped. Remaining t-063: rendered Vue entrance button and actual layout geometry coverage. No ArtJobs or deployment.

Added Vue source-contract checks to the existing Choking Works Chromium interruption regression: e06 choice-gated entrance, parent event transition, choking dungeon prop/store and bounded mobile grid. Browser store persistence at 390/820/1440 remains covered. Rendered Vue geometry remains outstanding; scoped PR and CI pending.

2026-11-05 PT: kind_robots PR #4846 merged (4a012749); all seven exact-head CI workflows passed on 3b225e4c628741df22eb8ba318570dc8d5d9b942. Vue source-contract coverage for e06 Choking Works button, parent transition, dungeon binding and mobile grid shipped. Actual rendered button click and DOM geometry Playwright checks still required; return to ready. No ArtJobs or deployment.

Added an adversarial Choking Works browser regression proving arrival at e06 4,6 alone does not unlock the dungeon: the choice must be resolved first at all three viewports. Rendered Vue component and geometry coverage remain outstanding.

2026-11-06 PT: Merged kind_robots#4847 (849cc7cb) after all seven workflows passed on exact head 9529b3db. Choking Works e06 4,6 cannot unlock by arrival alone; encounter decision is required at 390/820/1440. Remaining: rendered Vue button click and measured DOM geometry at those widths. No ArtJobs or deployment.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Replaced store-only Choking Works browser witness with actual compiled sea, dungeon, shared choice hand and header teleport components, real Tailwind layout and button clicks at 390/820/1440 widths, 36-tile geometry and persisted room/choice replay after reload and re-entry. Account/nav services and unrelated Chronicle modal isolated. Branch worker/memory-dungeon-t-063-render-8ea54b17. Close t-063 only after exact-head Chromium acceptance succeeds and PR merges.

KR #6566 merged 3da2bf574046d3e8c0d590b005d77c6bb04f2000; all nine exact-head workflows passed including Memory Dungeon browser interruption. Actual compiled Vue entrance click, grid geometry and reload/re-entry at 390/820/1440 are covered. Production QA separate.
<!-- note:end t-063 -->

## t-051 — Memory Dungeon: rebalance Briar's 64-tile pacing and House room variety

<!-- note:begin t-051 -->
2026-11-11 PT remaining: Independent 64-site/36-room pacing run, choice density and fun acceptance. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-051 row).
FROM GITHUB ISSUE silasfelinus/kind_robots#4721 (https://github.com/silasfelinus/kind_robots/issues/4721), opened by @silasfelinus on 2026-11-03. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#4721`) so it closes on merge; the bridge closes it otherwise once this task is done.

Silas-directed (2026-11-03 PT). Rewrite first overworld to reduce choice fatigue: preserve 64 authored coordinates and stable IDs, but mix instant flavor/consequence, real treasure, one-shot riddles, combat, and substantial story choices. First House dungeon should add meaningful shortcuts, treasure, rest/hazard/puzzle variety and route testing. Maintain save compatibility and once-only rewards. This is active implementation work, not a human gate. See master #4136 comments 6618231965 and 6618257813. Initial slice: rewrite low-stakes Briar scenes and validate state/choice compatibility, then tackle House separately.

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

Two low-stakes Briar sites now auto-resolve with their existing choice IDs, preserving old saves and reducing repeated dialogue prompts. Kind Robots PR #4783; CI pending. The full 64-tile pacing and House variety task remains open.

Partial Briar pacing slice merged as kind_robots PR #4783, squash a13933a79d51aa06257f32e70356eb65d7df181c; eight CI checks green on head 7b69f15fc7d5b3ca2ccb33739a137778a13aaab3. Keep task ready for remaining 64-tile encounter mix and House room variety.

House validator now accepts one-choice lore discoveries with a valid automatic choice ID, rejects missing automatic IDs, and has mutation-based regression coverage. Existing authored choices and save identifiers preserved. Remaining House room pacing and 64-tile variety remain open.

Scoped three cross-realm clue discoveries to auto-resolve with existing choice IDs; alternate historical choices remain valid for saves. Kind Robots PR pending CI. Broader Briar and House pacing remains unfinished.

Three additional Briar cross-realm clue auto-discoveries merged in kind_robots PR #5198, squash a51e2f8f95b275507da14ffdf92e0aa40da3f502; all eight PR-head Actions passed on fa6c4d1. Partial pacing increment only. Still needs independent 64-site and 36-room pacing playthrough, House shortcuts/treasure/room variety and UI acceptance.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Five low-stakes scenery and activity discoveries auto-resolve without removing historical IDs or replacing treasure/rune gameplay. The servants' passage earns a bidirectional return shortcut once both ends are visited. Added a deterministic exhaustive real-store playthrough of all sixty walkable tiles, four reserved seals, all 36 House rooms, rewards, gates, shortcuts, and save restoration to the existing World One browser workflow alongside seeded adversarial personas. Branch worker/memory-dungeon-t051-pacing-b4e8ac92. Close t-051 after exact-head green and merge; device-wide QA remains t-015.

Remaining met: KR #6586 merged bb8b9cd43a007898298cc5010ddeb9446e5eb10d; all ten exact-head workflows passed on 6c3e933f3793b3b079028a5527b38999bfb270a8 and branch janitor succeeded. Browser job 145654821589 explicitly logged 60 visited tiles, 4 seals, 36 House rooms, 12 automatic discoveries, both caches, rune, earned shortcuts and gate; 20 seeded runs, 36802 actions, 2449 reloads, zero softlocks or save drifts. Original scope met; device-wide QA remains t-015.
<!-- note:end t-051 -->

## t-064 — Bind the Earth letter and Last Train e03/e04 packets into the encounter registry with executable reducer tests

<!-- note:begin t-064 -->
2026-11-11 PT remaining: **Highest-value immediate code gap:** bind Last Train to actual e03/e04 encounters and replay-validated reachability; reject forged/out-of-order saved decisions. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-064 row).
Kaizen from t-025 Last Train review (conductor#7168): two writer packets (Earth letters, Last Train) now specify 24 choices and state rules but neither is wired in. Audit occupied e03/e04 cells, bind scene IDs into the registry and Pinia persistence, and implement each packet's acceptance matrix as executable tests (replay, forged-choice, missing-state fallbacks) before any more prose packets.

Partial t-064: isolated Unsent Letters choice ledger, strict restore validation, idempotent replay and 108 combination assertions. Runtime registry binding, Last Train, art and browser QA remain. Kind Robots PR pending.

Scoped Unsent Letters save-validation hardening rejects extra top-level fields, non-JSON objects, and explicit undefined decisions; added adversarial partial-save and cross-scene tests. Implementation PR pending CI. Registry and Last Train remain incomplete.

2026-11-09 PT: Merged focused Unsent Letters save-validation hardening in kind_robots PR #4941 (squash afb25f2781c484d61abd3ec6fc75aac8441922bf). All eight workflows passed on exact head dd6f65d67dd63fede5be7fe4cca2f99ff400e35d. Remaining t-064 scope: e03/e04 encounter registry and Pinia binding, Last Train reducer and acceptance tests. Return to ready for next session; no art jobs in this increment.

Adversarial reducer-boundary regression: reject new letter choices when caller supplies forged prior history; focused Kind Robots PR and exact-head CI pending. Registry and Last Train remain unfinished.

2026-11-09 PT: Merged focused forged-history reducer guard in kind_robots PR #4947 (merge 3aeb03bdb8ba88d772c5e68a8f5d0a84706b48dd), after all eight exact-head workflows passed at 0322e2b11f2d310f5957ddb4cb1bdeab0637718e. No art jobs. Remaining t-064: e03/e04 registry, Pinia persistence, Last Train scenes and acceptance tests; continue as ready, not done.

Partial runtime integration: project existing e03/e04 library choices into the Unsent Letters ledger from replay-validated Earth Pinia records, with 16 adversarial mapping combinations. Unauthored packet branches and Last Train remain open; Kind Robots PR pending CI.

2026-11-10 PT: Merged kind_robots PR #4957 (49bb51edea30a698f4e0b341c8ac44ed3cefed79), replay-backed Earth letter Pinia integration, after eight completed successful workflows on e6c2281f9c232bd0ca73124d139d3d77549a1404. Remaining: Last Train binding, remaining letter branches, art and device QA. No ArtJobs this increment.

Implemented Last Train versioned reducer with 12 stable packet choices, independent scene completion, strict save restoration, immutable replay, derived one-time rewards, and 256 combination regression matrix plus forged-save tests. Focused Kind Robots PR and CI verification pending. Encounter registry, Pinia binding, four production ArtJobs and rendered QA remain.

Added replay-derived Last Train encounter projection and strict restore against verified e03/e04 encounter records, plus adversarial forged/partial/world-mismatch regression assertions. Runtime registry and Pinia wiring still outstanding; this is a scoped partial increment, not task completion.

2026-11-12 PT reconcile: kind_robots#4957 and #4971 merged, both partial slices.
Released the expired 2026-11-11T02:46Z claim back to ready, not done: runtime encounter
registry + Pinia wiring for Last Train, the remaining letter branches, art and device QA
are still open per the notes above.

Partial Last Train replay chronology hardening in kind_robots PR #5142, head 6ebf4a221c4a31b235370de746cbf09d62a730fd. Added adversarial e04/e03/e04 test preventing retroactive e03 token minting and forged save acceptance. CI pending; not merged. Remaining registry/Pinia wiring, letter branches, production ArtJobs, rendered QA. No art or deployment.

CI recovery increment on Kind Robots PR #5142: fixed exact Prettier diff at 222ec420; prior Contract Tests and Fast Changed-File Formatting failed on formatting. New exact-head workflows queued, not yet green. Keep task ready for encounter registry and Pinia wiring, art and browser acceptance. No deployment or ArtJobs.

Focused adversarial Last Train malformed e04 boundary fix in kind_robots PR #5147. CI pending; runtime registry and Pinia wiring still outstanding.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Eight optional encounters and 24 authored choices attached to compatible existing Earth locations without displacing any of the 128 primary scenes. Replay-validated packet actions, journal compaction, immutable decisions, letter/train callbacks and derived rewards, Earth stage choice cards and route/forgery regression tests. Branch worker/memory-dungeon-t-064-packets-7f2d9b3a. Code acceptance pending CI; dedicated packet illustrations and rendered device QA remain. Do not close until remaining acceptance scope is verified.

2026-12-05 PT: Merged kind_robots PR #6575 (squash bb72b4a55702c3441c275890124c7305b396035d) after every check completed successfully on exact head b66c27a841. Eight optional Earth packet encounters, 24 stable choices, replay-validated decisions, compaction preservation and rendered packet browser test now on main. Partial, not done: dedicated packet illustrations and rendered phone/tablet/desktop acceptance remain. Expired worker claim released to ready.

Complete: kind_robots#6575 merged at bb72b4a5 with all ten premerge workflows green on b66c27a841, including rendered Earth packet choices and reloads (run 47509246742, job 145640472546, step 11). Conductor#8463 merged at c769e7a4 with four successful workflows. EARTH-PACKET-REQUESTS.yaml blob eef1f66298 records all 32 destination-bound requests done, ArtJobs 81329-81360. Matched all 24 reducer choice IDs to the ledger paths and all eight scene paths; consumer marks media targets satisfied only after media HTTP success. Eight optional encounters, 24 immutable choices, replay and compaction, cross-world consequences, artwork bindings and rendered acceptance satisfied. Full production device sweep remains t-080, no new scope. No subjective art review or live full-shell acceptance claimed.
<!-- note:end t-064 -->

## t-023 — Deliver photograph Chronicle, Earth timeline and ending spoiler gates

<!-- note:begin t-023 -->
Chronicle: 24 playable-world photo beats (two per world) plus preserve the retired 8 archival beats. Maintain Earth chronology independent of collection order, immutable reactions, once-only claims, replay-backed pickup routes and spoiler gates; never expose future totals or prematurely reveal Morrow's children. World 1 coordinates 2,5 and 8,6. #4861 (23fbe3ed, eight green workflows) made e08 earth-16 reachable via 5,7 → 6,7; earlier e08 earth-15 at 1,4 and other pickups remain. Audit live 24-beat coverage, remaining pickups, actual image delivery and ending validation using RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md and ASSESSMENT-2026-11-20.md. No old-save migration required by current alpha direction; don't delete old photos. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-023.

Added e09-e12 Chronicle pickups via replay-validated collision journal choices after existing campaign gates, preserved chronological immutable responses, excluded e13-e16 archive spoilers, and extended finale contract tests. Branch worker/memory-dungeon-t023-finale-photos-71d8c9bf. Remaining independent photo art receipt coverage and full acceptance; return ready if partial.

kind_robots#6504 merged after all ten premerge workflows passed on aa4572424e5608271fb093d8a24b2bbf1885185c. All eight finale pickups integrated, archive spoilers excluded. Partial: dedicated Chronicle photo art coverage remains to audit and close.

Partial slice merged: kind_robots#6523 squash-merged at 6a3d2e26 after all exact-head checks completed green (head 66c0f2b1). Earth Chronicle trigger is reachable from launcher and all later stages with focus return. Still unmet: dedicated photo asset audit found 4/24 exact receipts; inspect existing hosted files before commissioning missing photos. Rendered device review remains t-080. Returned to ready, not done.

2026-12-04 PT roadmap/art sync: 25 Earth Chronicle photos from FORGE-WRITTEN-BACKLOG are
rendered (ArtImage 268232-268270, earth-05 through earth-32) but were never delivered.
images/memory-dungeon/earth-photographs/earth-NN.webp returns 404 on both the media host
and kindrobots.org, and the world-event validator requires every photo, so players see
broken images. earth-10, earth-21 and earth-30 have a game slot but no ledger anywhere;
queue them.

2026-12-05 PT art delivery: curated all 28 Earth photos, 28 keep, 0 reject (FORGE-WRITTEN-BACKLOG
ArtImage 268232-268270 for earth-05..32 minus 10/21/30; EARTH-CHRONICLE-GAPS jobs 81097-81099 =
ArtImage 286309-286311). Morrow on Earth is on model wherever shown (short dark hair, grey cardigan).
Exported to public/memory-dungeon/earth-photographs/earth-NN.webp; chronicle.ts points earth-05..32
there and keeps earth-01..04 on /images, where they already serve. Delivery route: the media share has
no Memory Dungeon admin write route and round ledgers never send a destination, so the keepers ship as
a static export (rendered WebP bytes, unmodified, the House epilogues convention) in kind_robots
wt/memory commit 52d3a297. Paths are live once that merges and deploys; re-check them with a ranged
GET then. A tsx check confirmed all 52 static paths the code now uses exist in public/. 46 of 48
verifyMemory* tsx tests pass (same as before the change), plus PlaybookForge, Playbook,
ArtArchiveScanMemory and GameAchievements. Not run: the 2 browser tests (they need a running server).
eslint and prettier are clean. Still owed on t-023: full 24-beat acceptance and ending-validation
review. Stays ready.

Verified #6564 merged with all 14 premerge workflows green; 28 static WebP plates exist on main and first four media requests are done (jobs 50553-50556). Extended existing finale contract to cover all 24 registered photo encounters, both choices per photo, forged IDs, adjacent replay for e03-e06 and e09-e12, three complete pickup orders, immutable reactions, reload and eight archive spoiler gates; checks all 28 static WebP signatures and unearned ending exclusion alongside existing 32-ending acceptance. Branch worker/memory-dungeon-t023-chronicle-8e27c9a1. Close t-023 after exact-head green and merge; production full-shell device sweep and current live asset audit remain t-080. No new art or task scope.

Remaining met: KR #6605 merged e0c07f6cc588bfeda7acb9b239fd48e10565d8e0 after all eight exact-head workflows passed on f560fe6a53549409df135b82ba4c41d8361556d8. Contract job 145831887228 explicitly confirms 24/24 playable photographs, 48 choice routes, three complete pickup orders, 28 static plates, eight archived photos hidden and 32 earned endings verified. Existing art delivery receipt #6564 and four media receipts retained. Full production device and live-asset sweep remains t-080.
<!-- note:end t-023 -->

## t-035 — Deliver World One Comfy portraits, monsters, backgrounds and card art

<!-- note:begin t-035 -->
Actually submit the source-backed World One manifest in traceable batches via authenticated durable Comfy ArtJobs. Verify job IDs, status, attached ArtImages and final URLs individually. Prioritize illustrated portraits for any speaking NPC, named monster fights, Briar/House/secret/combat backdrops, Morrow prologue, map-unveil and second-realm transition, both selectable card backs, then 30+2 collectible card images and branch-specific outcomes. Prompt only is never done. Record job failures, retries and image coverage.

Read-only receipt audit extension reuses one ArtJob inventory for original 752 receipts, earlier 777 choice receipts, four dedicated early photographs, all 24 current photo paths and 64 Hoshimori gallery paths. No mutation or duplicate submission. Branch worker/memory-dungeon-t035-legacy-receipts-4ee19b; await merged audit run before final closeout.

Merged conductor#8422; read-only audit 47327242132 job 145021450664 confirms all 752 historical receipts and 777 earlier choice plates have ArtImages, plus 3087 final batch, 4/24 photo paths and 16/64 Hoshimori gallery paths. Dark Briar 32 gallery receipts included in 752. Original World One dedicated realm-decks/world-01 faces/card-back proof remains to reconcile separately (not in 752). No duplicate jobs. Return ready for exact remaining original artwork verification.

Extended existing authenticated read-only full-batch receipt workflow to check the 32 original realm-decks/world-01 faces and both selectable Briar backs against exact ArtJob destination identities, ArtImage IDs, and media HEAD MIME/freshness. Missing provenance and existing media remain distinct. No submissions or production writes. Branch worker/memory-dungeon-t035-original-art-39fce6b1. Verify merged audit output before closure or targeted gap recovery; do not duplicate renders.

Remaining met: reviewed and merged conductor#8474 (squash 708d7ac18c0721de48c2335a5f6e69d8d2fbc784, all 21 head checks green on 5631f837). Post-merge read-only audit run 47573558573 job 145841656402 reports originalBriarDeck 34/34 delivered: all 32 realm-decks/world-01 faces and both selectable card backs (briar-default ArtJob 44928/ArtImage 253001, briar-arcane 44929/253002) match exact ArtJob destination identities with ArtImages and fresh image/webp media. Same run reconfirms 3087 final batch, 752 historical and 777 earlier choice receipts rendered. This was the last outstanding t-035 item per prior note; no new art jobs or duplicate renders. Production device sweep remains t-080.
<!-- note:end t-035 -->

## t-007 — Integrate RPG combat masks and telegraphed enemies into match board

<!-- note:begin t-007 -->
2026-11-11 PT remaining: Verify live combat-mask UI, enemy telegraphs and player-facing behavior; test coverage is not full acceptance. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-007 row).
Apply selected geometry to same existing match board, with shape preview and consistent reveal/match/strike rules. Never shuffle a matched pair or obscure card values unfairly; preserve Classic matching; tune misses/tempo/streaks/Focus. Implement varied monster, rescue, guardian objectives.

Weapon combat in the Briar Camp rooms: kind_robots#4055 (Warden and both duels on the t-006 engine, accessible board, saves).

First slice merged in kind_robots#4055: the Rootbound Warden and both forest duels fight on the t-006 engine on a 4x4 board of the chosen deck, with telegraphed enemy, weapon bar (Focus/cooldowns), pivot-aimed previews with rotation, keyboard grid, spoken labels, live narration and in-save fights; Echo Chamber stays Classic. Per-room balance (200 seeds): memory 100%, blind 2-12%, spray 10-34%. Remaining for done: a rescue objective room, telegraphed board mutations (e.g. sealing a column), and a larger board for a set-piece fight.

Adversarial combat-coordinate integrity slice: reject off-board, fractional and non-finite Scout/Strike inputs before flattened card lookup or action costs. 72 seeded 4x4/4x6/6x6 regression witnesses added. Focused Kind Robots PR and exact-head CI follow; rescue objective, enemy board mutations and large set-piece remain open.

2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice
landed (or was superseded) and the note itself lists remaining scope, so back to ready
for the next slice rather than done.

Added 640 deterministic perfect-memory combat playthroughs across ten authored rooms, restoring checkpoints after every action. Kind Robots commit a05badda; exact-head CI pending. Remaining t-007 rescue objective, enemy board mutation and larger set-piece.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

Expanded HD-28 Twinned Guard to a 4x6 board and twelve image pairs with room-specific deck sizing and proportional grid layout. Preserved existing 4x4 Twinned Guard checkpoints; expanded seeded and adversarial regression coverage. Partial t-007: rescue and board mutation objectives still open. Branch worker/memory-dungeon-t-007-guard-4c6f92ab; CI pending.

KR #6545 squash-merged as e64d91a0; all 10 latest-head workflows passed. Expanded combat board landed. Rescue and telegraphed board mutations remain; return ready.

Remaining two combat mechanics implemented: HD-22 Index Collector rescue six witnesses, with one binding per matched pair regardless of bullseye; HD-28 Twinned Guard announces a column and temporarily seals it against weapon masks after each attack, Scout remains legal and identities never move. UI shows rescue meter, seal countdown/coordinate, blocked masks and accessible tile labels. Replay validates new state and old saves remain compatible. Added rule-specific regression tests and included variants in existing seeded balance simulations. Branch worker/memory-dungeon-t007-objectives-a61f9c82. Close only after exact-head green and merge; live full-shell device audit remains t-015/t-080. No new art requests; existing encounter plates reused.

KR #6607 merged 6689be87b637b743c91549cdf3656c21ceef0e0d after all ten exact-head workflows passed on 60a531753b4fbcbfefd799afcd98daa6b603ef64, including browser interruption. Rescue six witnesses and temporary telegraphed column seals implemented with targeted combat and room regressions. Return ready pending explicit rendered acceptance of these new player-facing mechanics; original acceptance note requires live UI verification.

Final acceptance slice: actual Vue combat board and real Pinia store in Chromium, Collector and Twinned Guard at phone portrait, tablet, short landscape and desktop sizes. Verify visible rescue count and victory, seal announcement and actual column labels, blocked weapon refusal, legal Scout and strike, keyboard aiming/rotation, bounded grid, save/reload and no unexpected commits from previews. Added explicit confirm strike and spoken mask coordinates per COMBAT-PATTERNS.md. Branch worker/memory-dungeon-t007-render-8b42fd91. Close t-007 after exact-head green and merge, then unblock t-008; full production shell and media acceptance remains t-015/t-080. No new tasks or art.

KR #6625 merged 21f17f85248e05dcf0f85506189134d4a52d7e77; latest-head CI passed. Rendered Chromium combat acceptance passed across rescue/seal rooms and four viewport sizes, with explicit aim/confirm, keyboard rotation and reload. Corrected test to preserve pivot rotation and off-board rejection.
<!-- note:end t-007 -->

## t-033 — Implement and verify all twelve 30+2 collectible realm decks and earned unlocks

<!-- note:begin t-033 -->
2026-12-03 PT reconciliation: realmGallery.ts, memoryDungeonDeckSource.ts, memoryWorldStore.ts and deck-selector.vue only implement World One. Author later registries and unlocks independently of the scene-plate receipt audit; reuse suitable existing art, request only actual gaps. See RECONCILIATION-2026-12-03.md.
Each world must earn a unique 32-face matching image set through its characters, locations, events, artifacts, and monsters. Thirty locally authored pictures feed four reveal waves (6+7+8+9). Two collaboration faces connect specific other worlds; keep these separate from the four reserved overworld seal coordinates. Reuse completed worlds' decks in later runs through unlockable selector. Require distinct scenes, fully delivered/verified Comfy images and accessibility. Commit per-world manifests and validators before mass-generating.

Partial realm deck slice: original Dark Briar 32 distinct gallery faces (ArtJobs 45815-45846) now use common registry, selector, real image loading and earned unlocks for completed playable realms. Preserve 16 scene plus 14 consequence artwork design; no re-render. Later e03-e12 registries and artwork remain. Branch worker/memory-dungeon-t033-realm-decks-9bce741a.

kind_robots#6506 merged on fde1eb9166c6f4552abb2ba62ec3e9a6462d4f56 after all ten premerge workflows green; branch janitor also passed. Two realm decks registered, actual image probes and campaign-earned unlocks shared. Remaining e03-e12 collection registries, reuse verified art, reconcile dedicated Hoshimori briefs before commission. No duplicate render requests.

Merged kind_robots#6512 6dc840ac1ced52a9d9c0dece7c36336477ee7b5a; all ten exact-head checks and janitor passed. Six of twelve registries on main. Remaining e03–e08. Ready event repaired; direct CAS fallback because processor lost concurrent main pushes.

KR #6525 merged at 073b548ae5cd7eda603c1d8f9a8adaf4ea80b3ec after 16 applicable exact-head checks passed on d4642c5a28f905f855d60b52faf12dd275fc029e; autofix skipped. All 12 registries with 384 distinct images and earned unlocks implemented. Original world-one receipt/media reconciliation and rendered device acceptance remain; preserve distinct t-035, t-045 and t-080 scope. No duplicate art jobs or production writes.

Real Vue selector, Pinia and realm image resolver Chromium acceptance at four viewport sizes, all twelve deck choices, missing-face refusal and recovery, four unique waves, reload and restart. Static exports load real bytes; remote media uses fixtures. Narrow selector layout and incomplete-gallery status corrected. Branch worker/memory-dungeon-t033-decks-c7e13f82. Close only after exact-head green merge and required provenance; live media acceptance remains t-045/t-080. No new art.

Remaining met: kind_robots#6642 squash-merged a9158b4bfb6891778dd0874cee204bb0748bfc17; all nine exact-head workflows succeeded on d25663bd6cd0c0044f8d0ac61a4b5921c4c9399c. Chromium run 47606387890 step 13 explicitly passed rendered realm gallery unlocks and deck reuse at four device sizes, 12 deck selections, missing-face refusal/recovery and 6/7/8/9 unique waves plus new expedition. All 384 manifests previously shipped #6506/#6512/#6525; render receipts verified 47327242132 and 47573558573 (original 34/34 fresh media, Dark Briar 32 in historical batch). Missing 16 Hoshimori images exported in merged #6564 using original ArtImages 260589-260604; registry binds their static bytes. Browser fixtures do not certify remote production availability; final live media and atlas acceptance remains t-045/t-080. No duplicate renders.
<!-- note:end t-033 -->

## t-008 — Recruit companions and unlock skills, relic synergies and levels

<!-- note:begin t-008 -->
One active companion, trust/debt ties, two relic slots, one run-earned sidegrade per floor and meaningful gear patterns rather than raw damage upgrades. New combinations unlock tradeoffs, story gates, and geometry without automatic victory.

Partial t-008 slice: derive six recruits and trust/debt from existing Briar and House choices, four earned relics with two equipped slots, one irreversible technique per revealed wave, single active companion, bounded once-per-wave combat clues with price, adjacency or enemy countdown tradeoffs and three relic/companion synergies. Persist in expedition checkpoints with evidence validation and legacy defaults. Settings party editor and combat clue action use real store methods. Branch worker/memory-dungeon-t008-party-2c61ab90. CI pending. Return READY after merge: remaining distinctive companion geometry, deeper story gates, full relic synergy and rendered acceptance.

Kind Robots #6638 squash-merged as de236b1a5528e98a2159894d629bff5679fdb093 after all ten exact-head workflows succeeded on a4fea2adc830930e17184d64890eb45a052ca053. Earned companion loadouts and tactical clues shipped. Distinctive companion geometry, further story gates, relic synergies and rendered acceptance remain in this partial task.

Added Vesper's previewed one-beat cyclic shift of live row slots, keeping matched cards and obstacles fixed; Brass Knight imminent-strike guard with ward; Oren/manifest resource synergy; Pip's earned ledger testimony route at the Warden. All share the existing once-per-wave aid allowance, no extra damage or automatic matches. Replay validation, party evidence on restore, 32 seeded geometry and guard regression cases, and rendered four-viewport shift and reload acceptance added. Branch worker/memory-dungeon-t008-sidegrades-5e619adc. Exact-head CI pending; close only if all scope verified. No new art or deployment.

Kind Robots #6654 merged as 30c877f8c5b0886e220e23252d0db19285755e42; all 10 PR workflows passed on 58063db3b1ce819849120e2206b62e0a3d0f53b5. Companion geometry, Guard and earned testimony merged. Retain any remaining full companion progression and campaign acceptance in this task.

Reconciled exact original requirements against merged KR #6638 de236b1a5528e98a2159894d629bff5679fdb093 and #6654 30c877f8c5b0886e220e23252d0db19285755e42: six earned recruits, one active ally, trust/debt, two earned relic slots, one irreversible technique per reveal wave, resource/timing synergies, Vesper's previewed one-beat board permutation, Knight's timed guard and Pip's earned peaceful testimony route. No automatic matches or raw stat upgrades. All ten exact-head workflows for each PR passed; final head 58063db3b1ce819849120e2206b62e0a3d0f53b5 browser run 47611519952 step 12 passed actual Vue/Pinia party-shift and save/reload witnesses at four viewports. Contract tests include 32 seeded permutations/guards, matched-card integrity and party evidence. Main source checked, sidegrade branch already absent despite cancelled janitor. The original t-008 scope is met; later narrative/cast acceptance belongs to t-024/t-046 and whole-game device sweep t-015/t-080.
<!-- note:end t-008 -->

## t-045 — Hoshimori e07/e08 art: style proofs, map/oven atlases and two 30+2 collectible galleries

<!-- note:begin t-045 -->
2026-11-11 PT remaining: No verified delivered style proofs, 2×(30+2) collectible galleries or atlas ArtJob IDs. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-045 row).
First compare renderable Hoshimori warm and horror styles with 2 overworld maps, 2 dungeon atlases, 4 portraits, 4 yōkai subjects, 4 scenes and 4 card samples, using documented prompt source and durable job IDs. After scene contracts stabilize, produce traceable complete sets of 30 local plus 2 collaboration faces per experience (64 total). Verify queued vs DONE vs attached vs final URL/media delivery explicitly; never reuse first-two-Briar ledger receipts or claim placeholder art shipped. Evaluate visual/cultural specificity without imitating copyrighted films.
Scoped e08 Hoshimori original ink-horror style proof: eight distinct production requests, separate audit and workflow submit/checkpoint/live-delivery evidence. Focused Conductor PR and exact-head CI follow. Existing e07 ArtJobs 52108-52115 are preserved; e08 durable IDs and render delivery require the post-merge workflow. Both 30+2 galleries, additional scene/card proofs, map geometry and visual QA remain.
2026-10-30 PT: Merged Conductor PR #6870 at ac3e1cbac169442f6a6d1fd5e5184cc17d5530b1 after 22 exact-head successful checks and two intentionally skipped on ebe2624f247e2b927072f51f38b4c666361da030. Added eight distinct e08 Hoshimori horror style requests, provenance/media audit, workflow submission and early receipt/status checkpoints. Existing warm ArtJobs 52108-52115 preserved. The merge triggers Auto Art Generate; durable e08 job IDs, ArtImage delivery, visual quality and map topology are not established by CI alone. Remaining: both 30+2 galleries, additional scene/card style samples, image integration and rendered device acceptance. Keep ACTIVE, not For Human Gate.
The first live e08 art submission failed 8/8 with HTTP 422 prompt-contract text-exclusion-pile because negative text exclusions entered positive Krea2 conditioning. Scoped repair replaces all eight with positive bare/unmarked surface descriptions and adds a regression guard. Focused PR and exact-head CI follow; no e08 ArtJob was accepted on failed run 41157636951.
2026-10-30 PT: Merged Conductor PRs #6870 (ac3e1cbac169442f6a6d1fd5e5184cc17d5530b1, 22 successful exact-head checks plus 2 skips) and #6871 (ac53eee2b07deab92308c705873fd5a3b49daac3, 24 successes plus 2 skips). First e08 art attempt #41157636951 failed all eight HTTP 422 text-exclusion-pile; repaired affirmative Krea2 prompts and regression. [...]
[Earlier history (14,970 chars) archived verbatim to projects/memory-dungeon/T045-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
2026-10-31 PT: Merged Conductor PR #6896 (squash 62d55f4520237f5b5b0efbb169e405eaadbe5dae), with 22 successful exact-head checks and two intentional skips on 984afa8906860a4f52f5a87b76cb272c762527c2; Worker CI #41250097648, Security Audit #41250097751 and handoff #41250097647 green. Added eight distinct e07/e08 source-backed gallery ArtJob requests (Vesper, Pip, baker, kitsune, Scylla, nurikabe), two-round provenance/receipt audits and seven adversarial tests. Existing first-round ArtJobs 52443-52450 and 20 style proofs untouched. Auto Art Generate #41250419398 and readiness #41250419313 triggered; round-two durable IDs and rendered media still require live verification. Return READY for receipts, remaining 48 faces, final-media QA, map/Oven geometry, unlock integration and gameplay QA. No deploy or human gate; Memory Dungeon ACTIVE.
Scoped gallery media acceptance patch: require bound ArtJob identity, ArtImage and fresh exact-destination HEAD before reporting delivery. Branch worker/memory-dungeon-t045-gallery-media-20261031-11; CI pending.
Merged conductor PR #6897 at f0efdf74e9b44ed86c8af993583e909440e3c56d. Hoshimori gallery media audit now requires bound ArtJob request/destination/targetRepo, DONE ArtImage and fresh media HEAD; never credits unbound existing renders. Exact head 778523b398a17c1f4d114c842d99eb564d902e6f passed all eight Worker CI jobs (3259 Python passed, 53 skipped), Security Audit and PR handoff. Existing gallery receipts 52443-52450 and 52514-52521 preserved; no new ArtJobs. Delivery/integration and remaining 48 faces still unfinished.
Scoped third Hoshimori gallery batch staged on worker/memory-dungeon-t-045-bound-gallery-20261031-6c8e: eight source-backed Krea2 requests use the existing destination-bound COMFY queue lane, with explicit private visibility, canonical media paths, receipt/live provenance checks and adversarial tests. PR CI and live ArtJob submission/receipts remain to verify.
Merged Conductor PR #6898 (f8bea1d) after 22 successful exact-head checks; the scoped bound-gallery workflow #41259160296 accepted and live-verified eight new private Krea2 ArtJobs 52582-52589 with canonical destination metadata. Total Hoshimori gallery submissions are 24/64; 40 still need requests. The first sixteen jobs remain unbound; no image/media delivery, playable gallery unlock or visual acceptance is claimed. Issue kind_robots#4136 updated.
Scoped Hoshimori gallery round-four source-backed location ArtJobs and fail-closed multi-batch receipt/media accounting prepared. Focused Conductor PR and exact-head CI follow; no ArtJob IDs or delivered images claimed before production workflow.
2026-11-04 PT cleanup pass: stale review with an expired claim; the recorded slice landed (or was superseded) and the note itself lists remaining scope, so back to ready for the next slice rather than done.

Submitted eight distinct Hoshimori e07/e08 gallery round-five requests from canonical briefs, four per world. Workflow submission and checkpoint wiring prepared in a focused PR. Accepted ArtJob IDs, ArtImages, media delivery and remaining 32 gallery faces require post-merge verification; keep task active.

2026-12-04 PT roadmap/art sync: 16 Hoshimori gallery faces from GALLERY-PILOT rounds 1-2
(ArtImage 260589-260604) are already bound in middleGalleryReceipts.json worlds 7 and 8,
but the files were never pushed to images/memory-
dungeon/hoshimori/e0{7,8}/gallery/*.webp, so they return 404. They are the only 16 of
the 192 middle-gallery receipts missing; the finale gallery is 128/128.

2026-12-05 PT art delivery: curated the 16 bound faces (GALLERY-PILOT-1/2, ArtImage 260589-260604,
jobs 52443-52450 and 52514-52521), 16 keep, 0 reject; Vesper, Pip, the kitsune clerks and Scylla match
across e07/e08. Exported to public/memory-dungeon/hoshimori/e0{7,8}/gallery/*.webp and the 16
middleGalleryReceipts.json artPaths repointed. Delivery route: the media share has no Memory Dungeon
admin write route and round ledgers never send a destination, so the keepers ship as a static export
(rendered WebP bytes, unmodified, the House epilogues convention) in kind_robots wt/memory commit
52d3a297. Paths are live once that merges and deploys; re-check them with a ranged GET then. A tsx
check confirmed all 52 static paths the code now uses exist in public/. 46 of 48 verifyMemory* tsx
tests pass (same as before the change), plus PlaybookForge, Playbook, ArtArchiveScanMemory and
GameAchievements. Not run: the 2 browser tests (they need a running server). eslint and prettier are
clean. The other t-045 scope (style samples, map/Oven geometry, unlock integration) is as noted above.
Stays ready.

Bind four existing delivered style proof references (52108, 52109, 52234, 52235) as decorative backdrops, not authority for geometry. Warm/night 8x8 maps reveal actual authored scene plates only at visited coordinates; preserve reducer movement and gate rules. Warm Oven now displays 36-room hearing register while inside, never pretends its sequential rooms are freely traversable. Furnace keeps authoritative 6x6 navigation, visited room art and reachable gates. Fix always-visible Illustration pending badge in shared dungeon surface. Source contract checks added. Branch worker/memory-dungeon-t045-atlas-6bd193e2. CI pending; return ready if visual style/atlas and live delivery acceptance remain. No new jobs.

Kind Robots #6659 merged as 0204229253cb1f092699aad956beb9ef5a77ae93 after all ten final-head workflows passed. Hoshimori maps and Oven atlas are wired. Rendered style and delivery acceptance remain.

Actual warm/night Vue stages and Pinia journals in Chromium at five sizes. Verify 64 coordinate controls and reducer-authorized moves, keyboard travel, hidden unvisited art, failed decorative map fallback, warm Oven 36-room hearing register and preserved progress on reload, choice-gated night Furnace and restored dungeon progress. Added coordinate test IDs; no changes to gameplay or art. Branch worker/memory-dungeon-t045-atlas-render-a4c7f921. CI pending. Rendered fixtures are not live-media or subjective style acceptance; reconcile recorded delivery evidence before t-045 closure. Full pair completion acceptance remains t-046.

KR #6681 merged 2653a04ee5a2d8b0ffe99ab3e6291cd1eacd51c6. Nine exact-head workflows passed including rendered Hoshimori atlas tests at five viewport sizes. Live delivery and style acceptance evidence remains to be reconciled. Return ready.

Verified warm/horror style STATUS ledgers each have 10 delivered proofs with concrete ArtImage IDs 260566-260586 (20 distinct receipts); canonical Krea2 briefs distinguish warm ink/gouache from original ink-horror. Four concept maps bound in #6659, 8x8 and 36-room geometry controlled by authored reducers, not painted pixels. Both middleGalleryReceipts sets contain exactly 32 distinct paths, 30 local plus two collaboration faces. All 48 nonstatic rows match exact job ID, status done and destination in EVENT-OUTCOME-REQUESTS-PART-5-CHOICES.yaml; full batch authenticated receipt audit 47299057694 job 144925711497 succeeded. All 16 previously missing gallery exports are present as nonempty WebP files on main #6564; original ArtImages 260589-260604, matching registry paths. #6642 rendered deck unlock/reuse passed. #6681 merged 2653a04ee5a2d8b0ffe99ab3e6291cd1eacd51c6, final head af35e20765362af9b6b7fc0fae075d6fa637e615 all ten premerge workflows green, branch janitor success; actual browser run 47648305984 step 15 passed Hoshimori map/Oven/Furnace test across five viewport sizes. No current live image or subjective inspection claimed; Nov 26/27 owner evidence standard permits closure with verified completed renders, integration and automated QA, no outstanding known broken Hoshimori gallery paths. Full pair route acceptance t-046 and whole-game media/device observations t-080 remain. No duplicate art requests.
<!-- note:end t-045 -->

## t-024 — Playtest and polish Scylla, Char, Oren and recurring party arcs

<!-- note:begin t-024 -->
Give matching-faced, different-colored mermaid twins strong farm builds and real proper/goth clothing; no waif or pin-up forms. Keep mermaid identity meaningful. Friendly instigators with individual agency, complementary abilities, and genuinely changing relationships. Oren wears headsman's hood at all times, carries an axe, shines in logistics and needs no invented traumatic reveal. Author first scene, mid-campaign conflict, and earned reconciliation. Request key character art and verify delivery.

Extend sea act with earned callbacks from all four royal escort and four Oren manifest outcomes into e05 packing/tide scenes and e06 evacuation/witness reconciliation. Existing authored choice IDs, Char agency and original fate preserved; no history invented from absent/forged early choices. Real sea store derives echoes from existing Briar and mirrored saves, no extra mutable ledger. 144 history combinations and reload/forgery assertions added to existing sea-act contract. Branch worker/memory-dungeon-t024-party-arcs-9d6a37f2. Existing artwork reused. Return ready if visual/cast art acceptance remains after green merge; no new jobs or scope.

Kind Robots #6647 merged as aab887dbbc5eb6de20596e64d4a3ddfe7f2eb5bf; all 10 PR workflows passed on 390427b6967998b5db5878564853085231b72126. Sea Act earned party callbacks merged. Rendered and cast-art acceptance remain.

Remaining met: verified Kind Robots #6647 merged aab887dbbc5eb6de20596e64d4a3ddfe7f2eb5bf; ten exact-head workflows plus branch janitor succeeded. Contract shard 1 job 145964092614 explicitly passed Sea Act (144 history combinations, reload and forged histories), first-two-world callbacks, House epilogues and World One side quests. The authored Oren manifest and Different Waters, Same Face arcs supply earned initial, conflict and resolution scenes; the sea callbacks preserve Char's independent choices and original fate. Verified ART-ROUND-2 curated keep receipts 257329 and 257330, jobs 49911 and 49912, and both nonempty static WebP files on current Kind Robots main under public/memory-dungeon/briar/quests with matching briarQuests.ts runtime root. Later scene/choice ArtImage coverage is recorded in t-075 and t-076. Current standard transfers unavailable manual live rendering observations to t-080/playtest; no known companion-specific missing feature or unrendered required art remains. No fresh production rendering, deployment or subjective approval claimed.
<!-- note:end t-024 -->

## t-081 — Adopt the shared save and the daily, weekly and evergreen quest board

<!-- note:begin t-081 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game's progress lives only in the browser today. Save: list every storage key that holds its progress in utils/gameSaves/registry.ts, call the game save store's `prepare` before the game store loads and `watch` after, and mount `<kr-save-panel>` in its settings; then test a save on one device and a load on another, the device-or-account choice and a backup restore. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, mount the board on the front screen and add the game to verifyGameSaves and verifyQuests.

Registered all 30 owned campaign/Classic progress keys plus shared quest state in account saves, gated initial chapter mount until prepare, wired watch/unwatch and shared save panels, added four daily/four weekly/five evergreen quests with real Classic action hooks and durable distinct realm receipts, and added focus-managed launcher quest board. Cross-device restore/conflict/backup isolation and quest receipt/claim regressions in existing shared tests. Local reset retains account backup and quest stars. Branch worker/memory-dungeon-t081-shared-progress-97cb1f35 head fa6679ed8a2cd569f577e4c17fd250a993b9c257; CI pending. Verify before closure; no live account mutation or deployment.

Merged Kind Robots #6755 as 05601de60aa6298dbf699db743d233e507cddb26. All ten exact-head workflows passed at fe03ed038dbc233596badb549a827c482038544c (Contract 47792879700; Memory browser 47792879676; Deepheart shared integration 47792879562; TypeScript 47792879745), branch janitor 47798670819 passed and branch absent. Shared registry includes all 30 owned keys plus quests; prepare before hydrate, watch/unwatch, save panels; 4 daily/4 weekly/5 evergreen quests and actual action/unique-realm receipts. Automated fresh-device envelope restore, conflict, backup and quest claim/deduplication cases passed. No production account mutation or live signed-in device observation claimed; optional playtest iteration, not a handoff gate.
<!-- note:end t-081 -->

## t-046 — Hoshimori pair adversarial acceptance: complete routes, companions, art and accessibility

<!-- note:begin t-046 -->
Run 6+ reproducible seeds/personas across both complete 8x8 and 6x6 worlds, photo/Chronicle order, happy/refusal/compromise endings, repeatable vs unique rewards, gallery unlocks, cross-world memory and interrupted save. Inspect live gameplay at 390, 768, 1440 and landscape tablet, including keyboard, reduced motion, map overlay topology, actual artwork and readability. Record defects with reproduction, fix them, retain Classic Match, and keep final public release and overall game verdict human-gated.

Found concrete gap: concludeHoshimoriNight accepted a supplied Furnace completed flag without replaying dungeon choices. Now requires replayed completion, matching entry from bakery choice, guardian and exit, outcome, resources and decisions. Expanded acceptance to six night seeds, both entry routes, three endings, all 36 rooms, interrupted journal reloads and forged completion/entry/resources/history rejection. Branch worker/memory-dungeon-t046-exit-8a619cf2. CI pending. Partial t-046, return ready if remaining integrated warm/night acceptance.

Kind Robots #6689 merged as 69b1eca7fb76cbd64195ee6bb4c428ef61130c22; all ten exact-head PR workflows and branch janitor passed on f5dbe0b83e971477bfc7ac604cfb1ed5889f620d. Six night seeds, both entries and three Furnace endings now require replay-proven completion; #6681 provides rendered warm/night atlas acceptance. Return ready for remaining paired-world integrated acceptance, not a duplicate implementation or a human gate.

Found and repaired missing playable e07 completion: after all 64 village choices and 36 Red Oven hearings, the earned Vesper reckoning at 8,8 exposes a crossing action; world store replays the entire route before recording e07 and unlocking e08. Extended existing paired exit contract to six complete warm/night routes, all Furnace endings, four chronicle photos, gallery unlocks, invalid warm histories and duplicate completion. Existing five-viewport atlas browser acceptance covers both worlds and dungeon entry/reload. Branch worker/memory-dungeon-t046-earned-warm-exit-2c8e71ab head 3d599c7381d71a0818644938fd8c9e6af53fecc4; exact-head CI pending. Do not close before green merge and scope reconciliation.

Merged #6759 as 5dd6541ceeb0f20e77e6ddb8b6650ad730114095; all ten exact-head premerge workflows passed at 4cc99c51f1ee56abce095e9f6492c8e82be10c05 (Contract 47793017403, browser 47793017495, TypeScript 47793017374); janitor cancelled but branch verified absent. Warm-to-night completion and six integrated paired routes landed; remaining original repeatable/unique reward, cross-world memory and device/media acceptance needs explicit reconciliation.

Final scope reconciliation: #6681 rendered atlas tests, #6689 night/Furnace replay acceptance, #6759 complete warm-to-night campaign transition (merge 5dd6541ceeb0f20e77e6ddb8b6650ad730114095; ten exact-head checks passed including Contract 47793017403 and Memory browser 47793017495, job 146540084939). Existing verifyMemoryHoshimoriWarm tests explicitly reject repeated lantern, pantry, Saffron and final bell rewards, duplicate medals/photos and reversed choices; Night tests reject repeated/reversed ridge, Bellroad, Lowbank and council rewards, and duplicate medals/photos; Furnace test verifies 20+ echoes including 18+ corresponding Red Oven rooms, actual warm choices change rendered opening text, entry and e07/e08 flags, all three endings. Exit test covers six full paired seeds, 64+64 sites, 36+36 rooms, two entries, three endings, gallery unlocks, all four photos and replay tampering. Atlas browser covers five viewports including landscape, keyboard/reduced motion, actual components with image fixtures; Classic remains separate. Original t-046 acceptance met under Nov 26/27 standard. No known Hoshimori-specific blocker; unavailable live production art/device observations transfer to final t-080 handoff, not another t-046 increment. No production deployment claimed.
<!-- note:end t-046 -->

## t-015 — Finish accessible one-screen UI and verify device readiness

<!-- note:begin t-015 -->
Verify actual render on phone/tablet/desktop/XL, large readable cards, accessible spatial targeting/keyboard/reduced motion, workmanlike tutorial in sidebar. Agent-owned UI verification completes this task; subjective feedback follows handoff. Production deploy/outward-facing release remain separate explicit human gates.

Added coordinate-aware keyboard focus in the original and reflected Briar maps and the reflected 4x4 matching board, skipping disabled/hidden cells without activation or wrapping. Native Enter/Space remains the sole keyboard activation; current position and card coordinates are exposed to assistive technology. Added collapsible sidebar instructions to both maps and five-viewport Chromium DOM focus tests for disabled/hidden/empty cells, boundaries, and activation isolation. Branch worker/memory-dungeon-t015-spatial-access-83e4ad19 head 3e28729748ece495fd817e3ddf4f4ee0100c6266; CI pending. This is a concrete accessibility increment, not full rendered production-shell device acceptance. Verify existing component/device evidence and remaining actual shell gaps before closure.

Merged Kind Robots #6763 as 65a79699412fb9a48cfecf5a2e20de9756ae99a3 after all nine exact-head workflows passed at 7bd77bdc4f28c11ae9a4208979a4743ba2845023 (Contract 47798424745, TypeScript 47798424909, Layout 47798424617). Both Briar maps and the reflected matching board have spatial focus, coordinate labels, and sidebar guidance. Remaining full actual game-shell device acceptance and card readability checks; this head did not run the dedicated Memory browser workflow, so do not claim the five new DOM focus cases executed in CI. No deployment claimed.

Closed on accumulated actual Chromium and code evidence under Nov 26/27 acceptance policy. Merged accessibility PR #6763 at 65a79699412fb9a48cfecf5a2e20de9756ae99a3 passed nine exact-head checks; original/reflected maps expose coordinates/current position, spatial focus and collapsible tutorial instructions. Executed the five new keyboard cases locally in actual headless Chromium (390x844, 768x1024, 844x390, 1440x900, 2560x1440; reduced motion) by compiling the byte-identical main spatialFocus.ts blob 8f860f7ebf482028e933a9bf3b4e6dce59da710b with strict tsc and using the exact test DOM and arrow/Enter/Space assertions; all five passed, no turn activation on focus, disabled/hidden/outside controls skipped. Prior exact-head browser job 146561366526 (run 47799429137) passed 9 interruption cases, 3 Choking Works, 4 Earth, 12 rendered combat, 4 realm decks, 5 main-game, 10 Hoshimori atlas cases; 20 original Briar and 36 Dark Briar seeded runs, 55,673 actions, 4,190 reloads, zero softlocks or save drift. Those render actual components using image fixtures, test bounded cards and controls, reduced motion and focus. No known material device defect; full production-shell and physical device observations unavailable and transferred to t-080 handoff, not a separate gate. No new code or deployment needed for this closeout.
<!-- note:end t-015 -->

## t-068 — Main-game standard: audit and close the gaps for Memory Dungeon

<!-- note:begin t-068 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

AUDIT DONE 2026-11-12: projects/memory-dungeon/STANDARD-AUDIT-2026-11-12.md holds the Met/Partial/Missing table, a proposed achievement list with award points, character-fit notes and the three smallest next PRs. Start there.

Start with the audit table from docs/agents/main-game-standard.md (title screen; settings menu; save/load and persistent progress; 12+ achievements; scrapbook; multiple endings with painted plates; customizable characters; 3+ replay hooks), marking each Met / Partial / Missing with evidence (file, route, live record). Put the table in this note and the first PR. Then close each gap in small CI-tested PRs; queue any needed ending, scrapbook or portrait art in an auto_submit ledger.

Item 7 (customizable characters) applies "in most cases": if this genre makes it a poor fit, say so in the audit with the reason and leave it for Silas rather than skipping silently.

Achievements are tracked by their own task; this one covers everything else.

Completed evidence-based eight-category main-game standard audit in Conductor PR (worker/memory-dungeon-t-068-audit-c82e); gap closures, live achievements, art delivery, and browser QA remain. Return READY after merging audit because t-068 is a multi-increment umbrella.

REVIEW 2026-11-11 PT (reviewer): worker branch worker/memory-dungeon-t-068-audit-c82e
(docs/t-068-main-game-standard-audit-2026-11-11.md) closed unmerged as SUPERSEDED, not a
quality failure, no pass spent. It landed 10 seconds after conductor#7276 merged the
fuller STANDARD-AUDIT-2026-11-12.md, which has line-level evidence, live-record checks
and a 16-code achievement map; two conflicting audits would mislead the next cycle (they
disagree on replay hooks and on whether character customization is a Silas call). Next:
start from STANDARD-AUDIT-2026-11-12.md and ship the smallest gap PR (export the 12
House epilogue plates that 404 live, or the settings additions).

Corrected the launcher that publicly displayed obsolete World 1 of 16 text; added a source regression to the existing memory-world contract suite. This is one small t-068 title-screen quality increment; settings, scrapbook, art export and visual QA remain.

2026-11-12 PT: Launcher canon subtitle and regression merged in kind_robots PR #5081 as 985fb13ac3339f0bb968b38f66860a249b017caf. All six exact-head GitHub Actions workflows passed. Broader main-game-standard t-068 remains incomplete: settings, scrapbook, ending art and rendered-device acceptance. Return ready for next gap closure.

2026-11-20 PT: stale claim/review released to ready (Silas, in session: "you are likely
the only agent working on this project currently, so any claimed roadmap items are
likely stale"). Playtest-ready means the complete twelve-world game; see
ASSESSMENT-2026-11-20.md for this task's gap.

daily-delivery:2026-11-21/memory-light-share-card | PR: silasfelinus/kind_robots#5513
(merged d142dd9) | Memory Dungeon shares a light title card. Live og:image measured at
643088 bytes before; verifySharePreview.test.ts pins a 250 KB budget for committed share
cards and forbids the media-volume fallback for this route.

daily-delivery:2026-11-22/memory-plain-description | PR: silasfelinus/kind_robots#5580
(merged de1be6c) | Memory Dungeon says what it is in one line: the 250-char share
pitch ending in 'the prompt and art modeller' became a short free/no-account line;
verifyFrontDoorPolish.test.ts caps it at 160 chars and forbids the jargon.

2026-11-26 PT: Settings gap (audit row 2) partly closed in kind_robots#5924 (merged 73c084ef, all 14 checks green): Reading and
comfort fieldset (three text sizes, in-game reduced motion, high-contrast captions and
focus rings), saved per device apart from the expedition; contract test
verifyMemoryDisplaySettings.test.ts in CI. Volume (no audio yet) and full reset remain;
plus title-screen settings entry, scrapbook and rendered-device QA. Return ready.

Shared title and in-game display controls with a single Pinia preference store, campaign-wide classes, and removal of the launcher SVG placeholder. Kind Robots branch worker/memory-dungeon-t-068-launcher-9f2b6e8c; CI pending. Partial only: audio, reset, complete scrapbook and remaining QA still open.

Kind Robots #6536 merged at f2349327ef0d2657d3c56df809e6d59ccde865c6. All nine premerge workflow runs succeeded on final head 69f08d58, and branch janitor passed. Shared launcher and campaign reading settings, persistent Pinia preferences and painted launcher backdrop shipped. Partial: audio/music, reset, remaining scrapbook and QA still open.

Implemented six original looping WebAudio themes, match/miss/turn/victory cues, persistent independent music/effects volumes and mute, gesture unlock and lifecycle cleanup. Extended the existing CI display contract with a fake AudioContext test. Branch worker/memory-dungeon-t-068-audio-52e6bd1c. Partial t-068: reset, full scrapbook, later-stage settings access and QA remain.

KR #6547 squash-merged as 27343922; all nine PR workflows passed. Original audio and settings landed; reset, scrapbook, later-stage settings access and QA remain; return ready.

Partial t-068: shared reading, accessibility and sound settings in all later campaign headers and shared dungeon stages. Focused settings and audio contract passed locally. Implementation commit bc862be7ba81d1e4e162ab6223d7eec2c7b60ef8; rendered checks and broader scrapbook/reset scope remain.

KR #6646 merged 00fb075b3f5858e030323d459efb09fac6ed8974 after nine exact-head workflows completed successfully. Later chapter settings modal delivered. Scrapbook, reset and rendered QA remain; return ready.

Kind Robots #6646 merged as 00fb075b3f5858e030323d459efb09fac6ed8974. Campaign settings now remain accessible in later chapters and dungeons. Scrapbook, reset and rendered device verification remain in t-068.

Unified scrapbook accessible from launcher and overworld, with six counted collections: journey/checkpoints, earned companions, realm cards, photographs, endings and medals. Reads existing evidence and reveals only earned content, preserves separate Chronicle reflection and checkpoint controls. Focus trap, Escape and return focus, responsive bounded dialog, unavailable image fallback. Source regression added. Branch worker/memory-dungeon-t068-scrapbook-01a7f5c9. Partial t-068, return ready after green merge for full reset and rendered acceptance. No production mutations or art requests.

Kind Robots #6665 merged as 0c0d75f9330498d9842be690f8b26658e338e24f after all nine final-head workflows passed, including Memory Dungeon browser interruption. Unified earned-memory scrapbook is implemented. Reset flow and broader rendered acceptance remain.

Full local reset control in launcher settings, requiring explicit typed RESET. Inventoried 30 exact campaign, checkpoint, collection, dungeon, and Classic high-score keys; preserve display/audio, unrelated games and account achievements. Snapshot prior values, rollback on storage failure, reload on success. Added simulated storage confirmation, isolation, rollback, failure and key inventory regressions in existing display contract. No actual user data erased. Branch worker/memory-dungeon-t068-reset-41cb8a7e. CI pending; rendered scrapbook/settings/reset acceptance remains before closure.

Kind Robots #6671 merged as 2b0e31e9c47f93f0ed416113aadc76be9c467c6b after all ten final-head workflows passed. Confirmed local progress reset uses a key allowlist with failure and rollback coverage. Rendered scrapbook, settings and reset acceptance remain.

Added actual launcher, scrapbook, settings, reset and native later-stage settings Chromium acceptance at five viewport sizes including XL. Real Pinia and storage; seeded earned collection/checkpoint fixtures. Verify all six collection views, concealed unearned content, dialog focus and bounds, persisted audio/comfort preferences, wrong reset phrase and cancel safety, confirmed isolated reset and preservation of unrelated keys. Fixed teleported scrapbook inheriting accessibility classes. Existing artwork fixtures; unrelated Classic difficulty and account achievement strip stubbed. Branch worker/memory-dungeon-t068-render-76f3a9d2. Close t-068 only after exact-head green merge and original scope reconciliation; full production shell/device and media acceptance remains t-015/t-080.

Kind Robots #6677 merged as a09ef51113f814d13305f6d8a900036cff6fa2d7 after all nine final-head workflows passed, including five-viewport launcher, scrapbook, settings and reset Chromium acceptance. Remaining original audit scope requires reconciliation before closure; full shell/device and media acceptance remain t-015/t-080.

Reconciled original standard audit: 12 House epilogue WebPs are committed at their runtime paths; t-069 records 20 seeded live achievements; prior merged PRs cover original audio, comfort settings, reset and unified scrapbook plus five-view browser tests. Added missing persistent manual/relaxed/steady/quick opening reading pace with cancellable automatic page advance, and a direct Achievements entry into the existing scrapbook medals panel with focus restoration. Extended display and five-viewport rendered acceptance. Branch worker/memory-dungeon-t068-reading-achievements-4b9d32fe head fb091f5b332186f55a5b46727ce021f1fb82d92e, CI pending. Fixed identity is canon, prologue provides meaningful starting customization; no new character exception assumed. Finished-run history currently distinct earned endings and checkpoints, not every run; reconcile that scope before closure. Shared saves t-081, device t-015, art t-080 remain separate.

Merged #6760 as 7c8e93164e01d41e8229a04efd36fcbe3d9132ad; all ten exact-head premerge workflows passed at 37907c47165f47356b438c9d73d20ceb99663f42 (Contract 47799429234, browser 47799429137, TypeScript 47799429256); branch absent despite cancelled janitor. Reading pace and direct achievements access landed. Remaining standard issue: completed expedition history and meaningful customization reconciliation. Shared save adoption merged separately.

Added versioned finished expedition pages to the shared save key inventory and Journeys scrapbook. Campaign e12 completion records the validated ending, pair decisions, opening choice and known Briar statistics; Classic defeat, retirement and deck exhaustion record floor, score, deck and actual lost hearts once per run. Existing unique earned endings migrate without inventing dates or statistics. Rewinds do not replace history; confirmed full reset removes it. Added deduplication, malformed-history, persistence and source hookup contracts. Branch worker/memory-dungeon-t068-finished-pages-a3f591bc head 45e43e9322597dff37de1171ac72f5ce70d2ce39. CI pending. Fixed story identities preserved; meaningful starting choice already shipped. No deployment claimed.

Merged #6769 as a6b22671db76d3b825af564aecf7b004b62a789a after all ten exact-head checks passed on 0c83d7c34d7bc5715a667d0e4fe749dd8ed5e3cc (TypeScript 47819038036, browser 47819038190, Contract 47819038244, Playbook 47819038216 successful after rerun). Finished expedition pages supplement existing collectible endings/checkpoints, account saves and reset. Reconciled original audit: illustrated title/opening, shared comfort/audio/settings, persistent local/account save, 20 seeded achievements (t-069), scrapbook with completed runs, twelve committed House endings and later authored endings, consequential prologue choice preserving canonical protagonists, replay via branching outcomes/collectibles/realm decks/Classic. Device acceptance t-015 closed. Prior main-game browser acceptance and exact-head regression suite green. No production deployment or live signed-in observation claimed. Close t-068.
<!-- note:end t-068 -->

## t-029 — Establish full enemy, item, achievements and unlock economy

<!-- note:begin t-029 -->
2026-11-11 PT remaining: Verify full enemy, item, achievement, unlock, and balancing matrices. Evidence: RESET-TASK-EVIDENCE-AUDIT-2026-11-10.md (t-029 row). Across 16 realms target 96 distinct enemy identities, 128 item definitions (16 relics, 32 charms, 48 tools/consumables, 32 keys/mementos), 64 achievements and 64 non-stat-inflation permanent unlocks. Four ordinary enemies plus elite/guardian per realm. Verify drop boundedness, meaningful tradeoffs and playstyle parity with multi-seed sims; author gallery art prompts. Scoped adversarial economy repair: make Dark Briar duels, original-Briar challengers and minefield vault rewards idempotent across repeated completion and save restoration. Focused Kind Robots PR and exact-head checks follow. Broader 96-enemy/128-item/64-achievement/64-unlock economy remains open. 2026-10-29 PT: Merged kind_robots PR #4429 at fbce49c61c04b687b0b58c7166e8c0ef9853936c after all 15 exact-head workflows passed on eb8f155f815b0e0dc38de70a6347fb0fab8d3f0b. Fixed duplicate loot from restored/repeated Dark Briar duels, original-Briar sprite/patrol bouts and 8x8/10x10 minefield completions using a common one-time reward ledger. 64 seeded 80-attempt reward simulations, save roundtrips and independent reality ledgers are regression tested in verifyMemoryWorld. Initial changed-file Prettier failure corrected; final formatting, TypeScript, four contract shards, layout and Memory browser workflows passed. No new ArtJobs or deployment. Return READY for the remaining enemy/item/achievement/unlock economy and art; not For Human Gate. Scoped combat checkpoint integrity increment: reject impossible pair inventories, half-matched cards, obstacle forgeries and contradictory fight outcomes. Kind Robots branch worker/memory-dungeon-t-029-combat-restore-5a81; focused PR and exact-head CI to follow. This does not complete the 96-enemy/128-item/64-achievement/64-unlock catalog or art acceptance. 2026-10-29 PT: Merged Kind Robots PR #4436 (squash 0b844f19779f32c8d21b58b752f928e5fce2479c), head 50b996ef7f587607e1bf4f5c264ce493e7aaa1e6, after all 14 exact-head Actions workflows completed successfully: Contract Tests #40894828803 (four shards), TypeScript #40894828900, formatting #40894828948 and Memory Dungeon browser interruption #40894830117. [...]
[Earlier history (5,897 chars) archived verbatim to projects/memory-dungeon/T029-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Scoped once-only reward integrity: reject blank keys, negative/fractional/nonfinite grants and safe-integer overflow without consuming claim keys; add adversarial regression cases. Broader enemy/item/unlock catalog remains open. PR and exact-head CI pending.
2026-11-06 PT: Merged kind_robots PR #4888 (dc3e98c8) after eight exact-head workflows passed on d0588657. Reward-ledger input validation and adversarial regression shipped. Remaining enemy/item/unlock catalog and art/QA work; task remains incomplete.
Focused negative-purse save corruption guard with regression coverage; implementation PR pending exact-head CI. Broader economy catalogs remain unfinished.
Authored six Earth-pair earned non-stat unlocks and a 120-scenario adversarial contract in a scoped Conductor PR. Documentation only; runtime wiring, tests and art remain.
2026-11-15 PT reviewer: merged conductor#7451 (6bc5c2c) after its only red check, the Worker PR handoff validator, passed once I reformatted the body into the required headings. This slice is docs-only (T029-EARTH-PAIR-UNLOCK-ECONOMY.md). The task goes back to ready for runtime binding, the wider enemy/item/unlock catalog, art and acceptance. Kaizen: t-072.

Scoped Two Witnesses information unlock: derive both independently witnessed library encounters from gated Earth journals, expose a side-by-side illustrated optional Chronicle view, add nine alternate-choice cases and forged/replayed/compacted save coverage plus four viewport browser acceptance. Kind Robots branch worker/memory-dungeon-t-029-two-witnesses-7e4d9a31 head f86d43ec40bf4feb3caa96ac37688656bfc8271f. Exact-head CI pending; wider economy and remaining unlocks stay open.

Merged Kind Robots PR #6708 at 843a4cfeb2bea869a6c8c3ed2d8ad64e0cb3dfa0 after ten exact-head workflows passed on 6fd3a0d67c4e98e5c081c3480ad646934d2b1365, including Contract Tests #47709494557 (four shards) and Memory Dungeon browser #47709494598. Two Witnesses provides an optional illustrated Chronicle comparison from independently replay-verified choices in both Earth chapters, with no stat/currency gains; nine choice combinations, corrupted/missing journals, compaction, reload and four viewport acceptance. Existing choice artwork reused. Remaining five Earth-pair permanent unlocks, full twelve-world enemy/item/unlock catalog, playstyle balancing and art acceptance stay open. No production deployment.

Scoped Honest Inventory unlock: honest Dr Sen laboratory record in e03 earns one optional category-only preview of an adjacent authored treasure in e04. Journaled use survives replay and compaction, adds no resources or stats, and is unavailable after use or resolution. Contract and four viewport browser regression cases added; Kind Robots branch worker/memory-dungeon-t-029-inventory-6a2f10bd head bb1be59f210420aa456a6d8d7c595812b530f72f. Exact-head CI pending; broader economy and remaining unlocks stay open.

Merged Kind Robots PR #6723 at 498d1bffad70ba4e7c0b407f368affc4c2b1167a after ten exact-head workflows passed on d2ad8b01d47a7cbf13c2e6d04f67496b78819e53 (Contract Tests 47719463802; Memory Dungeon browser 47719463685). Honest Inventory uses the honest e03 laboratory record to earn one optional e04 adjacent treasure category consultation, journaled through replay, compaction and reload, with unchanged resources and no repeat or resolved-target use. Current-campaign scope only; four other Earth unlocks and cross-expedition persistence, wider economy/catalog and balance acceptance remain open. No production deployment claimed.

Second Platform current-campaign increment: earn a route consultation by helping the conductor for an annotated route slip and returning the private timetable in e03. At the unresolved e04 Platform Zero packet, spend it to learn the brass-latch door returns to the known concourse without revealing encounters, changing resources or bypassing travel. Journal replay and compaction preserve the use; nine source combinations and wrong-world/forged/duplicate/late use plus four-width browser cases added. Branch worker/memory-dungeon-t-029-platform-d8b5f2a4 head 869fe29bfe5b904eb01cc499431b2fe071e780ad; CI pending. Earlier claim event failed on unrelated Deepheart lifecycle validation; documented same-session CAS claim verified. Remaining economy stays open.

Merged Kind Robots PR #6732 at f1dcb943fcd24ed38bb9382a2da452789d05b529 after ten exact-head workflows passed on 01be1aa3c75305b7f6848759db685f7fef5002b6 (Contract Tests 47759039492, Memory Dungeon browser 47759039534, Schema Migration Parity 47759039626). Branch janitor 47765119066 passed. Second Platform earns a one-use consultation from witnessed route-slip and timetable-return decisions, reveals the known concourse return without spoiling encounters, and lets the player use ordinary adjacent travel through the brass-latch door. Tests cover replay, alternate choices, invalid use, reload and four viewports. Three Earth unlocks remain, plus cross-expedition persistence and wider economy acceptance. No production deployment claimed.

Unclaimed Letter current-campaign increment: witnessed sealed-envelope return to lost property earns a third response to Kofi in the changed city, completing the courier encounter without supplies, trust, evidence or danger changes. The optional response is mutually exclusive with the existing two choices, reuses the scene plate, and is replay/compaction/reload safe. Pair validation rejects restored use without an earned source for all three consumable/optional Earth unlocks. Contract and four-width browser tests added. Branch worker/memory-dungeon-t029-unclaimed-letter-9bd27c51 head 922002ede13457591d770e299779032578282e43; exact-head CI pending. Two other Earth unlocks, permanent persistence and broader economy acceptance remain open.

Merged #6752 as 26b5557d45b5ebcf8b3980f87edab14984ed724e; all ten exact-head premerge workflows passed at 155982ae1a4f41897a6ef9326d6ba732018d13dd (Contract 47796204335, browser 47796204430, TypeScript 47796204327), branch absent. Unclaimed Letter and cross-journal validation integrated. Last Light, Borrowed Name, permanent persistence and broader economy acceptance remain.

Last Light: explicit optional journaled lantern donation after the original Kofi care response, then a no-payment lit corridor detour with Bea in changed city. Borrowed Name: original Gate Six refusal to use Rowan's name earns a single nonviolent verification challenge; evidence is required, failure preserves ordinary choices, and neither result increases resources. Both use existing scene art, retain source/use through compaction, reject forged cross-world uses, and add contract regressions. Branch worker/memory-dungeon-t029-last-light-borrowed-name-5cbad31e head e6b8d6dd91b572ee679d88e4452bee3037b63680; CI pending. All six authored Earth effects now have implementations after merge; permanent Chronicle persistence and full economy scope still require reconciliation.

KR #6776 merged b15063b1e58a94864fa1703f325ff3491e3f11b7, ten exact-head workflows passed on 219f4b8f3bd73b631bb7966deea48e702079163a; branch janitor 47844129331 passed and branch absent. Contract 47832902200 shard job 146676157838 explicitly reports 768 sites, 384 seeded routes, 24,576 decisions, 64 unique Chronicle medals, 384 distinct gallery faces (33 creature and 67 relic portraits, not equipment counts). All six authored Earth-pair non-stat unlocks now replay-validated, permanent witnessed proof archive with per-expedition opt-out, resource invariance, duplicate and incomplete source rejection, shared save/reset integration. Earlier #4429/#4436/#4888 prove once-only combat and treasure awards, corruption rejection and seeded replay; party skills, spatial weapons, bounded authored rewards and gallery reuse shipped. Reconcile against current owner-directed twelve-world authored overworld/dungeon economy and December 3 acceptance index, not the historical sixteen-realm procedural inventory targets (96 enemies/128 gear/64 unlocks are not claimed delivered). Existing current-scope encounters, items, achievements, tradeoffs and unlocks tested; no artificial quota expansion. No production deployment claimed. Close current-scope t-029.
<!-- note:end t-029 -->

## t-080 — After the art queue drains: verify every plate, re-run the device check, then report playtest readiness to Silas

<!-- note:begin t-080 -->
Follow-up for the agent who checks back when the Memory Dungeon art queue drains (Silas, 2026-11-20 PT: "assign another agent to check back when the queue is drained"). Full steps in projects/memory-dungeon/HANDOFF-2026-11-20.md. (1) kind_robots: npx tsx utils/scripts/exportMemoryArtRequests.ts /tmp/missing.json until it reports 0 still to paint; repair or resubmit failures; spot-check Rowan (grey cardigan), Morrow on Earth, Char and Scylla. (2) npm run memory:delivered-art and commit (status only). (3) Production device check at 390/820/1440: opening, an e03-e10 site, e11 + Well of Records, e12 Last Door to an ending. (4) Reconcile the open original roadmap scopes listed in the handoff against current evidence; finish all unmet build/art/QA work, then record the PLAYTEST-HANDOFF, set playtest/normal, flag and close kind_robots#4136. Human verdict follows handoff and is not required. No publication or deployment is authorized. At handoff 09:30 PT: 3,080 of 3,087 requests had ArtJob ids; fn-22..fn-28 (PART-6) were still pending for the next scheduled run.

Scoped reconciliation and full-batch render receipt audit on worker/memory-dungeon-t080-reconcile-7e9d4c21. All 46 open scopes mapped to six lanes in RECONCILIATION-2026-12-03.md; t-033 unblocked and stale build descriptions corrected. Partial t-080 only: live render receipts and real remaining game work still need completion. Refs kind_robots#4136.

Reconciliation PR conductor#8416 merged 19e63bd7919dabe0c6e3a470399e9642c643f39b after all six exact-head workflows succeeded. Full-batch render receipt workflow run 47299057694 triggered; inspect evidence and continue finite acceptance. Partial, not done.

2026-12-04 PT roadmap/art sync: Delivery gaps found by HEAD checks against the media
host: 8 Briar side-quest plates from ART-ROUND-2 (ArtImage 257327-257334) should be at
images/memory-dungeon/briar/quests/<id>.webp, which quest-log.vue shows, and they return
404. The Earth photos (t-023) and Hoshimori gallery faces (t-045) are in the same state.
7 monster plates (257324-257326 and 268273-268281) have no slot because the combat board
shows no enemy art. A receipt id alone does not prove delivery; check with HEAD.

2026-12-05 PT art delivery: curated the 8 Briar side-quest plates (ART-ROUND-2, ArtImage
257327-257334), 8 keep, 0 reject; the Char and Scylla plate keeps canon (faces alike, skin
contrasting). Exported to public/memory-dungeon/briar/quests/<id>.webp; briarQuests.ts ROOT repointed.
Delivery route: the media share has no Memory Dungeon admin write route and round ledgers never send a
destination, so the keepers ship as a static export (rendered WebP bytes, unmodified, the House
epilogues convention) in kind_robots wt/memory commit 52d3a297. Paths are live once that merges and
deploys; re-check them with a ranged GET then. A tsx check confirmed all 52 static paths the code now
uses exist in public/. 46 of 48 verifyMemory* tsx tests pass (same as before the change), plus
PlaybookForge, Playbook, ArtArchiveScanMemory and GameAchievements. Not run: the 2 browser tests (they
need a running server). eslint and prettier are clean. Monster plates (257324-257326 and the
268273-268281 set) have no slot because the combat board shows no enemy art. Recorded only; no combat-
art feature was started. audit_memory_dungeon_art_delivery.py --live: 752/752 saturate receipts
delivered. Remaining t-080 scope (device check at 390/820/1440, scope reconciliation, PLAYTEST-
HANDOFF) is unchanged. Stays ready.

Combat art slot now binds all ten authored duel rooms using exact ledger slugs and receipt IDs (older ArtJobs 46128-46130; 49906-49908 / ArtImages 257324-257326; 56906-56909 / ArtImages 268273,268276,268279,268281). Seven round-ledger plates use static WebP first and media fallback; older delivered destination-tracked plates use media first. Missing art never blocks combat. Added receipt coverage and four-viewport combat browser fallback tests. Branch worker/memory-dungeon-t080-combat-art-6e21c9bf head 7037c4dc89a7ab0561907332b967e8e611dd8de8, CI pending. KR_API_TOKEN absent and shell DNS to kindrobots.org failed; cannot retrieve the private original bytes in this harness. No media or production writes made. Existing conductor export_round_art.py can export the seven exact ledger subjects outside /images; bytes and live render delivery still need verification. Do not close final art/handoff scope on slot binding alone.

Merged #6766 as 45c9e508c3a51ac4ce0ec1d166e999c3c430952e; all 13 exact-head premerge workflows passed at 2d4f8ee2981e3673a49247e8dbfd643847396631, including Contract 47805021934, TypeScript 47805021924 and browser 47805021892/job 146580802125. Branch janitor 47811349503 passed and branch absent. All ten combat rooms now bind existing rendered receipts; seven additional private originals have a fail-closed permission-aware ArtImage route, without publishing the private assets. Browser uses fixtures for named media/receipt fallback, not live delivery proof. Device t-015 now done. Final handoff remains until other original finite tasks close; record live media/physical-device observations as unavailable under Nov26/27 policy, not a human gate. No production deploy claimed.

Verified actual full-batch workflow 47299057694/job 144925711497: 3,087 exact request/job/destination matches with attached ArtImages; it deliberately did not probe those media URLs. Historical 752 delivery and combat receipt binding already verified. Extended existing read-only full-batch workflow to use existing strict probe_media for every exact destination and report separate delivery results; no requeue, render, secret change or production write. Branch worker/memory-dungeon-t080-delivery-audit-88a24fc1 head a1cb1ea0b4460e0d08272c0b4018ee0dd9c617a8. CI and subsequent main audit pending; close only after final original economy scope and evidence reconciliation.

Final acceptance verified: Conductor #8535 merged edece0cfd6ef4ec36de9984bb7c59eed2e09d5b6, live audit 47844102016 job 146715153922 confirms all 3,087 exact full-batch media destinations delivered, plus earlier 752 renders, 777 early choice renders, four early photo renders and 34/34 original deck/backs delivered. Static alternate paths for 28 photos and 16 gallery plates verified by #6564/#6605 and t-045. Combat bindings #6766 merged, receipt-route fixtures passed. KR #6788 merged bfa5228473ab04c49049cda7dce3d4d477d761de; all eight exact-head premerge workflows passed at e71bb591a0978deba48a89fb25dc0e3592228539, including Contract 47922715323 and Memory browser 47922715329; janitor 47926270088 passed and branch absent. Event status manifest now 1,944 paths. All other 79 applicable tasks canonically done; t-039 cancelled. Device t-015 closed; latest rendered and adversarial browser evidence green. Unavailable current physical-device, signed-in and visual/audio observations transfer to playtest per CONTROL.md Nov 26/27, not a gate. No deployment or publication claimed. Close t-080; lifecycle handoff PR #8539 will transition playtest/normal after verified canonical closure and flag master #4136.
<!-- note:end t-080 -->

## t-082 — Memory-match combat for worlds e03-e12: hostile sites and dungeon danger rooms

<!-- note:begin t-082 -->
Silas, 2026-12-07 PT, in session, after being asked whether worlds three to twelve should get memory-match combat like Briar (e01/e02): "Should get combat". Not a handoff blocker: it rides as a playtest iteration, like t-081.

kind_robots#6804 (branch claude/serene-bohr-gi7vkn, head ef6406a49): a duel gate replaces the encounter choice hand until a memory duel is won. Duels happen at the catalog's monster sites in e03-e06 and e09-e12, at five yokai sites in each Hoshimori world (which have no site kinds), and in every hazard, guardian and climax room of the nine authored dungeons. Duels use Briar's seeded spatial-weapon board, the world's realm-gallery paintings as cards, the scene painting as the foe plate, and the existing site or room title as the foe's name, so no new canon is added. Boards are 4x4 for e03-e06, 4x5 for e07-e08 and 4x6 for e09-e12; guardian and climax duels are bigger. Losing allows a retry. A new ledger, memory-dungeon-duels-v1, is included in reset and the shared save. Daily, weekly and evergreen duel quests were added. Balance: at every tier, a player who remembers wins all 200 seeds and one with partial memory wins at least 97%; guessing wins at most 4.5% and spraying shapes at most 12%. The new verifyMemoryDuels contract test passes, as do all 45 Memory suites. A dev-server browser run at 390, 820 and 1440 covered both stage layouts and played a duel to victory with a reload. Close once CI is green and the PR is merged.
Silas, 2026-12-08 PT, on the duel screenshots: "You know we have rules against looking like a webapp. A twin blade sword should have art, a rune hammer should be a picture of a rune hammer, the stats should exist near the art for the beast, not just floating a void". The shared combat board, which Briar's rooms also use, was redesigned in the same PR:
- the foe's name, health bar and strike countdown sit on its portrait
- health, focus and guard are medallions beside the portrait
- weapons are painted item cards, and the board cards use the painted card back
- on wide screens the portrait and weapons move to a side column

kind_robots#6804 merged at 2026-12-08T00:55Z as 20ba53ee (head 6fa7c45d, 16 checks success, 1 skipped). That was before the weapon art rendered. The seven weapon paintings (ArtJobs 81841-81848, ArtImages 287959-287965, priority 100) were reviewed and committed in kind_robots#6820, with a contract test requiring a painting for every weapon. Rendered combat acceptance passes 12 cases.
<!-- note:end t-082 -->

## t-083 — Painted HUD icons replace every emoji icon on Memory Dungeon play surfaces

<!-- note:begin t-083 -->
Silas, 2026-12-08 PT, in session, answering the open playtest questions: "absolutely" (asked whether the HUD's emoji icons should become painted icons). A playtest iteration, like t-081 and t-082; the project stays `playtest` / `normal`.
<!-- note:end t-083 -->

- 2026-12-08: built in kind_robots#6857 (painted HUD icons, phone travel sheet, companion levels, difficulty and keepsakes, New Game+). Typecheck 0 errors; all Memory contract tests pass; screenshots at 390/820/1440 reviewed.

## t-084 — Travel between worlds from the Briar header on phones

<!-- note:begin t-084 -->
Silas, 2026-12-08 PT, in session, answering the open playtest questions: "as you decide" (asked how to travel between worlds from Briar's header on phones). The design is the agent's call. A playtest iteration, like t-081 and t-082; the project stays `playtest` / `normal`.
<!-- note:end t-084 -->

- 2026-12-08: built in kind_robots#6857 (painted HUD icons, phone travel sheet, companion levels, difficulty and keepsakes, New Game+). Typecheck 0 errors; all Memory contract tests pass; screenshots at 390/820/1440 reviewed.

## t-085 — Companions level up

<!-- note:begin t-085 -->
Silas, 2026-12-08 PT, in session, answering the open playtest questions: "yes" (asked whether companions should level up). A playtest iteration, like t-081 and t-082; the project stays `playtest` / `normal`.
<!-- note:end t-085 -->

- 2026-12-08: built in kind_robots#6857 (painted HUD icons, phone travel sheet, companion levels, difficulty and keepsakes, New Game+). Typecheck 0 errors; all Memory contract tests pass; screenshots at 390/820/1440 reviewed.

## t-086 — Difficulty setting and character creation for a new game

<!-- note:begin t-086 -->
Silas, 2026-12-08 PT, in session, answering the open playtest questions: "sure on both" (asked about a difficulty setting and character creation). A playtest iteration, like t-081 and t-082; the project stays `playtest` / `normal`.
<!-- note:end t-086 -->

- 2026-12-08: built in kind_robots#6857 (painted HUD icons, phone travel sheet, companion levels, difficulty and keepsakes, New Game+). Typecheck 0 errors; all Memory contract tests pass; screenshots at 390/820/1440 reviewed.

## t-087 — New Game+ after an ending

<!-- note:begin t-087 -->
Silas, 2026-12-08 PT, in session, answering the open playtest questions: "yes, new game +" (asked about New Game+ or a way to replay endings). A playtest iteration, like t-081 and t-082; the project stays `playtest` / `normal`.
<!-- note:end t-087 -->

- 2026-12-08: built in kind_robots#6857 (painted HUD icons, phone travel sheet, companion levels, difficulty and keepsakes, New Game+). Typecheck 0 errors; all Memory contract tests pass; screenshots at 390/820/1440 reviewed.
