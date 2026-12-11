# deepheart — task history archive

Full `note:` prose for completed deepheart tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-006 — Main-game standard: title, settings, save/load, 20 achievements, chronicle; verify one award live

<!-- note:begin t-006 -->
Audit table lives in kind_robots#5256. Shipped: title screen, kit settings, autosave +
3 versioned slots, chronicle (run pages, delvers met, endings, supports), 20 achievements
awarded through rewardAchievementByCode. Remaining: seed the catalog rows and verify one
award live after deploy.

Scoped Deepheart user-reported tutorial fix in Kind Robots: register /admin/deepheart/bible as a hidden Admin content tab with its own image and contextual help; repair the outdated main-game tutorial copy; add a route resolution regression test against the prior ArtJob tab. The remaining task t-006 live achievement award audit is not complete: return t-006 to ready after the scoped PR merges.

2026-11-25 PT reconciliation: scoped tutorial repair #5650 merged eb61724b; original catalog seeding and live award acceptance still outstanding. Release abandoned review ownership for the remaining work.

Scoped achievement fix at kind_robots commit 3cd2b40b: custom hero classes now contribute to Well Matched correctly. Regression covers original ranger versus warrior with identical companions. CI and live catalog/award verification remain outstanding; return ready after partial implementation merges.

Kind Robots #5839 merged 0013c4ed after all seven latest-head workflows passed (Playbook Kit 45712070183, Contract Tests 45712070144). Original ranger/warrior achievement regression shipped. Live catalog and earned-award acceptance still outstanding; release review ownership.

App commit 4b480ec2 fixes shared achievement retry loss affecting Deepheart: retain known codes after unsuccessful award writes, remove only confirmed awards during retry and guest migration, and add mixed-success/failure regression coverage. Live catalog and account award verification remain outstanding; no KR_API_TOKEN and local DNS cannot reach production. Return ready after verified partial merge.

Kind Robots #5873 merged e675ea28 after all seven completed successful CI workflows, including Contract Tests 45745064790 and Boot Achievement Budget 45745064728. Per Silas's direction to close t-006 when implementation checks pass, complete the implementation milestone and unblock saves, audio and QA; live catalog coverage and authenticated earned-award acceptance remain required in t-013 final QA and were not verified here.
<!-- note:end t-006 -->

## t-007 — Two-tier support scenes for all 35 pairs; three campfire beats per romance and oath

<!-- note:begin t-007 -->
Today each support has one scene and each companion has blurb, secret and heart lines.
Write a second support tier and a three-beat arc per romanceable preset, keeping the
romance setting able to hide every romance beat.

Art-first playable support and relationship progression implemented on worker/deepheart-t-007-camp-stories-d4a2. 35 distinct sequel scenes, second support tier earned after trust at a subsequent campfire (with a stronger real combat bonus), two personal conversations before a third commitment beat, platonic oath route when romance is off, hidden first-time relationship labels, anti-skip validation, old-save compatibility, UI tier labels, and regression tests. Await latest-head CI and PR merge. No new art jobs queued; existing approved portraits illustrate the camp scenes.

2026-11-25 PT reconciliation: #5658 merged d9c918f6; all eight recorded head workflow runs completed successfully, including Playbook Kit 45161520354 and Contract Tests 45161520305. All 35 sequel scenes and three-beat relationship progression delivered; art and full playtest QA remain separately tracked.
<!-- note:end t-007 -->

## t-008 — Room variety and balance from seeded sims

<!-- note:begin t-008 -->
More choice events and puzzle variants per layer; tune so auto-play survival stays
near 75-85% across party sizes and the Gilded threshold needs real greed.

Vertical-world and fairy-court setting implementation drafted: six human-faced deities, twelve kinship/affair/grudge relationships, six inhabited-community choice events, six deity encounters with visible seeded d20 negotiation, and a playable optional final court audience (bargain/expose/defy) layered over nine original endings. Court connections become a real unlockable scrapbook node-and-edge diagram. Kind Robots and Conductor branches are being reviewed and verified by CI; not complete until green and merged.

Kind Robots PR #5274 and Conductor PR #7522 have merged after full green CI. The twelve deathless human-faced fairy rulers, thirty-two relationship links, six populated strata events, seeded d20 nonviolent choices, optional fairy finales, and interactive scrapbook graph are implemented. All forty separate high-priority anthro style-test jobs are recorded DONE with art_image_id in the Conductor ledger (ArtJobs 69682-69721). Return t-008 to ready for the remaining original quantitative acceptance: verify the 75-85 percent survival target across party sizes and tune the Gilded ending threshold. Do not reopen or duplicate merged changes. Human style selection and the held 94-image repaint belong to the art review work, not a claim that images are approved.

Silas directed a difficult-but-possible moral roguelike, stat-relevant parties, and independent custom hero alongside 50 presets. Kind Robots PR #5306 implements a separate original hero slot, selectable class/identity/appearance, four stat points, seeded party-assisted checks, sacrifice costs before rolls, moral finale prerequisites, and regression tests. Conductor Design Brief/CONTROL direction PR follows. Awaiting tests/merge; task remains open for the original quantitative survival and greed tuning.

Shipped verified Deepheart roguelike direction in Conductor PR #7570 (71eb9105) and custom-hero/hard-won mercy/party d20 gameplay in Kind Robots PR #5306 (4f7d3484). All seven Kind Robots checks completed successful, including Playbook Kit, TypeScript, lint ratchet and four-shard contract tests. The custom hero is independent of fifty canonical presets and survives the existing save record; charitable options incur real up-front costs and Redemption requires two paid sacrifices alongside successful mercy. No new art jobs added. Remaining t-008 original balance work: targeted seeded simulations of 75-85 percent survival by party size/class, Gilded ending requiring real greed, and verification of compassionate non-holy paths. Remain ready rather than claiming the full playtest balance milestone done.

Kind Robots commit 330cc099 requires a recorded greedy choice as well as the existing 600 gold threshold for Gilded, adds regression coverage for both gates and non-holy Redemption, and directs the seeded ending trace toward greed. CI pending. Survival calibration by party size/class remains outstanding; return ready after this scoped fix merges.

Kind Robots #5845 merged e7893e29 after seven completed successful checks, including Playbook Kit 45719267042 and Contract Tests 45719266906. Gilded requires a greedy narrative choice and 600 gold; non-holy Redemption gate covered. Remaining scope is quantitative survival calibration by party size and class.

Previous Playbook Kit log 45730520383 proves 49/60 survival and all nine endings reachable. New app commit 1cee445b expands the suite with 300 seeded delves across all fifty presets, three party sizes and two trials per combination, reporting party size, hero role and joint rates. Retains the existing baseline. Await actual CI measurements and tune only if indicated; task not complete yet.

App PR #5864 merged 52d531ea; all seven CI workflows and branch janitor passed. Matrix survival 77/65/95 percent for party sizes 2/3/4. Return ready for remaining scaling calibration.

App commit 6e75e609 adjusts enemy HP and attack by original party size, preserves duo values, and adds a 300-run independent validation sample plus strict 75-85 percent acceptance on the original matrix. Await actual CI results, including all nine endings; do not close until verified.

Kind Robots #5871 merged 782b7336; all seven latest-head CI workflows passed. Playbook Kit 45741692123 job 139647991283 measured party 2/3/4 survival 77/81/80 percent (300 original runs) and 74/87/78 percent (300 independent runs, within 70-90 guard). Baseline 48/60, all nine endings reachable, 50 presets, 35 supports, 20 achievements. Earlier #5845 verified Gilded greed gate and secular Redemption. Original t-008 scope complete.
<!-- note:end t-008 -->

## t-009 — Account-backed save for signed-in players with local fallback

<!-- note:begin t-009 -->
Main-game standard item 3. Keep the versioned local record as the fallback.

App commit 1c38b4db implements explicit account backup/restore of autosave, three slots, and chronicle via a private revision-checked archive, retaining local saves. Added round-trip and invalid payload regressions; CI and authenticated live verification pending. No schema migration.

Kind Robots #5878 merged 90e8d8ae after all ten completed successful CI workflows, including Playbook Kit 45749360796 and Contract Tests 45749360778. Explicit revisioned account backup/restore of run slots and chronicle landed. Return ready for scrapbook/settings integration and live two-device verification.

App commit da815ccd includes the shared Kit scrapbook unlocks and settings in the account archive, restores only Deepheart's Kit record, preserves legacy archives without a Kit payload and protects unreadable local records. Added round-trip and invalid Kit data regressions. CI and authenticated two-device verification pending.

Kind Robots #5892 merged at 4a64c8bb; all seven latest-head CI workflows passed including Playbook Kit 45809076695 and Contract Tests 45809076749; branch janitor 45810888561 succeeded. Account slots, chronicle, scrapbook and settings implementation complete. Authenticated two-device verification remains in final t-013 QA.
<!-- note:end t-009 -->

## t-010 — Sound and music behind the kit sound setting

<!-- note:begin t-010 -->
Torchlit ambience per layer, combat stings, a campfire theme; respect the kit's
sound setting and reduced motion.

Kind Robots #5882 (778e4949) implements seven original synthesized themes and state-driven cues, gesture gating, shared kit sound/reduced-motion controls, tab visibility and cleanup, with loop/cue/lifecycle regressions. CI pending; actual browser playback unverified.

Kind Robots #5882 merged at 7975cce5; all seven latest-head workflows completed successfully, including Playbook Kit 45776917453 and Contract Tests 45776917406. Audio implementation and regression coverage complete. Actual browser playback remains unverified and belongs in final t-013 QA, not a separate subjective gate.
<!-- note:end t-010 -->

## t-011 — Art ledger: queue every brief auto_submit

<!-- note:begin t-011 -->
projects/deepheart/art/WRITTEN-BACKLOG-2026-11-16-KIT-DEEPHEART.yaml queues the 139
unpainted kit pictures (key art, 57 portraits, 41 romance plates, 9 ending plates, 31
scene/support plates) auto_submit at priority 1, from scripts/scan_written_art.py.
Still to queue: 3 faction emblems, 6 room plates (utils/deepheart/art.ts ROOM_ART) and
the 20 achievement badges (kind_robots scripts/generate_achievement_art.ts after the
catalog rows are seeded). Queued is not rendered: t-012 verifies delivery.

Deepheart foundation merged as Kind Robots #5257. The 139-item written art backlog exists, but t-011 remains unfinished: 3 faction emblems, 6 room plates and 20 achievement badges still need submission; queue completion cannot be inferred from prompt files.

Authored 29 remaining Deepheart asset prompts in worker/deepheart-t-011-missing-art-6b4278fa: 3 factions, 6 room plates and 20 achievements, sourced from the live Kind Robots catalog and art spec. The idempotent auto_submit queue will run after a green merge; review status pending verification of accepted ArtJob IDs.

Merged Conductor #7505 as fae31db; Auto Art Generate 43983771297 successfully submitted and checkpointed 29 unique Deepheart ArtJobs 69628-69656 in projects/deepheart/art/MISSING-ASSETS-2026-11-16.yaml (3 emblems, 6 rooms, 20 achievements). Previously queued original 139 jobs 69460-69598 are all DONE with ArtImage IDs. No duplicates. Submission is complete; t-012 now owns rendered media URL verification and wiring, including association of the badge ArtImages with live Achievement records.
<!-- note:end t-011 -->

## t-015 — Expand enemy roster to 40 distinct types and recalibrate seeded encounter variety

<!-- note:begin t-015 -->
Silas 2026-11-26 PT: double enemy variety so runs are not repetitive. Target twelve ordinary enemies per layer, three existing bosses and Mimic (40 total). Give newcomers distinctive names, silhouettes, traits and balanced stats. Prove each type is reachable in seeded combat, keep nonviolent routes and all nine endings, repeat the existing survival calibration. Preserve fixed-seed determinism.

App commit 72fd0bcd expands the three live encounter pools to twelve ordinary enemies each, preserves the three bosses and Mimic, and adds seeded door reachability tests for all 36 ordinary enemies. Existing survival and ending tests remain unchanged; CI results pending.

2026-11-26 PT: Kind Robots #5907 merged c23c16cd; seven latest-head workflows passed, including Playbook Kit 45902870505, TypeScript 45902870420 and branch janitor 45904314464. Forty enemy types, seeded reachability and existing survival/ending calibration shipped. Unlock t-016 for bestiary art.
<!-- note:end t-015 -->

## t-016 — Paint and integrate the full bestiary and three boss encounter plates

<!-- note:begin t-016 -->
Every one of the forty enemy types has unique Krea 2 artwork in target cards, including the three bosses and Mimic; reuse canon-compatible delivered assets. Each guardian also has an appropriate full-width battle plate. Record ArtJob and ArtImage IDs and verify final authenticated media URLs. No skull/crown glyphs as final combatants. Keep targeting, HP and statuses readable.

