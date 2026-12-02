# every-villain-tactics — task history archive

Full `note:` prose for completed every-villain-tactics tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Build Playbook Kit Vignette spec and designed console front screen

<!-- note:begin t-001 -->
npm run playbook:new in kind_robots; one-screen illustrated stage at /admin/every-villain-tactics, a real map, cast cards and tutorial battle instead of forms/status copy. Reuse real existing Prom of Doom character art and stable IDs. Queue painted new art with provenance, not fake coverage. Test 390/768/1440 widths, touch/keyboard/controller, reduced motion.

First Bell training console and Playbook Kit Vignette implemented on Kind Robots worker/every-villain-tactics-t-001-20261028-k7p2. Includes the existing Comet City art, 48-identity roster, playable seeded demo, LOS and odds preview, perspective scene sketches, full-screen admin tab and focused CI test workflow. The full tactical engine, 6 campaigns and actual delivered character art remain separate follow-on tasks. Awaiting CI and reviewer verification before merge.

Kind Robots PR #4409 merged as c1587ff; 26 head checks successful. First Bell playable admin console, canonical 48-identity roster, Vignette kit, seed-combat prototype and responsive UI merged. Dedicated full engine, authored four-role narrative and asset delivery remain separate roadmap tasks.
<!-- note:end t-001 -->

## t-002 — Create deterministic movement, cover, LOS and accuracy mechanics

<!-- note:begin t-002 -->
Pure seeded tile/elevation combat engine: pathfinding, AP, directional half/full cover, line blockers, high ground, range, flank, statuses, overwatch, attack hit and damage. Show LOS/available targets/hit percentages from a hovered destination BEFORE moving; display formula breakdown and use exactly that formula for resolved attacks and enemy AI.

Pure seeded combat system implemented in kind_robots branch worker/every-villain-tactics-t-002-20261029-c9v4. Integrates movement AP and dash cost, direction-sensitive half/full cover, flank/elevation, obstructed LOS, suppression/guard statuses, overwatch reactions and cover-aware deterministic AI. First Bell now exposes exact projected hit formula and AP on the command deck, including mobile odds preview. Added combat regression tests and CI runner; review and final CI required.

Kind Robots PR #4430 merged at 3aa72a1; all 23 head checks completed successfully. Pure AP/movement/pathfinding, directional cover, flank/high-ground LOS, deterministic attack previews and resolution, suppression, overwatch reactions, cover-aware rival AI, UI controls, target list, and regression suite. No production deployment or rendered cross-device acceptance claimed.
<!-- note:end t-002 -->

## t-003 — Playable First Bell battle in all four authored perspectives

<!-- note:begin t-003 -->
One complete start-to-ending seeded battle with two tactical approaches, independently authored hero/villain/henchman/sidekick dialogue, cinematic opening, multiple triggered exchanges, closing/ending, and a first bespoke fixed-cast route. Correct flip/strike/hit/death animations and accessible alternatives. Treat this as Playbook Kit Vignette, not full Saga.

Implemented First Bell campaign vignette with distinct authored hero/villain/henchman/sidekick opening, alarm, first-down turning-point, victory and defeat scenes; two approach routes and meaningful battle effects for rescue, containment, mercy and pressure. Backdraft's default fixed-cast route includes personal origin dialogue; other chosen leads remain exploratory roster previews, not counted as completed personal routes. Cinematic choice overlay, accessibility keyboard, card strike/hit/dodge/defeat animations and reduced-motion support implemented. Awaiting PR and full CI; rendered multi-device QA unverified.

Merged Kind Robots PR #4447 as af3a9cfe on main; 23/23 checks passed. Four authored perspectives with opening, turn alarm, rival-down reckoning, victory/defeat scenes, two infiltration routes, rescue/evidence/mercy effects, one bespoke Backdraft route and accessible animated card combat. No production deploy or public publishing claimed. Remaining 48 personal routes and six-level expansion stay roadmap work.
<!-- note:end t-003 -->

## t-004 — Map designer with terrain, cover, spawns, objectives and testing

<!-- note:begin t-004 -->
Admin in-browser paintable tile/elevation/obstacle editor with destructible props, squad spawn areas, victory/fail criteria, reinforcements, hazards, timings and AI behavior. Playtest in editor with exact game rules.

Submitted editable 9x6 studio implementation: fountain/quad, lab, plaza and First Bell stage presets; wall/cover/elevation/spawn/secret/hazard brushes, legality and accessible UI, seeded combat playtesting and regression CI. Initial editor is intentionally a Vignette slice. Fully interactive hazards, reinforcements, scripted triggers and saved/community-level editing remain t-004/t-005/t-011 follow-on scope; do not call them complete.

Merged Kind Robots PR #4451 as 3dfd9ace on main with all 16 head checks completed successfully. Delivered editable 9x6 walls, directional cover, elevation, squad/rival lead spawns, objective and turn limit, secrets and hazard markers, First Bell/fountain quad/science lab/plaza presets, validation and seeded battle playtests using the actual stage map, LOS, deterministic hit math and AI. This is a t-004 Vignette increment, NOT the full editor deliverable. Remaining t-004 work includes runtime destructible props, actual hazard and secret effects, reinforcement waves/AI scripting, flexible victory/failure criteria, and editor playtest coverage for each. Stage drafts are not persisted/shared yet; the linked t-005/t-006/t-011 tasks own cinematic editing, save-state and community sharing. No authentic new art, authored Picnic Panic battle, production deployment or final visual acceptance claimed.

Submitted a scoped live-enemy editor increment: Picnic Panic preset now uses Cornerstone's three named one-hit Warren Wreckers instead of generic rival heroes. A real deterministic two-turn burrow telegraphs safe tile destinations, supports blocked-tunnel counterplay, and applies normal attack, overwatch and shared LOS rules on emergence. The board displays accessible dust warnings. Added seeded studio regression tests; the six-mission editor, destructible props, hazard effects, expanded waves, civilian rescue and ArtJobs remain separate unfinished work.

Merged Kind Robots PR #4454 as cbb6bb5796728627c1943b844bd739b2dbecd3fd after all 16 final head workflows passed. Picnic Panic now spawns Foreman Thumpkin and two one-hit Warren Wreckers with deterministic next-turn burrow warning rings, blocked-emergence counterplay and real combat/LOS/overwatch rules. New seeded tests prove the behavior. This is a scoped t-004 live encounter increment; stage sharing, destructive scenery, active hazards, civilian rescue, lieutenant boss AI, original art, 96 personalized levels and narrative cinematics remain unfinished and separately tracked. Return READY.

Bounded map-studio battle increment: use the actual 48-signature villain lieutenant catalogue, add a Quarry lair playtest with Cornerstone's powered four-HP Mags Hardpan, distinct from 1-HP Warren Wrecker henchmen and Foreman Thumpkin's minor-captain role. Implement telegraphed seismic mechanic with actionable shot/move counter, battle UI and deterministic playtest. Keep 48 levels and bosses unfinished.

Added an actual seeded playable Quarry lieutenant editor preset, sharing existing tactical movement, LOS, hit chance, overwatch and burrowing. Mags Hardpan from canonical Cornerstone dossier is an independent four-HP seismic lieutenant; Foreman Thumpkin remains the 1-HP Warren Wrecker species captain, accompanied by a second 1-HP burrower. Mags marks 3x3 danger one turn ahead; squad can dodge or interrupt with normal hit. Added accessible tile highlights, clear authored dialogue and seeded mechanic tests. One boss prototype only: 48 lieutenants and 96 story stages remain authored concepts, not playable or painted. Kind Robots PR/CI pending.

Merged Kind Robots PR #4459 as 4adf16c1671d213bfb719d0d63c79655e4320885 after all 16/16 latest-head checks passed. New playable Quarry lair Stage Studio preset demonstrates Cornerstone's separate four-HP Mags Hardpan lieutenant versus two one-hit Warren Wrecker SPECIES minions, one named Foreman Thumpkin, with existing burrow AI. Mags marks the exact 3x3 quake tiles a full turn before impact. Legal normal shot hits interrupt the drum; legal player movement avoids damage. Seeded checks cover identity/HP distinction, telegraph, determinism, applied quake, dodge, interrupts, studio map, client preview and accessible warning. This remains one actual boss battle, not all 48 lieutenants or 96 stages. Remaining t-004 editor features, civilian rescue, destructible scenery, full authored scenes, SPECIES DB/ArtJob provenance, other lieutenants, save-sharing, visual screenshots, final human gates remain open. Re-arm for development.

2026-10-30: Merged kind_robots#4498 as 56d048ec after 22/22 green checks. This increment
carries t-018 scope (t-018 is still waiting on this task). It adds two more canonical
one-hit SPECIES crews as studio rival line-ups. Clockwork Wombat Ronin (Lieutenant
Teakettle) teleport: each marks a clock-face exit on its target's uncovered side, then
phases through it next turn; standing on the exit jams the portal. Licensed Legends (Sir
Cap-Permission) are wind-up toys: they swarm and block, and stamp a one-turn 'sealed'
status that locks a hero's signature power. New presets: Portal Watch at the Fountain
and Knockoff Mascot Recall; the studio gains a rival line-up selector and a Civilian
brush. Picnic Panic gains three named picnickers with a 1-AP evacuation action,
telegraphed tunnel abductions from Warren Wrecker dust rings, a defeat if every family
is lost, and original opening, three triggered and two final scenes driven by fired-
trigger history. Saves validate all of the new state. New tests:
verifyEveryVillainLackeys and verifyEveryVillainPicnic. Remaining t-004: destructible
props, active hazard/secret effects, reinforcement waves, flexible victory criteria,
saved/shared drafts. No art claimed.

2026-10-30: Merged kind_robots#4507 as f1171fad after 22/22 green checks; completes the
original t-004 scope. New stageRules.ts with live rules copied into the battle
(state.rules) and runtime field state (state.field); rule-less stages are byte-identical
to before. Breakable props: 1-3 HP all-round half/full cover, chipped by every shot at a
sheltering unit (hit or miss, incl. overwatch/AI), by quakes and by fire; at 0 the cover
is gone. Ticking hazards at round end: fire burns occupants and props and spreads one
tile per round to a tile telegraphed a round ahead (standing on it stamps it out, cap
8); water is live on even rounds; weak floors count down and collapse into impassable
rubble, shoving the occupant for 1 damage. Telegraphed reinforcement waves of canonical
one-hit crews (Warren Wreckers/Wombat Ronin/Licensed Legends) arrive on hatches marked a
round early; occupying a hatch seals it. Flexible victory: defeat all (waits for pending
waves), survive N, hold zone N, defeat named boss, evacuate N civilians (with
impossible-rescue defeat); turn limit and squad wipe still fail. Saves verify
rules/field/terrain/arrived reinforcements and reject forged props, floors, fires and
waves. Studio: 6 new brushes, victory/wave controls, presets Boiler Room Breach and Hold
the Fountain Steps (also in the front-menu One-Shot list), a local draft shelf (12) and
plain-JSON share codes imported via a strict allow-list. Fixed: Picnic Panic triggers
fired from Warren Wreckers/civilians in other stages made Quarry saves unloadable.
Verifier verifyEveryVillainStageRules (seeded tests for each feature, 8 save forgeries,
export/import of all presets). Server publishing stays with t-011; AI-behavior choice is
the existing rival line-up selector. No art claimed.
<!-- note:end t-004 -->

## t-005 — Opening/triggered/closing conversation tree and cinematic editor

<!-- note:begin t-005 -->
Author speaker/identity/role/emotion/camera, choice nodes, conditional branches, state effects and triggers for turn, tile, line of sight, health, rescue, objective, faction, kill, secret and chained conditions. Graph validator detects unreachable nodes, softlocks and missing actors/art.
2026-10-30: Shipped in two kind_robots PRs, each 22/22 green: #4510 (5e029a94) and #4513 (squash merged after it). sceneGraph.ts handles opening/triggered/closing scenes. Lines carry speaker (narrator, a stage unit or a canonical identity), an optional role tag (the hero/villain/henchman/sidekick), emotion (6, mapped to the speaker's shipped portrait) and camera (4). Choices (2-3) can set a flag, heal or suppress. Conditional branches check a flag, the player's viewpoint, whether a unit still stands, or which team outnumbers the other. Triggers: round, tile, line of sight, health, kills, rescues, secret, objective progress, faction lead, after-scene, flag (chained) and closing by outcome. Triggers latch into the save's fired history, and choice effects apply once when a scene finishes. The graph validator reports broken links, unreachable lines, softlocks, unknown actors, actors without shipped art, impossible triggers or conditions, unset flags, chain cycles and duplicate openings. Saves accept only this stage's scene ids and settable flags. The studio MAP/SCENES pane is the cinematic editor: scene list; trigger params; per-line speaker, role, emotion, camera and text; THEN targets; choices with targets and effects; IF branches; preview. Boiler Room Breach ships an original 7-scene script. Scripts travel in share codes through the strict importer. Verifier: verifyEveryVillainScenes. Scripts for the six campaign missions belong to t-007; server sharing belongs to t-011.
<!-- note:end t-005 -->

## t-006 — Save/load battle and level state including RNG and fired events

<!-- note:begin t-006 -->
Persist reproducible seeded state, unit positions/conditions, story flags, trigger history and schema version; multiple save slots, migration and tests. Do not disturb original Prom of Doom saved games.
2026-10-30: Shipped in kind_robots#4494 (squash 8a46c38d) after 22/22 green checks. utils/everyVillainTactics/saves.ts provides an auto slot plus 3 manual slots under kr- every-villain-tactics:save:*; Prom of Doom keys are untouched. Saves are schema v2: the exact seeded battle (xorshift RNG state, units, statuses, power cooldowns, burrow/seismic/signature warnings), the First Bell story run, and the new fired-trigger history (story beats, fire alarm). A tested migration from the v1 pre-role battle shape keeps legacy units on the default profile. A canonical-JSON checksum rejects edits. Each load is also rebuilt against a fresh reference roster, so 20 tested forgeries with recomputed checksums are rejected (HP, identity, role stats, power, cooldown, walls, overlaps, terrain, roster, story endings without triggers, unknown fields, slot copying, newer versions). Story and one-shot modes are isolated. Console: CONTINUE resumes the newest valid slot, per-slot SAVE/LOAD shows summaries or refusal reasons, and each round autosaves. The full t-016 splash/New/Continue/Settings/Scrapbook shell is not built; t-016 owns it and can reuse these slots.
<!-- note:end t-006 -->

## t-007 — Write and implement all six distinctive tactical story missions

<!-- note:begin t-007 -->
First Bell: basic combat; Science Wing Lockdown: doors and destructible cover; Crosswalk Crisis: civilian rescue/split objectives; Rooftop Broadcast: elevation/overwatch/betrayal; Under-Comet Breach: hazards/timer/multi-squad; Prom Night Everybody's Villain: three-phase finale. Each needs original opening, branching mid-fight, closing scenes, story callbacks and losses.

First Bell post-match navigation and terrain legibility increment is staged for review in Kind Robots. An art-led result panel links to playable One-Shots, replays, and the main menu without pretending the six story chapters are implemented. Existing Comet City illustrations now fill the arena and unit cards. The wider six-mission task remains unfinished after this slice.

Merged reversible First Bell post-match/art/terrain UX slice in kind_robots PR #4855 (merge ea4c4c811f83b7cee7318dea7657df6bf65f3e01) after all eight commit suites completed successfully, including all four contract shards. The six bespoke story missions are NOT complete; return t-007 to ready for continued development and keep the authored map art backlog visible.

Authored 12 private Unstable Diffusers tactical art subjects in art/TACTICAL-ARENAS-ROUND-1.yaml: six campaign location plates, four existing one-shot location plates, and two illustrated First Bell outcomes. Auto-submit starts only after main merge and real ArtJob receipts must be verified separately. The six distinct story missions are still unfinished.

Merged internal tactical art queue PR silasfelinus/conductor#7120 (8ea4ace24521d0f2e1fedec182b5ee3aadecdbda) with all PR checks completed successfully. Twelve private painted arena/result prompts now auto-submit through Auto Art Generate; accepted ArtJob IDs and rendered delivery still require receipts. The remaining authored six-mission story work remains ready and uncompleted.

Scoped authored Science Wing Lockdown encounter: distinct hero/villain opening, eight-round shutter deadline, destructible lab benches, live coolant-water hazard, turn-two rescue-or-evidence choice with real heal/suppression effects, flags and ending callbacks. Target repo implementation branch worker/every-villain-tactics-t-007-science-lockdown-5c91. Remaining multi-mission authored campaign work stays open.

Merged reversible Science Wing Lockdown authored story encounter to kind_robots main in PR #5107 (57e9fbc) after all seven CI workflows passed. Seven scenes, hero/villain testimony, turn-two rescue/evidence decision with real heal/suppress effects, branching callbacks, laboratory cover/hazard rules and regression coverage. Fixed rejected first-six-cast reveal prompts in Conductor PR #7340 (3b09526); generated ArtJobs remain unconfirmed until the triggered Auto Art Generate run records numeric receipts. Remaining work: Crosswalk Crisis, Rooftop Broadcast, Under-Comet Breach, Prom Night finale, linked six-mission campaign transitions, QA and art delivery.

Crosswalk Crisis authored rescue stage staged in Kind Robots branch worker/every-villain-tactics-t-007-crosswalk-e8f2. Uses existing generated harborline map ArtImage 265022, three civilians at opposite ends, eight-round evacuation objective, traffic props, electrified runoff, wind-up reinforcements, seven cinematic scenes with hero/villain branches, first-rescue beat and choice consequences. Contract tests include knockout-does-not-win and actual extraction. Awaiting PR CI.

2026-11-13 PT: Merged Crosswalk Crisis in Kind Robots #5121 (c310b0d) after all seven workflows passed. A real three-civilian eight-round rescue stage with traffic cover, runoff hazard, licensed mascot reinforcements, seven branching comic scenes, 48-identity support and authored outcome is playable from One-Shots using generated Crosswalk ArtImage 265022. The dedicated tactics, layout, TypeScript, formatting, architecture, schema, and four contract shards were green. Remaining t-007: connected six-chapter progression, Rooftop Broadcast, Under-Comet Breach, Prom Night finale, and full mission playthrough QA. Separately, all twelve first-six-cast hero/villain reveal ArtImages (270741–270752) are DONE but need attachment/visual verification under the art task.

2026-11-19 PT recovery: prior claim from 2026-11-19T20:25:00Z exceeded Conductor's 90-minute lease. GitHub branch search found no worker/every-villain-tactics-t-007 branch and open PR searches found no Rooftop Broadcast or Crossfire implementation PR. Releasing the stale reservation without changing any accepted mission content; First Bell, Science Wing and Crosswalk progress remains preserved on main.

2026-11-19 PT: Staged playable Rooftop Broadcast tactical chapter four as a distinct selectable one-shot on Kind Robots branch worker/every-villain-tactics-t-007-rooftop-20261120T010620Z-m7b2. Elevated 9x6 antenna hold, catwalk collapse, cover and telegraphed Licensed Legends reinforcement; nine hero/villain-aware scenes with gameplay-altering warning versus jamming decision, conditional closing consequences and deterministic studio tests. Uses existing finished ArtImage 265023. This is a vertical slice, not linked six-chapter progression. Rooftop test CI and final PR review remain required, then return umbrella t-007 to ready.

2026-11-19 PT: Rooftop Broadcast (Crossfire chapter four, real hold-zone gameplay and nine authored scenes) merged into kind_robots main via PR #5377, merge 0cd2bc15 after all required checks passed. Release its review reservation and return t-007 to ready for Under-Comet Breach, the Prom Night finale and connected six-chapter progress. No full campaign or completion is claimed.

2026-11-19 PT: Under-Comet Breach authored stage five committed to Kind Robots branch worker/every-villain-tactics-t-007-under-comet-breach-q9r4. New separate split-entrance battlefield with a seven-round defeat-seal-keeper objective, three active hazards, two telegraphed reinforcement waves, nine opening/choice/closing scripted scenes, two real choice effects, and seeded combat/story assertions. Reuses existing verified ArtImage 265024, no new art or route/save mutation. This is a partial six-mission task; Prom Night finale and durable linked progression are not done. Await full CI and merged PR, then return to ready.

2026-11-19 PT: Under-Comet Breach, Crossfire chapter five, merged into silasfelinus/kind_robots main via PR #5381 (d7cafdd) after all seven latest-head workflow suites passed. Distinct timed seal-keeper battle, split entry, hazards, waves, nine authored branching scenes and seeded QA. Return unfinished six-mission umbrella t-007 to ready: Prom Night finale and durable linked chapter progression still need implementation. This is not full campaign or human-playtest readiness.

2026-11-19 PT: Staged playable Prom Night: Everybody's Villain chapter-six finale on Kind Robots worker branch worker/every-villain-tactics-t-007-prom-night-finale-20261120T040500Z-k6p9. Distinct 9x6 ballroom, three phases of rival/borrower/mascot pressure, round-three and round-five waves, collapsing dance floor, hazard/cover rules, eleven hero/villain-aware scenes and consequences. Reuses finished ArtImage 265025. Fixed survive-round victory shortcut so players cannot win by clearing early rivals. New seeded gameplay assertions cover phases, choice effects, and earned round-six victory. Pending PR verification. Umbrella remains unfinished until the six missions form a persistent campaign with real postbattle advancement, callbacks and acceptance QA.