2026-11-26 PT: commit 93c0c8ce adds BESTIARY-2026-11-26.yaml, auto_submit Krea 2 priority 200, 36 ordinary portraits and three distinct guardian chamber scenes. Existing guardian and Mimic ArtJobs 69511-69513 and 69523 retained. Validated all 36 runtime keys and distinct prompt wording; CI and ArtJob receipts pending. Return ready after merge for delivery and integration.

2026-11-26 PT: Conductor #8080 merged 483c94a6 after four successful latest-head workflows. 39 private Krea 2 requests are on main with auto_submit enabled; no new ArtJob receipts yet verified. Resume delivery, curation, integration and URL checks, preserving existing guardian and Mimic assets.

Kind Robots commit 4f615697 integrates 18 DONE Krea 2 ledger receipts (jobs 77450-77467, ArtImages 280763-280780) into the private admin-only art registry. Verified unique IDs and enemy keys against runtime definitions. Actual authenticated image URLs and visual acceptance remain unverified; token absent and site DNS unavailable in runtime. Return ready after partial merge; remaining portraits and guardian plates pending. No duplicate jobs, no mature art changes.

Kind Robots #5934 merged 42076636; seven implementation workflows completed successfully. 18 ordinary portraits wired. Remaining 18 portraits and three guardian plates now have DONE receipts; integrate and test. Owner 2026-11-26 PT explicitly accepts completed render receipts as availability evidence; manual art approval is not a gate.

App head 6d2b5e4b maps the remaining 18 ordinary portraits and 3 guardian scenes from completed jobs 77468-77488 (ArtImages 280781-280801). Guardian battle stages use their own wide plates, separate from combat target portraits. Regression requires 40 distinct enemy art sources and three distinct guardian plates. All 39 new Krea 2 receipts plus four retained boss/Mimic portraits accounted for; owner-approved render-receipt acceptance applies. Close t-016 after green merge.

Kind Robots #5944 merged 4abdae6e, corrected head 045cd9b3: all seven implementation workflows and branch janitor completed successfully, including Playbook Kit 45939168471 and Contract Tests 45939168369. All 40 enemy target portraits and three dedicated guardian scenes wired and tested. Owner-approved render receipt acceptance applies. No manual art gate.
<!-- note:end t-016 -->

## t-017 — Distinct painted environments and significant encounters in live gameplay

<!-- note:begin t-017 -->
Show recognizable Ossuary Gate, Drowned Halls and Ember Deep landscapes during exploration and appropriate backgrounds during combat and room choices. Illustrate merchants, communities and significant authored non-court encounters, not merely six generic room types. Reuse canon-compatible existing artwork and queue only missing Krea 2 briefs; verify delivered URLs and responsive gameplay.

2026-11-26 PT: commit 4582e3fc commissions 15 missing non-court choice scenes in NONCOURT-ENCOUNTERS-2026-11-26.yaml, including all six community encounters. Existing six moment plates retained. Verified all 21 authored non-court event IDs against ledgers and checked prompt specificity (58+ unique words). CI, delivery and runtime bindings outstanding.

Conductor #8101 merged b5716014 after four completed successful workflows. Fifteen missing non-court scenes are on main with auto_submit enabled. Resume after receipt and visual verification, integrating all event-specific art. No delivered-image claim.

App head 7010d7cb maps all 15 new non-court DONE receipts (jobs 77489-77503, ArtImages 280802-280816), restores three existing moment mappings (jobs 69526,69527,69530), uses distinct authored encounter plates and layer-specific ordinary combat scenery. Regression asserts 21 distinct non-court event sources. Owner-approved receipt acceptance applies; manual visual checks are not a gate. CI pending; close t-017 only after green merge.

Kind Robots #5936 merged 14c55f7b after seven completed successful workflows, including Playbook Kit 45935725057 and TypeScript 45935725118. All 21 distinct non-court encounter plates wired and covered by regression; three layer landscapes used in exploration and ordinary combat. Owner-approved render-receipt acceptance applies. No manual art gate.
<!-- note:end t-017 -->

## t-012 — Every picture rendered, delivered, URL-verified and wired (set src / RENDERED_ART)

<!-- note:begin t-012 -->
Complete all rendered/delivered/wired art: Krea 2 normal anthropomorphic cartoon art; Furrytoon Mix XL v3 separate private adult-only romance unlocks, never public. Approved 94 normal and 41 mature jobs 69761–69895 have historical DONE records; #7564/#5303 accepted them via run 44256987440. #5641 references 122 approved normal assets; #5857 binds 12 court portraits; #5874 maps boss/artifact ArtImages 273855–273858, 273872–273873, 273875 (jobs 69511–69514, 69528–69529, 69531); #5895 maps badge jobs 69637–69656. #5902 merged 2478093b with all checks green, boss/Mimic and layer art wired. Actual authenticated delivery, visual curation, all intended surfaces and mature-unlock/privacy enforcement remain unverified. Coordinate t-016 bestiary/boss plates, t-017 environments and encounters, t-018 scrapbook/relationship art; don't duplicate pending jobs or assume art accepted by old references. Preserve organically earned knowledge and save gates. Review actual ledgers and media before claiming done. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-012.

App head bb973f1a restores three completed scrapbook receipts (jobs 69533-69535, ArtImages 273877-273879) for duo and guardian victories; adds all-ending and cast art coverage assertions. Full-party historical job 69532 explicitly depicts dwarf/elf rather than current animal-folk canon; held out pending suitable replacement. No duplicate jobs or mature asset changes. Return ready after partial merge; support art and remaining canon/gate reconciliation still outstanding.

Kind Robots #5952 merged a07a0156; all seven exact-head workflows and branch janitor green. Three scrapbook plates restored; all cast and distinct ending art assertions passed. Remaining full-party canon repaint and support art reconciliation outstanding.

Conductor commit c89b27b3 commissions one private Krea 2 Four at the Stair repaint using the current animal-folk spec and the unchanged moment:full-party node. All ten existing art ledgers checked; only legacy job 69532 / ArtImage 273876 depicts the obsolete dwarf/elf group. No duplicate pending replacement. After merge return ready pending job receipt, integration and delivery verification.

Conductor #8123 merged 2d8b21e4; all four exact-head workflows passed. Canon full-party repaint brief is on main; no ArtJob receipt yet. Return ready for integration and actual delivery verification.

Kind Robots head a2d4aaf2 adds opt-in authenticated media audit for all mapped normal ArtImages, anonymous route and direct-path rejection, same-origin redirects and image signatures, plus six mocked regression cases in existing Deepheart CI suite. No new art jobs, no live media request (token missing and DNS unavailable). Full-party job 77563 remains PENDING. Return ready after green merge, not done; actual delivery and curation remain outstanding.

Kind Robots #5977 merged 286ac884; seven exact-head implementation workflows passed on f16d7a2f (Playbook Kit run 45976884012). Branch janitor run 45981473535 was cancelled. Full-party job 77563 remains PENDING. Actual live media verification remains unavailable (token absent, curl DNS failure). Return ready for delivery and curation, not done.

Full-party Krea 2 job 77563 now DONE in FULL-PARTY-REPAINT-2026-11-26.yaml, ArtImage 280883. Kind Robots commit bb1ca511 maps the original moment:full-party slot to that ID, excludes obsolete 273876, and asserts distinct nonempty sources for every scrapbook moment. No new art jobs or save changes. Return ready after green merge if live authenticated delivery, visual curation, or private romance verification remains incomplete.

Kind Robots #5984 merged fd7c854e after all seven implementation workflows and branch janitor passed (Playbook Kit 45985738848). All 95 distinct scrapbook art sources pass coverage; full-party job 77563 / ArtImage 280883 wired. Return ready solely for actual delivery, visual curation and remaining maturity verification.

Kind Robots commit 384ee946 adds a read-only Deepheart Live Media Audit workflow, restricted to trusted main, with existing CI API authentication scoped to the audit step and fixed production origin. Automatically runs after relevant main changes; no new credentials or production writes. Live audit still needs successful execution and pixel/maturity curation before closure.

Kind Robots #5987 merged e19b17ce. Main-only media audit is integrated; live run evidence is still unavailable through the PR-only workflow listing. Return ready for delivery and curation, not done.

Live audit closes delivery: Deepheart Live Media Audit run 46021674043 on main e19b17ce
verified 257/257 mapped normal ArtImages (anonymous route 404, admin-authenticated
delivery, same-origin redirect, anonymous direct path denied, valid image signatures).
Route rejects isMature images and the registry asserts no private/after-hours keys, so
mature art stays out of normal surfaces. Per main-game-standard item 10, visual curation
is not a closure blocker. Pre-anthro ending plates 273934-273942 are re-commissioned
under t-018 (ENDING-PLATES-ANTHRO-2026-11-27.yaml).
<!-- note:end t-012 -->

## t-014 — Playtest graduation: readiness gate, status playtest at normal priority, flag the hub

<!-- note:begin t-014 -->
Silas, 2026-11-16 PT: once complete including art, mark ready for human testing and
swap to playtest with normal priority. Follow docs/agents/hourly-playtest-advancement.md
"Graduation". Public /play release stays a separate human gate.

Silas, 2026-11-27 PT: "Once the art is done, we are done." t-013 is cancelled as the same
post-human-gate playtest requirement; this task now waits only on t-018 (nine ending
plates, ENDING-PLATES-ANTHRO-2026-11-27.yaml). When t-018 closes, graduate immediately.

Graduated per Silas 2026-11-27 PT (art done = done): project-overrides deepheart status
playtest, priority normal. sync-playtest-master-issues flags and closes kind_robots#5256
as completed. Public /play release and creative signoff remain separate human gates.
<!-- note:end t-014 -->

## t-018 — Complete canon-consistent scrapbook, support scenes and relationship art

<!-- note:begin t-018 -->
Audit every authored scrapbook moment and ending, including all support pairs, romance and artifacts. Replace incompatible humanoid art with approved anthro canon where needed. Preserve earned-only discovery and existing maturity gates. Verify distinct delivered artwork on every required scrapbook entry. No publication or new subjective gate.

Commit 4a6e8dcf adds private auto-submit Krea 2 ledger for all 35 canonical support pairs: 12 pre-anthro replacements and 23 new support moments, with stable sorted pair IDs. Exact roster coverage and no duplicate accepted anthro requests; 56+ own words per prompt. Return ready after merge for delivery, missing scrapbook unlock wiring, and remaining endings/artifacts audit.

Conductor #8103 merged c2f606ed after four successful workflows. All 35 support art requests are on main. Resume runtime scrapbook mapping, render receipts, curation and ending audit.

Kind Robots commit 97651cd1 adds the 23 missing support unlock mappings and scrapbook entries, preserves all 12 existing IDs, applies romance visibility to lovers/exes, and adds earned-discovery regression tests for every pair. Art delivery and final ending/artifact curation remain outstanding; return ready after merge.

Kind Robots #5921 merged 288fcb85; exact PR head e3517e0a has seven completed successful implementation workflows plus successful branch janitor. All 35 support unlock mappings are integrated, with original IDs preserved. Art delivery, curation and ending/artifact audit remain outstanding. Return ready, not done.

App commit 31ca132c maps four completed support art receipts (jobs 77507-77510; ArtImages 280822-280825). All keys match existing authored scrapbook entries; checked distinct IDs and absence of collisions. Preserve earned discovery and maturity filters. Remaining 31 renders pending; return ready after green merge.

Kind Robots #5956 merged ffa95400; all seven exact-head workflows and branch janitor completed successfully. Four completed support illustrations wired (jobs 77507-77510, ArtImages 280822-280825). Return ready for remaining renders and curation; no new art jobs.

App commit 44dbb433 wires 25 additional DONE support receipts (jobs 77511-77535, ArtImages 280826-280850), making 29 of 35 support plates mapped. Checked all IDs against authored scrapbook and engine, no duplicates or collisions. Six render receipts pending; authenticated media and visual curation not verified. Return ready after green merge, not done.

Kind Robots #5966 merged 26d4cad6. All seven exact-head implementation workflows and branch janitor passed. Twenty-five additional support plates mapped; 29 of 35 total. Jobs 77536-77541 remain pending in the ledger. Return ready for remaining receipts and authenticated visual/media verification.

App commit b8ec8df1 keeps earned support paintings visible for successful second-tier campfire conversations, while rejected or stale actions clear presentation and cannot reveal art. Added regression assertions for first and second tiers, romance-off refusal, stale action, and unchanged earned moment list. Return ready after merge for six remaining render receipts and delivery checks.

Kind Robots #5970 merged 9421f42a; seven exact-head workflows and branch janitor green. Both support tiers now use earned paintings; refused/stale actions reveal none. All 35 support jobs now have DONE receipts, six remaining mappings (jobs 77536-77541, ArtImages 280852-280857). Return ready for final wiring and delivery verification.

Kind Robots commit 0fe7dd08 maps final six DONE support receipts (jobs 77536-77541, ArtImages 280852-280857). All 35 support mappings are distinct and agree with authored scene IDs. Added assertions requiring all 35 painted support scenes and matching scrapbook sources. Authenticated media and visual verification remain outstanding; reconcile after green merge.