2026-11-19 PT CI recovery: Crossfire's authored sixth Prom Night finale merged in kind_robots PR #5386 as c4e9282 after all seven latest-head workflows completed green. Corrected the unrelated Slime City PvP reconnect regression to schedule two simultaneous host-tab races by host action, preserving the strict one-winner assertion and full Slime City contract coverage. Earlier Prom patrol rescue PR #5385 had already merged as fee5f93; obsolete failing PR #5370 is closed. All six Crossfire battle stages are independently selectable and playable, but the six-chapter persistent progression, carryover and full end-to-end acceptance testing are still incomplete. Return umbrella t-007 to ready for campaign linking; do not close canonical issue #4407 or mark Playtest.

Focused Crossfire campaign connection on worker/every-villain-tactics-t-007-crossfire-journal-a6bf: six authored chapters now have an ordered replayable progression journal, separate v1 Crossfire key with embedded validated v2 battle checkpoints, first-bell ending requirement, next-stage advancement and resume UI. Script-specific scenes, shared 48 identities and old slot keys are preserved. Full six-chapter adversarial acceptance, cast-specific branching, art and 48-route completion remain pending. Kind Robots PR/checks to follow.

Continuity increment staged in Kind Robots: completed Crossfire mission choices grant a first-volley guarded squad leader after mercy/rescue or mark the enemy lead after gathering evidence. Surviving squadmates carry at most one wound into the next chapter. All effects derive from completed v2 battle snapshots and are persisted in the existing v1 Crossfire journal; 11 branch scenarios plus wounded/downed ally and save-validation tests added. A compact HUD disclosure shows the prior chapter callback. Remaining authored dialogue, visual acceptance, original art and 48 bespoke routes are not yet complete.

Canonical Crossfire rival continuity staged: the chosen First Bell foil now commands the remaining five stage battles (without changing the separate one-shot cast), and each checkpoint keeps the optional saved foil signature. A duplicate supporting rival gets a stable alternate identity. Old journal stages without foil metadata still load, recovering the chosen opponent on subsequent chapters. Test expanded across all 48 canonical leaders, 5 chapters, legacy migration, forgery and stand-alone compatibility. App PR and completed CI checks required before this can be considered merged.

Six authored Crossfire chapter debriefs now branch on actual rescue, evidence or command choices; four Prom Night conclusions derive from the completed first five battles plus the final shelter/command choice, rather than the HERO/VILLAIN menu selection. Story beats reuse 48 canonical identities, the stable foil, the old Crossfire save key and the existing battle-result art. Added 6x3 chapter-choice checks, all 48 lead aliases, all four earned finales and loss/skip guards in the dedicated Tactics test. Implementation PR pending CI. Full 48-route authoring, cinematic art and whole-run acceptance remain pending.

PR silasfelinus/kind_robots#5449 was already merged; the first Tactics workflow run 44825830068 failed with no jobs, but the subsequent run 44825892656 on the same head completed successfully. Six choice-aware chapter reports and four earned conclusions shipped; personal routes, art and adversarial complete-campaign acceptance remain unfinished. Return to ready.

Scoped Crossfire sixth-chapter gameplay increment staged as kind_robots commit ee07c64. Cumulative five-chapter rescue evidence now changes the final tactical opening: 3 earned rescue decisions guard all surviving squadmates, and 2 evidence branches mark all starting rivals. Preserves legacy saves, seeded campaign structure and canonical identities. New regression covers cumulative branch thresholds, losses and v2 save/load. 48 bespoke fixed-identity routes, art completeness and full QA remain.

Reopen the remaining Crossfire campaign continuity scope for independent production. No open matching implementation PR was found; preserve previously merged contributions and all acceptance requirements. Do not count partial implementation as done.

Crossfire rescue and evidence now independently grant earned tactical carryover and finale allies, including both in First Bell. Preserve existing single debrief classification and save schema. Regression tests for simultaneous statuses, save round trip and finale threshold committed at f9e4c7b03cd5468f21c7794e39af0a7ca86876ad, branch worker/every-villain-tactics-t-007-dual-callback-92b6. Full CI and full campaign QA remain pending; partial scope.

2026-11-24 PT: PR #5799 merged into kind_robots main at 7099e20291fb3785148d4f8e7af2b8b7050c1903 after all seven latest-head workflows passed (including Tactics gameplay and four contract shards). Rescue and evidence independently earn carryover and finale support; full campaign QA remains open. Returning partial umbrella scope to ready.

Crossfire finale now uses shared tactical support thresholds, preserving both rescue and evidence earned on First Bell and rejecting a defeated prior chapter. Rescue ending takes precedence if both thresholds are reached. Kind Robots 3045a23e8983a1f34d9aa1c40cd77a7d16939496; six isolated finale cases passed with stubbed helpers, real-save regression committed for CI. Partial umbrella; full campaign QA remains open.

2026-11-25 PT review reconciliation: Verified #5841 merged ad094b84643b; six chapter continuity fix landed, full campaign acceptance remains. Release partial scope for independent continuation. No open matching implementation PR or worker branch found in either repository.

Campaign replay repair committed to Kind Robots 411c831ca9d1999540f941e6985daa03ce7ebd57: retries reconstruct deterministic chapter opening from verified history, preserving prior injuries and guard/intel/finale support, persisting retry checkpoint and rejecting finished journal replay. Six real-save chapter retry regressions committed. Full CI and adversarial playthrough acceptance pending.

Verified #5860 merged at 95834809244ee8949b0fa75d9363f374e8e02b0f, nine latest-head workflows successful including branch janitor. Chapter retry preserves deterministic campaign opening and prior support. Full adversarial campaign acceptance remains open.

Finite six-mission acceptance audit: 976 assertions passed across 72 paths using extracted actual First Bell and five authored script/scene engine implementations, with synthetic combat events. Permanent regression committed in kind_robots cb2228a68b32b5fc17761fc597702c9ee0bf8360. Existing linked campaign, objective, carryover and retry checks are present; dedicated latest-head CI must pass before closing t-007. Broader all-identity adversarial gameplay and rendered QA remain t-013, personal routes t-008/t-009 and original art t-012. No claim of full live playthrough.

Finite six-mission scope verified and merged in kind_robots#5867, squash 2b1f4bc7148f957c7d314190ccfc71658f35ce52. Latest head 39c50c60b836a5e20cd63cbbde73e4de754a9c20: all seven workflows completed successfully, including dedicated Tactics run 45738017537 and all four contract shards in 45738017440. Reviewed the 72 narrative path regression, both perspectives, branching choices and victory/defeat closure; existing objective, linked chapter and save/retry tests also passed. Full adversarial gameplay and device QA remain t-013; personal routes t-008/t-009 and art t-012. No production deployment or human approval claimed.
<!-- note:end t-007 -->

## t-008 — Author 48 hero and villain playable arcs with distinct supporting cast

<!-- note:begin t-008 -->
For every permanent Prom of Doom identity, author two genuinely different playable routes: protagonist HERO or VILLAIN. Maintain independent characterization, dialogue and consequences for their supporting sidekicks and henchmen as NPCs, not extra starting modes. Audit 96 distinct playable arcs and meaningful supporting-actor agency; reject string replacements and renamed identities. Retain compatibility with saves made under the historical four-role preview. This supersedes the original 192-player-arc target.

Scoped playable increment: Kind Robots commit 2792765c3e3e4a31cc42b2790ed9d731d59bc846 implements 16 hero/villain First Bell arcs for the eight accident identities, with 80 distinct authored scenes and independently voiced squad support. Actual cast names are resolved from battle state; choices and legacy save schema remain intact. Source audit passed 80 unique nonempty scenes; integrated gameplay regression committed, latest-head CI pending. Partial: 40 identities remain, plus deeper supporting-cast agency and full route acceptance.

PR #5877 merged as 331f1c114a62610f86943088cae39fae664667cd after all seven latest-head workflows passed. 80 First Bell routes, 400 authored scenes, 2644 isolated assertions, permanent regression coverage; no remaining worker branch. Release incomplete scope for the final Psychic family and supporting-actor consequences. No full campaign acceptance claimed.

Kind Robots commit aede3283b4bc72ccfc4c77689160e1ce965baca1 adds all 16 Psychic First Bell arcs. All 48 identities now have 96 distinct hero/villain First Bell narratives, 480 unique authored scenes, and roster-wide permanent regression coverage. Extracted selector audit passed 3172 assertions with real roster and authored catalogs, stubbed generic base scenes. CI pending; supporting-actor mechanical consequences and full acceptance remain open, so do not close umbrella t-008.

PR #5885 merged at fea5beec98992795928e7d00a2374f0eea5ad1a1 after all seven latest-head workflows passed. All 96 First Bell narratives now on main. Remaining scope is independent supporting-actor mechanical consequences and full route acceptance; release for next increment.

Reclaimed existing PR #5898 after stale-claim sweep released the previous session during implementation. Commit 9c277f4adc5214f90af7261780ddf9cf1caa4794 adds deterministic independent companion actions, save receipts and field reports, with 1536 isolated story paths passing 19972 assertions and 384 permanent integration paths. Latest-head CI pending. No competing Tactics PR and no production deployment.

2026-11-26 PT: PR #5898 marked ready and squash merged as ef929e6d1d9e37d564718ae0ebdfc9bd63510772 after verifying all seven latest-head workflows at bcd1882606acf5632bfcdad0a0ff19438998fe5d. Tactics gameplay run 45823718109 passed. All 96 distinct hero/villain First Bell arcs and 480 authored scenes were previously delivered in #5877/#5885; supporting NPCs now have independently previewed and applied combat consequences, living-actor checks, refusal, field reports, and backward-compatible save validation. Permanent 384-path regression covers all identities and both player roles. Finite t-008 scope complete; bespoke six-level personal routes remain t-009 and full campaign/device QA remains t-013. No human acceptance, live deployment, or art approval claimed.
<!-- note:end t-008 -->

## t-016 — Cinematic front menu, story/one-shot modes, settings and scrapbook shell

<!-- note:begin t-016 -->
Front-load splash with New and Continue for both story and replayable one-shot fights, Settings, and a visually explorable scrapbook. Ground Continue and awarded scrapbook tiles in t-006 saves (never fake progress); preserve the admin-only route and original Prom saves. Story supports flexible foil selection without erasing exclusive fixed-cast arcs. Phone/desktop console QA.

Scoped cinematic intro increment for both Prom of Doom and Every Villain Tactics. Shared 192 role-key reveal definitions, accessible CSS comic panel with typography over real art, image fallback, keyboard dismissal, reduced-motion support, automatic first appearances and replay via character dossiers. The default six-subject Capes checkpoint review is already under a different claimed task t-028; no duplicate art jobs created. Remaining full tactical splash/new/continue/settings/scrapbook shell and complete ArtJobs are still unfinished; return t-016 ready.

The shared comic-character introduction slice was merged to Kind Robots main in PR #4461 at 62f2ad0 after 18/18 fresh CI checks passed and a non-force conflict reconciliation. Responsive accessible 48-character role-key reveals now exist in both Prom of Doom and the Tactical training console. This is NOT completion of tactical New/Continue/Settings/Scrapbook, saved first-seen ledger, verified original art delivery, or human visual QA. Return t-016 to ready for its remaining named shell work. Art export issue kind_robots#4470 tracks the already-rendered but unshipped six origins and eight affinities.

2026-10-30: Merged kind_robots#4505 as b3564f33 after 22/22 green checks. Title screen
over shipped Prom art (front/splash-v2) with New Story, Continue, One-Shot, Settings,
Scrapbook and a way back to the console (HUD MENU button). New Story picks 1 of 4
viewpoints (lead outcome art) and any of the 48 leads; Backdraft is labelled the only
bespoke fixed-cast route. Continue resumes the newest valid t-006 slot. One-Shot lists
Picnic Panic plus 5 studio presets. Settings: animation speed off/fast/normal/cinematic,
confirm-before-end-turn (two-press END TURN), threat preview (reachable tiles visible to
rival shooters, exact rival formula, hovered-tile odds), restore defaults and erase
saves+scrapbook behind confirm. Scrapbook: 12 pages, one per recordable trigger,
unlocked only from validated saves; no points or medals (t-019). Keyboard roving/Escape;
Playwright-rendered at 390/768/1440 in a component harness with no page errors or
overflow. Also fixed a #4494 bug: createSave structuredClone'd Vue reactive state, so
browser SAVE/autosave never wrote; regression test added. New verifier
verifyEveryVillainFrontMenu. REMAINING for done: flexible rival-foil selection in New
Story (only the squad lead is selectable; rivals stay the First Bell trio), and the
battle console itself is still cramped at 390px (pre-existing).

2026-10-30: The last missing piece shipped in kind_robots#4517 (squash 9cfefaee; all 20
triggered checks green). New Story now has a Rival foil portrait strip (48 heroes,
villain-outcome art). Squad duplicates are disabled; the default stays First Bell's
written rival, Skyline. The foil fights with their own role and power. Saves store an
optional foilSignature only for a non-default foil, so old saves are byte-identical; a
duplicate or dropped foil is refused. Labels state honestly that a non-default foil
plays the shared script (bespoke matchups are t-020), and Backdraft's fixed-cast route
is untouched. Together with #4505 the original scope is met: front splash; New, Continue
and One-Shot (8 presets); Settings; save-grounded Scrapbook; admin route; Prom saves
untouched; Playwright QA of the menu at 390/768/1440. Known issue for t-013: the battle
board itself is still cramped at 390px.
<!-- note:end t-016 -->

## t-017 — Distinct signature hero powers and tactical range/mobility/defense roles

<!-- note:begin t-017 -->
Define actual stats, short/mid/long range weapon profiles, mobility, defenses/tanking/support and at least one named mechanically distinct power per each of the 48 canonical heroes. Seeded legal-target previews, special cooldowns/AP/status/AI parity, accessibility and encounter balance. Start with a small tested roster subset, then verify 48/48 authored powers.
2026-10-30: Shipped in kind_robots#4490 (squash 7b12e664) after 23/23 green checks. All 48 canonical heroes have a tactical role (8 roles: striker, skirmisher, tank, controller, duelist, sniper, guardian, support) with short/mid/long weapon falloff curves, aim, mobility (walk/dash), HP and defense, and one previewed signature active power with AP cost, threat/target tiles, a recharge (2-3 turns) or once-per-battle limit. 42 powers are generated from the canonical Prom origin x affinity power data (8 affinity families x 6 origin modifiers, test-verified as 48 mechanically distinct fingerprints) and 6 are hand-authored for the First Bell cast: Backdraft Flare, Updraft Catch, Heartbeat Quake, Thermite Cut, Adhesive Pad Volley, Grand Illusion. The new verifyEveryVillainPowers test runs 395 seeded preview-vs-resolution checks (only strikes roll RNG, with the displayed shot formula plus an aim bonus), confirms allies are never harmed, checks recharge limits, and checks AI determinism with rival use of powers across all 48 rosters. Console: POWER action (key P), gold target tiles and outlined threat tiles, an effect list, role lines, and role and power on all 48 dossier cards. Prom of Doom interludes opt out (roles: false), so their saves and balance are unchanged, and the EVT workflow now runs the Prom tactical suites. Balance is sanity- tested only (stat ranges, weapon ordering, AI usage); human playtest tuning is part of t-014.
<!-- note:end t-017 -->

## t-019 — Deterministic post-battle points and earned scrapbook achievements

<!-- note:begin t-019 -->
Mission-end scored breakdown for flawless survival, zero damage, no knockouts, optional secrets, rescues and tactical bonuses, with explicit eligible conditions. Replay-safe recorded points, scrapbook heroes won with, villains beaten and authored route discoveries. Distinguish end-of-turn summaries from mission completion.

Scored battle debriefs, save-grounded medals and replay-safe scrapbook history implemented on the scoped worker branch. Pending PR and CI review.

Merged kind_robots PR #4566 (squash 2c7258c567de71dd8f0212f330506720119986ef) after all 22 commit checks completed successfully. Shipped deterministic post-battle points, visible mission debrief, earned and de-duplicated scrapbook results, medals, score regression suite. Task remains open for true historical no-damage tracking, broader hidden-secret achievements, and hero/villain ledger.

Added durable squad-damage history across gunfire, overwatch, powers and environmental hazards. The untouched medal now requires historical zero damage rather than healed full HP. Legacy saves remain compatible, cannot claim unrecorded flawless medals. Regression tests pending PR CI.

Merged Kind Robots PR #4568 as 9d2ab94dfc87c034682818e6348941cb11bfa75c after all 18 check runs completed successfully. Tactics now records historical squad damage across attacks, overwatch, powers, area hits, fire, water and collapsed floors. Untouched is earned only on a true no-damage victory; healed extraction does not qualify and old saves cannot invent provenance. Remaining task scope: secret-route medals, hero-villain history and campaign level achievements.

After reclaiming the stale t-019 claim and verifying session ownership, authored code for secret-trigger scoring, a new verified hidden-route medal and achievement, and visible 48-identity hero/villain/supported record in the Tactics scrapbook. Reversible scoped PR kind_robots#5470 is open at b0d27fb302e1fb93c536c25dbc0afa20b7049276 with regressions committed. CI pending: no local runtime execution in this connector-only session. Not done: 6-chapter full campaign scoring QA and broader secret-route audit.

Reopen the remaining Scoring and scrapbook scope for independent production. No open matching implementation PR was found; preserve previously merged contributions and all acceptance requirements. Do not count partial implementation as done.

Scoped score integrity repair on Kind Robots worker/every-villain-tactics-t-019-score-integrity-a8e4 at daa31471f90ccc1bd4b38c40dc4c94ea77fef43d. Reject malformed lines, duplicate lines and medals, defeat medals, and medals unsupported by positive score lines without discarding valid neighboring history. Connector-extracted actual validator reproduced old crash and rejected seven corrupt fixtures while retaining two valid records. Full TS and integration suite pending PR CI; six-chapter aggregation remains open.

Verified PR #5812 merged at 1eeeb00282f267c5ea72407aa5fde73ccf347c73 with seven successful implementation workflows and successful branch janitor. Malformed and inconsistent scrapbook records are now rejected. Full campaign scoring remains open; return to ready.

Crossfire journal scrapbook restoration committed at Kind Robots f1d5b6e2856700dec991311bd9a6a85a65956ae0 on worker/every-villain-tactics-t-019-journal-recovery-f93b. Recover validated completed and active chapter saves on load without awarding achievements again; finished journal excludes duplicate finale. Nine isolated selector cases passed with a stubbed validator. Added six-chapter real-save recovery and deduplication regressions to the existing CI verifier. Full integration checks pending; umbrella remains partial.

2026-11-25 PT review reconciliation: Verified #5838 merged 7f707034d252; scrapbook recovery delivered, cumulative six-chapter scoring remains. No open matching implementation PR or worker branch found in either repository.

Cumulative Crossfire scoring and aftermath display implemented in Kind Robots afc89fbb3fed1f13af41ea89908e10709cbc338f. Validated journal only, active victory counts once, no defeat credit, stable on advancement and reload. Six chapter regression coverage committed; CI and rendered QA pending. Full adversarial campaign and secret audit remain open.

Verified PR #5849 merged at 9d1c4b2516b6437d56ada9324d28a92277212493. Cumulative scoring and replay-safe checkpoint totals delivered. Remaining secret-route audit and adversarial campaign scoring QA remain open; release for further work.

Evidence scoring repair committed to Kind Robots 037906bcf8a1905f428593aa808730e847e3dba0. Four authored tactical evidence choices now grant 25 points and victory medal, stage-specific flags only; unchanged legacy score identities. Dedicated score regression tests added. Full CI and remaining secret-route/whole-campaign acceptance pending.

Verified and merged kind_robots#5866 at 43161967c9787864812dfb544a3655a152a674e6. All seven latest-head workflows completed successfully at 037906bcf8a1905f428593aa808730e847e3dba0, including Tactics run 45737097078 and contract run 45737097048. Authored evidence choices in four stages now earn 25 points, duplicate and wrong-stage flags cannot inflate points, defeat cannot earn the medal. Partial: historical scores remain unchanged; secret-route scoring audit remains open. Release for finite acceptance without duplicating t-013 QA.

2026-11-26 PT finite scoring acceptance: rechecked merged #5849 and #5866 and all returned latest-head workflows successful (Tactics runs 45722233951 and 45737097078). Reviewed existing six-chapter journal regression, including defeat exclusion, reload and advance deduplication. Executed 80 passing isolated assertions against current scoreFromSave source with type-only annotations removed, real authored scene IDs from all ten shipped stage scripts and synthetic save fixtures (checksum and flag helper stubbed). All four authored secret routes in Crosswalk, Rooftop, Under-Comet and Prom finale award 125 points and secret-route medal on victory only; unrelated/duplicate trigger IDs cannot increase points, active or defeated fights cannot earn that medal, both allegiances covered. Stages without authored secret scenes award none. The merged integration suite covers evidence, damage history, scrapbook validation, and replay protection. Scoring implementation and finite audit complete; full adversarial campaign and rendered QA remain t-013, not duplicated here. No production playtest or deployment claimed.
<!-- note:end t-019 -->

## t-026 — Every Villain Tactics achievement upgrade: 12 or more live achievements

<!-- note:begin t-026 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 0 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5037 (aff3ebd), all checks green: 17 live achievements awarded from one scrapbook diff in recordMoments() on live saves only (never on load), plus the stage-studio award in saveDraft(). Catalog seed workflow run 43138740407 succeeded. Contract test verifyEveryVillainAchievements.
<!-- note:end t-026 -->

## t-027 — Record the post-merge media-proof run's per-image aspect/blank/bytes outcome on the t-018 art ledger

<!-- note:begin t-027 -->
Kaizen from reviewer of conductor#7820 (2026-11-22). After the prom-tactics-media-proof workflow runs on main, record each Tactics telegraph ArtImage's actual result (downloaded bytes, aspect match, blank check) against its ledger receipt, so receipt-only rows stop counting as delivery. Never publish private art or switch is_public.