Kind Robots #5973 merged 8cbc9996 after all seven exact-head workflows passed. All 35 support paintings now wired and regression-tested. Remaining authenticated media and visual curation checks are not yet verified.

Kind Robots head 3c637aff stops locked Deepheart scrapbook and ending tiles from loading their actual paintings; uses the existing key-art cover until earned. Added regression coverage for every authored moment and ending, preserves other games and existing romance settings and saves. Live authenticated delivery/visual curation still outstanding. Return ready after green merge, not done.

Kind Robots #5979 merged 875b552f; all seven exact-head implementation workflows and branch janitor succeeded (Playbook Kit 45981967934). Locked artwork no longer loads before earned discovery. Return ready for actual authenticated delivery and visual curation.

Ending audit: all nine wired ending plates (jobs 69590-69598, ArtImages 273934-273942)
are original pre-anthro kit renders, which DESIGN-BRIEF rejects as final art. Commit
3c69399 adds ENDING-PLATES-ANTHRO-2026-11-27.yaml: nine private auto-submit Krea 2
briefs on the original ending:* nodes, current animal-folk delvers matching moment:full-
party, Aldric as an elderly moose, undead kept as monsters. Live prompt contract 9/9.
All 35 support plates and the full-party repaint are wired and live-verified (run
46021674043, 257/257). Return ready after merge: map the nine ending receipts in
renderedArt.ts, replacing 273934-273942, then close.

Ending repaint delivered: Krea 2 jobs 77602-77610 DONE, ArtImages 280939-280947
(private, not mature, authenticated webp delivery verified). Kind Robots #6018 maps all
nine ending:* keys, replacing pre-anthro 273934-273942, and asserts no ending uses a
pre-anthro plate. All 35 support plates, full-party repaint and scrapbook moments
already wired and live-verified. Minor nit, not a gate: one queue figure in the Gilded
plate reads as human.
<!-- note:end t-018 -->

## t-021 — Deterministic deckbuilding and per-copy three-tier evolution engine

<!-- note:begin t-021 -->
Pure card family/instance types, draw/discard/shuffle, actions/buys, typed effects, XP upgrades and card conservation. Build tests for all zones, duplicate prevention, caps and replay; retain original engine/saves.

Authored independent shared card primitives for competitive and Solo Delve, three-tier per-copy XP evolution in all active zones, deterministic shuffle, immutable action/attack/guard/buy accounting, stable instance IDs and conservation, removal tombstones, JSON save/replay, resource and deck caps. Tests wired to Deepheart CI; branch worker/deepheart-t-021-82c9e5af at dea1ce55. CI pending. Actual authored families, enemy/market rules and solo mode are subsequent tasks. Classic Solo unchanged.

Reviewed and squash-merged silasfelinus/kind_robots#6557 at expected head 48fb4b2049a7d52bd2fa68fc1471e30a63275cb6 as a2f21a36e348fb6503563553086c815805ac6997. All latest-head checks completed successfully (TypeScript, contract shards 1-4, verifiers, verify, Prettier, production image build). Scoped four-file diff: separate deckEngine primitives (families/instances, three tiers, seeded shuffle, zones, play/fight/buy/reward, per-copy XP evolution, removal tombstones, caps, immutable validated transitions), dedicated verifier wired into test:deepheart, short doc. Classic Solo untouched. Authored card families, enemy/market rules and mode wiring remain the subsequent tasks.
<!-- note:end t-021 -->

## t-022 — Competitive dungeon delve rules, seeded market, monsters and CPU

<!-- note:begin t-022 -->
Build a complete 2–4 seat CPU/hotseat match: play/draw/fight/buy, shared market, depth and bosses, loot/XP scoring, wounds and fair end rules. Use prototype content floor and simulate viable strategies.

Authored competitive shared MatchRules adapter with six hero starts, 24 card families and 72 tier faces, twelve monsters, three bosses, eight rooms, seeded finite market, three depth bands, rotating initiative, loot/XP scoring, wounds, evolution and CPU. Added 36 full seeded mixed-seat replay tests to test:deepheart. Branch worker/deepheart-t-022-351d9a7c at 39ce55ec. CI pending; balance and art delivery remain later scope, Classic Solo unchanged.

Verified KR PR #6561 merged and all 11 latest-head implementation workflows completed successfully; branch janitor succeeded. Scoped rules and regression suite landed. Final art, balance, UI and transport remain separate tasks.
<!-- note:end t-022 -->

## t-023 — Solo Delve roguelike run using shared evolving cards

<!-- note:begin t-023 -->
Separate branch-based solo run with enemy intents, HP/guard, rewards, shop, card removal/upgrades, camps and bosses. Versioned save/resume and seeded CPU adversarial playthrough, no change to Classic Solo.

Authored separate Solo Delve engine using shared catalog and deck primitives. Three layers, 15 branching stops, persistent HP, energy, enemy intent, combat rewards, shops, removal, camp evolution, puzzle/treasure and relics. Added 60 seeded complete CPU/reckless replay traces and versioned local snapshot restore tests to test:deepheart. Branch worker/deepheart-t-023-fc29a471 at 7015deb5. CI pending; illustrated UI, account save wiring and final art/balance remain subsequent work.

KR #6567 merged 4e7b96af77a13e65f82b88a4eca13cf0bafd752c; all eleven exact-head workflows passed, including seeded Solo Delve engine and replay/save tests. UI/account integration and art remain separate.
<!-- note:end t-023 -->

## t-020 — Shared multiplayer contract adoption and card engine reuse audit

<!-- note:begin t-020 -->
Audit current Deepheart types, engine, roster and art; coordinate with game-of-captains/t-050 and adopt its actual shared interface. Define Deepheart adapter boundary, content IDs and compatibility; no second multiplayer service. Can audit before shared PR, but do not mark done until actual interface verified.

Audited actual merged shared MatchRules adapter and trusted server registry (KR #6606 and #6613, completed green). Verified competitive/solo deck primitive reuse, version boundaries and catalog IDs, separate Classic Solo saves. Added regression coverage for version rejection, mixed human/CPU draft across serialized snapshots, private collections and replay plus adapter documentation. KR branch worker/deepheart-t-020-7fc31da2 at a7de9d9d; CI pending. Complete t-020 only after verified merge; live transport QA remains t-025.

KR #6636 merged bb2ef6e790a34ad678baee475b15de81ddd0b918 after eight exact-head workflows passed. Actual merged shared MatchRules adapter, registry, card reuse and compatibility verified, with mixed-seat serialized resume, private projection and replay regression coverage. Live transport and viewport QA remain separate t-025/t-024.

KR #6636 merged bb2ef6e790a34ad678baee475b15de81ddd0b918 after all eight latest-head PR workflows passed on bbabd725. Actual shared adapter and transport adoption verified against merged #6606/#6613 and existing green Playbook Kit evidence. New adapter regression source and version boundary audit landed; the test-only PR did not trigger Playbook Kit, addressed by #6644's workflow filter. Live HTTP/DB integration and viewport verification remain t-025/t-024, not this audit.
<!-- note:end t-020 -->

## t-019 — Add daily, weekly and evergreen quests through the shared quest board

<!-- note:begin t-019 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game already keeps an account save through its own route, so the shared save does not apply; moving that route onto server/utils/gameSaves.ts is optional tidy-up, not part of this task. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, make sure the quest progress key is carried by the game's account save, mount the board on the front screen and add the game to verifyQuests.

Partial increment: 13 Classic Solo quests (4 daily, 4 weekly, 5 evergreen), registered shared book, action-delta counters and optional backward-compatible quest payload in account archive. Shared quest verification covers registry, metric names and snapshot/restore wiring. KR branch worker/deepheart-t-019-49f2c7d1 at fd74f7db; CI pending. Front-screen board deliberately deferred to avoid conflict with open KR #6621; new-mode metrics and UI/QA remain. Return ready after verified merge, not done.

KR #6630 merged 4436f25fb0ce2d8a1da92518ab17b24f7a796319 after nine exact-head workflows passed. Shared Classic Solo quest progress and optional account archive integration delivered; title-screen quest board, new-mode metrics and QA remain.

Partial increment: title-screen Quests button opens Lantern Ledger with shared kr-quest-board, native accessible bounded dialog, explicit Close/Escape and internal scrolling only. Existing 13 Classic Solo quests and claimable stars now reachable; static wiring assertions added to verifyQuests. Minimal independent title insertion avoids online draft overlap. KR branch worker/deepheart-t-019-90d3af61 at fc18a8d1; CI and real viewport QA pending. Return ready after verified merge; new-mode quest coverage remains.

Kind Robots #6648 merged as e96c6332818598283ab697e72241bb9fcab731d2; all 9 PR workflows passed on 5df6e6118e3d4029ecfed450fe74436eb1df2d9d. Classic Solo quest board is reachable from the title screen. New-mode quests and rendered viewport QA remain.

Partial increment: six new quests for Solo Delve and Versus CPU, persisted forward-transition fight/victory/completion counters, no duplicate credit on unchanged saves/replay/resume, and shared quest board copy update. Existing 13 quests preserved. KR branch worker/deepheart-t-019-5c71b8f2 at 265b86a6. CI pending. Online match quest attribution and rendered QA remain; return ready after verified merge.

Kind Robots #6663 merged as 2660650e754c4956ca0298399df67554a6dcac6d after all 9 final-head workflows passed. Solo Delve and Versus CPU quest credit landed. Online attribution and rendered QA remain.

Added two evergreen online quests, authenticated completed-match outcome summaries and once-only persisted receipt accounting when the Lantern Ledger opens. Historical wins never credit today's/this week's counters. Receipts survive shared quest snapshots, account archive restore and cadence rolls; no claim for resignations. Tests cover loss, win, repeat and day roll. KR branch worker/deepheart-t-019-98d4c7a2 at 14bce2d1. CI pending; recent 100-match inbox and device/account archive scope are intentional limitations. After verified merge, evaluate t-019 completion against original scope and rendered ledger check.

Kind Robots #6685 merged ad090010a58f6730f6b1979e719106eaf5b5bd5a. All twelve exact-head workflows passed on d31f55c7. All four modes now have quest credit and 21 quests. Remaining rendered ledger verification; return ready. Branch ref verified deleted.

Final acceptance increment: extend existing Chromium matrix with real Lantern Ledger, shared quest board/store and receipt validation. Exercise opening, claiming, Escape/close, repeated sync and browser reload at 390/768/1440/1920; confirm three wins count once, resignation ignored, no historical daily credit, and stars persist. Auth and server responses are isolated fixtures. KR branch worker/deepheart-t-019-2c761eaf at c4088012. After verified green merge close t-019; broader live account and production art QA remains t-027.

KR #6696 merged 5a206aba6df6b1af3dc3c92241bb396c6e04337d after all nine exact-head workflows passed on 9c26b664. Chromium job 146230398816 verified four viewport sizes, claim/reload, receipt deduplication and screenshots artifact 16006443761. All original quest requirements delivered: 6 daily, 6 weekly, 9 evergreen, real action counters, shared account archive, title-screen board and verifyQuests. Close t-019. Broader live production QA remains t-027.
<!-- note:end t-019 -->

## t-024 — Illustrated launcher, deckbuilding table, solo board and admin deck review

<!-- note:begin t-024 -->
First playable board must be a polished art-led viewport experience with delivered art, no web-app or SVG art, no clipped cards or controls.
Build full-screen art-first Classic Solo, Solo Delve, CPU versus, Online and menu; playable hand, market, enemies, depth and opponents, card details and tier previews. Admin content/art review; no placeholder sets in final.

Partial increment: new illustrated local mode board connects Solo Delve and CPU match engines to the existing title menu, phase-specific choices, hero/monster/room art, card tier inspection, separate local saves and CPU replay. Bound first three completed strike tier ArtImages 286529–286531 through existing public non-mature allowlist; other renders explicitly pending. Branch worker/deepheart-t-024-e70dbf39 at be2d333a. CI and visual verification pending; remaining art binding, online mode, admin review, account backup and parity features require further work. Return t-024 ready after verified merge, not done.

Partial merged: kind_robots#6588 squash 7dcb786a0a5c5843b4e727b8467679323d83495f after all latest-head checks on b62e5d9c passed. Illustrated local Solo Delve and CPU versus board with first three strike tier art bindings. Remaining art binding, online mode, admin review, account backup, parity and rendered viewport verification remain.

Partial increment: integrated Online Delve launcher, accepted-friend/CPU invitations, inbox, accept/start/resume/resign/rematch and shared illustrated board with server-owned legal actions. Added reusable online client with account scoping, stale-response suppression and command idempotency. Branch worker/deepheart-t-024-c13a8b72 at dc6b0355. CI and browser verification pending; full visual recap, actual two-account testing, admin review and viewport QA remain. Return ready after verified merge, not done.

Kind Robots #6621 merged as 3d9290ab6898c3c06a60b01e08ded2143825be82 after all 11 final-head workflows passed. Online inbox, board and recap landed. Four viewport Chromium acceptance passed; live two-account auth, production art and broader board/admin polish remain.

Added title-linked administrator-only deck review for 24 families, side-by-side tiers, type and visit review filters, general and per-family notes, private validated Conductor Todo submission and receipt. KR branch worker/deepheart-t-024-7d3b91c2 at 6ad3d848. CI and rendered QA pending; review tracking is visit-local. Return ready after verified merge; remaining account backup and broader viewport/art delivery acceptance.

KR #6688 merged 4ad199a16adcf34f8f676e794c3cbc06a03345f1 after all twelve final-head workflows passed on 59ee50d7. Admin deck review and private Conductor feedback are on main. Account backup and broader visual/art delivery verification remain.

Added optional Solo Delve and local CPU state to existing account archive. Preserve omitted legacy fields, validate solo state, rebuild both CPU versions from bounded event history, reject foreign owners and online records at authenticated GET/PUT and client. Restore does not award quest credit. Regression coverage for legacy archive, both catalogs, ownership and tampered snapshot/revision. KR branch worker/deepheart-t-024-5b981c3e at 3b0ab7d5. CI pending; remaining rendered interface and production art acceptance.

KR #6699 merged 31b0ec8bcc377699dbf3057aa21f5af689b0c43f after all 13 final-head workflows on 6ce9fe24 passed. Chromium run 47705240277 passed actual title, solo and CPU resume, online board, ledger and admin review across four viewport sizes (artifact 16010981948); #6688 delivered admin feedback. #6706 merged bd0f2c07d2fd446070076dca14b80b7744fa221c, live media run 47709381848/job 146271340191 verified 331/331 public images and 2/2 excluded IDs denied. Branch refs deleted. Original illustrated interface and admin review acceptance satisfied, new-mode archive delivered. Close t-024; live two-account integration belongs to t-025 and final integrated production playtest QA to t-027.
<!-- note:end t-024 -->

## t-025 — Deepheart online integration via shared match service

<!-- note:begin t-025 -->
Verify any valid mixed human/CPU seating asynchronously, CPU progression while humans offline, durable action resume, turn inbox and visual recap; no simultaneous human presence.
Use game-of-captains/t-053 shared online service once merged; if pending, wait on that dependency and work independent tasks, do not implement duplicate. Validate invite/resume/rematch, hidden hands and markets, revisions, CPU parity and two authenticated players.

Extended actual authenticated HTTP + migrated disposable MariaDB integration test to finish Deepheart 2/3/4-seat matches with two independent authenticated fixture users, CPU recovery after interrupted persisted draft, idempotency, revision conflicts, hidden opponent hands/queues, deterministic replay, inbox outcome credit and rematch. KR branch worker/deepheart-t-025-3f8a71c2 at f3abacc8. CI pending. Existing browser recap acceptance already green. If exact-head CI and merge pass, close t-025; live production human playtest remains t-027.

KR #6713 merged 27baf686288862f72d49d2779b7b85635ab6b91d after all nine exact-head checks on 6f830eec passed. Shared Online Match Database run 47713221572/job 146283625859 confirms complete 2/3/4-seat authenticated Deepheart games, CPU recovery, replay, private hands, revision/idempotency, quest outcomes and rematch on disposable MariaDB. Existing Chromium recap and inbox coverage green. Close t-025; production integrated handoff remains t-027.
<!-- note:end t-025 -->

## t-026 — Expand card families, hero/bestiary content, art and balance

<!-- note:begin t-026 -->
Broaden seeded market, hero options, monsters, events and evolution effects with existing roster and forty-enemy bestiary. Render missing card tiers, backs, boss/room images; verify in-game delivery. Test infinite loops, runaway economy, card conservation, seed variety and fair scoring.

Partial increment: authored all 72 unique card tier prompts against merged runtime catalog plus two distinct deck backs in private auto-submit ledger DELVE-CARD-FACES-2026-12-05.yaml. Prompt specificity audit passed locally in connector JavaScript, no jobs claimed. Recorded owner directive to keep issue #5256 open until t-027. Branch worker/deepheart-t-026-914baf32 at 7bcf0b59. CI pending. After merge return t-026 ready for render receipts, actual delivery/binding, expansion and balance; do not close on prompt submission alone.

Conductor #8461 merged 8711850bd7332ad92dcd4f6444c4c7244bc2f583 with all three checks passing. 74 private art requests authored; render receipts, delivery, runtime binding, expanded content and balance remain.

Partial increment: all 74 completed unique art receipts verified in ledger (ArtJobs 81255–81328), mapped to existing guarded runtime delivery; all 72 tier faces and two deck backs, player reverse used in deck inspection. Catalog tests cover 74 distinct mappings, non-mature/active guards and prototype cast/bestiary art references. KR branch worker/deepheart-t-026-3e1b7a9c at b4dca82c. CI and actual browser delivery verification pending; encounter back use, expansion, balance and visual QA remain. Return task ready after verified merge, not done.

KR #6602 merged 91bd5f0ce8750f16b308cb7e326ac411c6a38d71; all nine exact-head workflows passed on da6394ede8bf5c000b8b162780a27a4f818c6c5b. All 74 art bindings landed; remaining encounter reverse usage, visual delivery, expansion and balance.

Partial increment: double Solo Delve hero roster from 6 to 12, with distinct ten-card decks and six existing non-mature cast paintings. Competitive-1 explicitly retains original six heroes in original order for seed/replay compatibility; existing solo hero starters unchanged. Current solo picker already reads expanded catalog. Added 72-run trace coverage and economy/conservation checks. KR branch worker/deepheart-t-026-a7c492e1 at 314b3ede. CI and browser QA pending. Return ready after verified merge; further competitive expansion, content, art and balance remain.

Kind Robots #6644 merged as 4453fd8ac1bd737c18a9c77dad78feab5abf4a13 after all nine PR workflows passed on 6b43c1e81ad0806bda000a4d764e0367ac3bd657. Solo Delve now has twelve heroes and 39 monsters with expanded economy regression coverage. Competitive content and remaining art, cards and balance stay in scope.

Partial increment: new server-created competitive online matches select delve-competitive-2, 12 heroes and 39 existing illustrated monsters. Shared resolver dispatches saved content version, preserving legacy delve-1. Added 12 expanded 2-4 seat simulations and compatibility assertions alongside 36 legacy traces. KR branch worker/deepheart-t-026-c58ab731 at b6164eef. CI pending; local CPU content resolver, card/encounter expansion and rendered QA remain. Return ready after verified merge.

Kind Robots #6673 merged as b412cb42688376feb00c72b04aaa0f4a7703a254 after all eleven final-head workflows passed. Competitive online hero and monster pools are versioned for deterministic replay. Local CPU migration, remaining cards/events and rendered acceptance remain.

Partial increment: local Versus CPU new matches select expanded 12-hero/39-monster catalog, saved matches select exact rules/content for replay, board, legal moves and CPU actions. Added resolver compatibility regression. KR branch worker/deepheart-t-026-6e2c4b91 at 693950e3. CI pending; additional cards/events and rendered acceptance remain. Return ready after verified merge.

Kind Robots #6678 merged a6dbe1f64a6407042a5cacabed99f84e4f4657ca. All eleven exact-head workflows passed on 5c2decef, including Chromium. Expanded local CPU matches now use the same content as online; old saves preserved. Further cards/events and delivery checks remain. Branch ref verified deleted.

Existing live media audit run 47575161844 failed because it expected authenticated-only art after the approved normal artwork became public; new deck art returned 404 at that time. Corrected audit to verify actual anonymous binary/redirect delivery for all mapped images and explicit 404 for excluded mature/unapproved IDs. No secrets needed, bounded rollout probe before full live audit. Mock tests enforce image signatures, missing delivery, same-origin redirects and excluded IDs. KR branch worker/deepheart-t-026-0d7a19e4 at ed631130; CI and post-merge live media audit pending. Return ready if content/acceptance remains.

KR #6706 merged bd0f2c07d2fd446070076dca14b80b7744fa221c after nine successful workflows and fifteen green or legitimately skipped checks. Public media audit corrected to validate anonymous image delivery and excluded-ID denial. Post-merge live audit, further cards/events and rendered acceptance remain. Return ready.

Final catalog expansion: 27 families (81 faces), 23 market families, 14 competitive encounters; nine new tier faces and six event scenes intentionally reuse existing delivered bestiary/classic illustrations. New competitive-3 and solo-3 content versions retain both previous versions' pools and replays. Added 18 full seeded competitive simulations, economy/conservation and winner/room/market variety assertions; existing solo traces and art guard checks updated. Live media audit 47709381848 verified 331/331 public images and 2/2 excluded IDs denied. KR branch worker/deepheart-t-026-4a3e71c9 at 4d49b24f. Fresh CI pending; close t-026 after successful acceptance and merge if no additional issue is found.

KR #6715 merged 399b755bdb0051482e14a148c98a0eb3ff3d93c3 after all twelve exact-head workflows passed on 36501a08; branch janitor succeeded. Delivered 27 families, 81 faces, 23 market families, 14 encounters, 12 heroes and 39 monsters with preserved prior catalog versions. Playbook Kit run 47714407211 verified 66 competitive and 78 solo complete traces, conservation and variety. Browser and authenticated MariaDB acceptance passed. Live public art audit 47709381848 verified 331/331 mapped images and 2/2 excluded IDs; expanded catalog reuses verified illustrations. Close t-026; final integrated handoff remains t-027.
<!-- note:end t-026 -->

## t-027 — Deepheart new-mode playtest handoff

<!-- note:begin t-027 -->
Require asynchronous mixed-seat tests and art-first viewport verification before playtest.
Verify Classic Solo save compatibility, competitive CPU/human game and solo run, quests, achievements, sound, tutorials, resume and viewport layout. Return to playtest/normal and close master issue only after all production/QA tasks complete.

New mode audit found title music continued through new modes and no contextual guide. Integrated public board/solo mood and action cues into existing shared sound controller, added native modal mode-specific help, pure cue assertions and Chromium help open/close acceptance. KR branch worker/deepheart-t-027-a4f98c61 at 6404daa4. CI pending. Final handoff must confirm all checks, production deployment, achievements and tutorial/save compatibility; do not close master issue before acceptance.

KR #6720 merged 582ff7121679882bf26c888635e291703d0e2a33 after all ten final-head checks on a948ce1c passed. New mode audio and contextual guides landed. Final review identified Classic Solo's 20 achievements are covered but new modes have no dedicated victory achievements. Return ready for that small integration, production deploy verification and final closure.

Added dedicated Solo Delve, Versus CPU and Online Delve victory achievements through the existing site reward path, using forward local quest deltas and authenticated completed-match outcome credit. Three existing verified illustrations reused as curated badge art, 23 achievements total; tests cover catalog/art/rule matching and no award on losses or invalid deltas. KR branch worker/deepheart-t-027-86a2d14c at 4ba29d20. Fresh CI pending. After merge verify catalog maintenance and final deploy, then complete handoff and master issue/lifecycle.

Final KR #6727 merged c529ed4dd0035b28e428c99aae478849ba1b0f6b after all ten final-head workflows on 10ba997c passed; janitor succeeded. All five post-merge workflows passed. Catalog maintenance 47730112008/job 146337288103 explicitly reconciled all three new victory achievements; production container publish 47730111913 succeeded; live media 47730111962/job 146337287769 verified 334/334 public mappings and 2/2 excluded IDs denied. #6720 sound/help acceptance green, 60 Classic traces all nine endings reachable, 66 competitive/78 solo traces, real authenticated 2/3/4-seat disposable MariaDB completion, account archives, quests and four viewport acceptance verified. Ready for human playtesting, not a claim of human playtest completion. Set project playtest/normal and close #5256 per owner direction.
<!-- note:end t-027 -->

## t-029 — Crew of two: draft two delvers, five role-shaped starter cards each, as the 10-card starting deck

<!-- note:begin t-029 -->
Replace the single-hero 10-card starter (today 3 strike, 2 ward, 3 coin plus two cards, so delvers differ by two cards) with a two-delver crew draft; each delver contributes five cards shaped by role with one signature card. New content version; keep old versions replayable. CPU drafts legally; Versus delvers stay unique. Draft screen shows each delver's five cards, faces uncropped. Rules: MULTIPLAYER-BRIEF.md "Owner direction: one coherent delve".
Done 2026-12-07: kind_robots#6738 merged (c93636fa). Versus content delve-competitive-4: snake draft of two unique delvers per seat; each of 12 delvers brings four role-shaped cards plus a signature card (existing art); older content versions replay unchanged; CPU drafts legally, preferring a partner of a different role; draft cards list the delver's five cards. Solo Delve unchanged (t-031).
<!-- note:end t-029 -->

## t-028 — Minimal front door: title art header, Versus / Solo Delve / Collections, admin hub, working Forget progress

<!-- note:begin t-028 -->
Silas 2026-12-06 PT opening-screen notes. KR #6737: header wordmark (titleArt) opens nav, settings gear in header tools, Playbook Kit minimal-chrome (no Classic meters or pane tabs), title is Versus / Solo Delve / Collections, Versus seat screen merges CPU and online, Collections screen, admin-only hub (deck review, art bible, art slots, art queue, retired Classic), Forget progress clears chronicle/slots/mode saves, delver portraits crop to the face. Close after verified merge.
KR #6737 merged bdf82f9c0b8256d087d8491e59a9fb4fd095b190 with auto-merge after required checks. Solo Delve then left the title per Silas 2026-12-07 (t-035).
<!-- note:end t-028 -->

## t-034 — Silas: confirm or redirect the one-loop rules

<!-- note:begin t-034 -->
FOR SILAS: soft checkpoint, nothing is blocked on it. Three calls in MULTIPLAYER-BRIEF.md "Owner direction: one coherent delve": (1) Solo Delve becomes the same table with no rivals, replacing the Slay the Spire route; (2) XP is dropped and evolving a card is bought with gold; (3) renown is kept as tokens, not deck-clogging cards. t-029 and t-030 proceed meanwhile.
Gate re-triage 2026-12-07: re-checked MULTIPLAYER-BRIEF.md one-coherent-delve rules (crew of two, gold-bought evolution, renown tokens). Proposal is written and reversible, posed 2026-12-06, so the 7-day default-recommendation window has not elapsed; t-029 is ready and proceeds meanwhile. If no answer by 2026-12-13, adopt the proposal and return this to done.
Answered by Silas in session 2026-12-07 PT: (1) no Solo on the same table; kill Solo Delve, single matches only for now; (2) drop XP; (3) renown comes from cards you gain and keep, and those cards must also do something when played: a defeated monster adds a card worth renown with a play benefit, so fighting stays the main loop. Recorded as t-035 and t-036.
<!-- note:end t-034 -->

## t-036 — Trophy cards and renown: each defeated monster joins the deck as a card worth renown that also plays; drop XP

<!-- note:begin t-036 -->
Silas 2026-12-07 PT rulings (verbatim in notes_from_silas; MULTIPLAYER-BRIEF.md "Owner rulings"). Defeating a monster adds that monster's trophy card to the victor's discard pile. Each trophy has a renown value and a real play effect (attack, guard, gold or draw scaled to its layer), so it is never a dead card. Final score is the renown on every trophy card the player owns at the end: hand, deck, draw and discard. Remove the loot+XP score and XP entirely. Card upgrades: paid for with gold as a buy, and certain monsters award a free upgrade as their prize. Fights are automatic by the numbers: a monster can be fought only when the hand's attack meets its strength, and then it is simply defeated; no partial damage, failed attacks, wounds or wound cards. New content version; older versions replay. CPU values renown and effects; simulations check that fighting outscores buying alone.
<!-- note:end t-036 -->

## t-032 — Re-home Classic-only achievements and quests to the deckbuilder; retire Classic Solo from player paths

<!-- note:begin t-032 -->
20 of 23 Deepheart achievements and 13 of 21 quests are earned only in Classic Solo, which is now reachable only from Admin. Give each an equivalent deckbuilder trigger (crew pairs, bosses, renown, layers, collections) keeping codes and earned records, or retire it with Silas's say-so. Keep Classic code and saves for reference. Since Solo Delve is retired (2026-12-07), its victory achievement and two quests are in scope too.
<!-- note:end t-032 -->

## t-035 — Retire Solo Delve: title entry, then engine paths, saves and help

<!-- note:begin t-035 -->
Silas 2026-12-07 PT: kill Solo Delve; single matches against CPUs or friends. Partial: KR #6739 removes the title entry and the channel copy. Remaining after merge: remove the Solo board paths, mode help and device save (with a one-line notice for an old save), and its quests/achievement via t-032. Return ready after the merge, not done.
KR #6739 merged: Solo Delve is off the title and channel copy. Remaining: Solo board paths, mode help, device save and its quests/achievement (t-032).
<!-- note:end t-035 -->

## t-037 — Versus setup as a four-way split: one large quadrant per seat, friend avatars and coy filler art

<!-- note:begin t-037 -->
Silas 2026-12-07 PT on the seat chips screen: "This screen needs to be much better designed. Come on. Four way screen split. Large, easy to read. Whole space. Friend avatars and or some coy filler images." Replace the chip row with four quadrants filling the stage: You (your avatar), and three rival seats that cycle Empty / CPU / Friend with large art: friend avatar, a CPU delver portrait, or a coy filler painting for an empty seat. The start button and continue/inbox stay large. No daisyUI chips or selects on the surface. Verify at 390/768/1440 px.
<!-- note:end t-037 -->

## t-048 — Write the v6 card list: class staples, delver signatures and passives, merchant deck, gear, spells, magic items, encounters

<!-- note:begin t-048 -->
Silas 2026-12-07 PT: "since this all just got planned, I doubt all the cards are even written yet." They are not. Write the full delve-competitive-6 card list as data with names, costs, effects, burn and renown values and art keys: four class staples, a signature and crew passive per draftable delver, ~20 merchant cards across weapons/coins/spells/gear, 6 to 10 magic items, encounter rooms including trading rooms, and monster strength/renown per pile. Feeds t-038 to t-040; tuned by t-046/t-047.

KR worker/deepheart-t048-9f6b2a1c at fd9905dc: authored v6 catalog with all 50 delvers, four class staples, 20 merchant cards, eight magic items, encounters and three dungeon layers. Existing v5 saves untouched. Candidate numerical values require t-046/t-047 simulations; engine integration remains t-038 through t-040. CI and merge pending.

Kind Robots #6886 merged at 4e919ce750324b3dc70d1e2f053695f0b0cefffe with all 11 exact-head workflows green. The versioned v6 catalog is in main. Balance, engine and presentation remain in their own roadmap tasks.
<!-- note:end t-048 -->

## t-043 — Win/loss record: CPU (by seat count) and online, best renown and boss kills, shown in Collections and results

<!-- note:begin t-043 -->
Silas 2026-12-07 PT: "Are we properly tracking wins and losses." Today local CPU matches feed quests and one-off achievements but keep no running record, and online outcomes are stored per user on the server but never shown. Keep a per-player record (wins, losses, ties by seat count for CPU; online separately), best renown and boss kills; restored or replayed saves never count twice; account backup carries it.

KR worker/deepheart-t043-d4b97e62 at a1ccc8e8: per-account match receipts with CPU seat-count and online buckets, wins/losses/ties, best renown and boss kills, authenticated terminal summary, replay deduplication, account archive filtering/merge, Collections record dialog and results tally. Added deterministic receipt assertions; CI and rendered viewport verification pending.

KR #6900 merged 3641722c45c6b6be15adfff6534b0a119ceb516c; exact head ad10b4da0ec7bc6ddd86e10d143fb5fbac7b12e5: 19 successful checks, one skipped formatting autofix. Account-scoped records, terminal online summaries, receipt deduplication and backup merge, Collections and results tally delivered. No historic unsaved CPU results invented.
<!-- note:end t-043 -->

## t-038 — Crew of four by class: Muscle, Magic, Support, Wildcard; each delver brings their own cards and a crew passive

<!-- note:begin t-038 -->
Silas 2026-12-07 PT (verbatim in MULTIPLAYER-BRIEF.md "crew of four"): choose one delver per class from a set of four; each delver brings their own cards so starter decks always have money and attacks. Proposal: classes by role (Muscle 15, Magic 13, Support 12, Wildcard 10 delvers); private offers of up to four per class; three starter cards per delver (two class staples, one personal signature) for a 12-card deck and hand of 5; one crew passive per delver. New content version delve-competitive-6; older versions replay. The draft is its own full-screen step with four class columns. Silas 2026-12-07 PT: not every delver needs 5 cards and 15 is about the most a deck should hold; set MAX_DECK_SIZE 15 and keep the per-delver card count data-driven so t-046 can compare crew formats.

KR worker/deepheart-t038-b9c3e51d at e3a7ab10: explicit v6 rules, seeded private class offers without overlap, four-class legal picks, data-driven 12-card starter, first-kind crew passives, 15-card capacity, illustrated class draft and tests for 2/3/4 seats, cap and passive reset. Kept v5 default until t-039/t-040 provide complete merchant and dungeon rules; explicit v6 is exercised by tests. CI and rendered viewport acceptance pending.

KR #6896 merged 300705ba509048cb6418820b620d201e0f89c256 after all 17 exact-head checks completed successfully or skipped autofix, including TypeScript, contract shards, online viewport matrix and disposable MariaDB. Explicit v6 four-class draft, passives and deck cap delivered. Keep v5 default until t-039/t-040 and confirm v6-specific rendered acceptance; return ready rather than claim final rollout.

KR branch worker/deepheart-t038-e471bd83 at e7bee68d adds real online v6 draft browser coverage at 390, 768, 1440, and 1920 px, four class columns, each pick and transition into the starter hand, plus screenshots. Legacy coverage remains. On green and merge, close t-038 as the completed crew-draft implementation; default v6 rollout belongs to t-039/t-040 and subsequent game-wide acceptance, not a dependency loop.

KR #6906 merged d299e1fd46d92eef77693d8b03090c98558c5a06. Final head f0f2e47f95eb62a59f631e7cea3cd69ed27b2671 passed 15 checks, one skipped autofix, including Deepheart online viewport matrix job 147889010134. Explicit v6 class draft, private offers, passives, 15-card cap, and four rendered viewport draft interactions accepted. Default rollout remains part of merchant/dungeon integration. Unlock t-039/t-040.
<!-- note:end t-038 -->

## t-045 — Turn ribbon and rival-turn feed: round, layer and whose turn; each rival turn plays back as a short feed

<!-- note:begin t-045 -->
Silas 2026-12-07 PT: "Is the layout of turns making sense, and how we display the other turns?" Today the rival strip shows portrait and score only and CPU turns resolve invisibly. Add a turn ribbon (round x of 9, layer, active seat) and a short rival-turn feed ("Corvin defeated Skeleton Footman, +1 renown; bought Cleave") from the same public recap data online Catch up uses; tapping a rival shows their trophies and crew. Art-led, no web-app chrome.

KR branch worker/deepheart-t045-f182b6ca at ccf3720713235569ef60c111fa1219f7ded2804b: active-seat/round/layer ribbon, public action recap shared with online catch-up, local CPU rival feed, rival crew and trophies dialog. Hidden cards and raw commands excluded. Shared server recap contract and viewport assertions updated. CI and visual acceptance pending.

KR #6913 merged 237795bda6186fd5b94c5b227a9ae1197b0bb941; final head a5464d2ac28a0d0a9735e51aa840ad0210e7a5c7 21 checks passed, one skipped, including browser matrices, shared contracts and layout. Turn ribbon, public rival feed, and crew/trophy dialog accepted; later new v6 actions can extend recap vocabulary.
<!-- note:end t-045 -->

## t-042 — Results screen: podium, renown breakdown, how the match ended, record change, play again

<!-- note:begin t-042 -->
Silas 2026-12-07 PT: "Do we have a good game over screen?" Today it is a heading and one line of scores. Build an art-led results screen: crew portraits on a podium, per-player renown by layer and boss (gear and magic items once v6 lands), how the match ended (Hollow King fell in round N, or round cap), the three biggest moments, win/loss record change, and Play again (CPU) / Rematch (online) / Back. Assessment: MULTIPLAYER-BRIEF.md "Rules assessment". Verify at 390/768/1440 px.

KR worker/deepheart-t042-7c1a98fe at f079302e: art-led results panel with ranked crew portraits, tied winners, final round and reason, renown split by layer/boss, top three trophy highlights, replay/rematch/back. Terminal-only view projection preserves hidden decks during play and saved rules. Automated score reconciliation and public projection assertions added. Partial until persistent record integration t-043, v6 gear/magic scoring and viewport acceptance; CI pending.

KR #6891 merged, latest-head 16 successful checks and one skipped. Podium and trophy scoring shipped; record deltas (t-043), v6 gear and magic scoring, and rendered results viewport acceptance remain. Return ready rather than falsely close.

KR worker/deepheart-t042-3ac7f2d9 at 9f3f57d1: separate gear and magic renown in results, terminal scoring reconciliation for all 2/3/4-seat v6 CPU matches plus known-card fixture, real v6 terminal server browser fixture for podium, record delta, rematch and back at four viewports. CI pending; close on verified merge.

KR #6935 merged d24c32c0e3f188c354fe1bd0268856a39c785b7c. Exact head a3cda39478ed8db7bff207ca3c3526a1a77f8007 passed 16 checks and one skipped, including real terminal results browser matrix. Gear and magic renown reconcile against score; records and controls accepted.
<!-- note:end t-042 -->

## t-040 — Dungeon piles: three monster piles per layer with bosses buried, encounters mixed in, magic items from bosses

<!-- note:begin t-040 -->
Three face-up monster piles; each layer's deck is seeded at setup with its boss shuffled into the lower half and rooms or encounters mixed in; the next layer opens when a layer runs dry. A defeated boss offers a choice of two magic items (game-changing cards); magic items appear rarely in the merchant and in encounters. End: Hollow King falls, dungeon empty or round cap; renown from trophies, kept gear and magic items.

KR worker/deepheart-t040-6b8e31c9 at 663773d3b1da0b60feab6bbc66883508504e7b97: three seeded piles per layer, buried boss, face-up encounters, depletion-driven depth and end reason, boss magic reward choices, rare merchant item, travelling merchant, shrine/library/gamble/chest effects and owned magic bonuses. Tests assert seed invariants and full CPU matches. CI pending. v5 default retained; visual pile layout and targeted magic tests remain.

KR #6926 merged 00650ae091bea45bceb8365ef2c1de7669835412; 17 exact-head successful checks and one skipped autofix. Seeded piles, boss rewards, magic and encounter mechanics merged; visual three-pile layout and targeted magic tests remain.

KR worker/deepheart-t040-bca19e74 at 62dfb567: targeted dungeon depletion, boss choice, hidden offers, relic turn effects, full-deck reward recovery and real server browser boss interaction across four viewport sizes. Fix allows playing and spell trash while resolving magic reward; visible effect descriptions. CI pending. Balance targets separate t-046/047, no premature closure.

KR #6955 squash merged as 569e8def6c6a6a893f60f431b8ebf0dbac09659e after reviewing the five-file diff and exact head d89e2635bdf03b42eb039295052168ae8e1844a6: 21 successful check runs, one skipped autofix, including Deepheart online viewport matrix run 48238339396, contract tests, TypeScript and four balance comparisons. Three piles already delivered in #6941; boss magic choices, full-deck recovery, private offers, depletion and all eight relic effects now have targeted acceptance. Balance and default-version promotion remain separate; no production deploy verified.
<!-- note:end t-040 -->

## t-039 — Merchant and card kinds: seeded five-slot shop, spells, stackable gear that burns for gold or scores renown, trash

<!-- note:begin t-039 -->
Dominion-inspired card kinds: weapons (attack), coins (gold), spells (action: draw, +actions, +buys, trash, play-twice), gear (free, stacks; burn from hand for its gold value, or keep for end-game renown). Five merchant slots seeded per match from a larger merchant deck, plus always-available basics; trash a card for 1 gold once per turn; one buy per turn plus card bonuses; free turn order (play, fight and shop in any order). CPU and simulations updated.

KR worker/deepheart-t039-93fca7d2 at 2915c7a81cc371f47e6edbfa1d5aa5f8efec6c61: actual seeded five-slot merchant, perpetual basic blade/purse, free-order action/fight/buy/end, one buy plus bonuses, gear burn and end-game renown, once-per-turn hand trash (cost 1 gold), CPU cap-aware choices and v6 full-match smoke tests. Partial: spell play-twice and special trash effects, full simulation comparison, and actual UI acceptance remain. v5 default unchanged. Return ready after verified merge for residual scope.

KR #6914 merged 073b80b8774009ea5d091f069dede41e416b937a after 16 successful checks and one skipped autofix. Free-order merchant, gear scoring/burn, hand trash, cap-aware CPU and seeded shop shipped. Spell play-twice/special trash effects and dedicated rendered acceptance remain.

KR worker/deepheart-t039-ef21a6c9 at 3d80a239: Ash Oracle repeats next played card, Rune Scribe grants free hand trash; charges expire at turn end; CPU and card labels wired. Targeted charge, gold, deck-size and expiry assertions added. CI pending; dedicated viewport acceptance and v6 simulations remain.

KR #6927 merged b3610a1016ad86cc81d5db08c934bc63a2c5d882; 17 exact-head successful checks and one skipped autofix. Merchant special spells implemented and regression tests green; dedicated shop layout/viewport acceptance remains.

KR worker/deepheart-t039-c8f41a9d at f31a76e92bf415abfc6dac4825f3c941c2a8db2f adds deterministic merchant browser acceptance: all seven cards within viewport, finite stock replacement, perpetual basics, purchase-limit enforcement, Oracle/Scribe spell charges, gear burn, paid trash and free spell trash through the actual command path. Close only after latest-head browser and required checks pass. Balance tuning remains t-046/047.

KR #6964 merged as 97f9fe7c5bd56316a48baf26d690458845c4fd97. Exact head 6da7ac451a18f1ff627c95cb84ed18364dd72808 has 15 successful checks (including post-merge prune), one skipped autofix; browser matrix run 48253561252 passed. Reviewed final diff and verified worker branch absent. Merchant stock replacement, basic buys, buy limits, Oracle/Scribe, gear burn and paid/free trash accepted. Full balance comparison already implemented in #6948; tuning remains t-047/t-046. No deploy verified.
<!-- note:end t-039 -->

## t-044 — Leaderboard: online wins, win rate and best renown, friends and global views; CPU stays personal best

<!-- note:begin t-044 -->
Silas 2026-12-07 PT: "Do we have a leaderboard?" No. Follow the Arcade precedent (aquarium leaderboard endpoint, display names only). Rank verified online results only; local CPU results cannot be verified server-side, so they stay personal bests.

KR worker/deepheart-t044-49b7e2c1 at 3dea7e84003dbc576d4b398ca1bf33d91e508b82 implements authenticated global/friends leaderboard API, ranking by wins, win rate or best renown from server-owned finished match snapshots and membership. Excludes resigned/local saves, blocked/restricted accounts; returns display names and statistics only. Added ranking/membership regression coverage. Partial: UI entry and viewport/real database integration verification remain; return ready after green merge.

KR #6979 merged e12cb2286c36bbbbfca882c33878733a2c79f33a after 17 successful exact-head checks and one skipped autofix. Server-verified terminal match leaderboard API and ranking contracts shipped. UI, browser and real database route acceptance remain; no deploy verified.

KR worker/deepheart-t044-d215f9a7 at b7cea4b2b44c8a6541a2bcc2ff0f9eb5c9a0b350 adds art-led leaderboard entry in Collections, Hall of Renown dialog, global/friends and all three metric filters, paging, account-safe response invalidation, loading/empty/error/guest handling. Four-viewport browser acceptance added for filter switching, render and close. Real database route acceptance remains; do not close t-044 until verified. No production mutation.

KR #6983 merged b955b002b08053bd67635d017331512e9c3220ea at verified head f7225c93b58dcb8e4e451019edf21ec1162bad18, 15 successful checks and one skipped autofix. Browser matrix 48294473915 passed all four viewports. Hall of Renown in Collections now provides global/friends, all metric controls, and states; database endpoint acceptance and paging coverage remain. No deployment verified.

KR worker/deepheart-t044-83c9ad61 at b13f5c84bfe03868348448acf67b534d370dcf79 adds real authenticated leaderboard HTTP acceptance in the disposable MariaDB workflow: compare finished match standings against aggregated ranks, verify every metric, pagination, friends and outsider scope, blocked/restricted exclusions, no private fields, invalid queries and unauthenticated rejection. Browser matrix now checks ten-row first page, two-row final page and back navigation. Workflow triggers on leaderboard changes. Together with #6979 and #6983, if exact-head CI passes and review confirms scope, close t-044 after merge. No production changes.

KR #7006 merged e63e84ecf80061a8415b0b526c8d04a92a32c127 after all 16 exact-head checks completed without failure. Authenticated HTTP leaderboard persistence, pagination, friend scope and browser acceptance delivered; no production deployment claimed.
<!-- note:end t-044 -->

## t-030 — One Dominion table: hand, market row, monster row and rivals on one screen, renown as the score

<!-- note:begin t-030 -->
The current board lists hand, market, monsters and rooms as one paged strip of five choices with text meters and daisyUI buttons; the market is invisible outside the buy phase. Build the table: monster row and rooms in the dungeon, market row always visible, player hand at the bottom, rival crews and renown along the side, deck/discard piles. Replace loot+XP points with renown (rules in t-036). Art-led, no paging or page scroll, verified at 390/768/1440 px. Single matches only (Silas 2026-12-07). Silas 2026-12-07 PT on the first match screen: "This first screen is unclear. What do the top monsters do?" Label every area (Dungeon: beat with attack; Merchant: buy with gold), keep the crew draft off the table (t-038), and follow the four-class crew, merchant and dungeon piles of t-038..t-040.

KR worker/deepheart-t030-4a8c91e7 at 075bab35: distinct three dungeon piles, persistent seven-slot merchant including basic cards, complete hand, selected-card actions, reward selection, upgrade selector, draw/discard counts, and end turn in the main v6 table. Legacy v5 layout retained. Four-viewport browser checks assert all three rows, card selection and end turn geometry. CI pending; remaining rival side placement and actual merchant/dungeon targeted interactions to verify.

KR #6941 merged 81c302d083b26fdfd8d5413be68e02e98e778ef7; 17 successful checks and one skipped including viewport matrix. Unified table delivered; remaining rival side positioning.

KR worker/deepheart-t030-0d6bf28a at 50cffa004079551bdaae3ba899d832c2a1d613bf completes the remaining responsive rival standings placement: right rail at 660px+ with all crew portraits, compact strip on narrow screens, public renown, active-seat indicator and existing inspect dialog. Added four-viewport browser geometry, portrait count, score, active indicator and dialog interaction checks. Previous merchant and dungeon acceptance already merged (#6964, #6955). If exact-head checks pass and review confirms no residual scope, mark t-030 done after merge. No production deployment.

KR #7001 merged f73966442e322e585b6b45a9e708de0aa416652b, exact final head 39279ea7e9cb448a0e067c9d26698edcb4195a49: 16 successful checks including branch prune, one skipped autofix. Browser matrix 48417092894 passed all four sizes with crew rail/strip geometry, visible portraits, scores and inspection, plus merchant/dungeon acceptance from earlier PRs. Final diff reviewed; branch absent. Completes t-030. No production deployment verified.
<!-- note:end t-030 -->

## t-046 — Playtest harness for v6: CPU playstyles and crew formats against fun targets

<!-- note:begin t-046 -->
Silas 2026-12-07 PT: "we need to test out different cpu playstyles and crew formats. And also, is it fun?" Extend kind_robots utils/scripts/deepheartPlaytest.ts (v5 baseline: maximiser 52% vs house CPU, 0.68 lead changes, 28% dead fight steps) to v6 content and the four crew formats in MULTIPLAYER-BRIEF.md (15-card cap; not every delver brings 5 cards). Report against the brief's targets: no style above ~60% vs the field, maximiser not best, a gear plan at least 30%, lead changes at least 1.5, dead fight steps under 15%, King falls 50 to 70%.

KR worker/deepheart-t046-5d8fa31c at 6bc1dad5: separate v6 simulator, seven playstyles including never-fight gear, four crew formats, paired seeds and seat swaps, split ties, opening hand, first-buy, win margin, lead change, dead fight, meaningful turn and King rates with targets. CI smoke runs and compares deterministic samples. Large comparison must run after merchant/dungeon integration; human elapsed playtime not measured.

KR #6932 merged 5f86996e194931a953c8c22de555ae7cc9e86070, 14 successful checks and one skipped; deterministic simulation harness and CI smoke are shipped. Full integrated v6 comparison against fun targets remains.

KR worker/deepheart-t046-3c82ae10 at 7275a03a: full integrated comparison workflow, one runner per crew format, 20 paired-seed matches per style pairing (1,680 total), repeatable manual run default 40 per pairing. Reports include all target flags and downloadable artifacts. CI pending; inspect measured results rather than assume targets are met.

KR #6948 merged ca6811f4c6bdb7893d7a4c105cc1de651590457e; 18 successful checks and one skipped. 1680 real integrated games, 420 per format. A/B/C/D: max win 83.3/78.3/83.8/82.1%; gear 12.9/13.3/22.9/13.8%; lead changes .50/.56/.49/.56; dead fights 34.9/29.1/38.8/29.2%; King 0% all; meaningful turns 85.2/82.6/88.2/85.5%. Biggest not best in all. Targets not met; revisit after t-047 tuning. Jobs 148066846484/601/538/146.

KR worker/deepheart-t046-a83f12c6 at 516bee4b2381a0379cb34aa21635d1fe70b6c93c adds exhaustive observed dead-turn reason counts (cap, absent front, reward-choice exposure, residual resources), action counts and all 21 paired-style matchup reports. Preserves previous metrics and thresholds, no game changes. Smoke verifies totals, paired fractional wins and determinism. Adds simulation file to full matrix trigger paths. Review pending exact-head CI; partial t-046 while targets remain unmet.

KR #7035 merged 33f308f414927f0cc401b896cb4672a54d7f866e, exact head ec6c1cdbc88fd26157d9ab56312f2cceafd886cf: 19 successful checks including prune, one skipped autofix; branch absent. Diagnostic run 48473983542 (same rules) observed 8262 dead turns, 6743 residual resources, 1375 cap, 144 absent front, zero reward-choice. Pairwise gear wins 0-2/20 vs combat styles despite aggregate 25-35%. Further tuning and acceptance remain. No deployment verified.

KR #7035 merged 33f308f414927f0cc401b896cb4672a54d7f866e at exact head ec6c1cdbc88fd26157d9ab56312f2cceafd886cf: 19 successful checks including prune, one skipped autofix; branch absent. Matrix 48473983542 classified 6743 of 8262 dead turns as residual resource shortages, 1375 cap, 144 no-front; gear against combat strategies usually 0-2 wins per 20. Diagnostic implementation complete, acceptance targets still unmet. Follow up to count guard-backed combat in cap classification and separate deliberately weak control strategies from the competitive field without altering original target metrics. No deployment verified.

KR worker/deepheart-t046-2ac9f3e1 at 018b872725f661c67db0b4f2b4cc381df2a6b410 updates cap diagnostics to include guard-backed affordability, reports five competitive styles separately from buyer and random controls with weighted rates, and asserts population, match, win and turn totals. Original seven-style metrics and target thresholds untouched. Full CI and matrix pending. Partial t-046.

KR #7057 merged 14997073bb80871358009895bcbd5888c0601f85 at exact head 00efffe23da2eb088de90f2f2b519df2f1acdd38; 19 successful checks including prune, one skipped autofix. Matrix 48499256456 competitive A/B/C/D: gear 3.75/6.875/19.375/11.25%, King 62/66/66/63%, lead changes 2.25/2.245/2.535/2.595, margin .381/.355/.342/.347, dead fights 26.01/20.48/19.42/23.09%. Original acceptance metrics remain unchanged; further game tuning required. No deployment verified.

Complete the harness deliverable, not the game acceptance: KR #6932, #6948, #7035, #7057 are merged and their CI and 1680-match four-format reports verified. Latest integrated rules run 48509654715 after #7060 gives A/B/C/D original max win 69.58/71.25/80.42/73.33%, gear 54.17/62.5/80.42/62.5%, leads 1.99/1.83/2.15/2.23, dead fights 28.75/25.39/25.16/26.64%, King 37.38/41.43/42.62/37.14%, margin .452/.462/.425/.439; meaningful turns .869/.856/.917/.890. Biggest not best A/B/C, false D. Competitive-only supplemental metrics also report all four formats, but do not replace original thresholds. The explicit t-046 scope is to extend the harness and report against targets; t-047 explicitly owns tuning until those targets hold, and remains open. t-049 human playtest must remain waiting on t-047. No default promotion or deployment verified.
<!-- note:end t-046 -->

## t-033 — Art canon audit: replace remaining human-style scrapbook and moment paintings with anthro Krea 2 art

<!-- note:begin t-033 -->
Found while building Collections: moment:campfire, moment:first-fight and moment:duo still show pre-anthro human delvers, although t-018 closed as canon-consistent. Audit every moment, scene and support plate in renderedArt.ts against the anthro canon, queue Krea 2 replacements in a ledger, verify delivery and rebind.

Conductor worker/deepheart-t033-6b7ea194 at 240fbae608167b8667d571395f04c451047088e2 adds private Krea 2 auto-submit ledger for 19 opening/moment plates still using original 273xxx jobs, plus ambiguous merchant choice room. Provenance audit mapped all 111 premise/moment/room/ending IDs to completed ledgers: 41 anthro romance, 35 anthro support, nine anthro ending, one anthro full party, 19 original plates and six original room plates. Keep five environment/monster rooms pending visual QA. This is source/prompt audit, not pixel inspection. Retain original keys, no runtime rewiring until render delivery and visual verification; update achievement aliases that share old IDs when applicable. Partial t-033: verify jobs, rendered images and bindings before done.

Conductor #8607 merged b64823ef4dd31716486092469c8efac3be2e47c6 at exact head 19a13b4e3086b0944edd6e97a5037c5c92c79083; all 17 check runs green including authoritative prompt preflight, Python suite, roadmap and handoff. New MOMENTS-ANTHRO-2026-12-09.yaml contains 20 auto-submit candidates. Render jobs and visual QA, runtime rebind and achievement aliases remain. Do not close until verified. No production changes.

Visual QA of kind_robots#7043 candidates (authenticated private reads, pixels not exported): 17 of 20 accepted (288411-288413, 288415-288421, 288424-288430), all private non-mature. Rejected 288414 ember-deep (two foxes, no boar), 288422 drowned-crown (crown on a seated robed figure's lap, not a submerged throne) and 288423 lantern-seed (human hands and knees, no hare face). Retained room plates 274133-274135, 274137, 274138 accepted (environment and monsters only). Retry ledger MOMENTS-ANTHRO-RETRY-2026-12-10.yaml queued Krea 2 jobs 82177-82179; 288476 lantern-seed accepted, 288474 (boar on all fours) and 288475 (two crowns) rejected; second retry jobs 82204-82205 gave 288478 ember-deep and 288479 drowned-crown, both accepted. Next: rebind ember-deep 288478, drowned-crown 288479 and lantern-seed 288476 on kind_robots#7043, merge on green and verify live media; then close t-033.

Verified KR #7043 actually merged as 2e3711750262792e9c9c742271b397ff7a5eb501; exact head dd8cc1fc59e5d3c6c0239ef1a1b14ed5d9d179d7 has 16 successful checks including prune and one skipped autofix. Main registry contains accepted retries ember-deep 288478, drowned-crown 288479 and lantern-seed 288476; patch covers all 20 bindings, aliases and channel images with regression checks. Production container publication run 48668431078 succeeded at descendant 311d73cc7d201c7225a5750371b5fdcc9ab29c64 (16 commits ahead, zero behind). Remaining: verify all 20 replacement and five retained room media URLs on self-hosted production after deployment, including actual image responses. Direct HTTPS failed DNS resolution in this session; web fetch also unavailable. Do not re-render or rebind these accepted assets; no new PR needed for the already merged change. Keep ready until live media verified, not needs-human.

KR #7043 merged with all required checks; recorded visual QA accepted all twenty replacement paintings and five retained rooms. Live media audit 48645242417 attempt 2, job 149614540004, completed successfully at 23:53Z: 334/334 public images verified and 2/2 excluded IDs denied. Art delivery on live self-hosted production is verified. Close t-033; no new generation or deployment required.
<!-- note:end t-033 -->

## t-047 — Interesting-choices pass: gear renown vs burn, ripening monsters, 15-card cap, trading rooms, King timing

<!-- note:begin t-047 -->
Silas 2026-12-07 PT: "Are there interesting choices, so it isn't just buy the biggest gear and fight the biggest monster you can take every turn." The v5 harness confirms the maximiser is near optimal and renown has one source. Implement and tune the brief's choice proposals (second route to renown, ripening monsters, cap with trash/burn, trading rooms, light Wildcard interaction, catch-up) until t-046 targets hold; CPU weighs ending the match on the King only when ahead.

KR worker/deepheart-t047-6e19af2c at 60cdc60be8328a9822964b78453a4d744ff7b795 fixes a pacing defect: each v6 layer previously contained all 13 monsters and all 8 encounters, requiring 42 clears just to open layer 3 in nine rounds. Seed three/four/five regular monsters (2/3/4 seats), two encounters and one buried boss per layer, keeping all catalog options in the sampling pool and persisted matches unchanged. Tests cover 2-4 seats, exact counts, uniqueness, valid catalog IDs, boss position, visible monster, reproducible seeds, variation and complete CPU play. Inspect fresh balance matrix against baseline; this is a partial tuning pass, not task closure. Ripening, additional tradeoffs and target tuning remain.

KR #6969 merged 7a10a606d113043ac024b4282f16db1e5f700e54; exact head f7e24bafb1e759cd0d5b3424c7770eea199056cc 21 successful checks including branch prune, one skipped autofix; branch absent. Sampled dungeon layers and full-deck paid trash verified by browser matrix 48273031366. Comparison 48273031323 (1680 matches): A/B/C/D King 5.24/7.38/3.57/2.14%; dead fight 49.72/45.23/47.82/47.09%; max win 77.50/78.33/75.42/81.67%; gear 13.33/12.50/20.42/15%; lead changes .45/.44/.41/.34. Pacing/cap improvements insufficient; address economy, trophy scoring, encounter blockage, ripening and King strategy next. No deployment verified.

KR worker/deepheart-t047-8c0db6af at 3611ff8e9887932463ddcdd9f0d71d29b62ec5e8 addresses low purchase rates and noncombat scoring. Starter purse yields 2 gold rather than 1; initial five-slot kingdom guarantees one affordable gear, one additional gear and one coin, remaining two and refills seeded; merchant gear worth one more renown without altering burn values. Gear simulation invests in coins early, preserves income and retires weapons at cap while still never fighting. Tests cover guaranteed stock diversity, scoring, spell repeat and trash. Re-run all four formats, return ready after green merge; not full t-047 closure. Ripening, interaction, catch-up and King timing remain.

KR #6976 merged 8fb791628533b47f1e9c8e0be43c7fe3994748f0; exact head 3611ff8e9887932463ddcdd9f0d71d29b62ec5e8 21 success including prune, one skipped autofix; branch absent. Balance run 48282568957 (1680 games): A/B/C/D gear win 41.25/35.42/43.75/44.58% (all meet 30% target); never bought 17.62/17.26/14.40/15.48%; lead changes .97/.95/.95/1.06; King 5.24/7.86/3.57/4.05%; dead fights 46.99/43.17/47.00/44.52%; strongest 74.58/76.25/80.83/76.67%. Biggest best in A only. Economy now viable, but combat access, King timing, ripening, interaction and other targets remain. No deployment verified.

KR worker/deepheart-t047-a1c7f506 at 2f6ec78f76238cc9bc83fc4ba0652518ba94326c implements full-round monster ripening (+1 renown, cap +2), immutable bonus attached to earned trophy, matching live card/score/result/recap values, and score-aware King selection by CPU and simulated non-maximizer styles. Existing snapshots without ripening field retain previous behavior. Added regression coverage for full rounds, cap, acquired bonus and removal, public projections and new fronts. Re-run 1680-match matrix; partial t-047, combat availability, interaction and catch-up remain. No production deployment.

KR #6990 merged 66e204ecce30ea1a22e0b816f1fbf4fa303e6907 at verified head 9973da03054904f14de3c151affc13d13d1bfde3; 20 successful exact-head checks, one skipped autofix; browser matrix 48401576262 passed. Simulation 48401576072 (1680 matches): A/B/C/D King 5.48/7.62/3.33/4.52%; dead fights 47.06/43.22/46.94/44.74%; gear 34.17/28.75/39.58/34.58%; lead changes .89/.91/1.04/1.14; max win 74.58/77.92/79.17/76.25%. Ripening and King choice shipped, but gear B regressed under target and combat/King access remain poor. Continue tuning. No production deployment verified.

KR worker/deepheart-t047-4f31ca90 at 58bdad292314f9bd110522af4af4f96906bee40d tunes new v6 matches: ordinary monster strength reduced about 30%, bosses 8/11/14 instead of 10/15/20, encounter guard reduced by one (minimum one). Existing snapshots retain old combat requirements; v1-v5 unchanged. Added contract checks for revised catalog, actual legality/cost and layer transition plus simulator depth-two/depth-three reach telemetry. Re-run all four formats; partial t-047, catch-up, Wildcard interaction and target achievement remain. No deployment or production changes.

KR #6997 merged 904394868f7d634ca967c94bde7df560934d00a4 at verified head 962c7ebd98d9affe701556318a4048bd730fb0e1; 20 success, one skipped autofix; browser matrix 48411475489 passed. 1680 matches in 48411475464: A/B/C/D King 31.19/35/23.10/25.48%; dead fights 34.61/29.54/38.52/33.03%; depth 3 reach 68.10/76.19/55.24/65.95%; gear win 24.17/22.92/32.92/27.08%; lead changes .85/.91/1.13/1.20; max win 80/77.92/76.67/80.83%. Combat access improved substantially but gear regressed and targets remain unmet. Continue catch-up and interaction; v6 not default. No deployment verified.

KR worker/deepheart-t047-2e8c91bf at 71f5b269e55bd5a2ee94904014e57a0164b62274 implements seeded layer merchant refresh using existing unsold stock, first access for the lowest-renown crew until its first finite purchase or end turn, deterministic trailing tie-break, no priority when all tied, basics remain available to all, explicit UI status. Prior snapshots without catchUpMarket flag preserve earlier shop behavior. Contract covers stock conservation, legal actions, priority expiry and legacy behavior. Re-run full matrix; partial t-047, Wildcard interaction and balance targets remain. No deployment verified.

KR #7011 merged 8cb962cfe9c0194c1f7768825378d8b5e50f480f at verified head 6037425245f40a65501795d68b0875ac23b43c94; 20 successful exact-head checks (incl. Deepheart balance formats A-D, contract shards 1-4, online viewport matrix), one skipped autofix; branch absent. Layer merchant refresh with trailing-crew first pick shipped; server legality enforced via legalActions. Partial t-047: Wildcard interaction and balance target attainment remain; re-read fresh 1680-match matrix. No deployment verified.

KR worker/deepheart-t047-c73a2b8f at 93d856f7cb2736a80e855f447e9f812689e09b51 implements once-per-turn Wildcard choice after playing Quick Scout or the drafted Wildcard signature: claim a face-up monster (+2 attack for rivals until next rival ends), or transfer 1 available gold from a rival. Legal actions, payment, expiry, UI selection, public recap and simulation policies integrated; legacy snapshots without feature flag unaffected. Regression tests cover legality, conservation, cap on uses, projection, expiry and clearing on defeat. CI and balance matrix pending. Latest merchant matrix 48431599022: A/B/C/D King 31.43/38.10/24.05/26.90%, dead fights 34.89/28.87/38.69/33.47%, gear 25/23.75/33.75/26.25%, lead changes .85/.90/1.11/1.21; targets remain unmet. No deployment verified.

KR #7018 merged c7d05574a573d325bc6018ea953d9aa52f9052d1, exact head 581ad5107810007d9d3254172bc7d6ee167aa81f: 21 successful checks, one skipped autofix, branch absent. Wildcard actions and recaps implemented. Full 1680-match run 48443582368 A/B/C/D: King 29.29/37.14/24.05/26.90%; gear 26.67/24.58/33.75/26.25%; dead fight 35.08/29.44/38.69/33.47%; max win 80.42/77.50/78.33/82.92%; lead changes .90/.90/1.11/1.21; margin .67/.67/.63/.65. All proposed mechanics now implemented; numerical targets still unmet. Continue scoring and encounter access tuning. No deployment verified.

KR worker/deepheart-t047-91dc6a32 at 3326f9233d489dc34f1e507b304e492869d99b00 adds a new-v6-only exploration alternative (spend available guard first, then 2 gold per missing guard) and one-gold gear purchase discount for lowest-renown crews when standings differ. Server legality, actual payment, view and CPU exploration cost preferences aligned. No changes to existing scores, no gold creation, no extra buys, old snapshots without flag unchanged. Regression covers failed unaffordable exploration, mixed payment, exact discount, stock depletion, score tie and legacy behavior. Re-run matrix before closing; no production deployment.

KR #7027 merged e3dc669f670ee39e20b6a71076ed06c870d5dd41, exact head 78c25f405d9db29b10dad8df69b80402172b13bf, 21 successful checks including branch prune, one skipped autofix. Matrix 48452091361 A/B/C/D: King 35.71/38.57/38.33/32.86%, dead fights 31.84/28.41/28.52/30.44%, gear 24.58/27.5/35.42/30%, lead changes 1.06/1.10/1.70/1.49, margin .61/.62/.53/.59, strongest 79.17/79.17/77.5/79.17%; biggest not best in all. Keep access tuning; remaining balance targets unmet. No deployment verified.

KR worker/deepheart-t047-3d91a4f8 at f5c702e614cb3a0c1db5b72acfdcb9cfb22510be addresses the diagnostic matrix 48473983542: 6743 of 8262 dead turns classified as residual resources; gear wins only 0-2 of 20 against each of four combat strategies. New v6 snapshots spend 2 guard per missing attack and give newly purchased gear +2 permanent renown on the card, forfeited on removal. Server legality/payment, card validation, market/hand display, results and CPU purchase valuation aligned. Prior snapshot flag absent preserves old rules. Regression covers mixed combat, insufficient guard, legacy behavior, purchased gear score/removal and result breakdown. Full CI and matrix pending; do not close until targets hold.

KR #7045 merged acec49c6431c51a48f099c104f03ccaa8f269222, exact head 06aab9a5a1f5b4957ca76a6be29f2923d3ac4918, 20 successful checks and one skipped autofix. Browser 48486647492 and DB 48486647491 green. Matrix 48486647499 A/B/C/D gear 31.67/35/42.08/40%, lead changes 1.60/1.54/1.77/1.90 (all meet targets); King 38.10/41.90/42.86/36.90%, dead combat 28.31/24.82/24.84/26.66%, maximum win 75/75.83/83.33/75.83%, margin .54/.54/.50/.50; biggest tied first in A. Keep tuning; no deployment verified.

KR worker/deepheart-t047-7ec8f3a1 at 8b8b8e00cf62646744d9cb557aa2df899f4a9b1a targets poor gear viability in matrix 48499256456 (competitive gear wins 3.75/6.875/19.375/11.25%). New previews reserve up to two of five merchant slots for remaining finite gear stock and raise purchased gear bonus from +2 to +4, forfeited on removal. Preserve seeded category ordering, deck cap, stock and prior snapshots. Merchant plates show actual renown. Regressions cover old and new purchase scores, removal, result breakdown, and refresh stock conservation. CI and balance rerun pending; partial t-047.

KR #7060 merged 2facb519f55045208dee7196f13229d445247eda, exact head eb07f11123c1dcb4706854a0acf8002972c572c2, 21 successful checks including prune, one skipped autofix, branch absent. Final +3 gear bonus and two reserved finite gear slots. Matrix 48509654715 A/B/C/D aggregate gear 54.17/62.5/80.42/62.5%, maximum 69.58/71.25/80.42/73.33%, King 37.38/41.43/42.62/37.14%, dead turns 28.75/25.39/25.16/26.64%, lead changes 1.99/1.83/2.15/2.23. Competitive-only gear 35/45.625/70.625/47.5%, max 56.25/57.5/70.625/61.25%, King 61/66/66/62.5%, margin .281/.281/.283/.282; promising, C gear dominant, original acceptance still unmet. Keep t047 open. No deployment verified.

KR worker/deepheart-t047-4f6c9a21 at 6b41eff6031fff0194d60d12bcce6d72c111ce46 targets dead combat turns: in new v6 snapshots only, one guard covers one missing attack and one gold covers one missing guard on room exploration. Preserve full payment, cap, claim surcharge, old snapshots and current gear balance. Existing UI consumes server-provided exchange rates; simulation cap diagnostic follows the revised rate. Regressions verify insufficient funds, new exact payments and old rates. CI and four-format balance pending; partial t-047.

KR #7070 merged f460d87fe5f86d4205e8094e370061f0301f97f0, exact head 71a76eaa17f5d5498274061d6c797a8262b9d4c8, 20 successful checks and one skipped autofix, branch absent. Matrix 48535501970 A/B/C/D all-field dead combat 21.72/22.28/19.12/21.84%, King 47.62/47.38/52.62/43.33%, max wins 77.5/69.17/75.42/71.25%, gear 45.83/63.33/75.42/61.25%, margin .438/.441/.436/.439. Competitive-only dead combat 17.22/17.0/12.59/17.92%, King 70/68/75.5/67%, gear 24.375/46.25/63.125/45.625%. Cap-blocked dead turns 425/629/331/434, residual resources 962/791/841/974. Further tuning required; no deployment verified.

KR worker/deepheart-t047-91f3c6a2 at 18604e4841dbb1d8d2e2512389e9730394044a7f permits one ordinary free retirement at the 15-card cap in new previews only, including cards outside the hand. Existing gold charge below cap and once-per-turn ordinary retirement rule remain, as do earned free-trash charges, cap, and older snapshot behavior. Server view supplies actual cost for UI labels. Regressions cover no-gold cap clearance, legacy paid retirement, and no second retirement after refilling. Full CI and matrix pending; partial t-047.

KR #7090 merged 259e629c95047d86565f8536a40b0a7fc44b7fe9 at exact head 40f798a88f6be5f68a271c2b432f88f573ce1ea8, 20 successful checks including prune and one skipped autofix. Matrix 48649269764: all-field dead combat A/B/C/D 18.16/15.74/16.23/18.01%, King 52.38/55.48/54.76/49.52%, max win 82.08/72.08/75.42/74.17%, gear 47.5/59.58/75.42/52.5%. Competitive-only dead combat 14.77/11.40/9.89/14.03%, meaningful turns 98.85/99.08/99.96/98.91%; margin .265/.264/.299/.263. Cap blocked turns fell from 1819 to 619. Original targets remain unmet, continue targeted tuning. No deployment verified.

KR worker/deepheart-t047-29b6c4f8 at f55ce47781daa6f6f486234719fa4db99506c982 adds a one-gold finite non-gear merchant discount for lowest-renown crews at least four renown behind in new v6 previews. Preserves existing gear and basic prices, equal standings, old snapshots, finite stock, and payment rules. Regression covers threshold, leading crew, basic prices, legacy, actual purchase and no free renown. CI and four-format balance rerun pending; partial t-047. No deployment authorized.

KR #7115 merged d8c697b6dc0339fff2b0cefa5c1218feab4af8ad at exact head ff4390c1c5b0a1b47f898fe723b63fc8aa758600, 21 successful checks including prune and security, one skipped autofix; branch absent. Matrix 48681541116 (1680 matches): A/B/C/D all-field max win 82.92/72.92/76.25/75%, gear 47.5/60.42/76.25/54.17%, dead combat 18.38/15.71/16.21/17.97%, King 52.62/55.48/55/49.76%, margin .439/.466/.450/.443. Competitive-only max 74.375/59.375/66.875/62.5%, gear 26.25/44.375/66.875/33.75%, margin .265/.263/.304/.268, dead combat 14.93/11.39/9.89/14.03%, meaningful 98.81/99.08/99.96/98.91%. Small discount did not materially improve balance. Keep original targets; next isolate score-leader advantage in actual format A, rather than more tiny price changes. No deployment verified.

KR worker/deepheart-t047-72c1f9a4 head 8ba5718014f792eb38dc77297a92aa61802980cf gives the lowest-renown crew at least four points behind two gold and two guard at the actual start of its turn, once per turn, with a visible table status. No renown awarded; older snapshot and projection shapes unchanged. Regressions cover threshold, ties, legacy, payment resources and ordinary actions with crew passives. This is a more direct anti-snowball experiment after the marginal merchant price pass. Full CI and matrix pending; partial t-047.

KR #7119 merged bd9240ad1df9d240c51d80a80a6d2861ec5cf91e, exact head 177869d834f0ee9971f2fdce09985e4fad4ad561, 21 successful checks including prune and security and one skipped autofix. Matrix 48688047212: all-field A/B/C/D max win 79.17/73.75/82.92/74.58%, gear 60/73.75/82.92/62.92%, dead combat 16.31/13.54/12.22/15.14%, King 55.48/56.90/58.57/55.24%, margins .363/.364/.382/.355. Competitive-only max 68.75/61.875/75.625/62.5%, gear 44.375/61.875/75.625/52.5%, margins .206/.206/.252/.205, dead combat 13.63/9.77/7.86/11.38%, lead changes 3.23/3.34/3.365/3.41. Supplies materially improve closeness and choices; strategy spread remains too high. Continue actual format A tuning, preserve original targets. No deployment verified.

KR worker/deepheart-t047-c81a5e92 head c3e056c7ba5f11dcdd83474350c5cd08c82c594c fixes house CPU sequencing: playable resources precede ordinary combat, trash and shopping; purchases consider actual price, card power, round and total renown, preserving the last-slot safeguard. Older content policy unchanged. Added regressions for play-before-fight and late-game scoring gear. Exact two-file diff reviewed. Re-run all formats against unchanged acceptance targets; partial t-047.

KR #7137 merged 66c9bdf84cdd30471bea53f967b10dc70babf9db at exact head f6afa8fa69194fcfa1787bcf5e4bdcf882919ebc with 20 successful checks and one skipped autofix. Matrix 48736749974 (1680 matches): all-field A/B/C/D max win 77.92/76.67/80/79.58%, gear 56.25/69.17/77.92/58.33%, dead combat 15.23/12.47/11.07/13.50%, King 56.90/58.81/61.67/57.86%, margins .366/.375/.398/.364. Competitive-only max win 67.5/71.875/74.375/71.25%, gear 38.75/55/68.125/45.625%, margins .213/.218/.263/.211, dead combat 12.66/8.19/6.36/9.41%, King 73.5/75/80.5/75%. House CPU now strongest competitive strategy across formats, superseding biggest. Actual format A competitive results meet gear, margin, dead combat, meaningful choices and lead-change targets, but not strongest win rate or King frequency. All-field targets still unmet; preserve evidence and scope. Human elapsed time remains unmeasured. No deployment verified.

Closeout 2026-12-11 PT (Silas: "Assess that we actually met our planned tasks, fill in any missing gaps, and then close the last task"). Every proposed mechanic is implemented and tuned through #7137. Format A competitive-only meets gear, never-biggest, lead changes, margin, dead combat and meaningful-choice targets; strongest style 67.5% (about 60%) and King 73.5% (50-70%) are near misses and human match length is unmeasured, recorded as playtest observations in PLAYTEST-HANDOFF-2026-12-11.md. Gap found and fixed: new matches still started on delve-competitive-5, so players never reached v6. KR #7149 merged 23147f0f50c1a5915d9c6d3360065cf268ca6b66 at exact head 1afa487d6cd8d46221df911362bc221ec8d98065 (2026-12-11T09:34:50Z): 22 successful checks including TypeScript, Deepheart online viewport matrix 48750957020, balance formats A-D 48750956958 and mixed-seat MariaDB, one skipped autofix. New local and online matches are v6; v1-v5 saves replay; v6 Versus credit, rules guide and sidebar updated. No deployment verified.
<!-- note:end t-047 -->