Scoped art QA implementation: authenticated private byte length, decoded image dimensions, blank and aspect check, pixel checksum and safe per-image media_proof metadata on the twelve t-018 receipts. CI workflow checkpoints only metadata with exact ArtJob/ArtImage identities and preserves the original private images and is_public=false. Branch worker/every-villain-tactics-t027-private-media-evidence-20261122-k5r8; pending full CI, merge and production API-run evidence before completion.

Verified completed finite QA scope: Conductor #7837 merged at 957cfd62e13375439a666c4c45f7e06cc2f00640 with four successful latest-head workflows. Main ledger records twelve matching ArtJobs 74393–74404 / ArtImages 277786–277797, all VERIFIED with nonzero downloaded bytes, decoded dimensions, aspect_match true, blank_check PASS and pixel hashes. Production proof run 45118667491 job 137507202611 completed successfully, including Tactics gameplay media and private access. Artistic approval and remaining gameplay work are separate.
<!-- note:end t-027 -->

## t-028 — Generate the tactical arena receipt map from verified ledger keys so fallback paintings drop out once an original venue render is proven

<!-- note:begin t-028 -->
Kaizen from reviewer of conductor#7853 (2026-11-22). The three dedicated venues (Last Order diner 71163/276806, Sunken Street 74323/277221, Valcourt Library 74324/277330) are pinned by hand in tests and the workflow. Source the arena→receipt map from ledgers whose media proof passed, and keep explicit art-review decisions separate, so a fallback painting cannot linger after an original render is verified.

Proof-backed generator, generated receipt map and runtime override implemented on scoped Conductor and Kind Robots worker branches. Existing 71163/276806, 74323/277221 and 74324/277330 authenticated media receipts are reused, not resubmitted. Cross-repo PRs and CI validation follow; no new jobs.

Implementation and verification contracts merged: conductor#7862 at e472637135cb06dac9b18b46c533ec736cd8d370, kind_robots#5604 at ec7e0988651e60d42767ea0282f9556d67e5c87b. Tactics' stage lookup now consumes generated proof-backed private receipt records for last-order, sunken-street and unlicensed-rescue, and preserves all other existing maps. Both original PR heads completed every relevant CI check green. No new ArtJobs, no invented visual-curator approvals. Self-hosted rollout and final browser proof remain separate from this generator task.
<!-- note:end t-028 -->

## t-029 — Ship original tactical music and contextual combat SFX with accessible persistent mixer before human playtests

<!-- note:begin t-029 -->
Silas's explicit 2026-11-22 PT pre-playtest requirement. Dedicated audio was absent from the finite tactical roadmap and page implementation. Compose original title, planning, action, danger, victory/defeat and cinematic/ending themes without borrowed franchise material. Hook meaningful sound to selecting, moving, shooting, ability counters, hit, damage, defeat, rescue, objectives, turn change, villain-reveal and mission outcomes; keep gameplay deterministic and never play during headless tests. Offer separately persisted master/music/SFX levels, mute, browser gesture unlock, SSR/hidden-tab cleanup and accessible visual equivalents. Verify cue mapping and preferences with tests plus at least one real browser playback, mobile mute/resume and cross-route cleanup check. Before claiming completion confirm original score and audible assets/oscillators are actually usable in the live game.

Original seven-mood WebAudio score and 13 context-mapped tactical sound effects implemented on a scoped Kind Robots worker branch. The game now unlocks playback from real gestures, follows battle/scene/turn/impact state with pure deterministic cues, persists master/music/effects/mute controls, pauses on hidden tabs, and disposes the player on route exit. Dedicated Node regression and source integration checks are included in the Tactics test command. PR CI and real post-merge browser/mobile playback proof are pending, so t-029 remains in review rather than being marked delivered.

Merged original sound implementation Kind Robots #5608 as 91f146a048a1188fa253c4f2df1f1c58b492b214 after all ten required latest-head workflows completed successfully. Seven original synthesized score themes, 13 contextual cues, gesture unlock, persistent mixer and reduced-interruption route cleanup are on main. Final self-hosted deployment, actual playback, phone mute/resume and speaker audition remain unverified; t-029 is partial and must return ready, not done.

Scoped scheduler repair committed to Kind Robots worker/every-villain-tactics-t-029-audio-lifecycle-4e9d at 6425d131446ae4637b007719f2d52bea8b531478. Cancel active and queued voices on mood/mute/visibility/disable/disposal, stop scheduling inaudible channels, prevent suspended-context cue buildup, preserve independent mixer channels, and add deterministic active WebAudio stand-in regression. CI and actual browser playback pending; this does not close t-029.

2026-11-25 PT: verified merged Kind Robots PR #5770 at d93c234ea958963bd3a696a32bb389e8c0b283cc; all seven implementation workflows and their required jobs passed, branch janitor also succeeded and no t-029 branch remains. Audio lifecycle regression is merged; browser/mobile playback and audible audition remain open. Return partial task to ready rather than done.

2026-11-26 PT explicit Silas direction: "If we have audio made, then that’s good enough until human testing." Verified merged Kind Robots #5608 and #5770, including original seven-theme score, contextual cues, persistent accessible mixer and lifecycle regressions. All returned latest-head Actions workflows completed successfully, including game tests and branch janitor; repair head 7b568b7b19e122fb587388eed4de5d02ccbbd77b. Actual speaker/browser/mobile playback and subjective audition are deferred to human playtesting by explicit user direction, not claimed verified. Finite audio implementation accepted for roadmap closure; no publication or broader game acceptance implied.
<!-- note:end t-029 -->

## t-049 — Accident: field eight canonical one-hit henchman crews

<!-- note:begin t-049 -->
Audit existing accident villainHenchmen.json species against runtime. Preserve already playable crews; implement missing named spokespersons, readable telegraphs, signature moves, actionable counters, loyalty/defection beats and original species art. Integrate playable placements with the editor and lair batch; validate one-hit stats, AI, counterplay and saved state. Do not duplicate t-018 Picnic Panic foundations. t-010 owns wider recruitment/AI integration acceptance.
2026-11-29 audit: all eight Accident crews already field the canonical captain, a readable telegraph, a signature move and an actionable counter in runtime (cinder, hush, burrow, drytap, countdown, mistake, windup, jingle). KR #6174 merged aafd787f adds authored loyalty/defection beats for all eight. Routing a named captain makes the last surviving crew member stand down once per battle. Saves validate the flag, and the Lackeys regression covers seven studio encounters. Partial: original telegraph art is still missing for cinder, hush, drytap, countdown, mistake and jingle (only burrow and windup have it), and editor/lair placement integration remains.

KR 06093c394c991963e2d23c6254c975aba10c4c45 binds all 48 existing original crew group paintings to battle standees and named speakers, prioritizes dedicated pose art, loads privately through the established art store and uses initials rather than an incorrect owner face if missing. Adds all-48 portrait mapping and all-eight Accident canonical lair defection/save regressions. Partial: six dedicated telegraph art sets and earned/visual acceptance remain. CI pending.

KR #6257 merged 26be6c1cbca15d3b5a2649e007551f4cd0650313. Exact head 03bf6d60 all workflows passed including dedicated tactics and branch janitor. Original group portraits and canonical Accident lair regressions delivered; dedicated warning art and earned/visual acceptance remain.

Conductor c2919e740f157e4af70cf91d52ef8877a8ccb27f authors 24 unique Krea 2 private auto-submit requests for the six Accident crews lacking dedicated warning, action, counter and captain paintings. Existing Warren Wreckers and Licensed Legends receipts preserved. Partial: ArtJob acceptance, rendered media QA, runtime wiring and earned acceptance still required.

Conductor #8282 merged 456774ec5b4b3b0e81966e33bd9d01578c557; latest four applicable workflows passed including corrected handoff. 24 private Krea 2 requests now on main with auto-submit enabled. Actual ArtJob acceptance, media QA, runtime wiring and earned acceptance remain.

KR #6291 integrates 14 actual DONE Krea 2 ArtImage receipts into exact captain/crew portraits, board warning overlays and a private counterplay gallery, with dimension validation and tests. Conductor #8295 extends existing authenticated media proof workflow to this ledger, including partial counts and privacy checks. Accepted jobs 79990–80013; ten pending/running at integration. Partial: both CI suites, production media proof, remaining ten receipts, visual curation and earned encounter acceptance.

Eight canonical Accident crews field named captains, one-hit stats, unique telegraphs/signature moves and counters, original defection dialogue, editor/lair integration and saved state (#6174, #6257, #6291). All 24 missing warning/action/counter/captain ArtJobs 79990–80013 DONE, mapped to exact runtime receipts and authenticated source/game-media/private metadata verified in conductor run 46583207656 (success); Warren and Licensed original sets retained. KR #6291 merged 06c898d848733690f30d19c0756692a433af5a77; exact head 87616b5d dedicated tactics run 46584341977 reports 64/64 earned hold-zone wins across all eight lairs and two lead/save perspectives, with round-trip saves and no stacking; TypeScript, formatter, all four contract shards, branch janitor passed. Unrelated Glitch Garden run 46584342092 reports failure with no jobs and rerun API 403; no failing check-run for it; not represented as green. Individual image composition and cross-device visual curation remain under existing t-012/t-013, wider recruitment/AI under t-010; no human gate for this completed crew batch.
<!-- note:end t-049 -->

## t-039 — Technology: build eight distinct playable villain lairs

<!-- note:begin t-039 -->
Use the canonical tech signatures in identityCampaignStages.json. Deliver eight actual authored maps and objectives with changing terrain/cover, secrets, cinematic consequences, reusable editor/runtime routing, and distinct verified original art (queue only genuine gaps). Each must have legal playable combat and save validation; test representative cross-matchings. No metadata-only close. Existing t-022 owns final all-family integration and cross-match acceptance.

KR dc5484b6cb2d3114512934f50b0181ee1ca4c286 adds eight Technology lair maps with four hold objectives, three rescue objectives and one survive objective, authored timed hazards, secrets, cinematic choice branches and existing temporary painted plates. Adds real stage creation, both perspectives and save/load assertions. CI pending; canonical owner/crew placement, bespoke machinery mechanics, original artwork, launcher and earned acceptance remain. Partial return ready.

KR #6188 merged 46e0d5fb4b4ed69dbe925c0d52e5ae6abde746dc; exact head c255e1f all substantive checks and prune green. Eight maps and both-perspective save assertions. Conductor #8233 merged dedicated art requests. Remaining original receipts, owner/crew placement, bespoke mechanics, launcher and earned acceptance.

KR b1217ee60ad5839e4f1ebe37031df27081e6d3e2 extends the real-action lair matrix to eight Technology arenas, 64 attempts including survival, hold and rescue objectives, cinematic choices, exactly-once effects, ending branches and save checks. No forced outcomes. Prior merged #6331 supplies verified lair paintings; canonical owner/crew and menu already integrated. CI pending; remaining specialized phases and earned/rendered acceptance must be verified before closing.

KR #6336 merged as ba2c28f51c7676f411bde4bf963f85caa5fad119; all nine exact-head workflows passed, including dedicated Tactics. Technology real-action and cinematic coverage landed. Remaining specialized phases and earned/rendered acceptance must be verified; partial, not done.

Finite batch acceptance met: eight distinct playable canonical Technology maps (KR #6188), authored timed terrain changes, cover, secrets, three objective types, cinematic decision branches, editor/save validation; all 48 lair launcher routes (#6219), canonical owners and crews (#6225), eight unique verified private original Technology paintings (#6331, ArtJobs 79449–79456, ArtImages 282559–282566), eight specialist crew behaviors (#6271), and 64/64 earned wins with real actions and save round-trips on exact-head 1aa116c, job 143094913740, #6336 merged ba2c28f51c7676f411bde4bf963f85caa5fad119 with all workflows green. Original finite t-039 criteria satisfied. Broader cross-family/phase integration remains t-022, lieutenant encounters t-045, remaining crew-specific fidelity t-051, rendered device/full-game QA t-025 and downstream acceptance. No public release or subjective art approval inferred.
<!-- note:end t-039 -->

## t-021 — Ship 48 power-specific playable origin opening battles

<!-- note:begin t-021 -->
Closure focus: four failed arenas, alternative consequences and full origin acceptance. Implementation/art deliveries t-032/t-033 complete. No need to block independent lair construction on origin bot retries.

48/48 metadata blueprints exist; each needs a distinct playable original arena, power-specific solution, meaningful alternative, durable consequence and cinematic intro, both allegiances. Recorded five playable origins (Backdraft, Ferris, Cornerstone, Valcourt, Chorus), last #5455 merged 0717c7b8d104; verify current coverage and finish the remaining 43 if unchanged. Preserve shared Story/Tactics launcher #5362, identity/allegiance routing and save anti-forgery. Dedicated painted venues, full identity and from-new-game acceptance remain. Metadata is not playable maps. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-021.

Kind Robots commit 14fae9d790b1295165027ac84304097a012b5adf adds Hydrant Blue, the sixth distinct origin battle. Tidewarden targets a broken main directly using her one-use signature and ordinary AP/attack restrictions, then evacuates two trapped fire crews. Separate cinematic hero/villain introduction, allocation choice, rescue and ending scenes; save validates identity, signature-spend and rescue gate. Environmental target remains usable if rivals are defeated. Existing painted foundry fallback, dedicated venue art outstanding. Extracted committed preview/commit and blocker passed 15 assertions; full CI pending. Partial scope: 42 other origins and full visual/route acceptance remain.

Kind Robots #5937 merged adb2c2209927110b88d0fd7994879a7a52fb3927; seven latest-head workflows and four contract shards passed. Six playable origins on main. Remaining 42 origin battles, dedicated arena art and full-route acceptance.

Kind Robots commit 05fa9aa174eecfd9649c51aca0dd22b1a8b8d6a7 adds Clocktower Collapse (even-round adjacent timing intervention) and Equation That Escaped (four-tile LOS analysis intervention), two distinct maps, perspective-specific cinematic openings, consequential choice scenes and rescue endings. Shared environmental origin registry preserves Hydrant Blue and enforces identity, normal power spend, rescue gating and save invariants. 33 extracted planner/commit assertions passed with synthetic powers and unit states; full engine CI pending. Eight Accident-origin implementations upon merge; forty other origins plus dedicated art and full acceptance remain.

Kind Robots #5943 merged as 7baa6fde756b3129d673d0a222a93fc2ecd60b43. Independently verified exact head 570c15fb95b899d4c87aaa2bd3b49bed9a3e7275: all seven CI workflows completed successfully, four Contract shards and verifiers green; branch janitor success. Clocktower Collapse and Equation That Escaped now join the eight playable Accident origins. Remaining 40 origins and original venue artwork/full acceptance; existing venue paintings are fallbacks, not new art delivery. Partial scope, return ready.

Kind Robots commit f1bf3be470fdca3309ad4f909e8cc9b31e2c3d46 implements Lanternwitch's The Candle That Wouldn't Die, a ninth origin arena with an adjacent two-AP one-use ritual, two gated rescues, hero/villain introduction, memory/extinguish choice with real combat effects and branching ending, menu routing and scoped save validation. Eighty-four extracted actual planner/commit/rescue and graph assertions passed using synthetic unit/tactic state, with permanent engine regressions added. Full CI and rendered QA pending; existing painted commons art is fallback only. Partial; 39 other origins, dedicated art and full acceptance remain.

Kind Robots #5964 merged as de7677a34d54c95dc19b2e51eb3411a32989469c. Reviewed exact head 801a1d913fca1b4abde88d547f79c18f4c13e406; all seven latest-head workflows completed successfully (including Every Villain Tactics 45956399924). Nine distinct playable origins now on main. Remaining 39 origins, dedicated artwork and full acceptance remain; return nonrecurring task ready. No deployment or rendered acceptance claimed.

Kind Robots commit c30d11f33088a4f082509aa668407b0380e8e386 implements The Orchard Under Asphalt and The Future in the Glass. Distinct 9x6 arenas, root-tile self ritual versus three-tile clear-sightline water ritual, both two AP, gated evacuations, Hero/Villain intros, two choices with heal/suppress effects, branching endings and scoped existing save receipt rules. 166 isolated assertions passed on actual extracted planner, geometry, reachability, rescue gate and scene graph with synthetic units/tactics and outcome stub; permanent integrated regressions added. Full CI and rendered QA pending. Existing painted locations are fallback only. Partial scope: eleven implemented origins upon merge, 37 others and dedicated art/full acceptance remain.

Kind Robots #5969 merged 0988245c6f7694383b04bf57ca5ca7b73a9ce999. Verified all seven workflows on exact head 9bfd033773027be5f580911e4b0e77d4f65ba675 and branch janitor succeeded. Granny Mayhem and Reflection origins are on main; eleven of 48 implemented. Remaining 37 origins, dedicated art and full-run acceptance. Partial, return ready.

Kind Robots 69272026f29eb76f5a6aa379b57f4d0d38c523ea implements Overdue Thunder and The Bell and the Door, two distinct 9x6 arenas, two-AP signature storm folding from four tiles with clear LOS versus adjacent warding gesture, two gated evacuations each, branching hero/villain intros, heal/suppress choice effects and distinct victory/defeat scenes. Identity-locked one-shot and story launch, existing save receipt validation. 96 isolated checks of committed map topology, registry and scene graphs passed; integrated studio and front-menu regressions expanded. Full CI and rendered acceptance pending; reused painted fallback venues only. Partial t-021: 13 of 48 playable upon merge; 35 others, original venue art and full new-game acceptance remain.

#6046 merged 67de34d6a6e62dc740dbd56739677c90bda64225. Exact head 96db8e7d46b72bd965ca35ba95429680d3fe5a8c all eight workflows completed successfully, including Tactics and branch janitor. Overdue Thunder and The Bell and the Door on main; 13/48 origin implementations. Remaining 35, dedicated artwork and full new-game acceptance. Partial, return ready.

Kind Robots da731e87fdd912a42150c161b636566d279f5750 implements When Two Plus Two Screamed, The Heir Who Said No and The Empty Applause, completing all eight Magic origin implementations. Distinct 9x6 arenas, two-AP five-tile LOS bridge proof, two-tile LOS ancestral pact ritual, and stage-mark monologue rewrite; gated evacuations, branching hero/villain intros, heal/suppress choice effects and distinct ending scenes. 145 isolated assertions passed against actual committed map/graph/registry/menu data; expanded Studio and Front Menu regressions. 16 of 48 implemented upon merge, 32 other origins and original venue art/full new-game acceptance remain. Existing painted fallback venues only. Full CI pending.

#6065 merged 91388bac63ad31ae2683166ea09d898aa0127786. Exact head 9b9cccb7589afb7bc8886f32efbefb731621820b all nine workflows passed including Tactics and branch janitor. Forty canonical origin arena implementations now on main. Remaining eight Psychic origins, dedicated venue paintings and full earned new-game acceptance. Partial return ready.

KR #6065 merged 91388bac63ad31ae2683166ea09d898aa0127786, exact head 9b9cccb7589afb7bc8886f32efbefb731621820b all eight substantive workflows and branch janitor passed. 40/48 playable origin implementations. Eight Psychic origins, dedicated paintings and full new-game acceptance remain.

KR candidate 7b4acebc67f9ed222b018b8d6ab07b3271f967e5 adds eight canonical Psychic origin arenas, signature interventions, both allegiance intros, choice receipts and endings. Registry covers 48/48 distinct identities; 489 isolated map/scene/preview/commit checks and 2304 actual identity-lock checks passed. Integrated Studio and Front Menu regressions extended. Full CI, dedicated paintings and earned new-game acceptance remain; partial t-021.

#6073 merged 8729b01c2edf0cb0779d51d037605a8942023fd8. Nine exact-head workflows including janitor green on 7170739. All 48 origin implementations and replay-menu registration on main; original arena art and earned new-game acceptance remain.

Conductor c69cbdae1b863ef01a9750d15da2bae318f64f23 adds six private auto-submit Krea 2 origin arena ledgers with 45 distinct missing subjects, canonical geometry and full 48-stage verified-receipt registry. Exact committed prompts audited for distinct subject wording, bounded coordinates, asset uniqueness and coverage; no duplicate existing assets. CI pending. Requests only, no ArtJob IDs or renders yet. Earned origin playthrough acceptance and delivered media remain; partial return ready.

Conductor #8175 merged fbec2374b3279e0655d598a9cd4b7c2c948da035; all four workflows green on c69cbda. Six origin ledgers with 45 Krea 2 requests and 48-map receipt registry on main. Render/delivery and earned playthrough acceptance remain. Partial return ready.

All 45 new origin ArtJobs 78442-78486 have DONE receipts, zero new source proofs. Conductor a3701e95bb3d1243e508de57eaa1094ce9cb3bf3 adds a narrowly scoped authenticated origin-media proof workflow reusing source/runtime/private visibility checks, per-ledger checkpoints and a receipt-only 48-stage registry artifact. No local API credential; no proof or delivery claim until workflow succeeds. Partial; return ready for registry attachment and earned playthrough acceptance.

Conductor #8191 merged 2a0ab3e43aaef5e147f0fd4ebe7c3dadc8ecbb5b; four exact-head checks green. Authenticated production run 46198104100 job 141143837221 completed successfully; all 45 new source/runtime/private checks and generated 48-stage registry passed. All six ledgers show verified receipts. Runtime attachment and earned origin acceptance remain; partial return ready.

KR f9990784d108b15f46dbd692bfa52ad973503f61 regenerates the existing receipt registry with all 48 verified arena paintings. Validated 45 new unique stages, jobs and images against six private ledgers, proof dimensions, hashes and canonical exporter mapping. Existing map resolver consumes registry automatically. CI and earned origin acceptance remain; partial return ready.

KR #6130 merged 7b2e97c58954c0214ef49519b5984e6d435fd31f; all substantive exact-head f999078 checks green. All 48 original arena receipts wired; earned origin acceptance remains.

KR f4b855b4b483036451ebf1bfda95a20583c94bb6 adds 78 actual-spawn playthroughs for 39 environmental origins in both allegiances, using legal movement, power, rescue, enemy turns and scripted scenes. Logs intervention, evacuations, earned outcomes and action counts; successful outcomes require intervention, full evacuation and valid save. CI pending; no win count claimed. Remaining nine origins and failed-route remediation stay open.

KR #6138 merged e901e1b12c9e8899694c29540be9f514742c3a9d; exact-head 5bf5c61 checks green. Job 141205747164 reports 74/78 earned origin wins, Bell and Door and Probability of Panic failed both allegiances. Nine additional origins remain. Partial return ready.

KR ecc396638a126d5888124c3ec04036e8ad4722ce extracts the existing earned origin playthrough driver and adds the nine bespoke early origins, including dynamic legal ally targeting for Valcourt and the clocktower timing mechanic. Asserts the 96 attempts exactly match the canonical 48-stage by two-allegiance matrix and the 48 unique verified arena images. Prior verified baseline 74/78 wins. Full runtime CI pending; no new wins claimed; failures and rendered acceptance remain open.

KR #6153 merged 28319edf8aeba59b6522ac29eb782f0ef3148efb; exact head b3b6a38 all substantive checks green. Job 141329850330 reports 88/96 wins from real spawns, 44/48 stages won in both roles. Ferris Wheel, Bell and Door, Probability of Panic, Equation That Escaped fail in both roles. Partial; origin remediation remains.

KR 2ef1f1c02520e1de0a33a37f32fc7a09a0fa5578 preserves the original 96 earned origin runs and retries failures with cover-aware movement, adjacent rescue positions, hunkering and combat-first alternatives across four deterministic seeds. Logs every result, intervention, evacuations, surviving squad and turn; protects the previously verified 88 cases. No difficulty changes or forced outcomes. CI pending; do not count new victories or close t-021 without actual results and remaining acceptance.

KR #6330 merged 5efe8cd2da76562f7792fa40b1ab96641b442e77; all nine exact-head workflows passed on 1e944879, dedicated job 143058377925 confirms 96/96 earned victories, strict regression now enforced. Remaining alternate choice consequences and full origin acceptance; return ready.

KR 42b7c7636e2e2557f02c4387003f6cb563934d58 preserves 96 primary earned origins and exercises 96 opposite-choice cases independently of allegiance. Opposite path deliberately leaves final rescue until the decision, verifies scene idempotence, exact save flags and fired scene receipts, and distinct closing branches where both decisions reached. Logs all alternative attempts and failures without forcing wins. CI pending; close only after actual alternate acceptance and remaining applicable scope verified.

Original finite scope verified: 48 distinct canonical playable origin arenas with signature-specific interventions, authored cinematic intro/choices/closings, distinct original private paintings and launcher identity restrictions. KR #6330 and #6348 merged (latest merge 12444a3e98cbe9a919653db63656a4acc4d3ef8e); all ten exact-head workflows on abd06f7344de8cf14787d6cd6b35e4b3caa76c82 completed successfully including branch janitor. Dedicated Tactics job 143163248674 reports 192/192 earned victories (48 origins x two allegiances x two choices), all with intervention, choice flags and closing scene; tests validate distinct consequences, save/restore, legal actions and identity-locked routes. Registry verifies all 48 original paintings. Full-game rendered/device QA remains t-025 and downstream integration; no public release or subjective approval inferred.
<!-- note:end t-021 -->

## t-037 — Accident: build eight distinct playable villain lairs

<!-- note:begin t-037 -->
Use the canonical accident signatures in identityCampaignStages.json. Deliver eight actual authored maps and objectives with changing terrain/cover, secrets, cinematic consequences, reusable editor/runtime routing, and distinct verified original art (queue only genuine gaps). Each must have legal playable combat and save validation; test representative cross-matchings. No metadata-only close. Existing t-022 owns final all-family integration and cross-match acceptance.

KR fd1fdc5c15e293991de3cae9ccfc3cf346e3cd3c adds eight distinct Accident lair studio presets with existing canonical crews, unique maps, hold objectives, timed collapse, water/fire hazards, secrets and branching cinematic consequences. Added preset/engine smoke assertions. CI pending; dedicated lair art, bespoke phase mechanics beyond shared hazards, full cross-match acceptance and lieutenant integration remain. Partial return ready.

KR #6175 merged 6461c0ebae2f3b197d027afee81979a85b8fe013; exact head 07d4074 all checks green including prune. Eight playable studio maps. Conductor #8228 merged dedicated art ledger; original receipts and specialized mechanics/launcher/earned acceptance remain.

KR 9af6e693895babb51f8c02dba6a24698c4d24a1f adds a dedicated Villain Lairs front-menu screen, existing fighter/view selection, six rival-family tabs with eight canonical owner titles each, authenticated painted preview with portrait fallback, and actual one-shot launch for all 48 stage presets. Tests assert unique canonical choices and valid stages. CI pending; no rendered check or canonical enemy roster completion claimed. Remaining original art receipts, enemy placement, bespoke phase mechanics and earned acceptance. Partial return ready.

KR #6219 merged ca910c7f3e8379484956d137dd3bbe3af87a9e4b; exact head 8106149 all substantive checks and prune green. All 48 lair launch routes now integrated. Original art, owner/crew placement, bespoke mechanics and earned acceptance remain; partial.

Conductor #8299 adds authenticated proof of all 48 existing DONE lair paintings, exact canonical lair asset registry and a 96-stage combined export. Existing origin-only exporter unchanged by default. No duplicate jobs. Accident 64/64 earned playthroughs already passed in merged KR #6291. Partial pending CI, actual verified source/runtime/private media receipts, KR registry binding, lair-specific remaining acceptance.

Finite Accident lair scope verified on main: eight distinct authored playable layouts, hold objectives, timed collapse and terrain hazards, secrets and cinematic branches (#6175); launcher #6219, canonical owner and one-hit crews #6225; all eight unique original authenticated paintings #6331 (jobs 79395–79402, images 282501–282508). Merged #6291 supplies earned legal combat and round-trip save checks; latest verified job 143094913740 reports 64/64 Accident wins across four seeds and both tested lead/save perspectives. Studio contract verifies unique valid maps, canonical crews, opening and saves. Original family batch acceptance met; broader cross-family integration belongs to t-022, powered lieutenants t-043, full-game rendered/device QA t-025. No publication or subjective art approval inferred.
<!-- note:end t-037 -->

## t-038 — Magic: build eight distinct playable villain lairs

<!-- note:begin t-038 -->
Use the canonical magic signatures in identityCampaignStages.json. Deliver eight actual authored maps and objectives with changing terrain/cover, secrets, cinematic consequences, reusable editor/runtime routing, and distinct verified original art (queue only genuine gaps). Each must have legal playable combat and save validation; test representative cross-matchings. No metadata-only close. Existing t-022 owns final all-family integration and cross-match acceptance.

KR 3a0ef7dc7cf4b9ddb6267f0341396140d71b95c4 adds eight Magic lair studio presets with individually authored terrain, phase hazards, five hold objectives and three rescue objectives, choice/secret/closing scripts and temporary existing painted plates. Tests cover preset construction and actual engine turn. CI pending; dedicated original art, canonical owner/crew placement, specialized phase mechanics and earned cross-match acceptance remain. Partial return ready.

KR #6181 merged ae82451f87cd8e509b37b0008004cf63616fb135; exact head 9988309 all checks green including prune. Eight Magic maps; original art, owner/crew placement, bespoke mechanics and earned acceptance remain.

KR b90600c3e6677848ce1f9f0c2c398613657d4a0d adds explicit canonical lair owner in stage snapshot, fields all 48 owners with their one-hit named captain and species member, retains existing specialist crew behaviors where available, generic attacks otherwise, preserves legacy save reconstruction and strict share/save validation. Tests cover both perspectives and legacy snapshots. CI pending; distinct lieutenant encounters, remaining specialized crew/phase mechanics, verified original art and earned acceptance remain. Partial return ready.

KR #6225 merged 3e7f710df68870e11e0145502d793dad5de4e430; exact head 9b19b5af all substantive checks green, Prettier autofix skipped, branch janitor cancelled. Canonical owners and named crews now fielded in all 48 lairs. Partial; original art, specialized phase/crew mechanics, lieutenants and earned acceptance remain.

KR 0f5093541b724ce79439405e231bef3a6b204a6a attaches all 48 dedicated lair paintings through the existing verified receipt override, preserving all 48 origins. Independently checked six private ledgers for matching DONE job/image and VERIFIED byte proof, 1152x768, blank check, hash and unique IDs. Existing exact-head Tactics log job 143052146204 verifies 64/64 Magic earned lair victories. New registry CI and rendered acceptance pending; partial until remaining t-038 mechanics and acceptance are verified. No duplicate jobs.

KR #6331 merged 2930b7ed353ac81724d858e99e5dbd85fc1467c6; all nine exact-head workflows and 14 substantive checks green on 0f509354, autofix skipped. All 48 lair paintings and existing 48 origins wired through verified private receipts. Magic 64/64 earned wins previously confirmed. Remaining specific phase mechanics and rendered acceptance; return ready.

Reviewer reconciliation of unowned ready finite family scope: eight distinct authored playable Magic maps with changing terrain/cover, secrets, objective and cinematic branches (#6181), canonical launcher and owner/crew placement (#6219/#6225), eight unique verified original private paintings (#6331, ArtJobs 79441–79448, ArtImages 282551–282558), specialist crew mechanics (#6258). #6360 merged 6f27bc1b108768504272b8b48496bc83a954546e after nine exact-head workflows and 14 substantive checks passed; job 143204521228 confirms 64/64 Magic earned victories with legal actions and save round-trips across four seeds and two tested perspectives. Finite family criteria met; t-022 retains final all-family integration, t-044 powered lieutenant encounters, t-050 specialist crew refinements, t-025 rendered/device QA. No publication or subjective art approval inferred.
<!-- note:end t-038 -->

## t-040 — Mutant: build eight distinct playable villain lairs

<!-- note:begin t-040 -->
Use the canonical mutant signatures in identityCampaignStages.json. Deliver eight actual authored maps and objectives with changing terrain/cover, secrets, cinematic consequences, reusable editor/runtime routing, and distinct verified original art (queue only genuine gaps). Each must have legal playable combat and save validation; test representative cross-matchings. No metadata-only close. Existing t-022 owns final all-family integration and cross-match acceptance.

KR 0ff629f273f304aec20234e52c661ea91f798dab adds eight Mutant lair studio maps, four hold-zone, three rescue and one survival objective, authored terrain and timed hazards, secrets, choices and distinct evidence endings, temporary painted plates and both-perspective save/load assertions. Static coordinates checked against walls, spawns and collapse/prop overlap. CI pending; original art, specialized mechanics, owner/crew placement, launcher and earned acceptance remain. Partial return ready.

KR #6194 merged 00252e1bec4c7bae07764d719678a7ae24c16f6d; exact head 31bf486 all substantive checks and prune green. Eight authored maps, both-perspective save/load smoke. Conductor #8236 merged art requests. Original receipts, bespoke mechanics, owner/crew placement, launcher and earned acceptance remain.

KR 7d7ce1ea95b192327826dd2e5b73eac5b22ca0f1 extends the shared real-action cinematic/save matrix to all 24 remaining Mutant, Alien and Psychic arenas (192 seeded attempts across both tested perspectives). Retains existing Accident, Magic and Technology tests and guards accepted Technology wins. The three families share the same authored evidence/choice scene contract. No new outcomes claimed before CI; t-041/t-042 remain independently owned and should be reconciled only against actual results.

Original finite family acceptance verified: eight distinct authored playable maps, timed hazards, cover, secrets, three objective types and cinematic consequences (#6194), canonical lair launcher and owner/crew placement (#6219/#6225), eight unique verified private paintings (#6331, jobs 79460–79467, images 282609–282616), specialist crew mechanics (#6275). #6360 merged 6f27bc1b108768504272b8b48496bc83a954546e, all nine exact-head workflows and 14 substantive checks green; job 143204521228 reports 64/64 Mutant earned victories with legal actions, cinematic choice checks and save round-trips. Full cross-family integration t-022, lieutenants t-046, crew-specific refinements t-052 and rendered/device QA t-025 remain separately owned. No publication or subjective approval inferred.
<!-- note:end t-040 -->

## t-041 — Alien: build eight distinct playable villain lairs

<!-- note:begin t-041 -->
Use the canonical alien signatures in identityCampaignStages.json. Deliver eight actual authored maps and objectives with changing terrain/cover, secrets, cinematic consequences, reusable editor/runtime routing, and distinct verified original art (queue only genuine gaps). Each must have legal playable combat and save validation; test representative cross-matchings. No metadata-only close. Existing t-022 owns final all-family integration and cross-match acceptance.

KR a19165a058193fc42f5aa529d564cf4eb76be6a5 adds eight Alien lair studio maps with four hold-zone, three rescue and one survival objective, authored terrain and timed hazards, secrets, choices, distinct evidence endings, temporary painted plates and both-perspective save/load assertions. Static coordinates checked against walls, spawns and collapse/prop overlap. CI pending; original art, specialized mechanics, owner/crew placement, launcher and earned acceptance remain. Partial return ready.

2026-11-29 PT: kind_robots#6200 merged at ebb2847c after all 14 applicable exact-head checks on 679e73ad completed successfully (Prettier autofix skipped), including Contract verifiers and seeded tactics. Eight Alien lair maps with objectives, hazards, secrets and save/load assertions delivered; conductor #8239 queued their eight original paintings (requests only). Remaining: art delivery, specialized mechanics, owner/crew placement, launcher and earned acceptance. Partial; returned to ready.

Reviewer reconciliation of unowned ready finite family scope: eight distinct authored playable Alien maps with changing terrain/cover, secrets, objective and cinematic branches (#6200), canonical launcher and owner/crew placement (#6219/#6225), eight unique verified original private paintings (#6331, ArtJobs 79502–79509, ArtImages 282718–282725), specialist crew mechanics (#6280). #6360 merged 6f27bc1b108768504272b8b48496bc83a954546e after nine exact-head workflows and 14 substantive checks passed; job 143204521228 confirms 64/64 Alien earned victories with legal actions and save round-trips across four seeds and two tested perspectives. Finite family criteria met; t-022 retains final all-family integration, t-047 powered lieutenant encounters, t-053 specialist crew refinements, t-025 rendered/device QA. No publication or subjective art approval inferred.
<!-- note:end t-041 -->

## t-042 — Psychic: build eight distinct playable villain lairs

<!-- note:begin t-042 -->
Use the canonical psychic signatures in identityCampaignStages.json. Deliver eight actual authored maps and objectives with changing terrain/cover, secrets, cinematic consequences, reusable editor/runtime routing, and distinct verified original art (queue only genuine gaps). Each must have legal playable combat and save validation; test representative cross-matchings. No metadata-only close. Existing t-022 owns final all-family integration and cross-match acceptance.

KR 74db6e30b3d60bbd6355777c9236cdba703311a3 adds eight Psychic lair maps with four hold-zone, three rescue and one survival objective, timed hazards, secrets, choices, evidence endings and temporary painted plates. Both-perspective save/load smoke and all-48 unique stage ID assertions. Static geometry checks passed; runtime CI pending. Original art, specialized mechanics, canonical owner/crew placement, launcher and earned acceptance remain. Partial return ready.

KR #6206 merged 87cd68d04ce42e7e7b73527358ee6a4dc5c55e67; exact head 554cb8f all substantive checks and prune green. All 48 layouts now on main. Conductor #8245 merged original art requests. Remaining original receipts, bespoke mechanics, canonical owner/crew, launcher and earned acceptance.

Reviewer reconciliation of unowned ready finite family scope: eight distinct authored playable Psychic maps with changing terrain/cover, secrets, objective and cinematic branches (#6206), canonical launcher and owner/crew placement (#6219/#6225), eight unique verified original private paintings (#6331, ArtJobs 79528–79535, ArtImages 282800–282807), specialist crew mechanics (#6287). #6360 merged 6f27bc1b108768504272b8b48496bc83a954546e after nine exact-head workflows and 14 substantive checks passed; job 143204521228 confirms 64/64 Psychic earned victories with legal actions and save round-trips across four seeds and two tested perspectives. Finite family criteria met; t-022 retains final all-family integration, t-048 powered lieutenant encounters, t-054 specialist crew refinements, t-025 rendered/device QA. No publication or subjective art approval inferred.
<!-- note:end t-042 -->

## t-063 — Starter roster and origin unlock gates shared with Prom of Doom

<!-- note:begin t-063 -->
Silas, 2026-12-01 PT (notes_from_silas): starter players separated out, with gates built in. kind_robots#6361 adds utils/cometAcademy/originGates.ts, one ledger shared with Prom of Doom (kr-capes-origin-gates-v1). Freak Accident is open; each other origin opens through one deed in either game (Tactics: win any battle, win an origin battle, clear First Bell, finish a Crossfire campaign, win with three different leads). startStory, startOneShot and chooseLead refuse a locked lead; the front menu and dossier show locked cards with the way in; leads with an existing save or battle result keep their origin; admins have a playtest switch. Verified locally: the new verifyCapesOriginGates test, the existing Tactics and Prom suites, the project typecheck, and a browser pass of both pickers. Not verified: the Tactics locked cards by eye, phone and tablet widths, a deed earned by playing a battle through. Close when kind_robots#6361 merges with green latest-head checks. Merged 2026-12-02T04:49:10Z: silasfelinus/kind_robots#6361 was merged by Silas as 90472530d1 on head 44bf1c72, with 21 latest-head checks green and 1 skipped. The unverified items above carry to playtest as observations.
<!-- note:end t-063 -->

## t-064 — Decide whether locked origins also hide their villains' lairs, crews and lieutenants

<!-- note:begin t-064 -->
Open product call for Silas, shared with Prom of Doom (comet-city-academy t-053). Today the gate limits who the player starts as, not what they meet. Evidence at kind_robots e5df9854: the eight Freak Accident leads' authored rivals are seven villains from Tech, Alien, Mutant and Psychic (none from Freak Accident); the Lairs tab lists all 48 strongholds; Prom's late-month patrol can spawn any of the 48 signature crews. So the per-origin villain batches (t-037..t-054) are all still reachable from a starter save, and gating players alone does not shrink the handoff scope. Option A (recommended): a villain's lair, crew and lieutenant appear only once that villain is an open identity's authored rival or its own origin is open; handoff scope then becomes the starter eight plus their seven rivals, and the other villains ship as origin packs. Option B: keep every opponent reachable from the start and leave the handoff scope as it is. Until he answers, leave t-009..t-062 scoped and labelled as they are. Answered by Silas, 2026-12-01 PT: 'Each heroes unlocked able characters should be available for selection so they can have the preset experience. That should be the default for. First run. Once they do a run, they can unlock doing it with different settings (with generic responses), and will unlock another set of hero's to play with their presets'. So a preset's own cast is never hidden, and choosing an opponent freely is free play, locked until the first finished run. Built in kind_robots#6368; the roadmap consequence is t-067.
<!-- note:end t-064 -->

## t-065 — Shared save and daily, weekly and evergreen quests (reference adoption)

<!-- note:begin t-065 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." Delivered in kind_robots#6361 as a reference adoption: the game's storage keys are registered in utils/gameSaves/registry.ts and sync to the signed-in player's account through /api/game-saves (the existing ArcadeCabinetSave table, no schema change), with a save panel in settings; a quest book of daily, weekly and evergreen quests is registered and the store reports its metrics; the board is on the front screen. Verified locally by verifyGameSaves and verifyQuests, the existing suites, the project typecheck and a signed-out browser pass. Not verified: a signed-in sync against a real database, and two real devices. Close when kind_robots#6361 merges with green latest-head checks. Merged 2026-12-02T04:49:10Z: silasfelinus/kind_robots#6361 was merged by Silas as 90472530d1 on head 44bf1c72, with 21 latest-head checks green and 1 skipped. The unverified items above carry to playtest as observations.
<!-- note:end t-065 -->

## t-066 — Presets first: finished runs unlock the next set and free play

<!-- note:begin t-066 -->
Silas, 2026-12-01 PT (notes_from_silas). kind_robots#6368 replaces the five deeds with one rule: a new player has the eight Freak Accident heroes, each played as its preset, and a preset's authored rival and partners are always available whatever set they come from. Each finished run (a Prom of Doom term or a Tactics Crossfire campaign) opens the next set of eight in picker order (Mutant, Tech, Magic, Alien, Psychic), and the first finished run also opens free play: the settings and matchups that answer with generic responses. One ledger is shared by both games. Tactics: a finished Crossfire campaign is a run; the Lairs tab and one-shots other than the lead's own origin battle need free play; the preset campaign is never behind it. Verified locally: the rewritten verifyCapesOriginGates test, the existing Tactics and Prom suites, lint, and a browser pass in both games (fresh player, a finished term, the same ledger in Tactics). Close when kind_robots#6368 merges with green latest-head checks. Merged 2026-12-02T06:01:39Z: silasfelinus/kind_robots#6368 was merged as ec47d51a85 on head ca6b4b50, with 17 latest-head checks green and 1 skipped. Not verified before merge: a term or campaign played through by hand, phone and tablet widths; both carry to playtest as observations.
<!-- note:end t-066 -->
