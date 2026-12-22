# save-the-plumber — task history archive

Full `note:` prose for completed save-the-plumber tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Gen-2 world design: eight world maps, node graphs, secret exits and level-type mix

<!-- note:begin t-002 -->
REWRITTEN 2026-10-22 PT for Silas's Gen-2 direction (projects/kr-arcade/GEN2-STANDARD.md).
Write projects/save-the-plumber/GEN2-WORLDS.md: for each of the eight worlds an overworld
node graph (6-9 nodes: levels, a fortress with a mid-boss, a Hush House haunted maze, bonus
cottage, shop or item house, the world castle), which levels have a secret exit and which path
each exit opens, where the Valve Chapel switch palaces sit and which blocks they make solid
campaign-wide, the Upstream Sky special zone and its secret entrances, and a per-level beat
sheet (3-6 minute first clear, midpoint, sub-areas, the secret, the skill test). Reuse the 32
Gen-1 stages as rooms and set-pieces where they fit. The node graph must be machine-readable
enough to become savePlumberOverworld.ts data (t-011 ships World 1's graph as the template).
Overworld map plates per world are queued in art/GEN2-ROUND-1.yaml.

Original (superseded) brief:
World-by-world authored maps/beat sheets from WORLD-ATLAS.md: 32 unique level objectives and diagrams, 40+ distinct enemy behaviors, eight readable boss movesets, four-stage pacing, secrets, rewards, original soundtrack motifs, intro, chapter and ending illustrations. Plan collision/exits before painting. Use internal art pipeline and verify delivered assets.

Prior production-bible session was interrupted by Silas's more specific four-princess cast direction. No Save the Plumber production-bible deliverable was committed in that session. Return this task to ready for the next agent to author its 32-stage and 40+ behavior design catalog; retain existing WORLD-ATLAS and DESIGN-BRIEF without overwriting.

DONE 2026-10-22: GEN2-WORLDS.md (eight worlds of 7-9 nodes, 81 nodes, 13 secret exits, four Valve Chapels, the Upstream Sky zone, a Wild Tap wonder moment per course, six powers plus the Spare Thermos reserve and Gurgle the newt companion, per-course beat sheets) and gen2Worlds.json with validate_gen2_worlds.py (PASS). Next: t-011 follow-up makes savePlumberOverworld.ts data-driven from gen2Worlds.json (unlock by node, nine node kinds, save v3 keyed by node id; migrate via each node's Gen-1 stage, never by id).
<!-- note:end t-002 -->

## t-003 — Build private /admin Arcade shell and original platforming physics

<!-- note:begin t-003 -->
Inspect existing Arcade platformer and its adapters before adding code. Create requiredRole ADMIN discoverable tab at /admin/save-the-plumber, isolated game state/score namespace, fixed-step jump/fall/coyote-time and buffered input, adjustable acceleration, camera/colliders, debug replay and mobile/gamepad control maps. No premature public /play route.

Private art-forward eight-world map and Bluebell movement lab wired to the shared Arcade cabinet, local input and private unlisted game registry; admin tutorial/sidebar, project placement and regression tests implemented. The 32-stage campaign and heroine generator remain subsequent roadmap tasks.

Merged kind_robots#3564 at a4e37feb4db759122ca2057d8a1145a4f2016c47. All 34 checks succeeded on 78e88f2d3c82eb49428a19acdad5f481c4221403; cancelled image build recovered on run 38200581045 attempt 2, job 114664187785. Complete diff, Main ruleset checks and reviews inspected. Combined arcade suite and isolated actual Vue-page/engine browser fixtures passed at 390/768/1440px. Tutorial.body and real tab resolver repair verified on main. Preserved both private previews during normal merge conflict resolution. No deployment/public launch; actual shared-cabinet integration and full 32-stage acceptance remain follow-up work. Conductor review handoff #6016 also merged.
<!-- note:end t-003 -->

## t-004 — Implement run-stable heroine generator, animations and opening

<!-- note:begin t-004 -->
Seed once-per-new-run a young-adult protagonist appearance and name from authored combinations; consistent collision bounds and silhouettes, optionally reroll during new-game setup. Represent the kidnapped plumber boyfriend as an original character with agency in the cutscenes. Persist seed across save/resume. 2026-10-13: the seeded generator (createHeroine, HEROINE_HITBOX, authored name/skin/hair/outfit palettes) and its persisted kept seed exist in kind_robots utils/arcade/games/savePlumberHeroine.ts and stores/savePlumberStore.ts, driving the front page. Remaining: use the kept seed in the game engine's sprite, New Game reroll in-cabinet, and the opening cutscene.
2026-10-16: the heroine is now chosen in the cabinet (silasfelinus/kind_robots#3735): title screen with New Game / Continue, an eight-heroine painted select (B picks at random), and the choice saved in the cabinet's resume save and starred on the front page. The engine draws the chosen roster heroine's sheets. Remaining: the opening cutscene (intro-discovery / intro-capture art exists) and the plumber's cutscene agency.
2026-10-16: the opening cutscene shipped and merged (silasfelinus/kind_robots#3756). A new game opens with three painted story panels: Teo sees the rivers rise, then brass claws snatch him; he jams his wrench in their gears and scatters brass tokens as the trail the heroine follows. A turns the page, START skips, and Continue goes straight to the saved stage. With the in-cabinet heroine select (#3735), the seeded roster and the rescue finale (#3754), t-004 is complete.
<!-- note:end t-004 -->

## t-006 — Build World 1: four complete garden/pipeworks levels and boss

<!-- note:begin t-006 -->
Four substantial and independently finishable authored stages with ramping jumps, enemy combinations, hidden alternate room and a fully attackable boss. This is the vertical slice quality bar: no reused 15-second procedural platform shuffle.
2026-10-16: merged silasfelinus/kind_robots#3735 at 7c160c17eb571c5520ee74905c96b5eab4489479. Four authored tile-map stages (1-1 Rainy Courtyard, 1-2 Copper Greenhouses, 1-3 Buried Meter, 1-4 The Pump Tower) with ledges, crates, valve-opened water gates, steam vents, springsteps, pistons, brass lifts, checkpoints, two pipe-door secret rooms, pumpbugs and rivet rollers (stun then kick), hearts and lives, and a three-hit Madame Pressure boss with a gauge tell and steam waves. A predictive autopilot clears every stage in verifySavePlumberLevels.test.ts. Powerup tracks remain t-005.
<!-- note:end t-006 -->

## t-007 — Build Worlds 2–3: eight new levels and two bosses

<!-- note:begin t-007 -->
Tideglass Marina and Lantern Orchard: water currents and floating platforms, overhead fruit levers and reversals; authored 2-1 to 3-4 levels, distinct foes, alternate exits and unique boss patterns, escalating checkpoint spacing.
2026-10-16: unblocked by t-006 (World 1 playable, silasfelinus/kind_robots#3735). The stage format, engine and autopilot playthrough test in savePlumberLevels.ts / savePlumberPreview.ts are ready for Worlds 2 and 3; tonight's art batch queues their ledge and block textures.
2026-10-16: Worlds 2 and 3 shipped and merged (silasfelinus/kind_robots#3746): eight stages, Captain Barnaclejack and the Overripe Baron, water, rafts, minnows, cork crabs, glass gulls, moss lanterns, spring hares and unlit stages; the autopilot test plays every stage through.
<!-- note:end t-007 -->

## t-008 — Build Worlds 4–5: eight new levels and two bosses

<!-- note:begin t-008 -->
Clockwork Fair and Cloudrail Commons: conveyor toys, parades, lift timing and airship movement, puzzle/combat variety, multiple secret routes, originally authored boss fights.
2026-10-16: Worlds 4 and 5 shipped and merged (silasfelinus/kind_robots#3748): eight stages, the Tick-Tock Duchess and Admiral Gust, conveyor belts, wind corridors, falling cargo, gasket golems, paper kites and umbrella mites; the autopilot test plays every stage through.
<!-- note:end t-008 -->

## t-009 — Build Worlds 6–7: eight late-game levels and two bosses

<!-- note:begin t-009 -->
Crystal Underworks and Night Market Rooftops: reflecting hazards, echo paths, mirrored doors, rooftop chase, vertical platform challenge with growing but fair mastery; challenge derives from telegraphed mechanics, not cheap hits.
2026-10-16: Worlds 6 and 7 shipped and merged (silasfelinus/kind_robots#3751): eight stages, the Prism Mole and the Umbrella Dragon, crystal bridges that are solid only while lit, echo gates, unlit caverns, puddle mimics, siphon sprites, chimney spirits and tea-kettle knights; the autopilot test plays every stage through.
<!-- note:end t-009 -->

## t-010 — Build World 8: four final levels, fortress and rescue finale boss

<!-- note:begin t-010 -->
Eight-world map culminates at the Stardrain Citadel; World 8 has its own four authored stages, multiple mechanical callbacks, legible final boss and real playable rescue. Distinct victory and continued-play/secret ending paths.
2026-10-16: World 8 and the rescue finale shipped and merged (silasfelinus/kind_robots#3754): four Stardrain Citadel stages calling back every earlier mechanic, Lady Spigot (the hissing valve marks the side her water jet fires from), and a finale over the painted finale-reversal art that saves the campaign as cleared. The autopilot test plays all 32 stages through. A secret or continued-play ending path is not built; that and the wider secrets work sit with t-011.
<!-- note:end t-010 -->

## t-011 — Finish map progression, lives, secrets, challenge and save system

<!-- note:begin t-011 -->
REWRITTEN 2026-10-22 PT for the Gen-2 bar (projects/kr-arcade/GEN2-STANDARD.md sections 1 and 3). Ship in Kind Robots: (1) a pure overworld module (node graph per world, paths with normal/secret unlock conditions, walking between revealed nodes, entering a level, revisits); (2) save v2 with three slots: map position, per-level clear and secret-exit flags, Golden Gear ids, switches, revealed paths, reserve item, lives, total time, deaths and completion percent, migrating a v1 save into slot 1 rather than dropping it; (3) a walkable World 1 map screen in the cabinet between stages, with completion marks per node, and a file-select screen with per-slot percent. Later worlds' graphs come from t-002. Account sync is kr-arcade/t-163.
Pre-Gen-2 note, kept for history: World map, exits/warps, collectibles, achievements, secret rooms, coin-equivalent reward economy, save/continue, difficulty assists, score and speedrun splits. Every planned secret is mechanically discoverable in a blind run; no impossible dead-end levels.
2026-10-16: unblocked. All 32 stages are playable (t-006 to t-010 done). Already in place: per-stage checkpoints, three hearts and lives, cabinet save/continue, secret pipe rooms in 1-1, 2-2 and 3-2, and tokens with an extra life every 100. Still to build: map exits/warps, achievements, difficulty assists, speedrun splits, a secret ending, and a blind-run secrets audit.
DONE 2026-10-22: kind_robots#4030 merged (17c094c) after 23/23 checks green. Eight walkable world maps (savePlumberOverworld.ts) with normal/secret-exit path unlocks, revisits and the castle road between worlds; save v2 with three files (map node, clears, secret exits, gears, deaths, time) migrating v1 saves; file select, map screen with locked stages dimmed and newly opened paths drawn in; verifySavePlumberOverworld test. Fortresses, Hush Houses, Valve Chapels and real secret exits arrive with t-002/t-020/t-021; painted map plates with t-024.
<!-- note:end t-011 -->

## t-015 — Prove the movement lab replay and real shared-cabinet controls

<!-- note:begin t-015 -->
Reviewer kaizen after kind_robots#3564: add deterministic input replays asserting coyote time, buffered jumps, landing/camera bounds and respawn; exercise real shared ArcadeCabinet keyboard/gamepad/touch controls and visible Admin help at phone/tablet/desktop widths. Use browser fixtures with actual consumers rather than source-field matches. Keep public registry and score exclusions. Initial isolated engine pixels are not shared-cabinet/auth integration or full campaign acceptance.

2026-11-02 PT: Input-guide slice on worker/save-the-plumber-t-015-input-guide-84c7: dedicated keyboard shortcuts, controller/keyboard help, menu labeling and regression assertions. Movement replay and cross-width browser fixtures remain on this task after the PR lands; do not close as done yet.

2026-11-02 PT: Merged user-reported controller and keyboard control guide fixes in kind_robots#4689 (merge 42b3e2ba68cf8063021c6820f18b3a74cec94467). All nine GitHub CI workflows passed, including TypeScript, Arcade viewport, Chromium cabinet browser contract, lint/format and contract test shards. Remaining t-015 scope is deterministic coyote-time, buffered-jump, landing/camera, and respawn replay plus real shared-cabinet keyboard/gamepad/ touch cross-width fixture coverage; do not mark this larger task done.

2026-11-05 PT, game-sprint adversarial slice: Added kind_robots
utils/scripts/verifySavePlumberMovementReplay.test.ts, wired into test:arcade-engine.
Deterministic lab-stage replays pin coyote time (7 frames), the jump buffer (5 frames
before touchdown), variable jump height, landing snap, edge and camera bounds, and
checkpoint respawn through game over. Across all 32 stages it checks that every start
and checkpoint respawn is open and solidly floored, and a vault battery shows no heroine
with Springstep can cross a closed valve gate or leave a locked boss arena. A seeded
581k-frame fuzz (8 heroines x 4 power states) asserts finite physics, in-bounds hero and
camera, no wall clipping, sane hearts and lives, and that deaths always resolve. The
fuzz found and fixed a real clip in 12 stages: jumping or being hit while crouched under
a one-tile gap (e.g. the 1-1 slide-under pillar) stood her up inside the block. She now
stays crouched in the air under a solid tile. Patch base kind_robots 02a1a83; the
coordinator applies it and opens the kind_robots PR. The Levels, Gears, Endless, Maker
and Overworld suites pass. verifySavePlumberPreview.test.ts was already red on main
(stale Screen regex). Remaining on t-015, do not mark done: real shared-ArcadeCabinet
keyboard/gamepad/touch browser fixtures and visible Admin help at 390/768/1440.

2026-11-04 PT: movement replay battery and crouch-jump ceiling-clip fix merged as
kind_robots #4775 (squash 89bba84); also repaired the stale verifySavePlumberPreview
Screen regex and an unused-var lint regression. Back to ready for the browser half:
shared-cabinet keyboard/gamepad/touch fixtures and Admin help at 390/768/1440. Pre-
existing: verifyArcadeEngine zuzu-pinball 2D-draw assertion still fails on main.

Partial movement-feel slice: sharpened opposite-direction ground braking while preserving running momentum, with deterministic reversal replay. Implementation branch worker/save-the-plumber-t-015-turn-response-m7q4. Remaining t-015 shared-cabinet cross-width/browser acceptance; do not mark done.

PR silasfelinus/kind_robots#5627 merged at 2026-11-23T03:46:24Z. The responsive-ground-turnaround movement replay slice shipped; the shared-cabinet real-device and camera-look-ahead acceptance remains, so return this nonrecurring task to ready rather than marking it done.

Added velocity-aware, bounded, smoothed bidirectional camera look-ahead with neutral centering, arena clamp, stage-start and pipe-teleport resets in worker/save-the-plumber-t-015-camera-lead-k7p9. Extended deterministic movement replays to prove visibility lead in both directions, smooth reversals, bounds, collision safety and restart reset. This is an incremental movement slice; real shared-cabinet keyboard/gamepad/touch and viewport browser fixtures remain required before the full t-015 task is done.

PR #5632 (bidirectional camera look-ahead) was verified merged at 2026-11-23T04:57:58Z and no Save the Plumber implementation PR remains open. Restoring the nonrecurring movement-lab task to ready for remaining shared-cabinet/browser verification and responsiveness tuning; no human gate.

Implemented immediate landing-tick buffered jumps in worker/save-the-plumber-t-015-landing-buffer-j6m8, preserving spring priority, eliminating redundant landing audio, and adding deterministic replay cases for 0-5 frame buffers and held-button nonrepeat. CI pending; shared-cabinet keyboard/gamepad/touch cross-width browser verification remains on t-015.

Merged kind_robots#5680 at c97fb087 after all eleven exact-head workflows passed, including the actual Chromium cabinet keyboard, gamepad and touch test (run 45275834533). Landing-tick jump buffering and replay regressions shipped. Remaining scope includes visible tutorial/help verification at all three widths and further movement acceptance; keep ready rather than claiming complete.

Implemented neutral-air momentum retention without changing ground or ice braking, speed caps or directional steering. Deterministic two-direction sprint-jump replay asserts retained speed, two-tile travel, reversal and collision safety. Branch worker/save-the-plumber-t-015-airflow-v4n9, head 7c839cf2. CI pending; task remains partial.

Verified kind_robots#5695 merged at efec50ae. Neutral-air momentum shipped; remaining movement and cross-width verification. Return to ready.

Independent movement-tuning slice: Springstep preserves momentum during held descent with normal drag restored on release, and deterministic bilateral comparison and counter-steering regressions. App branch worker/save-the-plumber-t-015-air-steering-p7m4 head 45a6a53d; full CI pending. Distinct Gen-2 glide power remains t-005 scope; shared-cabinet browser acceptance remains t-015 scope.

Verified kind_robots#5846 merged at 3273d5b3 after all 12 pre-merge exact-head workflows passed on 8d345d5b, including real cabinet Chromium run 45721357740 and movement replay contract run 45721357777. Deterministic movement, camera, respawn, keyboard/gamepad/touch and rendered tutorial at 390/768/1440 are complete for this task; physical-device and campaign acceptance remain t-013. Branch janitor in progress; production deployment unverified.
<!-- note:end t-015 -->

## t-016 — Art-led front page: title screen, overworld map, casting, cast and framed training run

<!-- note:begin t-016 -->
Silas 2026-10-13: "all of our projects need to have an impressive front end from the get go." Replaced the placeholder admin page with an animated SVG title scene (citadel, uphill rivers, heroine mid-leap), prologue panels, an interactive eight-island overworld map with per-world stage/boss detail, a seeded heroine casting call with reroll/keep, Teo and Lady Spigot, enemy toy box, powers and a framed training run. Painted world/cast vignettes queued in art-prompts.yaml (save-the-plumber-world-*, save-the-plumber-cast-*) and overlay only once delivered; queued is not rendered. Implementation: kind_robots#3624.
Merged kind_robots#3624 at 3434300ed807a8eba9841c915372904fc4dab7fa; all 34 checks green on 8108e3b (layout-contract fixed with container-width grids). Painted world/cast art is queued, not yet rendered; drawn SVG scenes stand in until delivered.
<!-- note:end t-016 -->

## t-017 — Wire delivered art into the movement lab: stage plates, tiles, keyed sprites, animated heroine

<!-- note:begin t-017 -->
Load the ART-PLAN.md assets in the engine with code-drawn fallbacks: the 1-1 stage plate as the far layer, the World 1 ground tile as the platform fill, pumpbug/token/pennant/goal-valve sprites keyed out of their white backgrounds at load time, and a canvas port of the front page's animated heroine (run/jump poses, scarf) using the kept heroine seed. Verify in a browser at phone and desktop widths, with and without delivered art.
Merged kind_robots#3650 at 76c34fda66bb67e1005fb01f128415352937e7a7. Engine draws delivered art with code-drawn fallbacks: 1-1 plate, World 1 ground tile, keyed pumpbug/token/goal-valve sprites, and an animated canvas heroine using the kept seed. Verified in Chromium with stand-in art and with none; the 84 queued assets render through Auto Art Generate.
<!-- note:end t-017 -->

## t-018 — Painted heroine roster: eight heroines with portraits and run/action sheets in casting and the engine

<!-- note:begin t-018 -->
Silas, 2026-10-14: "Love multiple heroines, with notable differences in body type, ethnicity, etc." The roster is in ART-PLAN.md ("The heroine roster"): Pip, Marisol, Tala, Ji-woo, Odette, Hodan, Priya and Nova, each with a character select portrait and six-pose run and action sheets. Waits on those renders. Then slice every sheet, re-roll any that fail, pick the heroine from the seed, replace the code-drawn casting with the painted portraits, and draw the chosen heroine's sheets in the engine, keeping the canvas heroine as the fallback.
2026-10-14: wired in silasfelinus/kind_robots#3676 (roster module, painted casting with an 8-heroine picker, painted Starring face, per-heroine sheets at her own height in the movement lab, code-drawn fallbacks in roster colours). Delivered sheets slice 6/6 except Marisol's run (figures overlap), re-rolled as heroine-marisol-run-v2. Hodan actions, Priya and Nova were still rendering. Done when #3676 merges and every roster sheet slices.
Reconciled 2026-10-14: PR kind_robots#3676 merged 2026-10-14T05:53:28Z.
<!-- note:end t-018 -->

## t-019 — Animate enemies and bosses from their painted sheets

<!-- note:begin t-019 -->
Waits on the 20 enemy and boss sheets queued in silasfelinus/conductor#6158 (reworded to drop "frame" in the roster PR). Slice each one and wire move/tell/attack/hurt/defeat poses into the engine as enemies and bosses appear, with the single keyed sprite as the fallback.
2026-10-14: front-page half merged in silasfelinus/kind_robots#3680 (e874c1dba26edb90374707155db9984e434af93d): the toy box shows all 14 enemy families looping their painted cycles with a hover/tap move, the world map's boss panel plays the attack sheet, and the slicer joins column-stacked shapes (spring hare above its spring). 13 of 14 enemy sheets and 2 of 8 boss sheets (Madame Pressure, Prism Mole) slice 6/6; tea-kettle knight and 6 boss sheets are still rendering. Remaining: put the other families into the playable level with their behaviours.
Reconciled 2026-10-14: PR kind_robots#3680 merged 2026-10-14T06:37:47Z.
<!-- note:end t-019 -->

## t-020 — Gen-2 level engine: sub-areas, vertical rooms, midpoints, secret exits, campaign-wide switches

<!-- note:begin t-020 -->
GEN2-STANDARD.md section 2. Doors, pipes and ladders into sub-rooms with their own camera bounds; vertical shafts and climbs; a midpoint checkpoint per level; a second, hidden exit type that reports `secret` to the overworld (t-011); Valve Chapel switch state read by every level so pressed switches make outlined blocks solid campaign-wide; auto-scroll and haunted-maze (Hush House) exit logic. Deterministic replay tests for each: secret exit reachable, sub-room return position, switch persistence across levels and save/reload.

Fixed x-only checkpoint activation: pennants now require physical proximity, preventing distant upper routes from silently changing respawn. Added a deterministic upper-route bypass/contact replay in verifySavePlumberMovementReplay.test.ts. This is a partial t-020 slice; subrooms, secret exits and campaign switches remain. CI pending.

Verified checkpoint contact PR #5635 merged at dfa809b2; no open Plumber PR found. Reopen remaining Gen-2 room and secret-exit work, not complete.

Implemented the first authored alternate exit on Buried Meter (1-3), requiring deliberate grounded Down on the upper gear route, recording secret clears independently and unlocking Verdigris Chapel on the overworld. Added campaign reachability and save/reload regression assertions. Commit a62c6930, worker/save-the-plumber-t-020-secret-exit-n4b7. CI pending; subrooms, additional secret exits, switches and the chapel course itself remain incomplete.

PR kind_robots#5705 merged at 7e8b705 after all 11 exact-head workflows passed, including secret route footing, overworld, movement and save regressions. First alternate exit works; further rooms and switches remain.

Authored six additional secret exits in existing courses 3-2, 3-3, 4-3, 5-2, 6-2 and 7-3, opening their existing map links to three chapels and three Upstream Sky entrances. Added real stage clear/save roundtrip assertions and existing reachability flood covers all six. Branch worker/save-the-plumber-t-020-orchard-exits-r8c4 head 60cc223. CI pending; destination courses, subrooms and switches remain.

Merged kind_robots#5732 at 5ad37ebb after 10/10 exact-head workflows passed. Seven secret exits implemented; remaining persistent switches, destination courses and subrooms. Return to ready.

Added a playable Verdigris Chapel branch course and per-slot persistent solid switch blocks in Rainy Courtyard and Copper Greenhouses, using the existing normal-clear node memory without changing campaign indices or save format. Added map, goal-contact, reload and slot isolation regression assertions. Branch worker/save-the-plumber-t-020-valves-6f8c head b485c045. Partial engine scope; CI and further chapels/subrooms remain.

Verified kind_robots#5769 merged 2026-11-24 PT. Verdigris Chapel and persistent switch blocks delivered; remaining chapels, subrooms and vertical stages. Return partial scope to ready.

Generalized optional chapel entry, respawn, completion and backdrop; authored Brass, Cobalt and Rose Chapel courses and persistent per-slot switch blocks in Worlds 3, 4 and 6. Added map, death-reload, clear, save and fresh-slot regression coverage. App branch worker/save-the-plumber-t-020-chapels-v5c1 head d1190ef3. Full CI pending. Subrooms, vertical traversal, auto-scroll and haunted mazes remain.

Verified kind_robots#5821 merged at cdd5acb4. All four Valve Chapels are implemented with persistent per-slot switches. Return partial engine scope to ready: subrooms, vertical routes, auto-scroll and haunted mazes remain.

Implemented sealed pipe chamber detection, independently bounded camera framing, exterior masking and pipe transition cleanup across all eight existing late-world chambers. Added replay coverage for entry, camera lock, collection and return. App branch worker/save-the-plumber-t-020-rooms-x4n8 head e617951d. Partial engine scope; new vertical courses, auto-scroll and haunted mazes remain. Full CI and rendered acceptance pending.

Verified kind_robots#5861 merged at 187ed4b6 after 11/11 implementation workflows passed on a5fe62e8; branch janitor queued. Eight independently framed pipe chambers delivered. Return partial scope to ready for vertical routes, auto-scroll and haunted mazes; production deployment unverified.

Added a checkpointed forced-scroll stretch to Cottongear Coaster (4-2), 1.15px/tick, independent heroine control, front movement cap, visible and audible rear warning, life-loss and checkpoint reset, and an authored rail release. Added replay tests for lag, sprint, bounds, recovery and campaign checkpoint. Extracted committed-method probe passed (175 idle ticks to death, 321 sprint ticks to release). App branch worker/save-the-plumber-t-020-autoscroll-m7q2 head 2a8d0367. Full CI pending. Partial scope; vertical courses and haunted maze exit logic remain.

Verified kind_robots#5865 merged at 5cd16eff after all 11 implementation workflows and branch janitor completed successfully on f856915f. Coaster auto-scroll delivered. Return partial scope to ready for vertical traversal and haunted maze exit logic. Production deployment unverified.

Extended Neon Tiles (7-1) with a 224px sealed vertical chamber, 128px rope descent/ascent, intermediate ledges and three lower tokens. Retained original pipe, gear, and normal route. Added real-input regression for pipe entry, descent, reward, climb and jump back to pipe. Source geometry checks passed including preserved 32px main-route headroom and unchanged exterior. Branch worker/save-the-plumber-t-020-vertical-v9k3 head a28c63e2. Full CI pending; partial scope, haunted maze remains.

Verified kind_robots#5872 merged at 7e886a9 despite failed Maker Gameplay Contract run 45744757369: movement replay line 1097 fails on ladder descent. Reopen for urgent repair before haunted maze. The 18px heroine overlaps the ledges immediately adjacent to the 16px ladder, blocking descent. Branch janitor succeeded; production unverified.

Fixed merged vertical shaft regression by opening tiles either side of rope so the 18px heroine does not land on adjacent ledges during descent. Extracted actual updateClimb/moveY/ladder methods reproduced original failure and passed repaired descent to y=224 and ascent to y=96 (76/75 ticks). Kept full replay and added geometry assertion. Branch worker/save-the-plumber-t-020-shaft-repair-r4m8 head dfdbda93. Full CI pending. Haunted maze remains.

Verified kind_robots#5876 merged at 207116fb after 10/10 implementation workflows and branch janitor passed on dfdbda93. Full shaft replay green. Return to ready for haunted maze exit logic, final t-020 integrated acceptance. Production deployment not verified.

Implemented Drip Parlour (1-h) playable Hush House: three sealed rooms, conditional door graph with directional clues and looping wrong choices, checkpoint, normal and elevated alternate exit, independent camera framing, map unlocks and save persistence. Added overworld input regressions for false doors, normal and secret clears. Isolated committed-source geometry and all six graph transitions passed, as did actual door method probe. Branch worker/save-the-plumber-t-020-haunted-h8z4 head b244c8d4. Full CI pending; engine baseline delivered subject to integration checks, expanded authored courses and visual art remain in t-021 and later tasks.

2026-11-26 PT: kind_robots#5881 merged after pr-medic fixed its TS2532 (optional slot
secrets in verifySavePlumberOverworld.test.ts, 81aec00); TypeScript and all contract
checks green. Engine baseline complete; expanded Drip Parlour art, attic/cellar and
world variants continue in t-021.
<!-- note:end t-020 -->

## t-029 — Save the Plumber achievement upgrade: 12 or more live achievements

<!-- note:begin t-029 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 0 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5050 (d2de843), all checks green: 15 live arcade-prefixed achievements via a PlumberRun feat queue and mastered list (cross-session backfill; Every Heroine accumulates), Level Designer from the Maker store. Catalog run 43142839846 succeeded. Not wired: the two secret-exit achievements, because SECRET_EXITS_READY is empty so they could never be earned.
<!-- note:end t-029 -->

## t-030 — Add one water-traversal fixture that runs every heroine and the speed-route pilot through Tidecoat swimming

<!-- note:begin t-030 -->
Kaizen from the t-005 Tidecoat review (kind_robots#5899, merged baa1b62c). The Maker regression only swims the default heroine on one custom pool. Build one shared pool fixture in test:arcade-engine that runs all eight heroines (each Y special, hitbox and float) and the autopilot/speed-route pilot through dive, buoyancy, surface breach and water exit, and asserts no death, no stuck-in-tile and that unsuited heroines still die in water. Reversible test-only change unless it uncovers a defect.

Tidecoat shared pool fixture exercises every heroine, both predictive pilots, collision clearance, unsuited death, and swim exit. Fixed pilot swimming steering and surface stroke in kind_robots commit f98adccc on worker/save-the-plumber-t-030-tidecoat-8f19c2. Exact-head CI required before done.

2026-11-26 PT: PR kind_robots#5908 merged at 823dee3100d84c2f26353ac11dca8624abc967a4. All eleven implementation workflows and branch janitor completed successfully on exact head f98adccc. Shared Tidecoat fixture and predictive pilot fix satisfy t-030; no publication or deploy claimed.
<!-- note:end t-030 -->

## t-005 — Implement enemy interaction, held objects and powerup systems

<!-- note:begin t-005 -->
Enemy interactions, meaningful movement powers and traversal: retain patrol/chase/ambush/flyer AI, held/throwable enemies and objects, moving platforms, slopes, ladders/lifts, switches/destructibles, damage/i-frames, lives/continues, checkpoint and softlock tests. GEN2-STANDARD.md section 4 requires 5–7 powers, reserve, map inventory and original ride companion. Recorded merges #3758, #4804, #5615, #5617, #5633, #5806, #5833, #5840, #5850, #5886, #5899 and #5910 cover six powers (Springstep, Bottled Storm, Pocket Lift, Sailwing, Ballast Boots, Tidecoat), ladder/key/ramp, carry/throw Rivet Rollers, reserve, map inventory/save isolation and regressions. Latest receipt #5910 at 835f9aca: 11 implementation workflows plus janitor passed. Remaining: ride companion, authored water courses and campaign traversal placement/reachability, painted Ballast/Tidecoat and other pending power props; verify full interaction and softlock regressions. Do not resubmit existing art requests (#8035/#8062) without checking delivery. Production deployment unverified. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-005.

Implemented Tidecoat submerged B-button kick burst, bounded cooldown, reverse cancellation and wall-safe collision. Added all-roster, both-direction replay, cooldown, wall and dry-land regressions. App branch worker/save-the-plumber-t-005-kick-46bc head ca88fed7; exact-head CI pending. Partial scope; Gurgle and authored water courses remain.

kind_robots#5915 merged at f724e64e after all eleven exact-head workflows passed on 0238b659. Tidecoat kick, collision/cooldown and all-roster tests plus guide and Maker labels shipped. Remaining companion, authored water courses and painted prop acceptance. Deployment unverified.

App branch worker/save-the-plumber-t005-gurgle-b6d4 head 21951354 implements Gurgle mounting, surface swimming, water-charge hop, hit/puddle recovery, park/remount and checkpoint return. Added actual-input pool regression and control guide. Dedicated art, slurp/spit, scale plates and inter-course persistence remain; no full task closure. CI pending.

Verified kind_robots#5926 merged at 9fac0f20; twelve implementation workflows and branch janitor completed successfully on a09f27ea. Gurgle mounting, swimming, water hop and recovery shipped. Remaining slurp/spit, scale plates, cross-course persistence, art and campaign acceptance. Partial scope; production deployment unverified.

Mounted X can slurp a nearby live or stunned normal Rivet Roller, then spit it using existing kicked-roller physics. Wall occlusion and dismount guard added; ordinary wrench and unmounted carry behavior retained. Existing real-input Gurgle regression extended for capture, spit, target hit and wall rejection. Branch worker/save-the-plumber-t-005-slurp-9af12d at 6416468ff918f9cd82b97bf72fef2824a7705848; runtime CI pending. Partial scope; other slurp targets, scale plates, cross-course persistence, art and authored water courses remain.

Verified kind_robots#5951 merged at 5d5b87a8; exact-head Maker and contract checks passed, but browser workflow failed without returned jobs. Subsequent descendant #5957 merged with both Maker and browser workflows successful (e6f2b08f is 12 commits ahead, zero behind #5951 merge). Slurp/spit partial scope; other slurp targets, scale plates, cross-course persistence, art and authored water courses remain. Production unverified.

Mounted Wrench now slurps one reachable power/heart pickup or replenishes the water hop charge from nearby water. Reuses standard pickup collection, prioritizes rollers, preserves course water and blocks supplies behind walls. Added real-input supply/occlusion regressions and control guide. Branch worker/save-the-plumber-t-005-sip-e92f at f33a3441c58282d6fa6dce4eb3c2fe8bfadaa0a0. CI pending; scale plates, further small enemies, cross-course persistence, art and campaign water course acceptance remain.

PR kind_robots#5965 merged at 16f8b926; twelve implementation workflows and all relevant individual checks passed on 61a86938. Gurgle supply slurp and wall occlusion delivered. Remaining other small enemies, scale plates, inter-course persistence, painted art and water-course acceptance. Production deployment unverified.

Branch worker/save-the-plumber-t-005-gurgle-travel-f5d81a at a0a4677839d88da6b9e75c81a6857673da177f83 adds per-slot companion travel after mounted course clears; restore on later courses and reload, park at checkpoint after death, no charge transfer, no Maker/demo/Endless leakage. Added mount/clear/save/restore and slot-isolation assertions. CI pending; scale plates, additional authored water courses, companion art and remaining acceptance still open.

PR kind_robots#5975 merged at b7892f8d; exact-head a0a46778 all 17 applicable checks passed (autofix skipped), including browser, viewport, TypeScript and contracts; branch janitor passed. Companion travels between compatible courses and saves; water charges reset. Remaining scale plates, small enemy interactions, authored water courses and painted companion/prop acceptance. Production deployment unverified.

Branch worker/save-the-plumber-t-005-small-foes-8c21 at bc60958e10dad04621cf49da51c0c846f320dbc0 adds mounted Gurgle slurp for ordinary pumpbugs and cork crabs (one token) and leaping minnows (spout-hop charge); one target per press, wall occlusion and roller priority retained. Added actual-input regression assertions and guide copy. CI pending. Partial scope: scale plates, authored water courses and painted companion/prop acceptance remain.

kind_robots#5980 merged at 9a5a07ae; exact-head 2dfa6ef5 returned twelve successful implementation workflows and successful branch janitor. Mounted small-foe rewards and occlusion regressions shipped. Partial scope: scale plates, authored water courses and painted companion/prop acceptance remain. Production deployment unverified.

kind_robots#5995 merged at 13b29666; all 17 exact-head checks on a549038f passed (autofix skipped). Scale plates (_) and sluice gates (Z): Ballast Boots hold a plate only while she stands on it, a parked Gurgle holds it for good, sluices lift while every plate is down and never drop onto her; both glyphs in the Maker; real-input regression verifyCabinetSavePlumberScalePlates runs in the Maker contract workflow. Partial scope: authored water courses and campaign plate placement, painted companion/plate/sluice props remain. Pre-existing: verifyCabinetSavePlumberGurgle fails locally at 'dry mount can sip nearby water', also at 2dfa6ef5 (manual soak only); needs separate follow-up. Production deployment unverified.

App branch worker/save-the-plumber-t-005-water-regression-3d7c91 at 29838fa2b13d1cc07a03b820a3ae5d855baa36f7 fixes the documented dry Gurgle sip regression: check the exposed waterline instead of tracing into the middle of a water tile through the intervening ground. Mirrored geometric probe confirmed both clear paths and wall occlusion. Add the existing complete companion replay to Maker contract CI. Runtime CI pending. Partial scope: authored water courses and campaign scale-plate placement, painted art acceptance remain.

Verified kind_robots#5997 merged at 0dd408f0; eleven implementation workflows and branch janitor successful on 29838fa2. Maker workflow includes passing complete Gurgle replay; viewport rerun succeeded after Microsoft apt mirror 403. Remaining authored water courses, campaign plate placement and painted art acceptance. Production deployment unverified.

App branch worker/save-the-plumber-t-005-wharf-9c2f7e at 24fcbba3deedd12d6b497006fa038d4e9c6efebd adds a shallow four-tile water practice pool immediately after the Floating Wharves Gurgle barrel and Tidecoat pickup, with real-input mount, swim, charge and safe bank traversal regression. Verified 24 by 355 rectangular grid, empty approach and solid bottom, scoped two-file diff. Full gameplay CI pending; partial scope, other authored traversal and art acceptance remain.

Merged kind_robots#6009 at 5a8b06e4 after all ten exact-head workflows completed successfully on 24fcbba3, including the actual Gurgle input replay and full contracts. Floating Wharves safe introductory swimming pool delivered. Partial scope: additional authored water courses, campaign plate placement and original art remain. Production deployment unverified.

App branch worker/save-the-plumber-t-005-rootcellar-5b8c21 at 207c596ccf056d00a8fbfbeea795f832182e4c3c adds a pipe-linked optional Rootcellar sluice tunnel with a companion scale plate, low gate, token cache and a safe exit for solo players. Real-input regression tests unweighted gate, Gurgle parking, reward collection, remount and exit using a test barrel to represent arriving with companion. Geometry verified rectangular and previously empty, two-file diff. CI pending; partial traversal scope.

Verified kind_robots#6020 merged at ee3bd413; all ten implementation workflows and branch janitor passed on exact head 207c596c. Rootcellar companion sluice tunnel and input replay delivered. Partial scope: remaining water courses, fruit weight interaction and original art acceptance. Production unverified.

App branch worker/save-the-plumber-t-005-boneyard-92f81a at 0eacf4f23e7ac90a10abfcf610c6c1b540e9467a adds optional Glassboat Boneyard pipe-linked swim chamber, six-tile pool, Tidecoat supply and token reward. Input regression exercises Tidecoat solo and Gurgle mounted routes, both banks and safe return. Verified rectangular geometry and two-file diff; runtime CI pending. Partial traversal scope.

Verified kind_robots#6033 merged at eaf0fda7; all ten implementation workflows and branch janitor completed successfully on exact head 0eacf4f2. Glassboat Boneyard optional swim chamber and Tidecoat/Gurgle input regressions delivered. Partial traversal scope; other authored water courses, fruit weight interaction and painted art remain. Production deployment unverified.

App branch worker/save-the-plumber-t-005-fruit-plate at 128bc846 makes carried weight count on scale plates: a Pocket Lift crate thrown or placed on a plate's cell holds it down; lifting it off releases the plate and drops the sluice. Real-input regressions (throw onto plate, overthrow miss, walk through, lift off) in verifyCabinetSavePlumberScalePlates. CI pending. Partial scope: springfruit itself, authored water courses and painted art remain.

kind_robots#6040 merged at bf34a52c; all 17 exact-head checks on 128bc846 passed (Prettier autofix skipped), including maker-contract, which runs the extended scale-plate regression. A Pocket Lift crate thrown or placed on a scale plate holds it down until lifted off. Partial scope: springfruit carry/bounce, other authored water courses, campaign plate placement and painted art remain. Production deployment unverified.

kind_robots#6048 merged at ee50ff94; all 16 applicable exact-head checks on 70a573db passed (Prettier autofix skipped), including maker-contract running the new verifyCabinetSavePlumberSpringfruit regression. Springfruit (glyph x, Maker tile): landing from above bounces her high, X lifts/tosses, Down+X sets down, a resting fruit weighs scale plates, a hit drops it, a fruit lost in a pit regrows home. Rootcellar tunnel now has a fruit so solo players can weigh its plate. Partial scope: Apricot Slope springfruit placement, other authored water courses, campaign plate placement and painted companion/plate/sluice/springfruit props remain. Production deployment unverified.

kind_robots#6051 merged at a5f019ef; all 16 exact-head checks on 7f5ebce6 passed (Prettier autofix skipped), including maker-contract running the extended verifyCabinetSavePlumberSpringfruit regression. Apricot Slope (3-1) now grows three springfruits on its climb (cols 60, 116, 166); the checkpoint fruit bounces her onto the row-14 terrace a plain jump cannot reach. Partial scope: other authored water courses, campaign scale-plate placement and painted companion/plate/sluice/springfruit props remain. Pre-existing on main: verifySavePlumberInteractions fails at '1-2 no platform by gate 23' (not in CI; needs separate follow-up). Production deployment unverified.

kind_robots#6052 merged at d50fdd37; all 16 exact-head checks on e6453686 passed (Prettier autofix skipped), including contract shards and maker-contract. Fixes the pre-existing verifySavePlumberInteractions failure '1-2: no platform by gate 23': the new Overgrowth pistons let the hero vault the closed valve gate over row 0 (local probe: 347 crossings, some without Wildwater). Copper Greenhouses gate moved col 23 to col 6 and valve col 17 to col 4, so pistons, pipes and pearl route lie past the gate; Potting Shed and Wildwater replays turn the valve with the wrench first. All 34 Save the Plumber suites pass locally. Partial scope: other authored water courses, campaign scale-plate placement and painted companion/plate/sluice/springfruit props remain. Pre-existing unrelated: runArcadeCabinetSuites fails at Glitch Garden 'each garden opens faster' on main. Production deployment unverified.

kind_robots#6054 merged at e8c193fe; all 16 exact-head checks on 5099abe5 passed (Prettier autofix skipped), including maker-contract running the extended verifyCabinetSavePlumberScalePlates regression. Echo Sluice (6-3) gains an optional pipe-linked chamber (ground pipe col 12): two springfruits, two scale plates and a full-height sluice guarding a seven-token cache; one weighed plate leaves it shut, both lift it; solo-solvable without powers or companion, safe pipe return. Real-input replay covers walk/jump blocking, one-plate rejection, two-plate open, cache and exit. Gears, Levels, MovementReplay, Interactions and Springfruit suites pass locally. Partial scope: other authored water courses and painted companion/plate/sluice/springfruit props remain. Production deployment unverified.
kind_robots#6056 merged at 190085a8; all 17 exact-head checks on 04bb8ba2 passed (Prettier autofix skipped), including maker-contract running the extended verifyCabinetSavePlumberScalePlates regression. Moonpool Locks (2-3) gains an optional pipe-linked lock chamber (ground pipe col 10) where the canal gate opens backwards: a full-height sluice seals a three-token cache behind the arrival pipe, the only plate lies across an eight-tile lock basin, Tidecoat supply inside; weigh the far plate with the chamber springfruit or a parked Gurgle, then swim back. Real-input replay covers solo and mounted routes, sealed cache, safe exit. Partial scope: painted companion/plate/sluice/springfruit props and art acceptance remain. Production deployment unverified.
App branch worker/save-the-plumber-t-005-painted-props at 6244677f adds keyed painted-sprite slots for springfruit, scale plates (up/down) and closed sluice gates with code fallbacks retained; Gurgle idle/puddle slots already existed. Conductor ledger projects/save-the-plumber/art/WATERWORKS-PROPS.yaml (auto_submit) queues six Krea 2 renders for those exact destinations. Springfruit, ScalePlates, Gurgle, Preview, Art and Interactions suites pass locally. CI pending. Partial scope: render review and media delivery of the keepers (no plumber delivery route exists yet) and art acceptance remain.

kind_robots#6082 merged at 6db5fe98; all 18 applicable exact-head checks on 6244677f
passed (Prettier autofix skipped), including TypeScript, contract shards, maker-contract
and cabinet-viewport. Springfruit, scale plates (up/down) and closed sluice tiles draw
keyed painted props when delivered, code fallbacks retained; art test pins all six
destinations. conductor#8173 merged WATERWORKS-PROPS.yaml (auto_submit, six Krea 2
renders incl. Gurgle idle/puddle). Partial scope: render review, media delivery (no
plumber delivery bridge; Tidecoat/Sailwing keepers still 404) and art acceptance remain.
Production deployment unverified.

Delivery bridge: round ledgers (TIDECOAT/SAILWING/WATERWORKS) only render private
ArtImages; the media-direct art-prompts.yaml lane is what writes Plumber files (steam-vent,
brass-token, stage plates return 200 on media.acrocatranch.com; all eight new keys 404).
Added eight pending kr-arcade rows targeting props/{tidecoat,sailwing,springfruit,
scale-plate-up,scale-plate-down,sluice-gate} and cast/gurgle-{idle,puddle}. Partial scope:
render, live-URL verification and art acceptance remain. Production deployment unverified.

Last open scope (render, live-URL verification, art acceptance) verified 2026-11-29: all eight keyed Plumber art destinations (props/tidecoat, sailwing, springfruit, scale-plate-up, scale-plate-down, sluice-gate, cast/gurgle-idle, gurgle-puddle) return 200 image/webp on media.acrocatranch.com and kindrobots.org. Reviewed every image: original painted cel-shaded props matching their prompts on flat white grounds that the keyed-sprite loader removes; PLUMBER_ART.prop/cast paths in savePlumberArt.ts match. Powers, companion, water courses, scale plates, springfruit and regressions merged earlier (#6009, #6020, #6033, #6040, #6048, #6051, #6052, #6054, #6056, #6082). Production app deployment status separate.
<!-- note:end t-005 -->

## t-028 — Main-game standard: audit and close the gaps for Save the Plumber

<!-- note:begin t-028 -->
Main-game standard: use STANDARD-AUDIT-2026-11-12.md and docs/agents/main-game-standard.md. Verify title, settings, persistent saves, 12+ achievements (separate task), scrapbook, multiple painted endings, customizable heroine and three replay hooks. Recorded merges #5722, #5772, #5773, #5832, #5843, #5883, #5884, #5890, #5896 and #5901 delivered settings/contrast, achievement browser, separate New Game/Continue, three endings/epilogues, reset, taunts, reading options, name entry and repaired engine tests. Latest receipt #5901 at 9debf882 reports all 17 exact-head checks passed. Remaining: global account-backed saves and permanent unlocks across devices (reload, account isolation and reset), actual earned/deduplicated achievement records and generated badges, complete scrapbook including run outcomes and locked counts, distinct delivered painted ending plates, rendered finale/gallery screenshots and accessibility against the current main-game standard; do not repeat shipped controls. No production deployment verified. Keep ready until actual visual/acceptance evidence. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-028.

Added strict canonical v3 Plumber file validation and enabled the existing authenticated revisioned Arcade save endpoint for the Plumber slug, retaining user-scoped CAS and size limits. Added regression coverage for migrations, malformed files, property ordering, and album retention after slot erasure. Branch worker/save-the-plumber-t-028-cloud-4e8c2d head b30a8cf031f2ce36967b827d0218683ea264e7fa. CI pending. Partial scope: client account sync, owner isolation/reset/conflict tests and other main-game acceptance remain.

Verified kind_robots#5957 merged at e6f2b08f; thirteen implementation workflows completed successfully on exact head b30a8cf0, including Maker, TypeScript and browser contracts. Janitor cancelled; check branch separately. Authenticated v3 save validation and revisioned endpoint delivered; client sync and remaining main-game acceptance still required. Production unverified.

Added three-way save reconciliation for independent slot changes, explicit same-slot conflicts, intentional slot erasure, monotonic album and Endless records. Added regression assertions for first sync, conflicting progress/erase, remote-only progress and independent slot edits. App branch worker/save-the-plumber-t-028-reconcile-2e67 at 783fe8ebbe453373bf74334cf3e4bcc99e7b2b66. CI pending. Partial scope; wire client account synchronization and conflict handling next.

PR kind_robots#5968 merged at 07336ae9; all ten implementation workflows and fifteen individual checks passed on c37da08e (autofix job correctly skipped). Conflict-safe three-way save reconciliation and slot/album regressions delivered. Partial scope: wire client account synchronization, isolation and explicit conflict handling; other main-game acceptance remains. Production deployment unverified.

Account-scoped client save integration on worker/save-the-plumber-t-028-client-b7f39a at 8c355f1b5236ba825fad087ac3ac796e92d1c178. Device caches isolate accounts and guests, pull before cabinet launch, PUT with expected revision, preserve local and server copies on conflict, expose sync status, and add account-switch/conflict regression coverage. CI and rendered acceptance pending; explicit conflict resolution and guest migration choice remain. Partial t-028 scope.

PR kind_robots#5974 merged at c46eede4; exact-head 27633a63 all 18 applicable checks passed (autofix skipped), including TypeScript, browser, viewport and contracts; branch janitor passed. Account-isolated client synchronization delivered. Remaining explicit conflict resolution, guest import decision, cross-device acceptance, scrapbook/ending art and final acceptance. Production deployment unverified.

App branch worker/save-the-plumber-t-028-album-83b1fa at 2c9454d24b66c2e6b41c615013c47265cc9b0354 archives first campaign finales and game-over outcomes before continue resets, preserving heroine name, outcome, node, score, falls, time and collectible counts across slot deletion and cross-device merges. Collection shows latest 12 memories (bounded for shared 8 KiB save envelope), correct account/guest copy and pearl counts. Added validation, deduplication, merge, bounded history and actual game-over regression. Four-file diff verified; runtime CI pending. Partial t-028; explicit account conflict resolution and remaining generated art/acceptance still open.

Verified kind_robots#6049 merged at cb4302f0. All eleven implementation workflows and branch janitor completed successfully on exact head 6798655c. Persistent recent adventure memories, cross-device deduplication and retention after slot erasure delivered. Partial scope: explicit conflict resolution, guest import and outstanding generated art remain. Production deployment unverified.

App branch worker/save-the-plumber-t-028-conflict-3d8af6 at a79b34fa7e63f5c4d07122a66915afbb04c01bb8 adds explicit settings-based device/account conflict selection with slot summaries, preserves independent changes and album history, validates fresh remote revision before accepting choice and uses CAS on writes. Regressions cover stale choices, owner isolation, both preferences, independent changes and missing-account recovery. Five-file diff reviewed; runtime CI pending. Partial scope: guest import and remaining art/acceptance.

Verified kind_robots#6060 merged at 58bc2c72 after all thirteen reported exact-head workflows succeeded on 6961c5e6. Explicit device/account conflict choices, preservation of independent slots and album, stale revision guard and missing-account recovery delivered. Guest import and remaining art/acceptance remain. Deployment unverified.

App branch worker/save-the-plumber-t-028-guest-d84b2f19 at ee7b0c350e463d26044352907f8187abc43f8cc2 adds explicit guest-to-account copying via Settings, empty-slot-only import, souvenir merge, size and owner guards, revisioned account sync and guest retention. Added actual cloud mock regression for account isolation, existing slot preservation, duplicate import, full slots and guest retention. Runtime CI pending; remaining art/acceptance partial scope.

Verified kind_robots#6070 merged at 4283bbd2; all eleven exact-head workflows and branch janitor succeeded on 774f5168. Explicit guest copy into empty account slots, retention and scrapbook merge delivered. Remaining original artwork and full acceptance. Deployment unverified.

2026-11-28 14:55 UTC production acceptance (kindrobots.org/play/save-the-plumber, Playwright, signed out): title menu, scrapbook Worlds, Achievements and Endings render at 390/820/1440 px with 0 page errors, 0 broken images and no horizontal overflow. Art gap closed: all 15 achievements return generated badge art (ArtImage 270282-270296) and all three ending plates (finale-reversal, finale-clockwork-gift, finale-open-tap) serve 1344px image/webp. A seeded guest album with all three endings shows 3 of 3 discovered with distinct painted plates and titles; locked state blurs the plates with hints. Defect found: phone footer wrapped TITLE MENU / ESC BACK; fix in kind_robots#6099. Remaining agent-verifiable gap: signed-in cross-device save acceptance (needs an account session) and an in-run finale cutscene render; then flag for human playtest.

2026-11-28 in-run finale acceptance via the real cabinet fixture (real arcade store, production art proxied): cleared 8-4 Valveheart with no gears, all 33 gears, and all gears plus all 8 secret exits at 390/820/1440 px. Defect found and fixed in kind_robots#6109: archiveOutcome called crypto.randomUUID(), absent outside secure contexts, so on plain HTTP the first campaign clear threw in the frame loop and froze on STAGE CLEAR. plumberRunId() now falls back to getRandomValues/Math.random with the validated 36-char shape, plus a regression. After the fix all 9 runs reached victory with 0 page errors and no overflow; the distinct painted plates finale-reversal, finale-clockwork-gift and finale-open-tap render with correct title, lines, epilogue, Teo and tally. Golden Gear prop art still 404 on production (fallback cog drawn; ArtJob 38620 pending). kind_robots#6109 merged at 31eaab15 after all 17 exact-head checks passed on e89cf32b. Remaining: signed-in cross-device save acceptance (needs an account session), then flag for human playtest. Production deployment of #6109 unverified.

2026-11-29 golden-gear art: the request row carried ArtJob 38620, which is the water-heart render (DONE), so the Golden Gear was never submitted and recovery could have adopted the water heart as its image. Kind Robots lookup by request key returns no golden-gear job. Cleared the bogus id so Auto Art Generate submits it, and added tests/test_art_request_job_ids_unique.py so two requests can't share an ArtJob again. Remaining: the golden-gear render, then signed-in cross-device save acceptance. Under the 2026-11-27 main-game direction that check is nonblocking and goes to the playtest handoff.

2026-11-29 close: Golden Gear prop now served on production
(kindrobots.org/images/arcade/save-the-plumber/props/golden-gear.webp, HTTP 200
image/webp, ArtJob 79029, art-prompts status done); visually inspected as the gold cog
with sapphire hub, not the water heart. With badges, ending plates, scrapbook, settings,
account saves/conflict/guest import and in-run finale all delivered and verified, the
main-game audit scope is complete. Nonblocking playtest handoff per main-game-standard
2026-11-27 owner direction: signed-in cross-device save acceptance not run (no account
session); production deployment of #6109 not separately verified. Game-level playtest
flag still waits on the open Gen-2 tasks.
<!-- note:end t-028 -->

## t-041 — Gen-2 3-c: Brass Chapel

<!-- note:begin t-041 -->
Canonical beat sheet: GEN2-WORLDS.md 3-c; new authored course, not a reused placeholder. 3-c Brass (gold) | 3-2 ⇢ sealed root tunnel | High-road stairs to upper routes | Upper routes in 4-1, 5-1, 7-1, 8-2; cache in 3-3 | | 4-c Cobalt (blue) | 4-h ⇢ inside the mirror | Dams, underwater floors, current breaks | 2-2, 2-4, 6-3, 8-1, sky-1 | | 6-c Rose (pink) | 6-2 ⇢ the dead glowpipe | Crystal bridges that stay solid unlit; chase rails | 6-2, 6-4, 7-2, 7-4, 8-3, sky-4 | Verify switch and permanent saved effect, cache revisit and chapel-free routes; target 60–90 seconds. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-041-brass-9f6c3e at 2617845e adds a three-key gallery Brass Chapel nave, immediate switch activation, outlined gold stairs in four later courses and a Firefly Canopies token cache. Actual-input full nave and cross-course saved switch assertions added; scoped three-file diff, runtime CI pending. Remaining cache revisit gameplay, original art, and device evidence must be verified before done.

Verified kind_robots#6186 merged at af06b7fb; all 19 applicable exact-head checks passed on 77c40ea4 (Prettier autofix skipped), including maker, browser, viewport, TypeScript and branch janitor. Expanded Brass Chapel nave, three key galleries, immediate gold switch and persistent high-road stairs delivered. Remaining cache revisit gameplay, original art and device evidence. Partial scope; production deployment unverified.

App branch worker/save-the-plumber-t-041-cache-f19c7a at 6d61bf91 implements the separate post-clear cache room, one-time 20-token/1-up/Springstep vial reward, six-slot saved power-vial roll, map X equip, full-roll retry without reward loss, and real-input save/return regression. Four-file scoped diff verified; CI pending. Original art and device/route acceptance remain; no human gate.

2026-11-29 PT: kind_robots#6195 merged at cd82028c after all 18 applicable exact-head checks on aca550b3 completed successfully (Prettier autofix skipped). Post-clear cache room, one-time reward, six-slot saved power-vial roll, map equip and save/return regression delivered. Remaining: original art and device/route acceptance. Partial; returned to ready.

Conductor branch worker/save-the-plumber-t-041-art-77e52b at 84bfaed0 stages one dedicated Krea 2 Brass Chapel nave background via the existing media pipeline; no ArtJob ID or render claimed. Generic reviewed job 43440 is a small valve-room concept, not the authored long nave. App branch worker/save-the-plumber-t-041-acceptance-77e52b at 9f29acde binds the exact media path with headless fallback and contract tests. Partial: artwork render, media delivery, decoded visual and route acceptance remain. CI pending.

App #6208 merged c771e1ca; all 16 applicable exact-head checks passed (autofix skipped). Conductor #8246 merged 20f82584; latest handoff succeeded, earlier handoff check failed and processor cancelled. Art request save-the-plumber-stage-3-c-brass-chapel now DONE, job 79536 recorded on main. Media decode not independently verified; connector shell DNS unavailable. Remaining chapel-free route acceptance and decoded visual proof. Return to ready.

Complete under the owner-directed finite acceptance standard. Merged kind_robots#6186, #6195, #6208 and conductor#8246; latest applicable gameplay, TypeScript, viewport and browser checks passed. Maker-contract job 141622952562 verifies the 61.8-second actual-input nave, three keys, persistent switch effects and cache replay. Secret-exit footing verifier passed; Rootcellar's authored secret exit opens Brass. Independent graph traversal of current savePlumberGen2Worlds.json with no secret exits or chapel clears reaches all eight castles and all five Brass target stages; unpowered stairs add no collision. Dedicated Krea 2 ArtJob 79536 submitted in run 46363392310; run 46363399109 job 141678221561 explicitly verified its exact media path already present and marked it done. Stage plate binding merged. Independent live image decode unavailable in this harness; nonblocking playtest observation, not a human gate. No production deployment claimed.
<!-- note:end t-041 -->

## t-012 — Produce illustrated world art, enemy animation, sound and cinematics

<!-- note:begin t-012 -->
Rich original illustrated world/background/foreground layers, heroine animation states, bosses and props; evocative palette families and art-readable collision planes, original music/sfx, skippable intro and world transitions, rescue/ending credits, subtitles and reduced-motion support. Track ArtJob IDs and delivered asset URLs, never call queued art done. 2026-10-13: 84 in-game assets queued (32 stage plates, 8 ground tiles, 14 enemies, 8 bosses x idle/tell, Teo sprites, 8 items, 4 cutscenes); see ART-PLAN.md. Queued, not yet verified delivered.

Original per-world chiptune score (eight distinct motifs) and a boss theme, using the existing gesture-unlocked Arcade cabinet mixer, are committed to worker/save-the-plumber-t-012-music-20261123T0404-au7m. Added score and scene-transition assertions to the existing preview test. Scope is partial: rendered soundtrack, unique effects, remaining art, cinematics and integration verification still require work.

Verified original world and boss music PR #5630 merged at 75e06c20; jump and landing cues are delivered. Return remaining original effect and audio integration work to ready, not done.

Implemented 15 original action cues for pickups, keys, bolts, checkpoints, health, powers, gears, springs, portals, tools, boss hits, damage, death and extra lives. Added actual interaction replay, cue fallback and non-stacking damage tests in cabinet CI. Commit 5763d97e, worker/save-the-plumber-t-012-effects-b8m6. CI pending; remaining cinematic, rendered asset and full audio acceptance remain.

2026-11-23 PT: PR kind_robots#5708 merged at 86ca2f4 after all 11 reported exact-head workflows completed successfully, including Arcade Cabinet Browser Contracts run 45333362973. Fifteen original responsive cues and deterministic trigger regression shipped. Music settings, device audition and remaining cinematic/art delivery still need verification; this is partial t-012 work.

Added real Pinia cabinet browser coverage for cold audio unlock, actual mixer mute and volume, and preference reload. App branch worker/save-the-plumber-t-012-audio-browser-e7k3, commit 9eb607c. CI pending; remaining art and device audio acceptance stay open.

PR kind_robots#5711 merged; real cabinet audio unlock and persistent settings browser coverage added. Remaining cinematics and asset verification stay open.

Partial t-012: kind_robots#6190 merged at 3979b2a3 after all latest-head checks completed successfully. Calm motion (still camera, defaulted from prefers-reduced-motion) now holds story cinematic panels still and stops the boss tell shake; cabinet Motion switch and Settings "Calm motion" toggle added, with assertions in verifySavePlumberReading. Rendered asset delivery verification and device audio acceptance remain open.

2026-11-29 PT asset-delivery verification: all 180 save-the-plumber-* requests in projects/art-prompts.yaml return HTTP 200 at their kindrobots.org source_url. 30 done rows (9 heroine motion sheets, 16 world ledge/block tiles, 5 props) had no ArtJob ID; unique prompt matches recorded ArtJobs 39532-39568 (all DONE with ArtImages). Every request now has a tracked ArtJob and live URL. Remaining: device audio acceptance and in-game integration review of the delivered art; partial, stays ready.

2026-11-29 PT partial t-012: the in-game art integration review found the delivered cutscenes/credits-vista.webp was never drawn and the game had no rescue/ending credits. kind_robots#6213 merged at ce4dfbe after all 21 latest-head checks completed successfully (one autofix skipped). After the final finale the run now rolls skippable credits over credits-vista (heroine, Teo, all eight bosses and their worlds). Calm motion shows still pages and slow reading lengthens the roll. Covered by verifySavePlumberCredits.test.ts, and a Chromium render was checked with the live art. Review result: boss -tell plates and legacy heroine-a* sheets are intentionally unused (attack and roster sheets replace them). Every other delivered asset has a runtime slot. Remaining: device audio acceptance.

Finite original art/audio/cinematics scope complete under Nov 27 owner direction. #5630 music and #5708 original 15 cues merged; #5711 actual Pinia cabinet browser audio unlock/mute/volume/reload regression merged; #6190 reduced motion and #6213 skippable illustrated credits merged. #6213 exact head 30293a04: 21 applicable checks passed, autofix skipped, including browser, viewport, maker and production image. Previous worker verified 180 original asset URLs and recorded missing ArtJob IDs in conductor#8238; #6213 integration audit confirms all except deliberately superseded boss tell/legacy heroine sheets have runtime slots. Physical device audition not performed here and transfers to playtest under the existing standard; no concrete audio defect reported. Gen-2 motion expansion remains separately owned by t-024/025/026 and world courses. No deployment or publication claimed.
<!-- note:end t-012 -->

## t-021 — Gen-2 World 1: re-author Bluebell Pipeworks as a full SMB3/SMW-class world

<!-- note:begin t-021 -->
Build World 1 to the GEN2-WORLDS.md graph: 6-9 nodes including a fortress, a Hush House, the first Valve Chapel and at least one secret exit, each level 3-6 minutes with sub-areas and a real secret. Wire the GEN2-ROUND-1 overworld plate and far-sky plate. Record first-clear times. This is the agent-verified production template for Worlds 2-8; human verdict is not a prerequisite. Completion checkpoints: 1-1, 1-2, 1-h and cottage, 1-3 and chapel, 1-f including Foreman Flange, 1-4 and 1-castle. Verify each authored beat, original art and route timing against GEN2-WORLDS.md.
Authored Rustbolt Keep (1-f) key chambers with two full-height bolts, a midpoint checkpoint, optional piston/steam token routes and a normal exit gating the main road. Added actual-input overworld replay for both keys, locks, checkpoint, clear and persisted map unlock. Committed geometry probe passed; full gameplay CI pending. App branch worker/save-the-plumber-t-021-rustbolt-k9v2, head 7d7e5fdc. Partial t-021; Foreman Flange, remaining fortress beats and expanded World 1 still required.
Verified kind_robots#5889 merged at b6121a1a after all ten implementation workflows passed on exact head 6db6c157. Rustbolt Keep key chambers and persisted map unlock shipped. Branch janitor queued. Partial World 1 scope; Sluicegate Steps, Foreman Flange, expanded rooms, art and full acceptance remain. Production unverified.
Implemented the first playable Sluicegate Steps dam climb (76 columns), rope, spring and elevated token routes, spillway checkpoint and exit gating the castle. Kept the legacy castle code 1-4 distinct from the dam runtime code 1-sluice and node 1-4, with regression coverage for map entry, input-driven climb, camera ascent, checkpoint respawn, clear and persistence. Geometry probe passed. App branch worker/save-the-plumber-t-021-sluice-s7m3, head 7e82d59f. Full gameplay and TypeScript CI pending; partial World 1 scope.
PR kind_robots#5893 merged at 5903f437; all eleven implementation workflows and branch janitor passed on 8c786ef9. Sluicegate Steps baseline delivered. Remaining World 1 scope stays ready.
Authored Rainy Courtyard's first optional sealed pipe chamber, with a token trail, Springstep reward, bidirectional travel and camera framing. Added cabinet replay covering actual movement, both portals and no duplicate pickups. App branch worker/save-the-plumber-t-021-cellar-a7f3 head 9991e8fa. Partial World 1 scope; CI pending, further authored rooms and Foreman Flange remain.
2026-11-26 PT: kind_robots#5913 merged at e67d7a81; all ten reported exact-head workflows passed. Rainy Courtyard's optional pipe chamber and input-driven reward replay shipped. Partial scope: remaining World 1 rooms, Foreman Flange, Wildwater, art and full route timing. Deployment unverified.
Authored Copper Greenhouses potting shed with paired pipe access, Pocket Lift, a practice crate and token trail; deterministic real-input regression checks carry, throw, reusable step, return and pickup isolation. App branch worker/save-the-plumber-t-021-potting-4b7e head 3a1e86a4. Geometry checked; runtime CI pending. Partial World 1 scope; Foreman Flange and Wildwater remain.
[Earlier history (34,289 chars) archived verbatim to projects/save-the-plumber/T021-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
App commit 8a6f5da0b424cd3f4efb35bffad4cd2604a98e30, planned branch worker/save-the-plumber-t021-tower-47cb91. Adds seven pressure-system traversal sectors and 1400 columns before original Pump Tower boss approach: vertical staircases, inspection ducts, exposed gusts, condenser descent, spring/piston gallery, forced-scroll emergency exhaust and final landings with four checkpoints. Original boiler room, Gear, Tower Tilt and arena unchanged. Adds rail release, elevation, belt, gust, gate and full-route/no-death regression. Exact scoped diff inspected; gameplay CI and timing pending. Boss phase-two and phase-three mechanics remain separate acceptance work, as do original art/device checks. Partial t-021.
KR #6453 merged 3784ba4e3becfcc4347a7d3c40da49fd5070e725. Exact head a36e6863b3d43fa4795bcef14e912de5d1756a8c: 19 successful checks (including prune), autofix skipped. Maker job 144156481204 measured Pump Tower 242s, full route no-death regression passed. World 1 broad pacing targets reached. Remaining Madame Pressure authored phase mechanics, alternate/first-clear evidence, art and device acceptance. Production unverified.
App commit 4871bf48514d49d3ae66e0346ebc504495b9bacf, planned branch worker/save-the-plumber-t021-pressure-4b6ec9. Madame Pressure now has gauge tell, second-phase steam float zones and third-phase ordered Storm-only relief valves, repeatable local refill, wrong-order reset, pressure waves, numbered visual cues and pilot input logic. Arena threshold and actual projectile-input fixture plus full cold clear regression added. Scoped diff inspected; gameplay CI and timing pending. Remaining alternate/first-clear evidence, art, device and world integration acceptance. Partial t-021.
KR #6460 merged ac8837c0863a32117fea266d25405527a0a19e79; exact head c9367795147dc7a713a8c75b8b02f671c0b14540, 19 successful checks including prune, one autofix skipped. Three-phase boss, actual Storm inputs, dialogue shield and cold route passed. Remaining integrated World 1 normal and alternate-route acceptance, first-clear proxy, delivered original art and device checks. No further broad length expansion.
App commit f85d6d92568f685c754b229a5f58740ecf9134c3, planned branch worker/save-the-plumber-t021-integrated-31fd8b. Replaces synthetic castle-clear fixture with a seven-course normal saved-adventure replay using shared real-input route drivers, unlock checks after every clear, no-death assertions, measured per-course first-visit agent timings, World 2 warp and reload. No direct stageClear calls or prefilled completion flags in this integrated test. Existing secret and chapel tests retained. Scoped diff inspected; CI pending. Remaining actual original art/device evidence and any replay failures. Partial t-021.
KR #6466 merged d3eb3671b5eb8ebbdea19c7e9cacc6d1f68bde6b, exact head 09812416ef99ebc635c7f8ab32bfe741dd6bf0e4 all 17 substantive checks successful including prune, autofix skipped. Maker 144591452226 integrated normal saved campaign to World 2: 124.0/140.0/111.9/276.9/138.8/147.0/233.4s, one Copper checkpoint recovery, all other courses deathless; reload and prior paths pass. #6465 device/control and synthetic interior integration merged. Five principal Bluebell plates previously delivered/hash verified; outstanding live media for three sprites and two Foreman poses. Keep t-021 open for remaining media acceptance only, no further construction. Production access unavailable in connector sandbox; read-only runner evidence next.

COMPLETE: World 1 Bluebell Pipeworks authored courses, secrets, Wildwater, chapel, fortress, boss and castle, integrated normal saved adventure, device controls, and original media acceptance. Prior #6466/#6465 and current maker run 47265583022 verify seven-course progression (124.0/140.0/111.9/276.9/138.8/147.0/233.4s, one Copper checkpoint recovery), secret/chapel checks and viewport/input evidence. Expert allocation previously verified, scripted first-visit evidence is not human novice timing. Five principal keepers previously delivered/hash verified; audit 47225828733 job 144679745239 verified teacup 80663/284402, wallpaper 80666/284424, bloom 80664/284403. Its only failed destinations were the two Foreman poses, now written and independently checksum verified by approved installation run 47269553295 job 144828643864 after conductor#8407 merged. Both verified=true, complete=true, HTTP 200. Actual-art Foreman viewport evidence in KR #6481/#6482; no remaining original World 1 blocker. Owner authorization restricted to these files, no public release or human playtest verdict claimed. Proceed with World 2; t-024 remains separate whole-campaign art scope.
<!-- note:end t-021 -->

## t-097 — Gen-2 1-1: Rainy Courtyard

<!-- note:begin t-097 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-097 -->

## t-098 — Gen-2 1-2: Copper Greenhouses

<!-- note:begin t-098 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-098 -->

## t-099 — Gen-2 1-h: The Drip Parlour

<!-- note:begin t-099 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-099 -->

## t-100 — Gen-2 1-3: Buried Meter

<!-- note:begin t-100 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-100 -->

## t-102 — Gen-2 1-f: Rustbolt Keep

<!-- note:begin t-102 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-102 -->

## t-103 — Gen-2 1-4: Sluicegate Steps

<!-- note:begin t-103 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-103 -->

## t-104 — Gen-2 1-castle: The Pump Tower

<!-- note:begin t-104 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-104 -->

## t-105 — Gen-2 2-s: Chandler's Shop gameplay and persistence

<!-- note:begin t-105 -->
Extract the already-required Chandler's Shop implementation from t-038 so it can proceed independently of course art delivery. GEN2-WORLDS.md defines token purchases of Tidecoat, Springstep, Gurgle Whistle and Spare Heart; Captain Barnaclejack keeps the till after clearing 2-castle. Implement a real visitable shop at existing node 2-s with readable prices, affordable and unaffordable purchase outcomes, persistent token and reward changes, post-castle NPC replacement, and safe return to the map. Test actual input, revisits and save restoration; preserve all existing course unlocks and do not require shop visits for the main route. Use existing art/fallbacks; no new art requests, production media writes or publication. This task is gameplay implementation only. Final world integration, art receipts and complete device acceptance stay in t-038.

KR 14d0f5926838121c278e6ad834ae9c2549e4d760 implements Chandler shop mode with map access, four token purchases, shared six-slot Tool Roll, save decoding, item use including Gurgle recall and extra starting heart, post-castle keeper swap, full/poor rejection and map return. Shop excluded from course completion. Existing inventory contract extended with real-input purchase, map walk, save reload, capacity and post-castle fixtures. Chosen provisional prices 20/20/15/15. Scoped four-file diff inspected; runtime CI pending. Planned branch worker/save-the-plumber-t105-shop-d7a3e9. No art generation or production write.

KR #6751 merged b573fd58f78add861d4665765630737386331017; final head 3567ce4275bc86507d0116e40fe2c88276b487dd. Twelve workflows passed including dedicated Maker run 47788155747 job 146523430857 step 8, log Save the Plumber map inventory and Chandler shop: OK. Actual-input map visit, four purchases, insufficient funds/full tool roll, save round trip, whistle and extra heart, return and post-castle keeper verified. Browser run 47788155821 cancelled after all three Plumber-specific steps passed; branch janitor cancelled but branch absence verified. Scope is gameplay only; final world device/visual and artwork delivery acceptance remains t-038. No production deployment verified.
<!-- note:end t-105 -->

## t-031 — Gen-2 2-1: Floating Wharves

<!-- note:begin t-031 -->
Canonical beat sheet: GEN2-WORLDS.md 2-1; extend Gen-1 spine 2-1 without confusing it with node ID 2-1. 2-1 Floating Wharves (level, Gen-1 2-1, 4 min). Introduce currents and bobbing piers in a first half without a companion. Mid: the fish market, where Gurgle hatches from a rain barrel. The second half teaches slurp, spit and spout hop over open water. Sub: an under-pier tunnel. Secret: the Gear is on a buoy chain that only a spout hop reaches. Wildwater, "High Tide": the sea rises and the wharves become a swim course, with crane tops as islands. Test: a run of sinking piers in a cross-current, with clockwork minnows leaping. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

kind_robots#6147 merged at 995c508e after all 19 exact-head checks passed on f911f73d (Prettier autofix skipped). Delivered the 2-1 Wildwater "High Tide": the pierhead Wild Tap floods cols 47-124 from row 19 into a swim course, old blocks stand as crane tops, Pearl on a crane-top ledge above high water; only a Tidecoat/Gurgle swimmer may turn the tap; drains on Pearl or death. Real-input regression covers guard, flood, swim-and-leap to Pearl, drain, spent tap and drowning reset. Partial scope: fish-market Gurgle hatch (barrel still at col 5), under-pier tunnel, buoy-chain spout-hop Gear, sinking-pier test run, first-clear timing and device evidence remain. Production deployment unverified.

Authored the 2-1 under-pier tunnel sub-area: a pipe (D col 190 row 16) in the wharf dip past the midpoint drops into a sealed tunnel beneath the far pier (cols 213-239, rows 15-22) with a five-token floor trail, two one-way catwalks with three-token clusters and a water heart; High Tide (cols 47-124) never reaches it. Real-input regression verifyCabinetSavePlumberUnderPier covers entry, both catwalks, return, no token farming and zero deaths. Local: new suite plus Levels, Gears, Wildwater, Gurgle, WorldOneRooms, Maker, Overworld, MovementReplay and ScalePlates suites pass. App branch worker/save-the-plumber-t-031-market-a4c1 head 9b6861b8; runtime CI pending. Partial scope: fish-market Gurgle hatch, buoy-chain spout-hop Gear, sinking-pier test run, first-clear timing and device evidence remain.

kind_robots#6151 merged at ebcd6f1d after all 17 applicable checks passed on exact head 9b6861b8 (Prettier autofix skipped). Delivered the 2-1 under-pier tunnel sub-area: a pipe in the wharf dip past the midpoint, a sealed tunnel beneath the far pier with a floor token trail, two one-way catwalks, a water heart, and a real-input regression (verifyCabinetSavePlumberUnderPier). Partial scope, so t-031 goes back to ready. Remaining: fish-market Gurgle hatch (the barrel is still at col 5), the buoy-chain spout-hop Golden Gear, the sinking-pier test run, first-clear timing and device evidence. Production deployment unverified.

kind_robots#6163 merged at 55b4aa4a after all 18 applicable exact-head checks passed on ff6d0b1c (Prettier autofix skipped). Delivered the 2-1 secret: the Golden Gear now hangs on a buoy chain (col 257 row 12, rendered chain and buoy) above plain-jump reach over the far bank; only a charged Gurgle spout hop reaches it. New buoyGear stage flag; the plain-move gear check now proves this Gear is out of plain reach. Real-input regression verifyCabinetSavePlumberBuoyGear covers dry miss, pool charge, single launch out keeping the charge, spout-hop pickup, no deaths. Local Playwright canvas render of the chain verified with 0 page errors. Partial scope, back to ready. Remaining: fish-market Gurgle hatch (barrel still at col 5), sinking-pier test run, first-clear timing and device evidence. Production deployment unverified.

kind_robots#6167 merged at 733be6c9 after all 18 applicable exact-head checks passed on 69556a98 (Prettier autofix skipped). Delivered the 2-1 fish-market Gurgle hatch: the rain barrel moved from the start (col 5) to the midpoint market plateau (col 168 row 13, just before the col-176 checkpoint), so the first half is crossed without a companion. A canvas rain barrel brims with Gurgle peeking out and stays empty after the hatch (extra cue). Respawn fix: a death before the market keeps Gurgle in his barrel instead of parking him at the start checkpoint. Real-input Gurgle regression covers no companion at start, death-before-market, walk-and-hatch, and death-after-checkpoint remount. BuoyGear mountedAt now starts on the plateau. Locally Gurgle, BuoyGear, UnderPier, Wildwater, ScalePlates, WorldOneRooms, Levels, Gears, Preview, MovementReplay, Overworld and Maker passed, and a headless canvas render showed 0 errors. Partial scope, back to ready. Remaining: sinking-pier cross-current test run with leaping clockwork minnows, painted market art, first-clear timing and device evidence. Production deployment unverified.

kind_robots#6168 merged at ce1199d0 after all 18 applicable exact-head checks passed on efefb1ac (Prettier autofix skipped). Delivered the 2-1 Test: the last channel before the goal (cols 307-324) is open water crossed on four sinking piers (cols 309/313/317/321) that settle under her and bob back up, a westward cross-current pushes pier riders and swimmers, and four clockwork minnows leap through the gaps on staggered beats; gap tokens reward short hops. New StageDef.sinkingPiers and pier platform with plank, bubble and current-foam rendering; autopilot/demo ride fixed decks. Real-input regression verifyCabinetSavePlumberSinkingPiers covers open channel, idle drown, current push, render, a timed crossing riding every pier with no hits, resurfacing and goal clear; a naive full-speed run crosses from 34/170 start phases. All Save the Plumber cabinet and verify suites passed locally. Partial scope, back to ready. Remaining: painted market art, measured first-clear timing and device evidence. Production deployment unverified.

kind_robots#6171 merged at d1ee5e79 after all 15 applicable exact-head checks passed on
71ba9a4e (Prettier autofix skipped). Added reproducible measured clear times: npm run
report:plumber-clear-times (utils/scripts/reportSavePlumberClearTimes.ts) plays each
stage with the autopilot at the fixed 60 Hz tick. Measured 2-1 Floating Wharves expert
route: 35.4 s (2126 ticks), 355 cols, 0 deaths. That is a floor, not a human first
clear: it skips the under-pier tunnel, buoy Gear and High Tide, and rides fixed piers.
It is still far below the 4 min beat-sheet target. Every campaign stage routes in 34-99
s, so the 3-6 min level length is unmet campaign-wide (also relevant to t-021 World 1).
Partial scope, back to ready. Remaining: level length or route expansion toward the 4
min target, painted market art and device evidence. Production deployment unverified.

Conductor branch worker/save-the-plumber-t-031-market-6c83af at 011d8d3e2ad7d828eac1ffb6de7fd20ca79d5343 adds auto-submit Krea 2 market art ledger with a painted fish stall and full/empty Gurgle barrel poses, exact runtime destinations. Kind Robots same branch at 0c627b312e9b945f22008b42977f447168cedd84 draws the stall behind gameplay (omits it in high contrast) and swaps barrel sprites on hatch, preserving fallback and live bubble cue. Audited existing ledger keys and scoped diffs. Render, keeper review, delivery, CI and device evidence pending; no ArtJob IDs yet. Partial t-031; duration and art acceptance remain. Both PRs must be reconciled before returning to ready.

Verified both paired PRs merged: conductor#8323 at 72508cbd4ab2eff48bdcb140d714fad60dc92196, head e8b1071773295b596378d8c38612c5868a2a4773 (24 success, 3 skipped); kind_robots#6332 at 616d205a7c32d8589aeeaea6cc83f5b461840182, head 4a9377d80e28e24f35f206524706048dc8835b89 (19 success, 1 skipped). Market and barrel art ledger and runtime hooks delivered; render/keeper/delivery receipts, duration and device evidence remain. Production unverified.

2026-12-03 PT: Reviewed the FLOATING-WHARVES-MARKET renders (stall 80365/284029, full barrel 80366/284030, empty barrel 80367/284031); all three KEEP, verdicts in the ledger. kind_robots#6458 pins them as opt-in art-deliver keys (marketStall, rainBarrelFull, rainBarrelEmpty) and mirrors the empty barrel so the spigot stays on the left at hatch. Remaining: after deploy, art-deliver those keys (dry-run first) and verify in-stage; level length toward the 4 min target; device evidence. No new scope.

App commit 0739a3fb3dfaf81aa66b26bb4a979ea5dfde4c74, planned branch worker/save-the-plumber-t031-wharves-a71e5c. Expands Floating Wharves 355 to 1315 columns via six harbour/cargo sectors, 480 columns on either side of market. Breakwater ramps, moving lifts/pistons, sheltered crawl belts, exposed wind and short jumpable swim slips. Original High Tide, Gurgle hatch, under-pier room, buoy Gear and final sinking-pier channel preserved by coordinate remap. Four existing actual-input regressions adapted and cold no-death expert timing asserted. Scoped five-file diff inspected; gameplay CI and actual duration pending. Partial t-031; no new art jobs, market art delivery and device evidence remain.

KR #6483 expansion and #6485 test coverage/minnow-phase repair merged (e9deb3a31b364a7b2e41fe58bde8fe60108c33c6); exact #6485 head 36470909f3f9c73b3aba6d18e6726eb61b2338de passed all 19 substantive checks, autofix skipped. Maker run 47265583022 proves buoy Gear, under-pier tunnel, sinking-pier no-hit crossing and deathless full route 127.6s. Meets revised medium expert allocation. Remaining market/barrel art delivery and actual-art device checks; not completed. No new construction needed merely to match superseded uniform duration.

Conductor commit fb5b3ca8610bf368975246446e923ecdfb86168b adds a scoped read-only trusted-main dry run and hash-verified manual delivery workflow for the three already reviewed KEEP Wharves originals (80365/284029, 80366/284030, 80367/284031), matching existing pinned app keys. No duplicate rendering, no overwrite, no production write. CI and live preflight pending. Actual delivery requires scoped owner approval; original-art device verification remains. Course gameplay and 127.6s expert pacing already verified in #6485.

Conductor #8429 merged at c1a76ff64c08028db1bc09eef6533a2ac5639893 after all five exact-head workflows and 24 applicable checks passed on fb5b3ca8610bf368975246446e923ecdfb86168b. Read-only audit and explicitly gated delivery mechanism are installed. Partial: live preflight, scoped owner approval for media write, receipt verification and actual-art device evidence remain. No production media write authorized or executed.

Conductor preflight run 47431929722 job 145387154973 completed successfully: all three pinned KEEP images would-write, SHA-256 verified at source, no conflicts, no production write. KR commit af7ecb6636354648858577375afcd88af151da20 adds private original-byte read-only device acceptance for 390/768/1440 actual cabinet, tracing keyed stall/full/empty mirrored barrel draws to visible canvas, and a credential-free synthetic PR smoke test. Trusted main only fetches exact original IDs; no publication or media mutation. Scoped diff inspected; CI and actual-art acceptance pending. Remaining scoped delivery approval and independent live hash receipt.

KR #6531 merged at a916811bd6efcdd86d6c5853b0055b2d0e47eb52 after 15 applicable exact-head checks passed on 69115deff47ed082b2f7a1b1a9c6929524d8470d. Credential-free synthetic browser check passed. Read-only original-art trusted-main check installed; actual original-art result, scoped delivery approval and independent live hash receipts remain. No production media write authorized or executed.

Trusted-main original-art workflow 47445494993 failed on the authenticated file route redirect; handler intentionally sends offloaded originals to versioned media paths. KR 0cacbda5a7357f583c57f967850aaaf772ed6e87 follows bounded same-origin /images/ redirects only, refuses external hosts, login paths and downgrade, tests redirects and loop behavior, preserves pinned DONE IDs and private read-only workflow. CI pending. No production write or new art. Remaining real-art audit and scoped installation approval/hash receipt.

KR #6542 squash-merged as 422acee0; all nine PR workflows passed. Safe same-origin redirect handling landed; trusted-main original-art cabinet workflow 47460776264 queued. Live original verification and approved delivery remain; return ready.

Reconciled KR trusted-main original-art cabinet run 47460776264, job 145485497477, completed success. Authenticated read-only fetch verified originals 80365/284029 (1024x512), 80366/284030 and 80367/284031 (512x512). Chromium drew the original stall, full barrel and mirrored empty barrel at 390x844, 768x1024 and 1440x900. Existing Conductor preflight run 47431929722 was SHA-verified would-write for all three. Device evidence is now verified against the actual original bytes, not placeholders. Remaining explicit production media delivery approval, execution and live hash receipts; no production write or publication performed. Do not rerender or repeat the completed original-art cabinet audit.

STOP repeated development: authored gameplay, 127.6s expert route, original-art cabinet checks and exact media preflight are complete. Remaining only production media installation of the three reviewed KEEP originals and served hash receipts; no authorization for write in this session. Blocked, not done. Resume only when scoped delivery is authorized/available; do not rerender or create more substitute checks.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all three Floating Wharves keepers: run 47949577040 succeeded, written and live SHA-256 verified. Last remaining scope met; done.
<!-- note:end t-031 -->

## t-032 — Gen-2 2-2: Kelpglass Shallows

<!-- note:begin t-032 -->
Canonical beat sheet: GEN2-WORLDS.md 2-2; new authored course, not a reused placeholder. 2-2 Kelpglass Shallows (level, new, underwater, 4 min). Introduce the Tidecoat: glass-kelp forests, with currents as rivers. Mid: an air-bell pocket. Sub: a wreck's hold. Secret: the Gear is behind a current only the Tidecoat can swim against. Cobalt blocks later add a resting floor. Wildwater, "Low Tide": the water drains in two seconds and every fish flops as a bouncy platform, so she runs where she swam. Test: a current slalom past cork crabs that unplug vents in bursts. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

kind_robots#6169 merged at 3c77339d after all 18 applicable exact-head checks passed on dee88526 (Prettier autofix skipped). Delivered the first authored Kelpglass Shallows course (code 2-kelp) at map node 2-2, which was previously coming soon: Tidecoat on the dry harbour shelf, a glass-kelp slalom (stalks rising from the seabed and trailing from the surface), a seabed river current carrying her east, a dry air-bell mid checkpoint entered through its floor with tokens and a spare oilskin for respawns, the Golden Gear at the dead end of a sealed channel whose outflowing current she must swim against, and a shore goal. New StageDef.flooded, glassKelp and currents (with silt-streak rendering); node-bound Gen-2 courses share one NODE_COURSES map. Real-input regression verifyCabinetSavePlumberKelpglass (in the Save Plumber contract workflow) covers wiring, layout, slalom, river drift, bell checkpoint, current push-back, the Gear behind the current, shore clear and air-bell respawn. Measured real-input clear with Gear: 1521 ticks (25.4 s), well short of the 4-minute target. Partial scope, back to ready. Remaining: wreck's-hold sub-area, Low Tide Wildwater and Pearl, cork-crab vent current slalom test, Cobalt resting floor, Tidecoat-only gating against Gurgle, course length toward 4 min, painted kelp/bell art and cues, device evidence. Production deployment unverified.

Wreck's-hold sub-area for Kelpglass Shallows on kind_robots branch worker/save-the-plumber-t-032-wreck-q7r2 head ed5cbb3a; PR opening, CI pending.

kind_robots#6180 merged at 136ab6d9 after all 18 applicable exact-head checks passed on ed5cbb3a (Prettier autofix skipped). Delivered the 2-2 wreck's-hold sub-area: the course widens to 200 cols and a sunken wreck (cols 136-172) sits on the seabed past the kelp. A deck hatch (cols 140-141) drops into a flooded hold, three bulkheads (148, 156, 164) weave low, high, low past seven cargo tokens and a water heart, and a stern porthole leads out. The main road swims over the deck past a mast stump and four tokens, with a trailing kelp stalk (col 178) before the moved shore (col 184, goal 195). Exported KELP_WRECK. The real-input Kelpglass regression covers hatch entry, the weave, cargo and heart pickup, the porthole exit, the shore clear and the optional over-deck road. Measured real-input clear with Gear and hold: 1959 ticks (32.6 s, up from 25.4 s). Every Save the Plumber suite passed locally. Partial scope, back to ready. Remaining: Low Tide Wildwater and Pearl, the cork-crab vent current slalom test, the Cobalt resting floor, Tidecoat-only gating against Gurgle, course length toward 4 min, painted art and cues, and device evidence. Production deployment unverified.

Low Tide Wildwater for Kelpglass Shallows opened as kind_robots#6202 (branch claude/youthful-faraday-0lrzhf, head 90b1f7bd). Air-bell Wild Tap drains the eastern basin in two seconds (sealed Gear channel kept), five stranded fish flop as spring pads at every too-tall wall, a barnacle ledge is bared on the shore, and the Pearl crowns the wreck's mast; the sea refills on Pearl or death. Real-input regression verifyCabinetSavePlumberLowTide added to Maker CI; local dry run bell to goal 813 ticks (13.6 s), 0 deaths. CI pending.

Verified merged kind_robots#6202 at abbd961f; exact head e84c86bf has 19 success checks and skipped autofix, including maker-contract and Chromium. Low Tide Wildwater delivered. Partial scope: current slalom, Tidecoat gate, course length, art and device acceptance remain. Reviewer reconciliation; production deployment unverified.

Reconciled (2026-12-01): kind_robots#6256 merged at 55db5461 (2026-11-30T22:23Z); exact head 1bcecbb4 has 19 success checks and one skipped. Delivered the cork-crab vent current slalom Test: course widened to 250 cols, reef-shelf checkpoint and spare oilskin, westward vent channel, four trailing/three rising kelp stalks, stompable cork crabs bursting vents on staggered beats; real-input regression verifyCabinetSavePlumberVentSlalom. Full real-input clear with Gear and hold now 3273 ticks (54.5 s).

Tidecoat gate: a slot traveling with Gurgle from 2-1 entered 2-2 mounted and skated the surface to the goal in about 1185 ticks with zero deaths, skipping slalom, bell, wreck and vent Test (Gear stayed unreachable). kind_robots#6269 (branch worker/save-the-plumber-t-032-gurgle-waits-om8a, head f1b39b64) adds StageDef.gurgleWaits on Kelpglass: Gurgle waits asleep on the harbour shelf, cannot be mounted, survives deaths and rejoins her after the clear. Real-input regression verifyCabinetSavePlumberKelpGurgle added to maker-contract; 20/21 maker-contract commands passed locally (Preview test needs installed yaml package). After a TypeScript narrowing fix, all 18 applicable exact-head checks passed on 1e373977 (Prettier autofix skipped), including maker-contract and TypeScript; PR mergeable clean. Merge was not performed in this session (merge permission denied), so it awaits a reviewer merge. Partial scope, back to ready. Remaining: course length toward 4 min, painted art and cues, device evidence.

Reconciled (2026-12-02): kind_robots#6269 merged at e3690047 (2026-12-01T02:30Z); exact head 1e373977 has 18 success checks and one skipped. Tidecoat gate delivered: Gurgle waits on the Kelpglass harbour shelf and cannot carry her past the slalom, bell, wreck or vent Test. Partial scope, stays ready with no active claim. Remaining: course length toward the 4 min target, painted art and device acceptance. Production deployment unverified.

2026-12-03 PT: Conductor art/KELPGLASS-SHALLOWS.yaml queues three auto-submit Krea 2 subjects (glass-kelp texture, wreck hull planks, air-bell interior) for the paired runtime hooks in kind_robots#6464 (head 7d4caa67): kelp stalk cells and the wreck's own blocks fill with the painted textures, the bell interior draws behind its dry pocket, high contrast and missing art keep the code fills. No ArtJob IDs, review or delivery yet. Remaining: render review and delivery, course length toward 4 min, device evidence. Partial scope.

App commit e3a7a1391cac87e4f31941be0aeca2c84f5f1779; planned branch worker/save-the-plumber-t032-reef-84f2b. Expands Kelpglass from 250 to 790 columns with three reef passages, alternating current lanes, kelp gates and a drowned stone arcade. Existing bell, wreck, vents, Gear and Low Tide remain coordinate-stable. Shared real-input course route traverses all added gates; asserts minimum 90-second measured traversal as partial pacing improvement. CI pending. Three art jobs 80947/80948/80949 are DONE, awaiting actual review and delivery. No completion claimed.

KR #6486 merged d0a84962e527df1419e5da8c15d4b265a7fd81d3; exact head 82ac308e930f540a196e945a7b78fe12770da9b1 all 19 substantive checks successful, autofix skipped. Maker run 47255668278 reports 6542 ticks / 109.0 s real-input clear with Gear (previously 54.5 s), 74.2 s shelf-to-goal, 12.8 s Low Tide dry segment. Three reef passages now verified in gameplay. Partial scope; remaining pacing allocation, original art delivery and actual-art device evidence. Production unverified.

2026-12-04 PT roadmap/art sync: KELPGLASS-SHALLOWS renders 285239-285241 are DONE. The
code already points at tiles/kelpglass-* and props/kelpglass-air-bell, but those return
404 until they are reviewed and delivered.

2026-12-05 PT: Reviewed KELPGLASS-SHALLOWS originals at full size and at the 32px runtime tile scale: glass kelp 80947/285239, wreck planks 80948/285240 and air bell 80949/285241 all KEEP (verdicts in the ledger). kind_robots#6601 pins them as opt-in art-deliver keys (kelpglassKelp, kelpglassWreckPlanks, kelpglassAirBell) on the exact KELPGLASS_ART paths. Remaining: approved production art-deliver of those keys with live hash receipts, course pacing toward the 4 min target, device evidence. No media written; partial t-032.

Conductor commit 3694582d7aacecc69120153dff8e46ca2aa29256, branch worker/save-the-plumber-t032-kelp-delivery-x4q9. Adds approval-gated export path for the three reviewed KEEP Kelpglass cues (jobs 80947/80948/80949, images 285239/285240/285241) pinned in kind_robots KELPGLASS_DELIVERY_ART; read-only preflight on main, write only by manual dispatch with APPROVED_CURATED_ART_DELIVERY, independent live hash check. Reuses Gen-2 backdrop checks via a table parameter. Local live preflight: all three would-write with source SHA-256. No production write. Partial t-032: approved delivery, live receipts and device evidence remain.

Conductor #8476 merged faabb21edc4061859395e3124abb28df3171d1e5; all six exact-head workflows passed on 3694582d7aacecc69120153dff8e46ca2aa29256. Read-only preflight and approval-gated delivery workflow installed; actual installation, live hashes and actual-art device QA remain.

KR commit 30e34a8d24dccbd6d0c4130c39ae12472d73726d on planned worker/save-the-plumber-t032-devices-e39b71 adds Kelpglass trusted-main read-only original-art acceptance for existing KEEP 80947/285239, 80948/285240 and 80949/285241. Credential-free synthetic PR smoke, real cabinet at 390/768/1440, trace canvas patterns through actual visible fills and air-bell draw, stage-node fixture verified by source inspection. Scoped three-file diff inspected; CI and trusted-main original-byte receipt pending. No new renders or production writes. Partial t-032; approved installation and live hash receipts remain.

Kind Robots #6652 merged as 83b277195db53abed16bd84c1f6e50a0396d34f5; all 10 PR workflows passed on bfcc152f0c08b184084f9ea5f5cdff9ea0363b0b. Kelpglass browser and source contracts passed. Trusted-main original-byte and approved delivery/hash receipts remain.

Reconciled trusted-main run 47615688355 job 145975198658: originals 80947/285239, 80948/285240, 80949/285241 rendered at 390x844, 768x1024 and 1440x900. All steps passed; approved delivery/live hashes remain.

Pacing reconciliation against CONTROL 2026-12-02: maker run 47255668278 measured actual-input 109.0s including Gear, not a clean expert main-route time. Fits the short-course allocation provisionally; do not expand toward superseded uniform four-minute floor. Record clean expert time separately before closure.

KR ed689935f0e362705ec50cfee8910cf82c8da1bd adds a separate continuous real-input clean main-road replay from fresh course spawn, retaining air-bell and shelf checkpoints, vent and reef crossings, asserting no deaths, Gear or Pearl and reporting total ticks/seconds independently of the existing completionist route. No geometry or gameplay modifications. Scoped one-file diff inspected; runtime timing pending. Planned branch worker/save-the-plumber-t032-clean-route-6c81fe. Partial scope; approved original-art delivery/live hashes remain.

KR #6734 merged 44194e6d148ce1dadfb980ff33a9626ea665ab06 after all nine substantive final-head workflows passed. Maker run 47744644454 job 146383678031 clean actual-input main route 5981 ticks / 99.7s, zero deaths, no Gear or Pearl. Branch absence verified. Gameplay timing complete. Blocked solely on approved media installation and served hash receipts; do not repeat tests.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all three Kelpglass keepers: run 47949580693 succeeded, written and live SHA-256 verified. Last remaining scope met; done.
<!-- note:end t-032 -->

## t-036 — Gen-2 2-f: Barnacle Bulwark

<!-- note:begin t-036 -->
Canonical beat sheet: GEN2-WORLDS.md 2-f; new authored course, not a reused placeholder. 2-f Barnacle Bulwark (fortress, new, 5 min). Water levels rise and fall inside a sea fort. The Tidecoat helps but is optional. Mid: the powder room. Sub: a flooded magazine. Secret: the Gear is in a cell that opens only at low water. Wildwater, "Barnacle Bloom": barnacles sprout across the walls as handholds, giving a wall-climb section. Mid-boss Bosun Brine: plugs the arena drains so the water rises. His claws clack twice before he lunges. A thrown crate pops him out of a drain and the water rushes out with him. Test: a rising-water shaft escape. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
kind_robots#6469 merged at c2e14afabaffe2f96f0bdd1f91f317f53eae32a8 after all 18 applicable exact-head checks passed on 6fa7a24c9cc747512e93f8bf5ddf96c873656d8f (Prettier autofix skipped; repair session added the 2-f completion-fixture line). Delivered the first authored Barnacle Bulwark at map node 2-f (previously unbuilt; it now gates 2-castle): new StageDef.fortTide floods and drains three tide basins on a 10 s cycle (dry runners cross at low water; the optional Tidecoat on the bastion lookout swims them any time), powder-room midpoint checkpoint, two keyed locks, a sealed flooded magazine via a yard pipe, the Golden Gear in a cell under the yard sill that floods at high tide, and Bosun Brine named in the arena with clack-then-lunge taunts (existing world-2 boss behaviour). Real-input regression verifyCabinetSavePlumberBulwark added to maker-contract. Partial scope, back to ready. Remaining: Bosun Brine drain-plug/crate-pop mechanic, Barnacle Bloom Wildwater and Pearl, rising-water shaft Test, course length, original art and device evidence. Production deployment unverified.

KR commit 48974f7bc1ac031ce6954a081f5cb16742d97f96 on worker/save-the-plumber-t036-bloom-f8c62d delivers Barnacle Bloom Wildwater: a dry bastion tap grows temporary climbable barnacle handholds, a high Wild Pearl, clean retract on Pearl/death and save whitelist. Existing Bulwark input regression extended for pre-tap, climb, collection, safe return, spent tap and reset. Three-file diff inspected; CI pending. Partial t-036; boss drain/crate mechanic, rising-water shaft, pacing, original art and device acceptance remain.

KR #6514 merged at a74f0ccd47a830c20a7bcb019530c9f1d9275ebb after 18 exact-head successes on d7bf18729cb2164278ddbd9836133bf887df794c and skipped autofix. Maker run 47331348443 logs confirm actual-input tap, climb, Pearl and safe return, with death reset and existing fort tide contracts passed. Partial scope: remaining boss drain/crate pop, rising-water shaft, pacing, original art and device acceptance. Production unverified.

KR commit fac8f3365b348ee0179502077c7cfb3e39f6fbc2 on worker/save-the-plumber-t036-bosun-d2b7c9 adds two-clack lunge, plugged drain with three rising water rows, dry crate supply and crate-only recovery damage, drain on hit, and fortress-not-world-boss progression distinction. Existing real-input fort replay extended through three crate hits and no-power clear. Scoped diff inspected; runtime CI pending. Partial: rising-water shaft, pacing, art and device acceptance remain. Predictive autopilot keeps existing boss path pending actual-input timing evidence.

KR #6520 merged at 42a440667373284abe468e46a489b31c6af4b609; exact head a7e82ecd961e93279437b88fb344254cdcb8e6ce had 18 successful checks and skipped autofix, including maker job 145076867443 with actual-input Bulwark contract green. Boss drain and crate fight delivered. Partial; shaft escape, pacing, original art and device acceptance remain. Production unverified.

KR commit b1b6e71a0e43593cb3b9bb6c0b396c6671bbac95 on worker/save-the-plumber-t036-shaft-85ba3e adds mandatory rising-water rope shaft before the arena: one-second warning, progressively flooding cells, dry climb opens gate and drains water, idle drowning and death reset. Existing actual-input fortress route now includes shaft ascent before Bosun; separate idle/reset regression. Three-file diff inspected; runtime CI pending. Partial task: course pacing and original-art/device acceptance remain. Autopilot does not exercise runtime shaft.

KR #6524 merged at 07f1f4d77580c1aa033c83dffcaa9abda87c89cd; 18 successful applicable exact-head checks on b1b6e71a0e43593cb3b9bb6c0b396c6671bbac95, one autofix skipped. Actual-input shaft ascent and drowning/reset covered. Partial: pacing, original art and actual-art device acceptance remain. Production deployment unverified.

KR 4a999d4fff69a545d039dc4bc118dd8df72cfb30 on worker/save-the-plumber-t036-fortress-b9e72f extends the fort from 200 to 1280 columns with six authored rampart wings, stepped floors, conveyors, two crouch corridors, moving decks, optional token shelves and an intermediate recovery checkpoint. Existing basins, Gear, powder room and magazine stay fixed; shaft and arena move east with their shared constants. Full real-input regression now requires every wing, both crawls, checkpoint, shaft and boss clear, no deaths, and records elapsed time. CI pending; no local runtime. Partial scope: pacing measurement, art and device acceptance remain.

KR #6582 merged 4db304be2141aee23d4732593eaab59ce6b4edd5; all 12 exact-head workflows and branch janitor passed on 4c4273f13801e2f80df6d5eb52ac1801acba85d5. Full input route 163.7s in maker contract run 47510671117, shaft and boss verified. Partial: authored pacing target, original painted art and actual-art device acceptance remain.

Conductor commit f8bdcbd4cb7c5101c490cdd9e5f24a139bc9ad0e adds four private auto-submit requests: sea fort interior, Barnacle Bloom handholds, Bosun Brine idle/tell. Kind Robots commit 1e0f60cbdf38c144cb0de1b3e76a6b6c0795c4ed integrates course-scoped interior and climb art with high-contrast and missing-art fallback, verifies existing boss-still paths. Planned paired worker/save-the-plumber-t036-art-f84b3c branch. Scoped diff inspected; runtime CI, rendered keeper review, delivery and actual-art device QA pending. Partial t-036, no production writes.

Conductor #8486 merged at 3fb7dda (squash of 90d65595a541e0043288d29bdd1453234f8a2986) after all 17 exact-head checks succeeded. Four private original Krea 2 requests (sea-fort interior, Barnacle Bloom holds, Bosun Brine idle and attack tell) are on main with auto_submit. Partial: ArtJob receipts, runtime binding of the four paths, pacing target and actual-art device acceptance remain.

2026-12-06 PT: All four BARNACLE-BULWARK originals are DONE and were reviewed at full size and with a simulated runtime white key: interior 81556/286967, Barnacle Bloom holds 81557/286968, Bosun Brine idle 81558/286969 and tell 81559/286970 are all KEEP, with verdicts in the ledger. kind_robots#6676 pins them as opt-in art-deliver keys (bulwarkInterior, bulwarkBarnacleHolds, bosunBrineIdle, bosunBrineTell) on the exact runtime paths. Remaining: approved production delivery with live hash receipts, the authored pacing target and actual-art device acceptance. No media written; partial t-036.

KR 4db4eb7d1e88580dd8b7923be5c64daa2e671ab9 adds a trusted-main read-only audit for four reviewed KEEP originals 81556/286967 through 81559/286970, plus cabinet checks for visible interior, keyed Barnacle Bloom and Bosun idle/tell art at phone, tablet and desktop widths. Credential-free PR smoke; scoped source reviewed, runtime CI pending. Planned branch worker/save-the-plumber-t036-devices-8e39afc2. Partial scope; approved production installation and live hash receipts remain. No production writes.

KR #6704 merged ffb6d07b1fcf589d1c3b489315b40a1770620c6d after all ten workflows and sixteen checks completed green or legitimately skipped. Credential-free Barnacle Bulwark device fixture and trusted-main read-only original audit delivered. Actual original-byte acceptance, approved delivery, hash receipts and pacing target remain. Return ready.

Trusted-main run 47709268254 job 146270887458 succeeded: all four pinned KEEP originals 81556/286967, 81557/286968, 81558/286969, 81559/286970 visibly drawn at 390x844, 768x1024 and 1440x900. Device acceptance is verified, not delivery. Partial: approved media installation/live hashes and pacing reconciliation remain.

CONTROL 2026-12-02 supersedes uniform five-minute expert floor; Moonpool is the long centerpiece and Drydock the four-minute finale. Barnacle Bulwark actual-input full fort route 163.7s with no deaths (maker run 47510671117), including all rampart wings and shaft/boss, fits medium 2–3min allocation. Do not pad to five minutes. Approved art delivery/live hashes remain.

Conductor c9dfbbcfb5863f4dd734449518dd641738dd38e9 adds four exact reviewed Bulwark media pins, shared non-mutating preflight, KEEP and explicit approval-gated manual delivery, and live hash verification tests. Matches existing KR #6676 pins and ledger. Planned branch worker/save-the-plumber-t036-media-9bf1d2; scoped diff inspected, CI and read-only preflight pending. No production writes or new art; actual approved installation and live receipts remain.

Conductor #8510 merged 75514ed0f12a3a1a43de1c735bd664d2d0c34d98 with all five substantive workflows green and branch absence verified. Trusted-main preflight 47728837020 job 146333260074 passed 10 tests, HTTP 200, exact four reviewed sources would-write with SHA-256 receipts. Gameplay, medium pacing and original-art device checks already complete. STOP duplicate development: remaining only scoped approved installation and served hash receipts. Blocked, not done; resume on delivery authorization/availability.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all four Bulwark keepers: run 47949583677 succeeded, written and live SHA-256 verified. Last remaining scope met; done.
<!-- note:end t-036 -->

## t-033 — Gen-2 2-3: Glassboat Boneyard

<!-- note:begin t-033 -->
Canonical beat sheet: GEN2-WORLDS.md 2-3; extend Gen-1 spine 2-2 without confusing it with node ID 2-3. 2-3 Glassboat Boneyard (level, Gen-1 2-2, 4.5 min). Combine throwing and riding driftwood with Gurgle. Glass gulls steal tokens and drop all of them when caught. Mid: inside a beached hull. Sub: hull rooms through doors, and a mast climb. Secret: the Gear is in the crow's nest, reached by riding a thrown driftwood log up a waterspout. Wildwater, "Ghost Fleet Sails": the wrecks refloat and sail across the screen in a ship-to-ship auto-scroll. Test: a raft ride under gull dive-bombs. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

kind_robots#6170 merged at c5f6f5ec after all 18 applicable exact-head checks passed on 7ba5993e (Prettier autofix skipped). Delivered the 2-3 Test: the last stretch of Glassboat Boneyard (Gen-1 stage 2-2, cols 274-339) is open water crossed on a drifting driftwood raft that waits moored until she boards, then drifts east to the far dock (0.9 px/tick, measured 1120 ticks / 18.7 s) while four glass gulls dive-bomb her; dives lead a rider on the drifting deck, stealing tokens (hearts once she has none) unless she jumps as each gull dives and stomps it. New StageDef.raftRide and drift platform (lashed logs, sea-glass sail, foaming wake); autopilot/demo hop fixed piers. Real-input regression verifyCabinetSavePlumberRaftRide (in the Save Plumber contract workflow) covers layout, mooring, cast-off and wake render, an undefended ride robbed and hit, a defended ride stomping all four gulls with no hits to the goal, stern-leap drowning with the raft re-moored on respawn, and autopilot piers; all 27 Save the Plumber suites passed locally and a headless canvas render showed 0 errors. Partial scope, back to ready. Remaining: driftwood throw/ride with Gurgle, beached-hull midpoint, hull rooms and mast-climb sub-area, crow's-nest waterspout Gear, Ghost Fleet Sails Wildwater and Pearl, course length toward 4.5 min, painted art and device evidence. Production deployment unverified.

kind_robots#6215 merged at e86f481c after all 17 applicable exact-head checks passed on f796607d (Prettier autofix skipped). Delivered the 2-3 sub-area: a hatch pipe just past the midpoint checkpoint (col 102) drops her onto the deck of a sealed beached hull (cols 50-96, rows 1-11) whose cargo hold, galley and mast well open into each other through doorways (token trail, shelf tokens). The mast's rope ladder climbs to a crow's nest (5 tokens and a water heart) above plain-jump reach. Real-input regression verifyCabinetSavePlumberHullRooms (in the Save Plumber contract workflow) covers entry, every room, the jump falling short, climbing up and down the mast, the exit and no token farming. Partial scope, back to ready. Remaining: driftwood throw/ride with Gurgle, the crow's-nest waterspout Gear (Gear not yet moved), Ghost Fleet Sails Wildwater and Pearl, course length toward 4.5 min, painted hull art and device evidence. Production deployment unverified.

kind_robots#6217 merged at b3fa1dbe after all 18 applicable exact-head checks passed on 38c83e51 (Prettier autofix skipped). Delivered the 2-3 secret: the Golden Gear moved from a plain-reach ledge (col 168) into a wreck's crow's nest over the lagoon (col 114 row 6, nest ledge cols 112-116 row 7). A driftwood log rests ashore (col 100). X lifts it, mounted or not, and X throws it. A log thrown into the waterspout (cols 108-110) bobs until she boards, then rises to row 8, holds 240 ticks and sinks. Thrown-elsewhere or dropped logs wash ashore, leaving no crate tile. New StageDef.waterspout and spout deck, with canvas log, plume, mast and nest. The plain-move Gears check now proves the Gear out of reach. Real-input regression verifyCabinetSavePlumberWaterspout (in the Save Plumber contract workflow) covers short jump, lift, wash-ashore, throw, wait, board, ride, nest Gear, sink, reset and autopilot. Gears, Interactions, Levels, Maker, MovementReplay, Preview and all other local Plumber suites passed, and a headless canvas render showed 0 errors. Partial scope, back to ready. Remaining: driftwood throw/ride combined with Gurgle, Ghost Fleet Sails Wildwater and Pearl, course length toward 4.5 min, painted hull/nest art and device evidence. Production deployment unverified.

App branch worker/save-the-plumber-t-033-gurgle-log-6f1a9c at 170fd3120bb6ada040558e3efd7945338339acb6 protects mounted deck support from water detection and removes repeatable log pickup score farming. Existing gameplay regressions now exercise the mounted throw, waterspout ride, nest Gear and saved companion, plus boarding the moving raft, staying aboard over three bob cycles and swimming after leaving it. Scoped diff inspected; CI pending. Partial t-033: Ghost Fleet Sails Wildwater, duration, painted art and device acceptance remain.

Verified kind_robots#6303 merged at c177eef532689a6dd983c5fe0921ec19791ec2bc, exact head 169aef0dccc5a79e0d459198f3664253cdcd629d. Mounted driftwood/raft route and anti-farming fix merged; 19 successful exact-head checks including prune, one skipped. Remaining Ghost Fleet Sails, course length, painted art and device evidence. Partial scope; production deployment unverified.

Verified kind_robots#6438 merged at 405c037edb4bd7ddfc8973c2a065dc0b18f737bf; exact head c4cc0d9c4df9d7843a156c47857318e46585c474 had 18 successful completed checks and one skipped. Delivered the 2-3 Wildwater "Ghost Fleet Sails": the Wild Tap in the crow's nest refloats four ghost ships that sail east in a ship-to-ship auto-scroll (camera rail), each sinking in turn; the flagship carries her under the Wild Pearl (col 190 row 1). Missing the fleet ends Wildwater unspent and re-armable; a fall from it is not a death. New real-input regression verifyCabinetSavePlumberGhostFleet in the Save Plumber contract workflow. Same PR raised the achievements suite pilot budget to 240 s because #6425's longer 1-1 (124.6 s) had turned it red on main. Partial scope, back to ready. Remaining: course length toward 4.5 min, painted hull/nest/fleet art and device evidence. Production deployment unverified.

Paired commits: Kind Robots 90a9fd6ffabc380946399e3c20ce9cd7ad4e681d, Conductor ecd4d35943d3e7a9fa36847682a9db90fb2adb2e; planned branch worker/save-the-plumber-t033-boneyard-art-84f2b. Adds three private original material requests for beached hull, crow's-nest wicker and spectral ship hull; runtime uses exact matching texture paths with existing geometry/high-contrast fallbacks. Tests assert path isolation and no unreviewed delivery keeper. Scoped diffs inspected; CI, render, review, delivery and device evidence pending. No new gameplay or completion claimed.

Recovered the stranded handoff 20261204T042200Z-plumber-boneyard-art-84f2b (its two
commits were on no branch and had no PR). kind_robots#6494 merged at
d3a81eba70eee140707ed27dc062c18b245c112c (exact head
743e710663425ef6e8a3172430760cc212af6469, a clean cherry-pick of 90a9fd6f: 18 success, 1
skipped): hull, crow's-nest and ghost-fleet texture hooks with code-fill fallbacks.
conductor#8410 merged at 65e7ed20f052d6ece6452c60fa7f3afa824d786b with art/GLASSBOAT-
BONEYARD.yaml (cherry-pick of ecd4d359; three auto-submit Krea 2 tiles, live contract
passes). No ArtJob IDs yet. Partial scope, back to ready. Remaining: render review and
delivery of the three textures, course length toward 4.5 min and device evidence.
Production deployment unverified.

KR 04c6f0197e772ae8cfb7000555c21288acdc6a93, planned branch worker/save-the-plumber-t033-wrecks-5e71b. Extends Glassboat Boneyard 357 to 1197 columns: two wreck decks with mirrored slope profiles, shelves and wind, central salvage yard belts, low beams and narrow water slips. Shifts final gull/raft and goal together; original hull, waterspout Gear and Ghost Fleet coordinates remain stable. Actual-input raft regression remains, adds full cold pilot timing assertion (minimum 120s) and shifted geometry. Scoped two-file diff checked, runtime CI and timing pending. Three textures 80990/285736, 80991/285737, 80992/285738 now DONE, review/delivery/device evidence outstanding. Partial scope, no completion claimed.

KR #6503 merged ba6e372b1976c9aaf97cfb2805a6b8ab47786213 at exact head f0d7a479befb66a0c82c79f587e94e2243f7e0e1, 17 substantive checks successful, autofix skipped. Four wreck/salvage/rigging sectors extend 357 to 1477 columns. Maker run 47314774427 reports 145.9s zero-death cold predictive clear; real-input raft finale separately verified. Meets revised medium 2-3 minute allocation. Remaining original-art review/delivery and actual-art device acceptance; production unverified. Partial scope, not done.

2026-12-04 PT roadmap/art sync: GLASSBOAT-BONEYARD renders 285736-285738 are DONE. The
code already points at tiles/boneyard-*, which returns 404 until they are reviewed and
delivered.

2026-12-05 PT (05:49) art review: fetched 285736-285738 and checked each as a 2x2 tile. Hull
planks 80990/285736 KEEP, pinned as opt-in delivery key boneyardHull in kind_robots#6599.
Nest wicker 285737 REDO (photoreal, hard wrap seam) and ghost hull 285738 REDO (square
glass tiles, not planks); redo requests boneyard-nest-wicker-redo and
boneyard-ghost-hull-redo queued in GLASSBOAT-BONEYARD.yaml. Remaining: render review of
the two redos, media delivery after deploy and actual-art device acceptance. Partial
scope; production unverified.

Conductor commit e7a9dece279800763186dbfb197f80d200d0b3cd, branch worker/save-the-plumber-t033-hull-delivery-k7q2. Adds read-only preflight and approval-gated export path for the one reviewed KEEP Boneyard hull tile (job 80990 / ArtImage 285736), pinned in kind_robots BONEYARD_DELIVERY_ART (#6599); shares Gen-2 backdrop checks (krea2 KEEP, exact identity, no overwrite, independent live hash). Nest wicker and ghost hull REDOs are not deliverable. 11 synthetic tests pass locally. No production write. CI pending; partial t-033.

Conductor #8477 merged 28e988fd37714e0f455b56e89036decff05dc9cc; all five exact-head workflows passed on e7a9dece279800763186dbfb197f80d200d0b3cd. Hull keeper delivery path installed; ledger now shows both replacement renders DONE (81362/286618 and 81363/286619), awaiting visual review. Delivery and actual-art device QA remain.

KR commit 0ad050b08d9474aaf8e1df45ac42f421dda4d73d planned worker/save-the-plumber-t033-devices-c41b7f adds read-only Boneyard cabinet artwork acceptance. Pinned KEEP hull 80990/285736 and candidate REDO replacements 81362/286618, 81363/286619, never the rejected originals. Traces visible hull and nest texture fills and ghost ship polygon fills at 390/768/1440, synthetic credential-free PR smoke and private originals on trusted main. Scoped three-file diff inspected; runtime CI pending. No keeper verdict for candidates, delivery, new render or production write. Partial t-033; actual original-byte device run, candidate visual review and approved installation/hash receipts remain.

Kind Robots #6661 merged as a313e02c8dd1a5e155631f8106f3d0f5377eb229 after all ten final-head workflows passed. Glassboat Boneyard device acceptance harness landed. Original-byte trusted-main evidence, candidate review and approved installation/hash receipts remain.

Reconciled trusted-main run 47626758255 job 146009877301: original hull KEEP 80990/285736 and replacement candidates 81362/286618, 81363/286619 drawn at all three cabinet sizes. Candidate visual review and approved delivery/live hashes remain.

STOP repeated development: 145.9s cold expert clear and original-byte device rendering are recorded. Remaining visual review of replacement candidates 81362/286618 and 81363/286619, then scoped delivery/live hashes. Private pixels unavailable to this connector session. Blocked, not done; resume on actual review/delivery availability, no duplicate renders or substitute checks.

2026-12-07 PT: Visual keeper review done. Nest wicker redo 81362/286618 and ghost hull redo 81363/286619 are KEEP, pinned to the original nest and ghost hull slots; delivery via the extended deliver_plumber_boneyard.py (now three tiles). Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed the hull planks tile directly through the pinned route (written, live hash 20021a96... matches). Nest and ghost hull redos install once kind_robots#6801 is merged and deployed (dispatch the Boneyard workflow with mode=deliver).

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: Boneyard run 47970110244 succeeded; hull, nest wicker and ghost hull written and live SHA-256 verified (all three paths HTTP 200). Gameplay, device and art scope complete; done.
<!-- note:end t-033 -->

## t-034 — Gen-2 2-h: The Lighthouse Hush

<!-- note:begin t-034 -->
Canonical beat sheet: GEN2-WORLDS.md 2-h; new authored course, not a reused placeholder. 2-h The Lighthouse Hush (Hush House, new, 4 min). Exit logic: rooms exist only while the beam lights them. Hitting the lens with Bottled Storm turns the beam and changes which rooms exist. Mid: the keeper's study. Sub: the spiral stair and the oil cellar. Secret (⇢ sky-1): on the beam's third turn, climb past the lamp onto the outside gallery. The Bypass Valve in the lens housing turns the beam into the first updraft spout. Wildwater, "Lamp Out": the house goes dark, only her scarf glows, and wallpaper shades show only as outlines. Test: a lens-timed staircase that exists for two seconds per turn. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-034-lighthouse-b8e31f at 7d6fe0905870197eb881c8817f85a3276ee84dd5 authors playable 2-h Lighthouse Hush: four distinct rooms, keeper study midpoint, gust-rotated beam selects accessible door, unlit doors refuse entry, oil cellar hatch/ladder/Gear, Gurgle waits, map and save Gear registration. Real-input normal route regression added to existing overworld CI; rectangular geometry and scoped diff checked, runtime CI pending. Partial t-034: secret third-turn gallery/upspout, timed staircase, Lamp Out Wildwater, full duration and original art/device acceptance remain.

Verified kind_robots#6305 merged at 2c84cb4ced4bfa991250d46010168afd6ca91e71, exact head c1d59a42a007c5c85e85e6ed8093f69c15e4fefb. Lighthouse normal-route chambers merged; 18 successful exact-head checks, one skipped. Remaining third-turn secret, timed staircase, Lamp Out, duration and art/device acceptance. Partial scope; production deployment unverified.

App branch claude/youthful-faraday-4dp8xp at db4fabb34c6dc635b8ed4029e5a1b5d6bc407be0 delivers the 2-h third-turn secret: the Lantern Gallery's third storm-lens turn unseals a roof hatch (rungs at col 92 continue through row 7), she climbs past the lamp onto a railed outside gallery with a two-token trail, and pressing down at the Bypass Valve (col 85) takes the secret exit; 2-h joins SECRET_EXITS_READY so the existing 2-h => sky-1 map path opens. Real-input regression covers sealed hatch, two-turn refusal, third-turn opening, climb, roof tokens, deliberate secret clear and zero deaths. Locally Overworld, Collection, Levels, Gears and Maker suites pass. Partial t-034: timed lens staircase, Lamp Out Wildwater, duration and art/device acceptance remain. Runtime CI pending.

kind_robots#6320 merged at 5f3911d1dcde75b2d6c3d08544b07390ef06b418 after all 18 applicable exact-head checks passed on db4fabb34c6dc635b8ed4029e5a1b5d6bc407be0 (Prettier autofix skipped). Delivered the 2-h third-turn secret: the Lantern Gallery's third storm-lens turn unseals the roof hatch, the rungs climb past the lamp to a railed outside gallery, and the Bypass Valve takes the secret exit; 2-h is in SECRET_EXITS_READY, so the 2-h => sky-1 path opens. Real-input regression covers sealed hatch, two-turn refusal, opening, climb, roof tokens and deliberate secret clear. Partial scope, back to ready. Remaining: lens-timed two-second staircase Test, Lamp Out Wildwater/Pearl, duration, original art and device evidence. Stray branch worker/save-the-plumber-t-034-secret-k4q8 (same commit) could not be deleted through the proxy. Production deployment unverified.

App branch worker/save-the-plumber-t-034-stair-39adf1 at 80e4177f7fc78e6f84da897b5931c778732d19a7 implements Lantern Gallery's normal exit via two solid-light steps refreshed by each storm lens turn for 120 ticks. Elevated door cannot be used from the floor, only while lit; steps expire and reset on room travel/reload, roof secret remains independent. Adds visible countdown and real-input expiry/retry/two-hop normal exit regression. Scoped three-file diff inspected; runtime CI pending. Partial t-034: Lamp Out Wildwater, oil cellar acceptance, duration, original art and device evidence remain.

Reconciled merged kind_robots#6353 at d4d08682378d94c7da6273237a21ea2d3202b341; exact head ab0fd74dc2629a177caaa455f71d59ab71a2f8de reported 19 successful completed checks and one skipped Prettier autofix. Partial authored course scope, not full duration/art/device acceptance. Production unverified.

App commit 07e89a31c634a06167d94d7522b080cff16819b9, planned branch worker/save-the-plumber-t-034-lampout-a91f3c. Implements Lamp Out Wildwater in the oil cellar, scarf-centered darkness, outline-only moving wallpaper shades, ladder-accessible Pearl and save whitelist. Existing normal and secret lighthouse exits preserved. Added actual-input oil-cellar entry, tap, shade motion, ladder climb, Pearl, restoration and return regression. Static route geometry and scoped diff inspected; runtime CI pending. Remaining duration, original art and device acceptance stay open.

Verified kind_robots#6391 merged at 56a0bebfc53f63e163a9691b069819fd8bc769d2; 19 successful exact-head checks on a69b4117fa3f75c6f49fae06010ce3af82c74275, one skipped. Lamp Out shipped; remaining duration, art/device acceptance. Production unverified.

KR 8a44baf0388bef987780d54e3b6df5144e2ffc2c, planned branch worker/save-the-plumber-t034-lighthouse-6fa1. Expands Lighthouse Hush 120 to 800 columns, inserts Fresnel Workshop eastbound and Stormwatch Passage westbound wings with mandatory furniture hops and optional different-height token shelves. Preserves the four original rooms, cellar, Lamp Out, timed staircase and third-turn secret coordinates; updates hatch/stair room indices. Actual-input normal and secret routes now use width-aware doors and obstacle traversal, report scripted duration and assert meaningful wing traversal. Scoped two-file diff inspected; CI/timing pending. Partial t-034; original art and actual-art device acceptance remain.

KR #6502 merged as f4188e0c2e46bb94788ccd849a0b1aa1f534d92d after all 12 applicable exact-head workflows passed on 2c7445e0bf31b217e7a18c6a1388d180a520e0c3, including maker gameplay and Chromium cabinet coverage. Expanded lens galleries and width-aware normal and secret input routes landed. Partial t-034 remains ready for original art and actual-art device acceptance; deployment unverified.

Original Lighthouse Hush art pass: Conductor commit 5c3bc9523dd7f3c9a9a09ec1fd3034864a87d789 adds private auto-submit Krea 2 request for painted lighthouse interior and Fresnel lens, runtime paths props/lighthouse-hush-interior.webp and props/lighthouse-fresnel-lens.webp. Kind Robots commit b14c1e9748c88e7d3abc529bc2f1cca8f1741b10 adds course-scoped backdrop and keyed lens hooks, preserving live beam, darkness, high contrast and missing-art fallback; tests verify paths and scope. Planned paired branch worker/save-the-plumber-t034-art-c7e19b. Scoped diff inspected; CI, render, keeper review, delivery and actual-art device QA pending. Partial task only, no production writes.

Conductor #8484 merged ef9faa526f261931589aa031644ec35299ade82b after 17 green checks; original ArtJobs 81552 and 81553 now PENDING. KR #6631 merged e408a5a96ee596a437f6db532c9491f00c37e501 via another worker; exact head 40a18d45545dc7a6f98f858dfa867b99ac08ca0b passed maker gameplay, TypeScript, viewport and contract tests, but shared Arcade Cabinet Browser Contracts run 47597462814 failed Hedgehog Crossing special crossing 13. Branch janitor passed. Do not claim all CI green or course complete. Remaining art renders, keeper review, delivered art/device verification and shared cabinet retest. No production writes.

KR commit 9d5e2b3bf4f1ad51fe516a39dd9245991014e987 planned worker/save-the-plumber-t034-devices-b712d9 adds read-only Lighthouse original-art cabinet acceptance. Fetches existing DONE candidates 81552/286963 and 81553/286964 only; traces direct backdrop and keyed Fresnel lens visible canvas draws at 390/768/1440. Credential-free synthetic PR smoke and trusted-main originals; scoped three-file diff inspected, runtime CI pending. No keeper verdict, new renders or production writes. Partial t-034; visual review and approved delivery/live hash receipts remain.

KR #6705 merged 694a6f2731951bb55efa6908d4f039e5b63cd42d; all ten final-head workflows passed on e25a6f781a0ace5f777a5f05cad60f0c2520c581. Branch absence verified. Trusted-main original-art run 47711130006 job 146276795640 success: exact candidates 81552/286963 (1344x768) and 81553/286964 (512x512) visibly drawn at 390x844, 768x1024, 1440x900. Partial: visual keeper verdict and approved delivery/live hashes remain.

Maker run 47634849471 job 146035660704 measured Lighthouse Hush scripted clear with cellar 99.4s, wings 64.7s. This supports the short-course allocation; no human timing claimed.

STOP repeated development: scripted clear 99.4s and original-byte device rendering already recorded. Remaining actual visual review of 81552/286963 and 81553/286964, then scoped delivery/live hashes. Private pixels unavailable to this connector session. Blocked, not done; resume on actual review/delivery availability.

2026-12-07 PT: Visual keeper review done. Interior 81552/286963 and Fresnel lens 81553/286964 are KEEP; delivery via new deliver_plumber_world2_finish.py. Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) Lighthouse keepers install once kind_robots#6801 is merged and deployed (dispatch the World 2 Lighthouse, Moonpool and Drydock workflow with mode=deliver); approval already recorded.

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: World 2 finish run 47970114134 succeeded; Lighthouse interior and Fresnel lens written and live SHA-256 verified. Gameplay, device and art scope complete; done.
<!-- note:end t-034 -->

## t-035 — Gen-2 2-4: Moonpool Locks

<!-- note:begin t-035 -->
Canonical beat sheet: GEN2-WORLDS.md 2-4; extend Gen-1 spine 2-3 without confusing it with node ID 2-4. 2-4 Moonpool Locks (level, Gen-1 2-3, 5 min). Subvert the canal gates: filling a lock lowers the water above her, and she climbs by draining. Mid: the lock-keeper's hut. Sub: three lock chambers, each a room with its own water level. Secret: the Gear is in a flooded lock that only the right order of valves drains. Wildwater, "Moonpool Inversion": water and air swap places, so the water hangs as a ceiling band and she swims in the "sky". Test: the three-lock sequence against a tide timer, with minnows. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App commit c9c440ef1760ae4bc5778371e2e79e9287447b08, planned branch worker/save-the-plumber-t-035-locks-1c7a92. Adds two sealed optional pipe chambers with different water depths, Tidecoat and far-bank token rewards. Existing scale-plate lock, checkpoint and Golden Gear preserved. Added actual-input chamber entry, crossing, return and pickup-isolation regression. Static grid/door pairing/enclosure checks passed; runtime CI pending. Partial scope: valve inversion, Gear puzzle, Wildwater/Pearl, three-lock timer, duration, art and device acceptance remain.

Verified kind_robots#6381 merged at f511028a6eb2d3bd9bd848e4489ad6be95bf4650; exact head af0cc1053fce3204cd5273c6e59016913cd18b60 has 18 successful checks including branch prune and one skipped Prettier autofix. Authored chamber scope shipped; remaining original beats, duration and art/device acceptance stay open. Production unverified.

App commit 04d2b7dbc33c3a563f0457df4a477319f70fd373, planned branch worker/save-the-plumber-t-035-inversion-f83b12. Adds Moonpool Inversion Wildwater in the deep lock: Tidecoat-only tap swaps 36 basin water cells with 36 ceiling air cells, swim-up Pearl, underside waterline cue, and restoration on clear/death. Actual-input swimming, return, no repeat and save whitelist regression plus reset check; static geometry verified. Runtime CI pending. Remaining ordered-valve Gear, lock timer, duration, art and device acceptance stay open.

Verified kind_robots#6395 merged at 00660078c64ae4ff16f718f51b96c129a7222714; 19 successful exact-head checks on 25969c78cc2de84145d632a82feaae8ff25d28dd, one skipped. Moonpool Inversion shipped; remaining ordered valve Gear, lock timer, duration, art/device acceptance. Production unverified.

kind_robots#6421 merged at 085e255c4b270030a432f1be0aa763ca3eaca9ca; exact head d26cf5a260381df12950971a47b35c5df22a4ee3 has 18 successful checks and one skipped. Delivered the ordered-valve Gear secret: the 2-3 Golden Gear moved into a sealed flooded valve lock on the high road (cols 118-131); three moon-marked wheels on a one-way walkway must be turned crescent, half, full (wrong wheel resets all); the lock drains row by row and its gate opens. Plain-move Gears check proves it out of reach; real-input regression verifyCabinetSavePlumberValveLock added to maker-contract. Partial scope: three-lock tide-timer Test, duration, painted art and device evidence remain. Production unverified.

kind_robots#6463 (branch worker/save-the-plumber-t-035-tidelocks-k3v9, head
0eef5a7d64a18bdcde0c4e9e5271b8238a32ea1e) delivers the 2-4 Test: Moonpool Locks' final
stretch is a climbing flight of three tide locks, each lock pool with a leaping
clockwork minnow and a checkpoint before it. Crossing col 315 starts an 11 s tide clock
(HUD TIDE/LOCKS, rising tide band); each wheel opens only its own water-sheet gate; at
zero the tide sweeps her away and the flight reseals. Gates are runtime-only for player
runs, so static gear checks and autopilot see an open flight (autopilot 2-3 clear, 0
deaths). Real-input regression verifyCabinetSavePlumberTideLocks (clean run 260/660
ticks) added to maker-contract. All 18 exact-head checks green, one skipped autofix;
mergeable clean. Merge was refused by this session's permission classifier, so the PR is
open and awaiting merge. Pre-existing on main: verifySavePlumberLevels autopilot fails
on 1-3 (not in CI). Remaining after merge: measured human first-clear duration, painted
art, device evidence. Production unverified.

kind_robots#6463 merged at 03d0676671e467f09343c238f5308169bdad9405 after all 18
applicable exact-head checks passed on 0eef5a7d64a18bdcde0c4e9e5271b8238a32ea1e
(Prettier autofix skipped). Delivered the three-lock tide-timer Test with minnows.
Partial scope, back to ready. Remaining: measured human first-clear duration, painted
art and device evidence. Production deployment unverified.

KR ee3be3476ec1445252522dbe21a327ec6d0605b2, planned branch worker/save-the-plumber-t035-moonpool-9b71e. Extends 365 to 2765 columns via ten canal galleries with staggered stairs, crawlways, counterweight platforms, cargo belts and checkpoints. Original three pipe chambers, valve Gear and Inversion Pearl remain coordinate-stable; final tide-lock coordinates remap, original eleven-second timer retained. Existing real-input tide flight regression remapped, added cold predictive end-to-end timing minimum 240 seconds as step toward approximately five-minute centerpiece. Two-file scoped diff inspected, runtime CI/timing pending. Partial scope; original art and actual-art devices remain.

KR #6509 merged at 90adf8085ee640b57a69b3d9fd0e3f1cc632c0b8; exact head 84a3f6ae1724ca13939832af21688e44016cece8 has 18 successful checks and skipped autofix, including branch prune. Maker run 47321976035 measured 272.9s zero-death predictive expert clear and actual-input tide-lock flight 260/660 ticks. Revised long centerpiece pacing met. Remaining painted art, delivery, first-visit evidence and actual-art device acceptance; partial scope only. Production unverified.

Conductor commit 97be62f0e5f6b20412db8beebfb99eb2349148b8 adds private auto-submit Moonpool masonry and valve-wheel requests. Kind Robots commit 6d6332a20ef8643cabed81ce94eaedf2b6855d17 integrates course-scoped masonry and wheel art while preserving solid geometry, water, moon plates, numbered tide locks, state and contrast fallbacks; adds path tests. Planned paired worker/save-the-plumber-t035-art-3af91d branch. Scoped diff verified; CI, actual renders, keeper review, delivery and device QA pending. Partial task, no production write.

Reviewer merged silasfelinus/kind_robots#6635 (squash d8190e42) after all latest-head checks passed: Moonpool masonry tile pattern and keyed valve-wheel hooks with null fallbacks plus path contract assertions. Partial scope; returned ready. Remaining: render and deliver the matching artwork, then device acceptance.

KR 4297fdf3b3de8ff477a918e37a6c9ffec6fff562 adds credential-free PR smoke and trusted-main read-only cabinet verification of DONE Moonpool candidates 81554/286965 and 81555/286966, tracing masonry pattern and keyed valve wheels in both the ordered puzzle and timed tide-lock contexts at 390/768/1440. Scoped diff inspected; runtime CI pending. Planned branch worker/save-the-plumber-t035-devices-a970dc41. No keeper verdict or production writes; partial scope.

KR #6712 merged de6808693a310e886554ee8e96ec34cc142bf11b after ten successful workflows and sixteen completed checks. Synthetic device smoke and trusted-main read-only original art verification delivered. Actual original-byte audit, keeper review and approved delivery remain. Return ready.

Trusted-main run 47719513094 job 146303635403 success: actual candidates 81554/286965 and 81555/286966 (512x512 each), visible original masonry plus both ordered and timed valve wheels at 390x844, 768x1024, 1440x900. No production delivery or keeper verdict. Remaining keeper review, approved delivery/live hashes and continuous first-visit proof.

KR 041c0ea3892746ef6585313376c72c0520cc710d adds continuous player-physics route from normal spawn to final checkpoint and three live timed gates, using the existing pilot solely for input generation and existing wheel sequence without position fixtures. Asserts clear, no deaths and all gates opened before timeout, reports elapsed seconds. Scoped one-file diff verified; runtime CI pending. Planned branch worker/save-the-plumber-t035-first-visit-4d8a9c. Partial scope; art review/delivery remains blocked, do not add substitute art checks.

KR #6735 merged e65b32d68b11b6754d5a89e478aa3efe854fe466 after all nine substantive final-head workflows passed. Maker run 47746151382 job 146388318003 continuous actual-input clear 283s, zero deaths, 267 tide ticks, all three gates opened; expert pilot 272.9s. Branch absence verified. Gameplay timing complete. Blocked on actual keeper review of 81554/286965 and 81555/286966 plus approved installation/live hashes; no more substitute verification.

2026-12-07 PT: Visual keeper review done. Masonry 81554/286965 and valve wheel 81555/286966 are KEEP; delivery via new deliver_plumber_world2_finish.py. Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) Moonpool keepers install once kind_robots#6801 is merged and deployed (same World 2 finish workflow); approval already recorded.

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: World 2 finish run 47970114134 succeeded; Moonpool masonry and valve wheel written and live SHA-256 verified. Gameplay, device and art scope complete; done.
<!-- note:end t-035 -->

## t-037 — Gen-2 2-castle: Tidal Drydock

<!-- note:begin t-037 -->
Canonical beat sheet: GEN2-WORLDS.md 2-castle; extend Gen-1 spine 2-4 without confusing it with node ID 2-castle. 2-castle Tidal Drydock (castle, Gen-1 2-4, 6 min). Board the dry-docked ship. Mid: the gangway. Secret: the Gear is under the keel. Wildwater, "Hull Roll": the ship rolls over, and she runs along the keel while the deck becomes the ceiling. Boss Captain Barnaclejack: his anchor glows before it swings, and the tide always pulls the same way. In phase two the tide tilts the whole arena. In phase three the dock floods. Gurgle waits outside, but the Tidecoat shines here. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

KR commit 45ae83cf3fc5dc3b50132134fc9e66971f389a0a on worker/save-the-plumber-t037-keel-7d9ae1 moves the Golden Gear from the upper ledge to a sealed under-keel pipe room near the existing gangway checkpoint, with two cargo tokens and paired return. Gurgle waits outside the castle when traveling with Pip. Adds dedicated real-input secret replay from checkpoint fixture, token repeat protection, companion waiting/death regression, and CI wiring. Static geometry and three-file diff inspected; runtime CI pending. Partial task; authored Hull Roll, full castle boss phases, pacing, original art and device acceptance remain.

KR #6518 merged at 1f55964178b24e647e5824ecf63d5a9ffc0607d9; exact head 45ae83cf3fc5dc3b50132134fc9e66971f389a0a had 18 successful checks including branch prune and skipped autofix. Maker job 145052563036 confirms under-keel pipe, Gear, return and Gurgle wait. Partial; Hull Roll, full boss phases, pacing, original art and device acceptance remain. Production unverified.

KR 746d8b29653cf062648b17a09441201cfd685904 adds a sealed pipe-linked Drydock Hull Roll chamber below the raised deck, reverse gravity and upside-down heroine rendering, ceiling-walk Pearl, restoration and safe exit. Existing keel Gear room retained. Extends real-input Drydock regression for paired rooms, activation, upside-down traversal, Pearl save whitelist and return. Three-file diff inspected; CI pending. Partial task: full captain boss phases, pacing, art and actual-art device acceptance remain.

KR #6570 merged 1b523864512e6bf8b5576c29233c0f359f8a3dd1; thirteen exact-head workflows passed. Hull Roll chamber and real-input regression shipped; full boss phases, pacing, original art and device acceptance remain.

KR c253c88f6896403af7478988f7e7cd508488f339 implements Captain Barnaclejack's fixed-home anchor warning, raised ramp deck and westward drift in phase two, flooded eastern arena and renewable Tidecoat on the dry shelf in phase three, draining on victory. Actual-input wrench and recovery phase regression uses positional fixtures; not a continuous first-clear replay. Existing Hull Roll and Gear regressions retained. CI pending; remaining pacing, original art and actual-art device acceptance.

KR #6581 merged e03f277b5da1c8282d9905b3fb0953712a54b7f5; all 13 exact-head workflows passed on 6aa804b0f1becba61ef05b29deb099890fd0ef6e. Maker job 145650972082 confirms anchor, tilted deck, flood, Hull Roll and under-keel Gear regressions. Partial: continuous first-clear timing, painted art and actual-art device evidence remain. No production deployment verified.

Kind Robots commit 682a3f7b449156c8b49f0943def8dc2db3a9beaf, planned worker/save-the-plumber-t037-decks-8f2ad917, extends Tidal Drydock by eight shipyard decks with different floor profiles, hoists, belts, two crawlways and two recovery checkpoints. Existing under-keel Gear and Hull Roll rooms stay fixed; captain arena coordinates are remapped. Adds actual-input deck traversal and cold predictive full-route timing assertions, retaining three-phase boss tests. Scoped three-file diff inspected; runtime CI pending. Partial t-037: continuous actual-input first clear and original art/device acceptance remain. No production writes.

KR #6620 merged b00130fc97853fcfee11460ddb7996063d0d9d28; all exact-head workflows and applicable checks passed. Eight-deck approach and input replay merged; continuous first-clear, original art and device acceptance remain.

Conductor commit e3075393fb3335b6766f64e0ce3815fc451e7f0f requests hull timber texture and Hull Roll cabin interior. Existing stage and Captain Barnaclejack jobs 38624, 38661, 38662, 38961 are already marked done in art-prompts; do not regenerate. KR commit c77592aa0317f12c31784f3e02dc57347c7ac2d1 scopes hull texture to the two secret rooms and rotates the cabin backdrop with actual gravity reversal, preserves fallback and high contrast, tests exact room bounds and art paths. Planned paired worker/save-the-plumber-t037-art-a1c7e9 branch. Scoped diff inspected; runtime CI, render review/delivery, actual-art device QA and continuous first-clear replay remain. Partial t-037, no production write.

Kind Robots #6657 merged as 41fb0d670ca7cdc8bcab81f41e922756c825fe33 after the final-head PR workflows passed. The Drydock artwork hooks preserve Moonpool and Lighthouse integrations. Original art delivery, device acceptance and continuous first-clear replay remain.

KR commit 507e99c7776898c7880316bcd0d5d79bdc9ddeab planned worker/save-the-plumber-t037-first-visit-e512a7 adds continuous real-input first-visit Drydock replay from normal campaign spawn with traveling Gurgle. Autopilot and demo disabled; predictive input generation on the approach and phase-aware captain controller feed ordinary input frames without teleportation, immunity or direct boss damage. Asserts clear, all four phase values, Tidecoat acquired during flood and final checkpoint. Reports ticks, deaths, furthest/final coordinates and phase evidence. Existing local fixture tests preserved. Scoped one-file diff inspected; runtime CI pending, no measured continuous result yet. Partial t-037; original artwork review, delivery and device evidence remain.

Kind Robots #6670 merged as 0e559967230b61a18bcff79e12135eec73f664a0 after all nine final-head workflows passed. Continuous Tidal Drydock campaign replay is covered by the green contract suite. Original-art keeper review, installation and device acceptance remain.

KR cd026470c27ef2f3ae7ba45f9a42a0836469deab adds credential-free PR smoke and trusted-main read-only cabinet verification of DONE Drydock candidates 81594/286971 and 81595/286972, tracing visible hull timber pattern and cabin backdrop upright and inverted during Hull Roll at 390/768/1440. Scoped diff inspected; runtime CI pending. Planned branch worker/save-the-plumber-t037-devices-c718f09a. No keeper verdict or production writes; partial scope.

KR #6721 merged f9b237cf99e2b34e1040dd5f225431d8a76df712 after all ten final-head workflows passed on 3c631ec3cffca15dd27c9ab6191d3c5e45ca2e5d; branch absence verified. Trusted-main run 47723652095 job 146316829412 success: original candidates 81594/286971 (512x512) and 81595/286972 (768x768) visibly drawn upright and inverted at all three cabinet sizes. Maker run 47634849471 job 146035660704 independently confirms continuous actual-input first visit 243.8s, zero deaths, all four phases, Tidecoat during flood, clear; expert pilot 246s, meets revised four-minute finale. Partial: keeper review and approved delivery/live hashes remain.

STOP repeated development: continuous 243.8s zero-death clear with all four boss phases and original-byte upright/inverted device rendering verified. Remaining actual visual review of 81594/286971 and 81595/286972, then scoped delivery/live hashes. Private pixels unavailable to this connector session. Blocked, not done; resume when actual review/delivery is available.

2026-12-07 PT: Visual keeper review done. Hull timbers 81594/286971 and Hull Roll interior 81595/286972 (checked upright and rotated 180 degrees) are KEEP; delivery via new deliver_plumber_world2_finish.py. Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) Drydock keepers install once kind_robots#6801 is merged and deployed (same World 2 finish workflow); approval already recorded.

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: World 2 finish run 47970114134 succeeded; Drydock hull timbers and Hull Roll interior written and live SHA-256 verified. Gameplay, device and art scope complete; done.
<!-- note:end t-037 -->

## t-106 — Gen-2 Tideglass Marina: connected saved-adventure gameplay replay

<!-- note:begin t-106 -->
Extract the existing full-world gameplay replay requirement from t-038; no new scope. All seven World 2 courses have merged gameplay and measured course-level evidence; their remaining blockers are artwork review/delivery. There is no connected World 2 actual-input adventure comparable to the existing World 1 replay in verifySavePlumberOverworld.test.ts. Reuse the proven course input routes as callable drivers; begin from a legitimate World 1-completed save at Harbour Steps, walk the real connected map, earn every normal exit in order, verify each newly unlocked path and persisted progress, visit Chandler's Shop if useful without requiring it, clear Bosun Brine and Captain Barnaclejack, and walk the real warp to World 3. Verify normal route requires no secret or optional shop, reload/revisit retains progress, and measure elapsed gameplay per course and total. Do not invoke clear internals, teleport, inject completion flags during the replay, or repeat isolated course QA. This is a gameplay-only acceptance slice: existing art/fallbacks suffice. Preserve t-031 through t-037 and t-038 requirements; no art generation, delivery, publication or duplicate device audits. Final acceptance still depends on all course art receipts and the delivered-build check in t-038.

KR e8ab2399f945fb3ea8e8bb9eb3d3940821bc62c7 extracts existing Kelpglass, Moonpool and Drydock input-only routes into importable functions shared with their existing regression suites, preserving the fixture-free campaign path and explicit workflow path triggers. Scoped diff inspected; CI pending. Planned branch worker/save-the-plumber-t106-route-drivers-a9e5c2. Partial scope: connected map replay and remaining routes still required, return ready after merge, do not close t-106.

KR #6779 merged 85330efdc2306d2328e7698f46bcf64923ec4d1b after all nine substantive final-head workflows passed; branch janitor succeeded and branch absence checked. Shared Kelpglass, Moonpool and Drydock input drivers are merged. Partial only: connected saved-adventure replay remains; do not open additional roadmap fragments or repeat isolated course checks.

KR 70c33d984b032c43028613115d33891240101ded connects all seven normal-route courses from a World 1-completed save via actual map inputs, actual-input course drivers, earned boss clears, save reloads and World 3 warp. Extracts existing Lighthouse and Bulwark drivers, adds dedicated Maker CI step. No stage-clear injection or teleport in integrated replay. Runtime acceptance is unverified; fix actual replay failures before closing. Planned branch worker/save-the-plumber-t106-connected-87cf25. No roadmap expansion or art delivery.

KR #6794 merged 09be7e9be65dd1c2916c978b224a78f444ec082b at 22:21:58Z before Maker run 47931416565 job 147020928692 failed at 22:23:01Z. Connected replay failed 2-3 at col 1394, exactly raftRide.from (274 + BONEYARD_WRECK_LENGTH 1120). Generic predictive pilot cannot wait aboard moving raft; cold autopilot substitutes fixed piers. Reuse the real-input raft crossing controls in verifyCabinetSavePlumberRaftRide.test.ts for the connected live run, entering naturally from the approach, keeping actual moving raft and enemies, no teleport, fixture, or clear injection. Do not close until connected Maker workflow passes. Auto-merge allowed an unverified gameplay workflow; required protection endpoint returned 403, do not enable on repair until all relevant checks pass. No art delivery performed.

2026-12-07 PT: KR silasfelinus/kind_robots#6801 commit ddb57f0c adds savePlumberBoneyardRoute.ts: the live pilot plays to the west dock, then real raft controls board, stomp each diving gull, ride to the far dock and walk to the goal (no teleport, fixture or clear injection). It also stops Moonpool walkTo once play ends (the next failure, 2-4 col 3). Local connected replay passes: 2-1 127.6s, 2-2 99.2s, 2-3 158.7s, 2-h 90.5s, 2-4 274.1s, 2-f 163.6s, 2-castle 243.2s; total 1156.7s, zero deaths, reload after each course, World 3 warp. Close only after the Maker contract workflow passes on the PR head and it merges.

2026-12-08 PT: kind_robots#6801 merged (d7e5c4af) after the Maker contract workflow passed on head ddb57f0c: connected World 2 saved-adventure replay from a World 1-complete save, real map input and actual-input course drivers, all seven normal-route courses cleared (2-1 127.6s, 2-2 99.2s, 2-3 158.7s, 2-h 90.5s, 2-4 274.1s, 2-f 163.6s, 2-castle 243.2s; 1156.7s total), zero deaths, reload after each course, World 3 warp. Done.
<!-- note:end t-106 -->

## t-038 — Gen-2 Tideglass Marina: world integration and acceptance

<!-- note:begin t-038 -->
Verify every Tideglass Marina course task and the full connected map; verify the completed Chandler's Shop implementation from t-105, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Verify the integrated real-input replay and full-world timing from t-106 against the final delivered build; record phone/tablet/desktop captures and art delivery receipts; no human approval gate.
2026-12-08 PT acceptance against production builds aca69e16 and 82f07c88 (both include kind_robots#6801 d7e5c4af). Art receipts: all 33 approved World 2 and Gen-2 sky/vista images (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) delivered and live SHA-256 verified; runs 47949577040, 47949580693, 47949583677, 47949586856, 47970110244, 47970114134. Device captures (Playwright, live kindrobots.org, seeded device save on each node, real keyboard map entry): desktop 1440x900, phone 390x844 and tablet 768x1024 each enter all seven courses (2-1 Wharves, 2-2 Kelpglass, 2-3 Boneyard, 2-h Lighthouse, 2-4 Moonpool, 2-f Bulwark, 2-castle Drydock), painted Tideglass Marina map and course art; every Save the Plumber art request HTTP 200 except the expected anim/bosun-brine-attack.webp 404 probe (Bosun Brine's ledger commissions idle/tell stills only, both live and used as the fallback); zero page errors apart from one chunk fetch during the mid-run redeploy (chunk now 200). Gameplay: t-106 connected real-input replay passed in CI (1156.7s, zero deaths, World 3 warp). Local sim on main: Bulwark mid-boss clears straight to the map (clear>map, no world-clear scene); Drydock castle plays the world-clear scene (clear>victory>map), reveals w3-start, worldCompletion(2) 7/7 stages, shopkeeper turns Chandler to Captain Barnaclejack, the real walk reaches World 3 (w3-start), and a cleared 2-1 replays from the World 3 save. Suites: 53 of 56 Save the Plumber tests passed locally, including Inventory (Chandler's Shop, t-105) and the World 2 replay; Overworld (secret exits incl. Lighthouse roof to sky-1, save round trips) passes after kind_robots#6822 (Node 22 parse fix only, CI on Node 24 unaffected); Gears --secret-exits-only (the CI mode) passes, the full Gears run exceeds 15 min locally. Out of scope, found: verifySavePlumberLevels (not in CI) fails because the World 1 demo autopilot no longer clears 1-3 within 180s. Done.
<!-- note:end t-038 -->

## t-024 — Gen-2 art round 1: overworld maps, far skies, arrival vistas, level types, Pip key poses

<!-- note:begin t-024 -->
art/GEN2-ROUND-1.yaml (36 subjects x krea2/zimage = 72 cells) submitted 2026-10-22 through scripts/sweep_art_ledgers.py (auto_submit). Done when every cell is DONE, reviewed in the ledger (keep/reroll with a reason) and the keepers are exported to the media host for t-011/t-021.
2026-10-22 review of the first 14 renders: the Z-Image overworld maps are excellent (SMB3-style painted maps with empty clearings, a fortress, cottage and waterfall trail); far skies and arrival vistas also keep. Next: when the round is DONE, review the rest in the ledger, export keepers to the media host, and author per-map node coordinates matched to each plate's clearings so savePlumberOverworld.ts draws the painted map instead of the code-drawn land.
2026-10-22: map plates shipped in silasfelinus/kind_robots#4034 (merged e1aa28c). The eight Krea 2 maps are public/save-the-plumber/maps/world-N.webp, every GEN2-WORLDS node is placed on its painted clearing, and the overworld runs on the GEN2-WORLDS graph with save v3. Remaining in this task: review the far-sky, vista, level-type and Pip-pose renders as they finish; the poses feed t-025.
2026-11-02 PT: GEN2-ROUND-1 curated; each subject's verdict is in the ledger. Krea 2 wins the far skies for worlds 1, 3, 5, 6, 7 and 8, all eight arrival vistas, the fortress, Upstream Sky and the whole Pip pose set (on-model, facing right, steady proportions). Z-Image wins Hush House and Valve Chapel. Redo is queued in GEN2-ROUND-1-FIXES.yaml (auto_submit, 8 cells): skies 2 and 4 (foreground boats, piers and floats in both lanes) and Pip's skid and hurt poses (the Krea 2 takes read as walking). Vistas paint the heroine brown-haired, so future vista prompts must name Pip's magenta bob. Nothing is exported yet: the game has no slot for skies, vistas or level- type plates, and the poses feed t-025.

App commit 197261df49825c42b546fe55d9863e4c69f26812; planned branch worker/save-the-plumber-t024-bluebell-sky-7d2c8f. Independent World 1 art requirement while t-021 galleries are in CI. Wires five curated GEN2-ROUND-1 keepers: sky job 43389/image 251324, vista 43391/251325, fortress 43435/251347, Hush House 43438/251373, chapel 43440/251374, with explicit destination paths. Exterior sky pans at one third speed with feathered upper backdrop; interior plates and first-stage intro vista use loaded-media fallback; high contrast unchanged. Adds path selection, missing-asset fallback, parallax blend and canvas state tests. Scoped three-file diff inspected; runtime CI and visual evidence pending. Art delivery not claimed: connector session KR_API_TOKEN absent and media DNS unreachable; do not rerender selected keepers. Remaining media export and verification, other worlds, poses and clips stay open. No new roadmap scope.

Verified kind_robots#6403 merged at e41704976d623b1348350f1f04d4d372fb833cb7; 19 successful exact-head checks on 197261df49825c42b546fe55d9863e4c69f26812, one skipped. Five Bluebell art runtime slots, parallax and fallback tests shipped; media export/delivery and rendered verification, remaining worlds and poses stay open. Three missing sprites queued in art-prompts.yaml at 74e4be746fcb16d9594266b3f45e266ac04a282c. Production unverified.

2026-12-02 PT: Bluebell keepers delivered through POST /api/admin/save-the-plumber/art-deliver (dry-run first, then write+curated): sky 43389/251324, vista 43391/251325, fortress 43435/251347, Hush House 43438/251373, Valve Chapel 43440/251374 all "written". Each /images/arcade/save-the-plumber/{skies/world-1,vistas/world-1,level-types/fortress,hush-house,valve-chapel}.webp serves 200 image/webp with SHA-256 matching the endpoint digest. Production render checked with Playwright: stage 1-1 Rainy Courtyard draws the painted World 1 sky and the vista loads; fortress/interior plates are served but not yet seen in-stage. Remaining: other worlds' skies/vistas, Pip poses (t-025) and GEN2-ROUND-1-FIXES keepers. No new scope.

2026-12-02 PT: kind_robots#6409 merged at 5240a6355b13d845697347a5fe6e9b08f38cdbd5 wires the pinned keepers sky3/5/6/7/8 (jobs 43401/43413/43419/43425/43431) and vista2-8 (43397/43403/43409/43415/43421/43427/43433); skies 2 and 4 wait on GEN2-ROUND-1-FIXES review. Production art-deliver dry-run for those 12 keys: all would-write (1344x768, pinned DONE job/image pairs valid). Media URLs still 404, so the write+curated call is the next step; this session's sandbox refused the production write, so it was not run. No new scope.

App commit 0e0b9255bd5bc2742d9f58d94b6953d11e5331ff, planned branch worker/save-the-plumber-t024-sprites-7a9c2e. Integrates completed teacup haunt (80663), wallpaper shade (80666) and bluebell bloom (80664) painted sprites into actual World 1 gameplay rendering, with missing-art fallbacks, existing platform collision cue and Lamp Out silhouette behavior preserved. Foreman Flange already resolves named idle/tell assets. Scoped single-file source change checked; runtime CI and asset delivery verification pending. Media host DNS unavailable from this sandbox. Partial t-024, not full art acceptance.

kind_robots#6417 merged at e3c201f63b67cb8989c79bc7a07e64d2d8602082; 18 successful completed exact-head checks and one skipped autofix on 0e0b9255bd5bc2742d9f58d94b6953d11e5331ff. Original haunt and bloom art wired; media URL and actual rendered acceptance remain unverified. Partial t-024.

App commit 17009c36129974a065d92b17095d579baa41c472; branch worker/save-the-plumber-t024-foreman-delivery-3f7c91. Extends pinned admin media delivery for Foreman Flange idle/tell candidates (77542/280876, 77543/280877). Explicit key selection only; defaults unchanged; existing curated-write, admin, no-overwrite, mature-content and DONE job/image checks retained. Tests assert runtime paths, pinned IDs, explicit selection and prototype-key rejection. No claim of visual curation or delivery: media DNS unavailable and KR_API_TOKEN absent in sandbox. Partial World 1 art acceptance; CI pending.

KR #6423 merged 08010da44b03fee9ba73899dc3e8acd688498cae, all 19 substantive exact-head checks passed. Explicit pinned candidate jobs 77542 and 77543, images 280876 and 280877; default approved delivery unchanged. Return ready: visual curation and actual media delivery remain unverified. No production write or deployment claimed.

App commit ed2c68b7e5c1898fbdddf7220ad3ccf05bf6c715, planned branch worker/save-the-plumber-t024-interior-qa-6d3e17. Adds Chromium cabinet fixture for decoded interior plates on four World 1 courses at 390, 768 and 1440px widths. Intercepts pinned paths with synthetic browser-decodable images, observes actual canvas draws and bounds, not production artwork quality or delivery. Scoped diff inspected, CI pending. Partial t-024.

KR #6465 merged 18174d2369a12aefab7ab903e331d7a80020d2ce; 14 successful exact-head checks on 562b8abb01a26e9f1a3a2e2b4eeadc29f35796e3, autofix skipped. Chromium job 144581477974 verified decoded synthetic interior plates drawn in-stage at 390/768/1440px, real keyboard/touch/gamepad and audio controls. Original source imagery and production delivery are not verified by synthetic images. Remaining original art delivery; partial t-024.

Conductor commit 4bd92991389de9437995b511278bccbf2a0c9190, planned branch worker/save-the-plumber-t024-media-proof-5d4a8f. Read-only trusted-main CI audit uses existing ArtJob credential to obtain the exact five existing DONE job/image receipts, verifies identity and public runtime WebP response, timestamp, decoding, dimensions and hash, records artifact and reports failure if any unverified. No render, write, curation or public launch; destination proof alone does not establish pixel identity. Synthetic tests for success, stale, wrong job and corrupt media. Partial t-024. CI and live receipts pending.

Conductor #8399 merged 582df1da70f8c48d54e1260ccd69145e726deb2a, 22 exact-head checks successful, 2 skipped. Actual production audit run 47225828733 job 144679745239 artifact 15782049567: teacup haunt 80663/284402, wallpaper shade 80666/284424, bloom 80664/284403 all destination_verified (768x768 decoded WebP, SHA-256 receipts). Foreman idle 77542/280876 and tell 77543/280877 DONE, runtime media_unverified; ledger still pending visual review. Audit exited 2 for those two only. No duplicate generation, no production write. World 1 gameplay fully merged; two pose delivery proofs remain, other worlds' art still open.

Conductor commit 37e5c095cdea5ad7dedb91ac64b86d71209b65f6, planned branch worker/save-the-plumber-t024-foreman-export-c79f41. Exact pinned two-pose admin endpoint export path, automatic dry-run preflight on trusted main, manual dispatch only for write with explicit approval and actual ledger KEEP verdicts, independent final URL WebP decode and source digest match. No new jobs or overwrites; no actual source verdict or production mutation claimed. Synthetic fixtures verify no writes on pending review, exact request IDs, read-only defaults and reviewed dispatch guard. Actual export remains blocked until the two original private poses can be visually reviewed and authorized for delivery. Partial t-024; #8399 proved three remaining sprites already live.

Conductor #8401 merged 1a530678618a28a13f4d46668cd239e4cec596e9, exact head 37e5c095cdea5ad7dedb91ac64b86d71209b65f6, 22 successful and 2 skipped checks. Actual preflight run 47232460991 job 144702829137: both exact originals (77542/280876 and 77543/280877) return would-write, valid source checksums, HTTP 200, not delivered. No media write or false curation. Source poses still need private visual review and export approval; connector sandbox has no token and cannot resolve production host. Other art-round items remain; partial t-024.

Recovered interrupted visual-review evidence from kind_robots#6481 and #6482. Both code fixes merged on green exact-head checks (b3ab0959 and 61f26c18). Prior reviewers inspected the exact two ArtImages and kept both; actual cabinet test at 390/768/1440 with those source images reported no page errors and visible backdrop through wheel spokes. Record the prior reviewer verdicts in the ledger; delivery and hash proof remain, not a completion. No new render or publication.

Conductor #8404 merged fad462929f6e87f8a51e92839dd8e46a1c2673d2; all 22 substantive exact-head checks passed, two skipped. Both prior-agent KEEP verdicts are now canonical. Remaining delivery requires existing manual export workflow explicit approval and actual source/destination hash verification; no production write performed. Other art-round items remain. Partial scope.

Conductor commit ae3658d4a946364d1e13ea2b9ea00b74e6033315, planned branch worker/save-the-plumber-t024-export-review-4f9ce7. Root cause: exporter requires nonexistent top-level verdict rather than canonical review.krea2; synthetic tests invented verdict and preflight never checked write eligibility. Read exact lane review, reject malformed/rejected reviews or bogus verdict, test real committed ledger, restore full YAML-safe KEEP receipts. Existing manual explicit approval, exact private job/image IDs, no overwrite and hash checks unchanged. CI pending, no production write performed. Partial t-024.

Owner explicitly replied Yes to installing only the existing reviewed Foreman idle 77542/280876 and tell 77543/280877 (kind_robots#4873 comment 7401264830). Recovered the staged validation repair and opened conductor#8407 at 2ecf7a841d76701b91c612d0f2d30c8862e0cdc7. Exact dated approval receipt and trusted-main-only installation workflow added because connector cannot dispatch manually. Existing approval checks, no-overwrite semantics, source pins and independent destination hashes retained. No public launch or broader production authorization. CI pending; merge only on green and inspect Approved Foreman Flange installation workflow; close t-021 only on both verified=true, then return t-024 to ready for unrelated art round scope.

Conductor #8407 merged 94e11ce6d4dd85844aed29393605051bb1aaa0d4 from exact head 2ecf7a841d76701b91c612d0f2d30c8862e0cdc7, 23 successful and 2 skipped checks. Approved Foreman Flange installation run 47269553295 job 144828643864 succeeded: foremanIdle 77542/280876 written and verified, sha256 92bba38882f36b970c01decc127529ba6cd9507d2ec6384ca6242fc11607400a; foremanTell 77543/280877 written and verified, sha256 7fb7ac481dc536947167a047fcd01304d6215698f7ff14b91569661549c54f0c. Reviewer independently fetched both live WebP URLs (HTTP 200) and matched the same digests. Foreman sprite delivery is complete; no other production change. Partial t-024: remaining art-round scope stays open. t-021 not closed here, its other World 1 checkpoints were not verified in this review.

2026-12-04 PT roadmap/art sync: Kind Robots #6409 already references 12 Gen-2 keepers,
but none were delivered, so they return 404 on both kindrobots.org and the media host:
skies 3, 5, 6, 7 and 8 (ArtImage 251330, 251336, 251339, 251342, 251345) and vistas 2-8
(251328, 251331, 251334, 251337, 251340, 251343, 251346). Only the dry run ever ran; the
production write and curated step did not. The FIXES round (260693-260700: skies 2 and
4, Pip skid and hurt) is rendered but unreviewed, and GEN2_SKY_STAGES has no world 2 or
world 4 entry. The Upstream Sky keeper 251350 has no slot in the code. Deliver these
first: players are seeing missing backdrops now.

2026-12-05 PT private visual review of the FIXES round (canonical review.krea2 in
art/GEN2-ROUND-1-FIXES.yaml). KEEP sky 2 Tideglass Marina 53866/260697 and sky 4
Clockwork Fair 53863/260694: open air, faint horizon only, no foreground boats or piers.
Twin seeds 260693 and 260698 rejected as duplicates. Pip skid (260695, 260699) and hurt
(260696, 260700) rejected again: skids read as a forward sprint, hurts as a calm upright
float. Queued art/GEN2-ROUND-1-FIXES-2.yaml (auto_submit, Krea 2, two seeds each) with
silhouette-first prompts and negatives naming those failures. Remaining: GEN2_SKY_STAGES
world 2 and 4 entries for the two new keepers, the Upstream Sky 251350 slot, approved
production delivery of the 12 undelivered keepers plus these two, skid/hurt review, and
other art-round items. No production write or delivery performed. Partial scope.

Conductor #8440 merged 541c3312 (exact head 2033cbf0, 17 success, 1 skipped). Kind
Robots #6552 merged af712d5e (exact head c26e1e1f, 16 success, autofix skipped):
sky2 53866/260697 on 2-1..2-3 and sky4 53863/260694 on 4-1..4-2; fortresses and
Mirror Ticket Hall keep plates. Media delivery still pending (paths 404, fallback draws).
Remaining: Upstream Sky 251350 slot, approved delivery of 14 keepers, fix-2 pose review.

Conductor #8469 merged a5ec9ef5b7f837bdda9e2e4973e3a205d23e6b74 from exact head 2ab19177a374e61ea0186ded640e8478a1915964, 22 successful checks. Trusted-main read-only preflight run 47533045289 succeeded: all fourteen reviewed Gen-2 backdrops (sky2-8 incl. FIXES 260697/260694, vista2-8) would-write with pinned job/image IDs and krea2 KEEP verdicts. No media written; worlds 2-8 skies/vistas still 404. Next: dispatch "Save the Plumber Gen-2 backdrop media acceptance" with mode=deliver and approval=APPROVED_CURATED_ART_DELIVERY (needs a context permitted to make the production write), then confirm verified=true. Pip skid/hurt still REJECT; Upstream Sky 251350 has no code slot. Partial t-024.

2026-12-05 PT private visual review of GEN2-ROUND-1-FIXES-2 (Krea 2 jobs 81181-81184): all four REJECT,
recorded in review.krea2. Skids 286312/286314 are smiling upright walking strides; hurts 286313/286315 are
upright smiling floats with a palm pushed forward (stars and chest burst present). Queued
art/GEN2-ROUND-1-FIXES-3.yaml (auto_submit, Krea 2 + Z-Image, one subject each) reframing both poses around
physical analogies with expression first. No production write or delivery. Remaining unchanged: approved
delivery of 14 backdrop keepers, Upstream Sky 251350 slot, skid/hurt keepers. Partial t-024.

2026-12-06 PT private visual review of GEN2-ROUND-1-FIXES-3 (canonical review in the ledger): Pip skid and
hurt finally land on Krea 2. KEEP skid 81364/286759 (torso leaned back, boots planted forward, dust and skid
streaks) and hurt 81366/286760 (airborne backward tumble, impact star, star ring). Z-Image rejected: skid
286761 paints a literal tow rope, hurt 286762 is near-frontal. GEN2-ROUND-1 stand-in verdicts now point to
the keepers, which feed t-025 clips. No production write or delivery. Remaining: approved delivery of the 14
backdrop keepers, Upstream Sky 251350 slot. Partial t-024.

KR #6690 squash-merged d36e14c04d1e76d00d2c36a3967f34fe724f907e from exact head 42088ae5a77f02c174801b13e75c711ed533bcd2; 17 checks succeeded, Prettier autofix skipped, and the non-required Chromium cabinet job was cancelled when the PR merged. The Upstream Sky keeper (Krea 2 job 43441 / ArtImage 251350) is now pinned as the opt-in delivery key upstreamSky at /images/arcade/save-the-plumber/level-types/upstream-sky.webp. It is also the special world 9 overworld map plate, and the code-drawn land shows until it loads. Local tsx verifySavePlumberArt and verifySavePlumberOverworld passed. Nothing was delivered or written to production, so the path returns 404 until an approved art-deliver run includes upstreamSky. Still needed: the approved delivery of the 14 backdrop keepers plus upstreamSky. Partial t-024.

2026-12-06 PT: every remaining in-repo step of t-024 is done (FIXES-3 skid/hurt keepers reviewed, sky2/sky4 wired by KR #6552, Upstream Sky 251350 slot by KR #6690). The only remaining scope is the production write of fourteen reviewed KEEP backdrops onto the live media share. Latest trusted-main read-only preflight (run 47579937734, head faabb21e) reports all fourteen as would-write with pinned job/image IDs and source SHA-256: sky2 53866/260697, sky3 43401/251330, sky4 53863/260694, sky5 43413/251336, sky6 43419/251339, sky7 43425/251342, sky8 43431/251345, vista2-8 43397/251328, 43403/251331, 43409/251334, 43415/251337, 43421/251340, 43427/251343, 43433/251346. Worlds 2-8 still draw the fallback backdrop. Owner decision needed, by the same pattern as the Foreman Flange install (kind_robots#4873 comment 7401264830): do you approve installing exactly these fourteen existing reviewed images (no new renders, no overwrite, no public launch)? On a Yes, dispatch "Save the Plumber Gen-2 backdrop media acceptance" with mode=deliver and approval=APPROVED_CURATED_ART_DELIVERY (or add a dated approval receipt like 2026-12-03-foreman-flange.json), verify the destination hashes, then close t-024 if the Upstream Sky key is delivered too. No approval inferred; no production write performed.

Gate re-checked 2026-12-06 (gate-triage NO_GATE_BASIS): the gate is real. Remaining scope is the owner-approved production install of fourteen reviewed KEEP backdrops (see the 17:30Z needs-human note for pinned job/image IDs). Recorded gate_reason creative-approval, matching the Foreman Flange curated-delivery precedent. No approval inferred; no production write performed.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all fourteen Gen-2 skies and vistas (sky2-8, vista2-8): run 47949586856 succeeded, written and live SHA-256 verified. Remaining only the Upstream Sky key 251350, which was not in this approval.

2026-12-08 PT: Done. Silas approved the Upstream Sky plate (receipt art/approvals/2026-12-08-upstream-sky-plate.json, conductor #8557). Delivery run 48010208912 (save-plumber-upstream-sky-media, mode deliver) succeeded; /images/arcade/save-the-plumber/level-types/upstream-sky.webp is live (200, 93624 bytes) and its SHA-256 932a513fd62aef2871bc936f74c28eee089defeaa35e6ac15a26bc8e0829f12f matches the approved preflight. With the 33 keepers installed 2026-12-08, every GEN2-ROUND-1 keeper is reviewed, wired and delivered.
<!-- note:end t-024 -->

## t-040 — Gen-2 3-2: Rootcellar

<!-- note:begin t-040 -->
Canonical beat sheet: GEN2-WORLDS.md 3-2; extend Gen-1 spine 3-2 without confusing it with node ID 3-2. 3-2 Rootcellar (level, Gen-1 3-2, dark, 4.5 min). Combine carrying with light: a moss lantern lights a short radius, and scale plates need fruit or Gurgle's weight. Mid: the cider-barrel room. Sub: three root tunnels. Secret (⇢ 3-c): carry a lantern into the sealed tunnel, where the light shows a Bypass Valve no unlit view reveals. Gear: in a pitch-black alcove, found by the sound of a hare. Wildwater, "Roots Wake": roots grow and retract like bridges that follow her light. Test: carrying a flickering lantern across crumbling roots before it dims. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-040-root-tunnels-d4be73 at b259d7ae adds two enclosed root tunnels, low arches and a two-tier root-ledge ascent, six optional tokens and real-input paired entry, traversal, return and revisit regressions. Preserves existing weight-gated tunnel. Geometry and scoped diff inspected; runtime CI pending. Partial t-040: carryable lantern, cider-barrel checkpoint, light-revealed Bypass Valve and Gear, Wildwater, duration, art and device acceptance remain.

Verified merged kind_robots#6239 at 2f5903c8; exact head 755d51cc has 18 successful checks and skipped autofix, including maker-contract and branch prune. Two root tunnels delivered; carryable lantern, checkpoint, secret/Gear, Wildwater, art and duration remain. Partial, return to ready.

kind_robots#6773 (head 0feb53bf) adds the carryable moss lantern ({ glyph):
lift/toss/set/plate weight/regrow like springfruit, 64px resting and 132px carried
light, no bounce, lanternLit() hook for the Bypass Valve reveal, Maker tile, code-drawn
fallback with keyed props/carry-lantern slot. 3-2 places one at (6,20); real-input
regression carries it down the weight-gated root tunnel onto the plate. 3-2 autopilot
39.3 s unchanged. Merge in kind_robots was refused by this session's permission policy,
so it needs a merge by a session or person allowed to. Remaining: cider-barrel
checkpoint room, light-revealed Bypass Valve, hare-sound Gear, Roots Wake, lantern
crumbling-root Test, length, painted art and device acceptance. Partial t-040.

KR #6773 merged ee91e750ffebacea4b5aca1b45205ff313a7de4d after all exact-head workflows and nineteen checks completed green or legitimately skipped. Carryable moss lantern and real-input Rootcellar tunnel route delivered. Remaining cider-barrel checkpoint, Bypass Valve, hare-sound Gear, Roots Wake, lantern root Test, duration, original art and device acceptance; return ready.

kind_robots#6785 squash-merged via auto-merge as 1db0641278b90c6400ecef51c497a3b238c0a813 from exact head 1727d2c75ad4c67d4afb8cd85c1ded79413afdd0; 17 checks succeeded including TypeScript, maker-contract, contract shards 1-4, verify and changed-file Prettier (autofix skipped; non-required Chromium Seats/menus job and branch prune still running at merge). Delivered the 3-2 Secret: the Bypass Valve secret exit (to 3-c) now sits past the sluice in the sealed weight-gated root tunnel (85,7) and, via StageDef.lanternValve, stays hidden and refuses Down until a carried moss lantern's light reaches it. Real-input regression in verifyCabinetSavePlumberCarryLantern covers the unlit route (lantern left on the plate, valve stays dark) and the lit route (springfruit holds the plate, lantern carried through, valve revealed, Down takes the secret exit, 0 deaths/3 hearts); overworld secret-route test updated. Partial scope, back to ready. Remaining: cider-barrel checkpoint room, hare-sound Gear, Roots Wake, lantern crumbling-root Test, duration, original art and device acceptance. Production deployment unverified.

2026-12-08 PT: kind_robots#6869 OPEN (branch claude/plumber-w3-rootcellar-1796719627, head 75c0626c0ed4b95c14dcb7dc9e8776cf36cd04cd; CI queued at handoff, unchecked). Reports every remaining 3-2 beat built and proven by real input from the map node: lantern-only root curtains; shelf ferry plate lock; Mid cider-barrel room with checkpoint (687,20) and vat death/respawn with locks reset; Gear in a sealed pitch-black alcove found by hare thumps whose volume follows distance (render proves nothing drawn over the dark); Test of flickering lantern over crumbling roots (arrives with 35% burn, crumble death respawns at Test checkpoint); damp lab; Wildwater "Roots Wake" Pearl (roots grow in her light, withdraw in the dark). Course extends east to col 1120; old spine Gear (214,4) became a token. Measured expert real-input clear 180.1 s, 0 deaths (target 170-200); autopilot 109.3 s. New verifyCabinetSavePlumberRootcellar.test.ts + savePlumberRootcellarRoute.ts in maker-contract CI. Engine fields rootCurtains, plateLocks, crumblingRoots, lanternFlicker, hareAlcove, ciderBarrels, WildwaterDef.rootsWake (3-2 only); solidAt now asks sluiceOpenAt(col). 3-2-only Gears flood passed; full flood not completed locally. Next agent: watch CI, fix/rerun, merge (expect conflicts with the other World 3 PRs in savePlumberLevels/Preview and the maker-contract workflow: merge main, never rebase), then art/device in t-047.

Kind Robots #6869 merged at a88d9fc4579b9eb106c6665c7a975c23ca9d001a with all 13 exact-head PR workflows green. The Rootcellar real-input clear measured 180.1 seconds. Painted art and device evidence remain in World 3 acceptance.

Kind Robots branch worker/save-the-plumber-t040-root-art-b61f8d at 0016a05bdda1568c27667c33a780b5254834f746 wires rendered Rootcellar root bridge texture into lit, grown Roots Wake cells only, keeping the contact highlight, existing fallback, high contrast and custom routes. Existing root growth render test now also asserts unlit cells do not draw solid roots. Scoped diff verified; CI pending. ArtJob 81952 / ArtImage 288171 is DONE but review, media delivery and device evidence remain. Partial task only.

Kind Robots #6884 merged at 939f9066731f8bafef50c1191e7004e5310b0962; all 14 workflows on exact head 0016a05b succeeded including branch janitor. Root bridge runtime texture wiring and dark-cell assertions delivered. ArtJob 81952 keeper review, installation and device evidence remain; partial scope only.

Kind Robots branch worker/save-the-plumber-t040-delivery-candidates-2d7f91 at 752a7b1272ecd2bb6152288ebb11e4909f362d4c pins all nine Lantern Orchard DONE job/image pairs and runtime destinations in the existing admin delivery allowlist as explicit opt-in candidates. Default keys unchanged; existing admin curation and no-overwrite requirements preserved. Contract assertions cover exact pairs, paths and opt-in parsing. No art approval or media write claimed; scoped diff inspected, CI pending. Shared partial acceptance for t-040 and t-047.

Kind Robots #6923 merged at 147c7d22f69e382d0eb55af191bb9a00dc9c4dc9; all 11 premerge workflows on exact head 752a7b12 passed, branch janitor running. All nine Lantern Orchard ArtJob/ArtImage candidates now have explicit opt-in pinned delivery keys. No approval, production media installation or device acceptance claimed; partial scope only.

Kind Robots #6869 and #6884 merged with gameplay and root texture tests green; connected replay 180.08s zero deaths; root tunnels, lantern-only secret, Gear, Roots Wake, checkpoints and respawn covered. Actual original canvas acceptance 48224640461 verified the applicable assets at 390/768/1440 without overflow or page errors. Owner approval recorded in Conductor #8595, merged 696e0b892bd3eca7f1504f5afbe470c515166a12 with all five PR workflows green. Production installation 48238747420 job 148080287017 wrote and verified 81951/288170 and 81952/288171; independent audit 48238747609 job 148081235474 returned all nine already-delivered and verified. All course-specific gameplay, art and device acceptance satisfied. Final live whole-world integration remains t-047.
<!-- note:end t-040 -->

## t-042 — Gen-2 3-h: Hollow Cider House

<!-- note:begin t-042 -->
Canonical beat sheet: GEN2-WORLDS.md 3-h; new authored course, not a reused placeholder. 3-h Hollow Cider House (Hush House, new, 4 min). Exit logic: doors "ferment". A door changes its destination whenever a teacup haunt passes through it. Follow one particular haunt, the chipped one, through the house to the exit. Mid: the vat room. Sub: the attic still. Gear: the chipped haunt detours past it once. Normal exit only. Wildwater, "Bubbling Over": cider rises as a buoyant liquid she can launch out of for very high jumps. Test: a six-door chase in which a second haunt tries to scramble the doors. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-042-cider-62fa91 at c290448d adds six authored rooms with timed chipped-guide and decoy haunt door rewiring, vat checkpoint, sealed attic still with ladder Gear, and normal-only map progression. Input regressions cover stale door, six-door clear, decoy scramble, checkpoint and map gating; room geometry and diff inspected. Runtime CI pending. Partial: actual haunt transitions between rooms and Gear detour timing, Bubbling Over liquid launch, attic Gear/respawn/revisit replay, artwork, first-clear timing and device acceptance remain.

Verified merged kind_robots#6286 at 4dc8968f; exact head 83494967 has 14 completed successful workflow runs including maker-contract, TypeScript, formatting and branch janitor. Six-room haunt chase, door rewiring, vat checkpoint and attic Gear delivered. Remaining haunt room transitions, Gear detour, Bubbling Over, attic replay, art, timing and device evidence. Partial; return to ready. Production unverified.

Kind Robots #6787 merged as 9b40d9818f7062a5104a39fa82c516ef3f9cbc2a; required checks passed on exact head f2bc0b8c (17 success, 1 skipped). Adds Bubbling Over Wildwater: the Vat Room tap floods rising buoyant cider that floats her to its surface; a surface launch reaches the ceiling Wild Pearl that no ordinary jump reaches; cider drains on Pearl or death; 3-h counts as a Wildwater course. New real-input regression verifyCabinetSavePlumberBubblingOver.test.ts is in the maker-contract workflow. Partial; return to ready. Remaining: haunt transitions between rooms, chipped-haunt Gear detour, attic Gear respawn/revisit replay, art, first-clear timing and device acceptance. Production unverified.

Kind Robots #6861 merged at 8785a6bf7424ca4e538fca3711df0caa86b9374e with all 13 exact-head PR workflows green. The travelling-haunt doors, attic Gear detour, six-door chase and Gear respawn/revisit are implemented and exercised through real input. The verified route with the Gear took 109.7 seconds. Original art integration, device evidence and first-clear pacing acceptance remain.

2026-12-08 PT: kind_robots#6861 merged at 8785a6bf7424ca4e538fca3711df0caa86b9374e from exact head dcd95786cdc72f5b693caa3825b111ad7bf07419 (18 checks succeeded incl. maker-contract, TypeScript, contract shards 1-4; Prettier autofix skipped). Completes the 3-h beats: chipped and decoy haunts are tracked objects that rewire each room's door as they pass (run.ciderHaunts / run.ciderDoor); the chipped cup's once-per-life attic-hatch detour is the only way to the Gear (sealed hatch, 300-tick give-up, no second detour); attic mash vat hazard with Vat Room checkpoint respawn keeping the Gear; Test is a six-door chase (rooms 7-12) where the cup never waits and the decoy scrambles each door 45 ticks later; three sealed 350-tile galleries (Rack Cellar, Apple Loft, Press Gallery) for length. 3-h grew from 6 to 13 rooms. New real-input verifyCabinetSavePlumberCiderHouse.test.ts + savePlumberCiderHouseRoute.ts in maker-contract CI. Measured expert real-input clear 103.7 s from the map node, 0 deaths, normal exit only; Gear route 109.7 s. Gameplay scope complete. Remaining: painted art install (cider-house-interior keeper from LANTERN-ORCHARD-ROUND-1) and device evidence, both carried by the World 3 finish in t-047.

Kind Robots branch worker/save-the-plumber-t042-cider-art-9b73ce at e954279760ce2eedb7e21dc49d60c05894cfe69d wires the Hollow Cider House backdrop using the existing preferred-plate loader and fallback. Art contract assertions cover route isolation and missing asset. Scoped diff inspected; CI pending. ArtJob 81945 / ArtImage 288164 is rendered DONE but keeper review, delivery and device evidence remain; partial task only.

Kind Robots #6879 merged at 4d4a03749a0c6fc11160cc4fb28e202ee2a3bc83, exact head e9542797 with all 12 workflows green including branch janitor. Hollow Cider House painted backdrop runtime path and missing-image fallback delivered. ArtJob 81945 keeper review, media installation and device evidence remain; partial scope only.

Kind Robots branch worker/save-the-plumber-t042-world3-device-7f83a1 at b33553387d9692e6fa9fb653717ca783dfabde8d adapts the existing trusted-main original-art cabinet acceptance pattern to all nine Lantern Orchard assets. PR smoke test uses synthetic fixtures without secrets; trusted-main job reads the pinned private originals through the established same-origin helper, checks visible canvas draws at 390/768/1440 and records screenshot hashes without publishing private images. Visual staging is separate from the already-green real-input replay. Scoped diff inspected; CI and original audit pending. Shared partial evidence for t-042 and t-047; no keeper approval, installation or final acceptance claimed.

Kind Robots #6933 merged at da502d70b85b8b28098e992c23384d125d66a3ae; all 11 exact-head 209f64ad PR workflows passed including branch janitor. Trusted-main run 48224640461, job 148033152593, fetched all nine actual originals (81945-81953 / 288164-288172), verified visible canvas draws and recorded 27 screenshot SHA256 hashes at 390x844, 768x1024 and 1440x900 with no overflow/errors. Staged browser scenes, not a production delivery or continuous gameplay replay; connected replay separately green in #6920. Keeper approval and live delivery receipts remain. Partial acceptance evidence for all nine assets and t-047.

Kind Robots #6861 and #6879 merged green; connected replay 103.73s zero deaths, separate Gear route 109.7s; authored rooms, haunt door chase, vat checkpoint, Gear and respawn verified. Actual original canvas acceptance 48224640461 verified the applicable assets at 390/768/1440 without overflow or page errors. Owner approval recorded in Conductor #8595, merged 696e0b892bd3eca7f1504f5afbe470c515166a12 with all five PR workflows green. Production installation 48238747420 job 148080287017 wrote and verified 81945/288164; independent audit 48238747609 job 148081235474 returned all nine already-delivered and verified. All course-specific gameplay, art and device acceptance satisfied. Final live whole-world integration remains t-047.
<!-- note:end t-042 -->

## t-043 — Gen-2 3-3: Firefly Canopies

<!-- note:begin t-043 -->
Canonical beat sheet: GEN2-WORLDS.md 3-3; extend Gen-1 spine 3-3 without confusing it with node ID 3-3. 3-3 Firefly Canopies (level, Gen-1 3-3, dark, 5 min). Subvert: firefly swarms showed the path in 3-2, but here one swarm leads to a pit. The true path is lit by swarms of exactly three. Mid: the lantern bridge. Sub: treehouses linked by ziplines. Secret (⇢ sky-2): follow the single blue firefly off-screen up through a gap in the canopy to the Bypass Valve in the treetop. Gear: a dark canopy drop with a moss-lantern tell. Wildwater, "Lights On": every firefly ignites at once, the course is fully lit and its hidden platforms appear, but so do the sleeping spring hares. Test: the false-swarm crossing. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-043-fireflies-7bd92e at 342eef6b adds distinct three-firefly guidance, a four-firefly false pit cue and single blue secret cue, a sealed treehouse, Lights On Wildwater lighting and temporary climb to a persistent Pearl. Real-input regression covers tap, climb, Pearl, restored darkness, return and save filtering. Geometry and scoped diff inspected; runtime CI pending. Partial t-043: sleeping-hare activation, linked treehouses/ziplines, false-swarm traversal, treetop secret and Gear authoring, length, art and device acceptance remain.

Verified merged kind_robots#6245 at e9c937b5; exact head a8e3762f passed all 18 pre-merge checks, autofix skipped, prune queued. Firefly guidance and Lights On treehouse Pearl delivered. Remaining linked treehouses, hares, false-swarm route replay, secret/Gear, art, duration and device acceptance. Partial; return to ready. Production unverified.

2026-12-08 PT: kind_robots#6864 OPEN (branch claude/plumber-w3-canopies-1796719626, head 85c6df513477545d94c1cf5431895e14c9dec679; first head failed TypeScript on one noUncheckedIndexedAccess line, fixed; CI running at handoff). Reports every 3-3 beat built and proven by real input from the node: 14 groves subverting 3-2 (3-swarms have footing, 4-swarms sit over pits); Sub treehouse village with 6 ziplines; Mid lantern bridge with tower-top checkpoint respawn; Test false-swarm crossing (following the 4-swarm dies, following 3s crosses in 15 hops); Gear by dark canopy drop lit by the moss lantern; Wildwater "Lights On" Pearl with woken hares; Secret: blue firefly shows the off-screen valve, 5-step trail, exit `secret` opens sky-2 via `up` (persisted on reload; sky-2 itself is t-090, unbuilt). Measured expert real-input clear 273.2 s, 0 deaths (target 260-300), normal exit opens 3-f. New verifyCabinetSavePlumberFireflyCanopies.test.ts + savePlumberCanopiesRoute.ts in CI; Wildwater test 3-3 section updated. Engine fields ziplines, fireflies[].trail, WildwaterDef.hares (guarded). 3-3-only Gears flood passed (292 s; the maker-contract Gears step gets that much slower). Next agent: watch CI, merge (merge main on conflict), then art/device in t-047.

2026-12-08 PT reconcile: kind_robots#6864 merged at 2d35ec3f28888fddc9abcd2a2709c4cb917a68c2 (exact head 11e7e955; maker-contract, TypeScript and contract shards succeeded). 3-3 Firefly Canopies: real-input clear 273.2 s. Returned to ready: gameplay is complete, so do not rework it. What remains is the painted art install and the device evidence (390/768/1440); both are carried by the World 3 finish in t-047.

Kind Robots branch worker/save-the-plumber-t043-canopy-art-5cd923 at 60f89d6514231dfb958f056229a4d8c2ab70b4ac selects painted treehouse plank texture only on authored landing, branch, top and intact lantern-bridge ledges in 3-3. Broken bridge gaps, other courses, custom/endless modes and high contrast retain original behavior. Added path and geometry assertions. Scoped diff inspected; CI pending. ArtJob 81953 / ArtImage 288172 rendered DONE; keeper review, delivery and device verification remain. Partial scope only.

Kind Robots #6912 merged at 6e88bdac7747dc6894f8d817d3b8a9e16678431b; all 14 workflows on exact head 60f89d65 passed, including maker-contract and branch janitor. Authored deck texture wiring delivered; ArtJob 81953 keeper review, delivery and device evidence remain. Partial scope only.

Kind Robots #6864 and #6912 merged green; connected replay 273.23s zero deaths, false-swarm crossing, ziplines, treetop secret, Gear and Lights On verified. Actual original canvas acceptance 48224640461 verified the applicable assets at 390/768/1440 without overflow or page errors. Owner approval recorded in Conductor #8595, merged 696e0b892bd3eca7f1504f5afbe470c515166a12 with all five PR workflows green. Production installation 48238747420 job 148080287017 wrote and verified 81953/288172; independent audit 48238747609 job 148081235474 returned all nine already-delivered and verified. All course-specific gameplay, art and device acceptance satisfied. Final live whole-world integration remains t-047.
<!-- note:end t-043 -->

## t-044 — Gen-2 3-f: Pressroom Keep

<!-- note:begin t-044 -->
Canonical beat sheet: GEN2-WORLDS.md 3-f; new authored course, not a reused placeholder. 3-f Pressroom Keep (fortress, new, 5 min). Combine presses, a conveyor of springfruit and key doors. Mid: the bottling line. Sub: a pulp drain. Secret: the Gear is in a press bed, reached by riding a pressed fruit's rebound. Wildwater, "Juice Flood": the keep fills with sticky juice that slows her walk but lets her cling to walls. Mid-boss Old Pulpjaw: drips gather under his plate before each slam. Lure him to press springfruit, and the rebound launches her to his release valve. Test: a crusher corridor where only a carried fruit is safe to stand on. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-044-pressroom-3fa71c at ad215da3 adds a 200-column playable fortress with two real key bolts, fruit conveyors, bottling-line checkpoint, sealed pulp drain and timed high Gear bed, Old Pulpjaw slam boss with drip tell, and normal map progression distinct from the world finale. Input replay asserts belt movement, both locks, checkpoint, arena entry and map gating. Scoped diff inspected; runtime CI pending. Partial t-044: unique fruit-press rebound counter, crusher corridor, Juice Flood, complete Gear/clear/respawn replays, painted art, route timing and device acceptance remain.

KR #6249 merged at 2a515ed6 after all 13 latest-head checks passed. Partial fortress delivered; fruit-press rebound counter, crusher corridor, Juice Flood, complete Gear/clear/respawn replays, original art, timing and device evidence remain.

2026-12-08 PT: kind_robots#6868 OPEN (branch claude/plumber-w3-pressroom-1796719625, head 93d5fbe6853fe1ffe5a9ce1f94c03e3385d816ab, includes main after #6861; CI queued at handoff, unchecked). Reports every 3-f beat built and proven by real input from node 3-f: presses with up/tell/slam timing and conveyor; Mid bottling line checkpoint with gantry key; Gear only by pressed-fruit rebound (plain bounce falls >2 tiles short); Juice Flood Wildwater (wading speed, clinging) with Pearl; crusher corridor Test (empty-handed crush death, fruit props carry her through); Old Pulpjaw boss with full drip tell before every slam, plain stomps do nothing, three valve hits; respawn replay. Pulp drain sub kept from #6249 (structure only). Course rebuilt at 532 cols. Measured expert real-input clear 161.5 s, 0 deaths (target 150-180), incl. 44 s boss. New verifyCabinetSavePlumberPressroomKeep.test.ts + savePlumberPressroomRoute.ts in CI; overworld test's Pressroom block updated. Engine fields presses, wildwater.juiceFlood, pulpjaw (guarded; hitBoss/camera changes only when pulpjaw set). Gears --secret-exits-only not confirmed locally. Next agent: watch CI, merge, then Old Pulpjaw painted stills (LANTERN-ORCHARD-ROUND-1 old-pulpjaw-idle/tell, pressroom-keep-interior) and devices in t-047.

2026-12-08 PT reconcile: kind_robots#6868 merged at b526b962467ba15c966681273fdf692f8ca084a6 (exact head b8460e0a; maker-contract, TypeScript and contract shards succeeded). 3-f Pressroom Keep: real-input clear 161.5 s. Returned to ready: gameplay is complete, so do not rework it. What remains is the painted art install and the device evidence (390/768/1440); both are carried by the World 3 finish in t-047.

Kind Robots branch worker/save-the-plumber-t044-pressroom-art-7ce6b2 at c3b8864946202144d00c7a83be81655694aa311c wires the Pressroom Keep interior as the preferred stage plate with existing fallback. Existing Old Pulpjaw sprite renderer already selects idle/tell; regression assertions now cover all three paths, absent-image fallback and neighboring stage isolation. Scoped diff inspected; CI pending. ArtJobs 81946-81948 rendered DONE; keeper review, delivery and device verification remain. Partial scope only.

Kind Robots #6893 merged at 366921e907d9095ba0490edec6da5739cdfdda38 after its PR workflows passed. The Pressroom backdrop is wired with fallback. Keeper review, media delivery and device evidence remain.

Conductor branch worker/save-the-plumber-t044-media-preflight-c239b7 at 6558fc53ccacef6d5ed1fafbff937c119344ec64 adds a strictly read-only audit of all nine pinned Lantern Orchard sources and destination URLs. Trusted-main CI uses existing credential, requests write=false, validates source identities and independently verifies existing live WebP hashes; tests distinguish would-write from delivered and reject write flags. Scoped diff inspected, CI pending. No curation or production write claimed. Shared partial t-044/t-047; #6933 original asset device evidence now passed.

Conductor #8594 merged at 7b77b4a4a78743742d5f10911b2dcdfaec027872; all five exact-head 6558fc53 PR workflows passed, including three delivery preflight tests. Trusted-main preflight 48231271220 is pending. Owner has now expressly authorized the nine existing World 3 artworks 81945-81953 for non-overwriting media installation, no public launch. Delivery and final device acceptance remain.

Reviewer opened and merged conductor#8594 (squash 7b77b4a4, exact head 6558fc53) after every latest-head check passed: read-only Lantern Orchard media preflight (nine pinned sources, write=false receipts, would-write never counted as delivered) with tests and trusted-main workflow. Partial t-044/t-047; returned ready. Remaining: keeper review, actual media delivery and device evidence.

Kind Robots #6868 and #6893 merged green; connected replay 161.05s zero deaths, two key bolts, bottling line, pulp pit, Gear, Juice Flood, crusher corridor and Pulpjaw defeat verified. Actual original canvas acceptance 48224640461 verified the applicable assets at 390/768/1440 without overflow or page errors. Owner approval recorded in Conductor #8595, merged 696e0b892bd3eca7f1504f5afbe470c515166a12 with all five PR workflows green. Production installation 48238747420 job 148080287017 wrote and verified 81946/288165, 81947/288166 and 81948/288167; independent audit 48238747609 job 148081235474 returned all nine already-delivered and verified. All course-specific gameplay, art and device acceptance satisfied. Final live whole-world integration remains t-047.
<!-- note:end t-044 -->

## t-045 — Gen-2 3-4: Windfall Ridge

<!-- note:begin t-045 -->
Canonical beat sheet: GEN2-WORLDS.md 3-4; new authored course, not a reused placeholder. 3-4 Windfall Ridge (level, new, on-rails cart, 4 min). Combine the world on a fruit cart that runs downhill through a storm. Lantern tunnels go dark and moss lanterns on the walls light the next jump. Mid: the cart depot. Sub: a switch to the lower track. Secret: the Gear is on a high track, reached by jumping off the cart at the broken trestle. Wildwater, "Orchard Takes Flight": the cart sprouts seed sails and floats, becoming a gentle flying auto-scroll. Test: a dark-tunnel jump sequence. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-045-windfall-c64a90 at e13add9f adds a distinct 112-column Windfall Ridge node course (3-windfall, preserves 3-4 castle identity), a boardable cart descending six rows across a pit, high Gear trestle, dark lantern route and depot checkpoint. Existing raft transport generalized only for cart configuration, with rail cues and moving wheels; actual-input regression covers boarding, carriage, descent and depot. Geometry and scoped diff inspected, runtime CI pending. Partial t-045: lower-track switch, full storm/tunnel sequence, Orchard Takes Flight, clear/gear/respawn replays, original art, timing and device acceptance remain.

Verified merged kind_robots#6251 at 3af93287; exact head 04ea3cba passed 19 applicable checks including maker-contract and prune, autofix skipped. Cart course and depot delivered; lower-track switch, storm tunnels, Orchard Takes Flight, Gear/clear/respawn replays, art, timing and device acceptance remain. Partial, return to ready.

2026-12-08 PT: kind_robots#6863 OPEN (branch claude/plumber-w3-windfall-1796719627, head 83cbc46b913ad01a6044f71b190ddef2610e6601, includes main; 16 checks green incl. maker-contract and TypeScript, Contract shard 3/4 still running at handoff). Reports every 3-4 beat built and proven by real input from a seeded map save: two cart lines meeting at a depot checkpoint with bough snags; lower-track lever switch (52 vs 36 tokens, re-bonk restores); three storm tunnels with moss lanterns; dark-tunnel jump Test (14 snags, 0 hits); broken-trestle Gear only by a mid-cart leap in cols 260-271; Wildwater "Orchard Takes Flight" Pearl (cart flies, careless flyer hit, no flight without Wildwater); depot respawn. Measured expert real-input clear 129.0 s main, 129.0 s lower, 121.7 s Gear, 129.4 s flight; 0 deaths (target 120-150). New verifyCabinetSavePlumberWindfallRidge.test.ts + route in CI. Engine: optional cartLines, snags, cartStations, darkZones, mossSconces, storm, wildwater.seedSails; old cartRide path removed (Windfall was the only user); cart jumps keep cart speed; gulls lead cart riders. Next agent: confirm shard 3, merge, then art (windfall-ridge-storm, windfall-fruit-cart) and devices in t-047.

Kind Robots #6863 merged at fe6833419b1599f3437abd27a8d63e676ac2c29e with all 13 PR workflows green. Windfall Ridge measured 129 seconds on the main real-input route. Painted storm and cart art and device evidence remain.

Kind Robots branch worker/save-the-plumber-t045-windfall-art-84ec12 at f91e1e09064a24153293445379273387ba611091 selects the storm backdrop only for 3-windfall, renders the keyed fruit-cart art while retaining its contact edge, seed sails, and code fallback. No collision or control changes. Art contract assertions cover exact paths, neighboring castle isolation and headless fallbacks. Scoped diff inspected; CI pending. ArtJobs 81949-81950 rendered DONE; keeper review, media delivery and device evidence remain. Partial scope only.

Kind Robots #6905 merged at b20bb00900a8998ea7b5e05accb8a867bb38cb2f; all 14 exact-head f91e1e09 workflows passed including maker-contract and branch janitor. Storm plate and fruit cart wiring delivered; ArtJobs 81949-81950 keeper review, media installation and device evidence remain. Partial scope only.

Owner explicitly approved installation of exact ArtJobs 81945-81953 without overwrites or public launch in this conversation. Conductor #8594 merged; trusted-main preflight 48231271220 job 148055427447 passed with all nine would-write, no conflicts. Branch worker/save-the-plumber-t045-approved-delivery-d8f4e2 at 3b5a2064184ea9d2232711be3c5c4877af9efd64 records dated exact approval and owner delivery selection in ledger (not claiming human visual inspection), adds one-time main-only install workflow and tests requiring exact receipt and fresh preflight, uses existing no-overwrite API and independent live SHA checks. No installation or final closure claimed pending CI and live receipts. Shared t-045/t-047 scope.

Windfall Ridge gameplay #6863 and art wiring #6905 merged and verified. Connected World 3 replay 48198255850: 128.95s, zero deaths; main, lower track, Gear, flight and respawn tests passed. Actual original art canvas acceptance 48224640461 passed storm and cart at 390/768/1440, no overflow/errors. Owner approved exact nine images; Conductor #8595 merged 696e0b892bd3eca7f1504f5afbe470c515166a12, all five PR workflows green. Production installation run 48238747420 job 148080287017: all nine written and verified, including 81949/288168 and 81950/288169. Independent audit 48238747609 job 148081235474 returned all nine already-delivered and verified. Course acceptance complete; final live whole-world integration remains t-047.
<!-- note:end t-045 -->

## t-039 — Gen-2 3-1: Apricot Slope

<!-- note:begin t-039 -->
Canonical beat sheet: GEN2-WORLDS.md 3-1; extend Gen-1 spine 3-1 without confusing it with node ID 3-1. 3-1 Apricot Slope (level, Gen-1 3-1, 3.5 min). Introduce springfruit: bounce on it, carry it and throw it to make bounce pads. Mid: the picker's ladder. Sub: a climb up the inside of a hollow trunk. Secret: the Gear is on the canopy, reached by a chain of three thrown springfruit. Wildwater, "Harvest Wind": every fruit drops at once and rolls downhill as a bouncing avalanche she rides down. Test: a spring-hare bounce chain up a cliff. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-039-trunk-8f6d2c at 51f7bc62 adds a sealed hollow trunk with a paired ground pipe, interior ladder, three canopy tokens and input-driven climb/return/revisit assertions in the existing springfruit contract. Geometry and scoped diff inspected; runtime CI pending. Partial t-039: remaining picker's ladder, canopy Gear springfruit chain, Harvest Wind, length, painted art and device acceptance.

Verified merged kind_robots#6238 at 4d6354e4; exact head 3c04985c has 18 successful checks and skipped autofix, including maker-contract and branch prune. Hollow trunk delivered; remaining picker's ladder, canopy Gear chain, Harvest Wind, length, art and device acceptance. Partial, return to ready.

App branch worker/save-the-plumber-t-039-harvest-8cbb6d at d71b7814 adds a sealed harvest chute, repeating four-fruit downhill wave, bounce-gated Pearl and cleanup, retaining ordinary springfruit and hollow trunk. Input regression covers tap, moving wave, bounce and reward; room geometry and exact diff inspected. Runtime CI pending. Partial t-039: course-wide fruit avalanche, picker ladder/checkpoint, canopy Gear chain, spring-hare cliff replay, first-clear timing, original art and device acceptance remain.

Verified kind_robots#6308 merged at 6acc9ad70f2fb741d34f9c5e677571c298032e72; exact head d55abe86f558978c98ccc2d89dd32f0458618c76 has 19 successful checks and one skipped. Harvest Wind chute, repeating fruit wave and bounce-gated Pearl delivered. Partial scope, back to ready; course-wide avalanche, picker ladder/checkpoint, canopy Gear chain, cliff replay, duration, artwork and device acceptance remain. Production unverified.

kind_robots#6694 squash-merged as 76b9032e155f6d9be09fa68b156978abd467e88e from exact head 109d47d2933eeb86a188d06e3f2042d53bd9bf8e; 16 checks succeeded incl. required TypeScript, Contract verifiers and verify, Prettier autofix skipped, and the non-required Chromium cabinet job was cancelled at its time limit after every step passed. Delivered the 3-1 "Mid: the picker's ladder": a rope ladder (col 120, rows 6-15) rises from the orchard step beside the mid checkpoint to a canopy shelf with three one-visit apricot tokens that drops onto the hilltop. Real-input regression in verifyCabinetSavePlumberSpringfruit covers the checkpoint hop, shelf out of plain-jump reach, ladder climb, tokens once, hilltop landing, no farming and zero deaths. Autopilot clear 34.8 s unchanged. Partial scope, back to ready. Remaining: canopy Gear via a chain of three thrown springfruit, course-wide avalanche, spring-hare cliff replay, course length, painted art and device acceptance. Production deployment unverified.

kind_robots#6743 squash-merged as 6adfc7873fe2df4ad6a53e5bd1d0e5cd814b458e via auto-
merge from exact head 74c4744fc3661fa2e75305dfbbf2799373798697; required TypeScript,
Contract verifiers and verify plus maker-contract, contract shards and cabinet checks
succeeded (Prettier autofix skipped). Delivered the 3-1 secret: a hilltop stump pipe
(150,17) leads to a sealed canopy crown past the flag whose Golden Gear is reached only
by a chain of three springfruit (throw one under the low branch, carry one up to it,
carry the third up two bounces to the high branch). Old ledge-top Gear became a coin;
canopyGear flag proves it out of plain reach. Real-input regression in
verifyCabinetSavePlumberSpringfruit covers entry, plain-jump shortfall, the full chain,
two-fruit shortfall, gear pickup, zero deaths and pipe return. Autopilot clear 34.8 s
unchanged. Partial scope, back to ready. Remaining: course-wide avalanche, spring-hare
cliff replay, course length, painted art and device acceptance. Production deployment
unverified.

Correction to the #6743 note: the full local verifySavePlumberGears flood then showed
the crown Gear reachable without the chain (3-1's Springstep raises a plain jump to ~7.5
tiles, over the 6-tile branches; 24 rows cannot fit taller tiers). kind_robots#6744
squash-merged as eac151ab118898f8f4ebc2bfcc476570b9772a56 from exact head
1f374047395870786ffef1c0b47853720d3e05a4, every check green incl. required TypeScript,
Contract verifiers and verify: the Gear now sits in a sluice-sealed nook that opens only
while floor, low-branch and high-branch scale plates each hold a springfruit. Real-input
replay asserts plate-by-plate progress, shut sluice at two fruits, open nook and Gear at
three; 3-1-only gears flood passes; autopilot 34.8 s unchanged. CI runs gears only with
--secret-exits-only, so full-campaign flood is not CI-covered. Partial scope, still
ready: avalanche, cliff replay, length, art, device acceptance.

kind_robots#6745 squash-merged via auto-merge as
aacae6cf68202edd478ef2368b7c8713af6905de from exact head
29342512e114d493c836f45acbf55155558e9053; required TypeScript, Contract verifiers and
verify plus maker-contract, contract shards 1-4, layout/cabinet-viewport succeeded
(Prettier autofix skipped; non-required Chromium Seats/menus cabinet job cancelled at
its limit). Delivered the 3-1 Test: spring-hare bounce chain up a cliff
(APRICOT_HARE_CLIFF, cols 235-255): gap checkpoint (236,17), basin, floor doorway into a
six-wide shaft, floor hare -> one-way ledge (+9) -> ledge hare -> cliff top (+9) with
three coins. Each tier ~1.5 tiles past a Springstep jump. Engine: StageDef.hareHutch
keeps shaft hares in the shaft; a sprung rising heroine stuns a hare instead of taking a
hit; autopilot-only pilotLedges (tide-lock precedent). New
verifyCabinetSavePlumberHareCliff real-input replay (in maker-contract CI) covers
Springstep shortfall per tier, chain with and without Springstep at 0 deaths/3 hearts,
checkpoint, hutch containment and autopilot clear 36.1 s (was 34.8). Partial scope, back
to ready. Remaining: course-wide avalanche, course length, painted art and device
acceptance. Production deployment unverified.

kind_robots#6762 squash-merged via auto-merge as
30c4270cf95ee9b8b5a9d24ca9d2f7376d05614a from exact head
382d328e24fc195d8185a0b33ec3e59b5d26ea9e; required TypeScript, Contract verifiers and
verify plus maker-contract, contract shards 1-4, layout/cabinet-viewport and changed-
file Prettier succeeded (autofix skipped; non-required Chromium Seats/menus job still
running at merge). Delivered the 3-1 Harvest Wind avalanche: seven fruit hang on one
canopy row, all fall together on activation, then roll downhill as one hopping avalanche
that wraps so the slope never empties; Pearl gate and cleanup unchanged. Real-input
replay in verifyCabinetSavePlumberSpringfruit asserts simultaneous straight-down drop,
downhill roll, hops, a never-empty upper slope, bounce, Pearl, cleanup and zero deaths.
Partial scope, back to ready. Remaining: course length toward 3.5 min, painted art and
device acceptance. Production deployment unverified.

2026-12-08 PT: kind_robots#6862 OPEN (head 6693924eab94b14762fa8f36e1184acebb061110, CI running at handoff; first head failed TypeScript on the crown fruit tuple, fixed and merged with main). Delivers the remaining length beat: six 160-column orchard grove sectors (terraced rows, ladder grove, midway barn with checkpoint, stepping stones, low orchard with checkpoint, ridge return) spliced into the hilltop plateau at col 167 between the stump pipe and the hare cliff (369 -> 1329 cols). Required line is plain-jump; springfruit, two picker's ladders and hares lead only to optional coin shelves and a barn heart. APRICOT_HARE_CLIFF / APRICOT_CROWN move via apricotCol(), so the Test stays last. Hare chain driver moved to utils/scripts/savePlumberApricotRoute.ts with driveApricotSlope(). New verifyCabinetSavePlumberOrchardGroves.test.ts (maker-contract CI): connected real-input clear 130.2 s, 0 deaths, sector splits 16.2/31.4/46.5/61.5/76.5/91.4 s, both grove checkpoints; barn-checkpoint respawn after a pit fall; ladder shelf out of jump reach and climbed; barn heart only by springfruit bounce. Autopilot 36.1 -> 128.2 s. 3-1-only Gears flood passes. Every authored 3-1 beat is now complete. Next agent: confirm green CI and merge, then the remaining acceptance is painted art and device evidence, carried in t-047.

Kind Robots #6862 merged at 3f47ca306870d8c94af51f45dcfc65ba7f8f00bd with all 12 PR workflows green. Apricot Slope measured 130.2 seconds on the connected real-input route. Painted art integration and device evidence remain.

Kind Robots branch worker/save-the-plumber-t039-connected-replay-a13df8 at 42fe65389506e641ca1cb9376bab8598b993f568 adds a connected World 3 real-input replay from a completed World 2 save, using existing course drivers and map input. It verifies locked next nodes, earned clears, bosses, victory interlude, normal route without chapel/secret/bonus dependency, save reload after each course, persistent inventory and warp to World 4, and reports course/total times and deaths. Added maker-contract CI invocation. This is shared acceptance evidence for t-039 and t-047; runtime not yet verified. Art and device evidence remain.

Connected replay #6915 merged at 84fe3d5708f94061991c1dee0d308b80fc87d5a9 with a failing nonrequired maker contract: 3-1 to 3-2 directional path shadowed by 3-b. Corrective #6920 merged at c001e0ff1707f145cf6dd957e957bf731426eafa; verified all 13 exact-head 4b0bac33 workflows green including maker run 48198255850. Actual connected World 3 replay log: 3-1 131.37s, 3-2 180.08s, 3-h 103.73s, 3-3 273.23s, 3-f 161.05s, 3-4 128.95s, 3-castle 242.60s, total 1221.02s, zero deaths. Saved inventory/progress, victory and World 4 warp assertions passed. This is shared t-047 evidence. Art delivery and device captures remain, so partial scope only.

Apricot Slope gameplay #6862 merged green; connected replay #6920 run 48198255850 measured 131.37s zero deaths, authored springfruit/trunk/Gear/Harvest Wind route proven. KR #6965 merged e872f611d54cb3ce28a262536efe37dd274ea655 with all ten exact-head workflows green including janitor. Trusted-main 48269361170 job 148182905209 fetched actual served Apricot Slope WebP (SHA256 80c5de2e9d5d13b7a6ea45cd031b97c74f85451b3e6143f6049f284b1711ba77) and verified visible staged canvas draws at 390/768/1440 with no overflow or errors. Course acceptance complete; final integration t-047 separate. No physical device claim.
<!-- note:end t-039 -->

## t-046 — Gen-2 3-castle: Hanging Conservatory

<!-- note:begin t-046 -->
Canonical beat sheet: GEN2-WORLDS.md 3-castle; extend Gen-1 spine 3-4 without confusing it with node ID 3-castle. 3-castle Hanging Conservatory (castle, Gen-1 3-4, 6 min). A climb through swinging planters. Mid: the palm house. Secret: the Gear is on the roof lantern. Wildwater, "Greenhouse Spin": the conservatory rotates 90°, so the swinging planters hang as stairs. Boss The Overripe Baron: he wobbles and drips before every belly-slam. In phase two he spits seeds that sprout as platforms. In phase three he goes soft and bouncy, and she must bounce on him to reach the stem. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-046-planters-1b7d9c at 7ea09c63 adds a sealed greenhouse room, two suspended swinging planters, Greenhouse Spin tap aligning them into a stair route, a Pearl and reward ledge, and Overripe Baron drip tell. Actual-input regression covers tap, platform alignment, three jumps, Pearl and restored swing; geometry and scoped diff checked. Partial t-046: full 90-degree greenhouse presentation, main-route planter traversal and palm checkpoint, roof Gear, unique Baron phases/counterplay, replay timing, art and device evidence remain. Runtime CI pending.

Verified merged kind_robots#6289 at ebc75be4; exact head 18b3386a has 14 completed successful workflow runs including maker-contract, TypeScript, formatting and branch janitor. Swinging planters and Greenhouse Spin Pearl delivered. Remaining main-route traversal, palm checkpoint, roof Gear, full rotation, Baron phases, art, timing and device evidence. Partial; return to ready. Production unverified.

2026-12-08 PT: kind_robots#6870 OPEN (branch claude/plumber-w3-conservatory-1796719626, head 67339be80775152ad8da32c2e214959e29e588ee; CI unchecked at handoff). Reports every 3-castle beat built and proven by real input from node 3-4 (stage code 3-4): a ten-room climb over 160+ swinging planters; palm house mid with checkpoint (palm-bed death respawns there); roof-lantern Gear only by carrying springfruit up and bouncing (plain jump falls short; roofLanternGear exemption in the flood); Wildwater "Greenhouse Spin" full 90-degree turn (48 ticks) with fixed planters to the Pearl and turn back; a carried-fruit plate sluice; Overripe Baron with >=60-tick tells before every slam, phases 1-4, phase-2 seed-sprout leaves over juice (leaf stomp), phase-3 soft bounce and pluck; victory -> 3-castle done, w4-start reachable, save reload and warp walked; arena respawn resets boss and gate. Measured expert real-input clear 242.6 s from the map node, 0 deaths (target 220-260). New verifyCabinetSavePlumberConservatory.test.ts + savePlumberConservatoryRoute.ts in CI; Wildwater Greenhouse Spin section rewritten. Engine: Baron logic gated to 3-4 human play; pilotSluiceOpen flag; wildwater.spin; planters still for autopilot/demo. Only the 3-4-filtered Gears flood was run. verifySavePlumberLevels (not in CI) will likely flag the 3-4 autopilot (~251 s vs its 180 s cap). Next agent: watch CI, merge, then Overripe Baron art (already live) check and devices in t-047.

2026-12-08 PT reconcile: kind_robots#6870 merged at 70665e75a0524372e24075eb7d18fb9c0de68eb6 (exact head 7a85727f; maker-contract, TypeScript, contract shards 1-4 and all other latest-head checks succeeded). 3-castle Hanging Conservatory: real-input clear 242.6 s, 0 deaths. Returned to ready: gameplay is complete, so do not rework it. What remains is the painted art install and the device evidence (390/768/1440); both are carried by the World 3 finish in t-047.

Kind Robots branch worker/save-the-plumber-t046-live-media-device-61a4c2 at 9aa4183323a0038aba70b037371d67bed595649e adds read-only public media fetch and staged canvas acceptance at 390/768/1440 for Apricot Slope, Hanging Conservatory, and both Overripe Baron fallback stills. PR uses synthetic fixtures; trusted main checks real served WebP bytes and screenshot hashes. Existing original-art device suite covered the other nine cues; connected input replay passed separately. Scoped diff inspected; CI and live media proof pending. No actual production-browser or physical-device acceptance claimed. Shared partial t-039/t-046/t-047.

Hanging Conservatory gameplay #6870 merged green, connected replay 48198255850 measured 242.60s zero deaths; boss, Gear, Greenhouse Spin, respawn and World 4 warp proven. KR #6965 merged e872f611d54cb3ce28a262536efe37dd274ea655, all ten exact-head 205cafdd workflows green including branch janitor. Trusted-main 48269361170 job 148182905209 fetched actual served Conservatory plate and Overripe Baron idle/tell stills (HTTP 200, WebP, hashes logged), verified visible staged canvas draws at 390/768/1440 with no overflow or page errors. All four tested assets rendered, 12 captures total. Course acceptance met; whole-world integration t-047 separate. No physical device or full production-site browser claim.
<!-- note:end t-046 -->

## t-096 — Add daily, weekly and evergreen quests through the shared quest board

<!-- note:begin t-096 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game already keeps an account save through its own route, so the shared save does not apply; moving that route onto server/utils/gameSaves.ts is optional tidy-up, not part of this task. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, make sure the quest progress key is carried by the game's account save, mount the board on the front screen and add the game to verifyQuests. Arcade cabinets are out of scope; Save the Plumber is a main game, so it is in.

Kind Robots branch worker/save-the-plumber-t096-quests-5c68a1 head 0fcdf0835b901340a3fff575427d256ec3d2474b delivers four daily, four weekly, five evergreen quests; credits campaign clears, hitless clears, tokens, gears, pearls and secret exits in real play only. Shared board on title menu, claim and restore through owner-scoped account file; canonical old-day validation and three-way merge of independent counters; conservative lifetime-star merge across expired periods. Added shared verifyQuests collision and account roundtrip regressions. Scoped eight-file diff inspected; CI and visual acceptance pending. No live account writes or deployment.

Reviewed merged Kind Robots #7024 at e4b1efc97647c4c8fe50ba0a1dbac1af23bbbf34. Exact final head b4e98975bdf2f9bafbec2486bca23797d868789e: all 16 pull-request workflow runs successful including branch janitor, TypeScript, maker-contract, viewport matrix and contract shards; only Prettier autofix skipped. Shared quest contract job 148829759718 ran verifyQuests successfully. Inspected the eight-file diff: 4 daily, 4 weekly, 5 evergreen, real campaign metric hooks, title-menu board and owner-scoped account file with roundtrip, old-day validation, independent counter merge and collision regressions. Original implementation scope complete. Live account and quest-specific visual acceptance not claimed; full campaign device QA remains t-013. No production mutation performed.
<!-- note:end t-096 -->

## t-047 — Gen-2 Lantern Orchard: world integration and acceptance

<!-- note:begin t-047 -->
Verify every Lantern Orchard course task and the full connected map; finish hub nodes 3-b Beekeeper's Cottage, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Record actual full-world timing, deterministic replays, phone/tablet/desktop captures and art delivery receipts; no human approval gate.
2026-12-08 PT: 3-b Beekeeper's Cottage built in kind_robots#6866 OPEN (branch claude/plumber-w3-beekeeper-1796722172, head f0d5c84564ef8c83660f1692404be2f632c60a2b; CI queued at handoff). A 25 s round: 23 honey lanterns from 5 hive vents on a seeded beat; she catches them in her jar (left/right only). One 1-up per 5 caught (cap 3), Spare Heart in the Tool Roll at 16+. One paid round per stock, refilled by each new World 3 clear (1-b rule); full Tool Roll plays a practice round; tampered stock dropped; room never counts as a clear. Real-input proof in verifyCabinetSavePlumberBeekeeper.test.ts: map walk 3-1 -> 3-b and entry, expert 23/23 = 3 lives + Spare Heart, standing still 5 caught = 1 life, return to map at 3-b, revisit rules. New optional save field `beekeeper`; nodeBuilt includes 3-b. Code-drawn art only.
2026-12-08 PT handoff state for World 3 (Lantern Orchard). Merged: t-041 3-c, t-042 3-h (#6861). Open PRs with every authored beat reported complete: t-039 3-1 #6862, t-040 3-2 #6869, t-043 3-3 #6864, t-044 3-f #6868, t-045 3-4 #6863, 3-b #6866; t-046 3-castle #6870. Real-input expert times: 3-1 130.2, 3-2 180.1, 3-h 103.7, 3-3 273.2, 3-f 161.5, 3-4 129.0, 3-castle 242.6 s. These PRs all touch savePlumberLevels.ts, savePlumberPreview.ts and save-plumber-maker-contract.yml: after each merge, merge main into the next (no rebase), re-run its course test and the shared suites. Remaining for t-047 after merges: connected World 3 real-input replay (t-106 style) with per-course timing; art: LANTERN-ORCHARD-ROUND-1 (9 krea2 subjects, jobs 81945-81953) needs keeper review, kind_robots runtime wiring with fallbacks, owner-approved delivery + live hash receipts; device captures at 390/768/1440; then close t-039..t-046 and t-047. Known unrelated: verifySavePlumberLevels fails on main (1-3, 1-4, 2-3, 2-4 autopilot clears exceed its limit; not in CI). Full verifySavePlumberGears flood exceeds local container limits; CI runs --secret-exits-only.
2026-12-08 PT reconcile: 3-b Beekeeper's Cottage kind_robots#6866 merged at 503f192106a594a270e50e827de8ddd37040927c (exact head f0d5c845). Its one failing check, "Arcade Cabinet Browser Contracts / Hedgehog Crossing", is an assertion in a different cabinet game, not Save the Plumber. Course PRs #6862 (3-1), #6863 (3-4), #6864 (3-3), #6868 (3-f), #6869 (3-2) and #6867 (sky-1) are also merged. Those tasks are back at ready with only art and device evidence left. The last open course PR is t-046 3-castle #6870 (branch claude/plumber-w3-conservatory-1796719626, head 7a85727f). Main is merged into it, with Conservatory and Canopy/Pulpjaw kept side by side, and it waits for green CI and an owner merge. After that merge, reconcile t-046 the same way. Then t-047 owns: the connected World 3 real-input replay with per-course timing; LANTERN-ORCHARD-ROUND-1 keeper review, runtime wiring with fallbacks, and owner-approved delivery with live hash receipts; device captures at 390/768/1440; and closing t-039..t-046 and t-089 once their art is installed.

Owner-directed takeover, Dec 9 PT. Verified actual Kind Robots maker-contract run 48271651747 job 148190756101 on head dcf336b31422f4ffd487f8df9935a64f77009770: connected saved-adventure replay through seven normal World 3 courses, 1221.0167 s total, zero deaths; individual 131.37, 180.08, 103.73, 273.23, 161.05, 128.95, 242.60 s. Trusted-main job 148033152593 (run 48224640461) draws all nine original candidates at 390x844, 768x1024, 1440x900; job 148182905209 (run 48269361170) verifies served WebP hashes and canvas draws of Apricot Slope, Hanging Conservatory, Baron idle and tell at all three widths. PRs #6915, #6923, #6933 and #6965 merged; latest maker-contract successful despite initial #6915 failed check. These are browser fixtures and real media tests, not physical device play or proof that opt-in nine candidates are installed. All eight individual World 3 course tasks now canonical done; do not reopen or repeat the replay. Partial t-047: confirm outstanding actual installed delivery receipts and remaining hub/map/alternate-route acceptance before closing. No public release or production mutation authorized by this reconciliation.

Kind Robots branch worker/save-the-plumber-t047-baron-6c82d1 at 509a74915284aceb5d3868b2421400ab736eb692 implements the missing authored post-castle Beekeeper's Cottage host: repaired Overripe Baron, existing painted idle art with fallback, stable bad fruit jokes, and regression for before/after castle and reload without duplicate payouts. No gameplay economy changes. CI pending. Partial t-047; installed art delivery and remaining alternate-route acceptance stay open.

Kind Robots #7048 merged 698424f54ac66602bb02ffdf22cd0e9e7067de5c from exact head 509a74915284aceb5d3868b2421400ab736eb692. All 13 PR workflows and 18 checks succeeded (optional autofix skipped); maker contract 48490108138 includes the Beekeeper regression. Repaired Baron hosts after castle, stable jokes and save/revisit payout preservation. Partial t-047; installed art receipts and alternate-route acceptance remain.

KR branch worker/save-the-plumber-t047-delivery-f28b91 at 55694f701561c295ab801eeef5ba9db5b3e4a216 adds a trusted-main read-only audit of all nine owner-approved Lantern Orchard delivery keys: explicit write:false, pinned job/image/path and already-delivered receipt, independent runtime HTTP WebP SHA-256 and dimensions, then browser canvas provenance at 390/768/1440 using installed bytes. No production writes or release. Local DNS could not resolve kindrobots.org, so actual installation remains unverified. Partial t-047; alternate route acceptance remains. CI pending.

KR #7126 merged 2327b7d8f04f3a319a35d6605dd7aa59d6dc1bc7 from exact head 95aa25cbe4f7f1509545b3126773938dfc02d77a; all nine workflows and 14 checks succeeded, optional autofix skipped; branch absent. Crucial recovered evidence: Conductor #8595 trusted-main install run 48238747420 job 148080287017 explicitly logged complete:true and all nine exact ArtJobs 81945-81953 status written, verified:true, independent served SHA-256 per path (artifact 16252892375). Original-art cabinet run 48224640461 already drew these exact nine at three widths. Installation happened Dec 8 PT, not outstanding; no new delivery needed. Fresh main audit 48714548621 running. Remaining acceptance: real-input Rootcellar secret entry/chapel link and alternate-route traversal; existing Firefly Canopies secret test already earns its valve via actual input. Partial t-047.

KR branch worker/save-the-plumber-t047-rootcellar-9c17ba at 05576da8432b200059409223bc0f5c95c499675f extends the existing connected World 3 replay, forking the earned Apricot Slope save to take the Rootcellar secret by button frames (carry entrance lantern, park it, weight the sluice plate with fruit, retrieve light, reveal and use bypass), walk the unlocked Brass Chapel, persist its clear, return to Rootcellar and clear its normal route, then earn Firefly Canopies secret and travel to sky-2 and back across a save reload. No gameplay mutations or injected progress. Fresh trusted-main artwork audit 48714548621 job 149745739067 passed all nine installed SHA-256 receipts and canvas rendering at three sizes. Final gameplay test is pending CI; close only when passing and merged.

Final World 3 integration acceptance: KR #7141 merged 9ed176be970f37230ecf9cee67872a03fdd5fc65 from exact head 05576da8432b200059409223bc0f5c95c499675f; all nine PR workflows and 14 active checks passed, optional autofix skipped. Maker run 48734372804 job 149811084698 explicitly logged connected seven-course replay 1221.0167s, zero deaths, and alternate-route replay Rootcellar secret 5.2167s, Brass Chapel 61.7667s, both earned secrets 3-2 and 3-3, return from sky-2 to 3-3 after save reload. Actual input verified sluice weight/light, normal/secret independence, chapel galleries and completion persistence. Earlier Conductor install run 48238747420 job 148080287017 all nine ArtJobs 81945-81953 written and independently verified; fresh KR main audit 48714548621 job 149745739067 all nine served SHA-256 and canvas renders at 390x844, 768x1024 and 1440x900 passed. All eight individual course tasks done, Beekeeper host regression merged #7048. No human verdict gate; browser evidence, not physical-device testing. Sky-2 course construction belongs to its separate later task, not this verified map link. World 3 integration complete.
<!-- note:end t-047 -->

## t-026 — Save the Plumber: ship WAN opening cinematic and animated heroine in handheld title

<!-- note:begin t-026 -->
FROM GITHUB ISSUE silasfelinus/kind_robots#4081 (https://github.com/silasfelinus/kind_robots/issues/4081), opened by @silasfelinus on 2026-10-23. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#4081`) so it closes on merge; the bridge closes it otherwise once this task is done.

## Player-facing problem
Silas (2026-10-23) flags the Save the Plumber page's janky SVG animation as higher priority than its webapp layout. A single-screen handheld-console shell is implemented in PR #4080. That PR swaps the SVG title for shipped painted WAN motion **map** loops as a concrete first-pass improvement, but those are top-down overworld animations, not a bespoke title cinematic or animated heroine. This issue tracks the actual illustrated-motion delivery, not another vector placeholder.

## Ready source art; export these before requesting duplicates
Conductor `projects/save-the-plumber/art/GEN2-CLIPS-1.yaml` reports all four existing WAN 2.2 clips DONE:
- Opening discovery (uphill rain/copper pipes): job 43383, ArtImage **251358**
- Opening capture (machinery and Teo): job 43384, ArtImage **251359**
- Finale reversal: job 43385, ArtImage **251360**
- Credits vista: job 43386, ArtImage **251361**

These **are not yet bundled at the public app asset paths**. Export/import reviewed encoded motion to `public/save-the-plumber/cinematics/` as WebM and H.264 MP4 with poster WebP, or equivalent storage backed by verified URLs. Respect private art metadata and media-host publication boundaries; no broken placeholder URLs. Use actual painted/video art on the title and prologue, not SVG motion, CSS-bobbing paper dolls or a fallback stuck forever.

## Next art round
Develop an original adult heroine character-led title performance with readable silhouette and a short purposeful animation (entrance/idle/wrench stance), consistent pose/identity across frames and title, using reviewed original keys and WAN first/last-frame recipe from save-the-plumber t-025. Avoid melting faces, drifting hands, moving camera, duplicated limbs, watermark/text from AI. Encode mobile-friendly loop, poster and reduced-motion fallback. The first real art delivery outranks cosmetic UI refinements.

## Acceptance
- Title cinematic and story beats display the **rendered opening cutscene**, with actual decoded video in a fresh production browser; no active animated SVG.
- Continuity, face/hand integrity, loop seam, safe color/contrast, portrait/landscape crop tested at 390×844, 844×390 and tablet/desktop.
- Missing clip: immediate legible poster, not blank.
- Automatic playback silent/playsinline, reduced-motion static, no uncontrolled bandwidth or multiple simultaneous videos.
- Character joins/title motion distinguished from overworld motion; a screen-to-screen console layout remains intact.
- State exactly which art jobs were queued, completed, reviewed, exported and deployed. No "submitted" claim without a real job/ledger reference.

Related: PR #4080, issue #4062, conductor/save-the-plumber t-025.

Conductor commit 3f19d3ff7f61970deb5e034fb7fa7f7b6f95c2fe, planned branch worker/save-the-plumber-t026-cinematic-export-91c4b8. Adds offline private cinematic candidate exporter pinned to four DONE WAN clips (43383–43386 / ArtImages 251358–251361). Validates animated WebP dimensions and timing, encodes WebM/MP4 via existing map encoder, creates still posters and hash-stamped unreviewed manifest, refuses public paths/overwrites. Adds synthetic source and manifest tests. Actual clips are not available here; no visual approval, export, delivery, publication or runtime playback claimed. Partial t-026; CI pending.

Conductor #8390 merged 9a52a7872373333939b6165bf77108f1fe5eac70 after all 22 substantive exact-head checks succeeded on 3f19d3ff7f61970deb5e034fb7fa7f7b6f95c2fe. Private pinned cinematic exporter and synthetic regression tests shipped. Actual source curation, real encoding and runtime delivery remain; production unverified. Partial t-026.

Kind Robots #7073 (branch claude/youthful-faraday-dccx11, head 473642cb) ships the four GEN2-CLIPS-1 WAN cutscene loops 251358-251361, fetched with the owner-authenticated file route, frame-reviewed and exported by scripts/export_plumber_cinematics.py, to public/save-the-plumber/cinematics as WebM/MP4/poster with a hash-pinned reviewed manifest. The story, finale and credits draw the loop, falling back to the still plate and then the poster. Calm motion draws the still, and only one loop plays at a time. Chromium decoded all four WebMs. Local tests passed (cinematics, credits, reading, preview, art, front page, animations). CI pending. Partial t-026. The title animated heroine performance and the device check remain.

Kind Robots #7073 merged by Silas as e3d70c61c6f0f84898fea79f232b7dea5ec15665 from exact head 473642cb5daff34c9e63ac724328a257a2f920d9. All 19 latest-head checks succeeded, including maker-contract with the new verifySavePlumberCinematics step, TypeScript, contract shards 1-4, layout and cabinet viewport. The Prettier autofix was skipped. Delivered the four reviewed GEN2-CLIPS-1 WAN cutscene loops (43383-43386 / 251358-251361) as WebM/MP4/poster under public/save-the-plumber/cinematics. The story, finale and credits play them, with the still fallback and calm motion held still. Production deploy and the phone/tablet/desktop check are unverified. Partial t-026. The animated adult heroine title performance is not delivered: it needs new key poses plus WAN. Issue #4081 was already closed as a duplicate on 2026-11-07.

Partial t-026: commit 3ed8d4a239ad2d584eda02062b14c0564c3b4e39 on worker/save-the-plumber-t026-title-9f21c7 stages GEN2-TITLE-POSES-1, two private Krea 2 title performance key poses for Pip (ready stance and wrench salute). Auto-submit requested; no ArtJob or visual review claimed. After render, review endpoint continuity before WAN, export reviewed loop and poster, wire the title's existing single video slot and verify device crops. Do not close t-026 or release t-025 dependencies.

Conductor #8705 merged as ba561b4cbcebfbe30f44a10349e37f173b3631ce after all three latest-head workflows passed. The private GEN2-TITLE-POSES-1 ledger is in main. Render receipts, key pose review, WAN motion, title integration and device checks remain. Partial t-026.

Partial t-026: branch worker/save-the-plumber-t026-export-6e59c2 commit 44594b6efc355aaf20a4e7dbfa98cfbac5e47f19 adds private two-half title exporter and regression tests. Requires GEN2-TITLE-MOTION-1 ledger round save-the-plumber-gen2-title-motion-1 with gen2-title-pip-outbound and gen2-title-pip-return subjects, completed distinct WAN jobs and reversed endpoints, 832x480 16 fps approximately two-second halves. Hash-pinned unreviewed MP4/WebM/poster bundle. Synthetic Pillow join probe passed; full CI pending. Existing title key ledger 82856 DONE/289092, 82857 RUNNING at inspection. KR_API_TOKEN absent and media DNS unavailable; no keeper review or WAN submission claimed. Return ready after merge, not done; t-025 dependencies remain held.

silasfelinus/conductor#8712 merged as 09eec212d4bb186d7c85557c90fc2e8569f48c33. The offline two-pose WAN exporter and synthetic tests are in main. Render review, live export, title integration and device checks remain.

Partial t-026: Kind Robots branch worker/save-the-plumber-t026-title-runtime-e81b7c commit d4f4c1bdaae9aaf38d5d4f52e9bd190e148ab01b prepares the title video slot for a reviewed delivery manifest, uses the shipped intro cinematics on the story menu, preserves a visible poster until playback and honors calm motion. Added contract checks; CI pending. Actual title assets remain disabled pending reviewed WAN delivery and device QA. Return ready after merge, not done.

silasfelinus/kind_robots#7181 merged as 22bbee39c33e4f92037d480c207bcaf24e991d60. The single menu video slot and reviewed prologue playback merged after all thirteen workflows passed. Reviewed title WAN delivery and device verification remain.

Partial t-026 (2026-12-12 PT): key pose review of GEN2-TITLE-POSES-1 (fetched with the owner-authenticated file route). KEEP ready stance 289092 (job 82856). REJECT salute 289093 (job 82857): Pip on model, but a different garden (stilted water tower, moved valve and pipes), so first/last WAN would morph the scenery. Staged GEN2-TITLE-POSES-FIXES-1: two private Flux Kontext re-poses of keeper 289092 (seeds 82411/82412) that change only the wrench arm. Auto-submit requested; no ArtJob, render or review claimed. Next: review the salute keeper, then GEN2-TITLE-MOTION-1 WAN halves, export, title wiring, device checks. Return ready, not done.

Partial t-026 (2026-12-12 PT): frame review of GEN2-TITLE-POSES-FIXES-1 against keeper 289092 (owner-authenticated file route). KEEP salute 289146 (job 82882, fix 1a): on model, same garden, wrench clear of her head, best alignment scale 1.00 with ~30 px (~2%) horizontal drift; caveat, the wrench recolors silver to brass as it rises. ALT 289147 (job 82883) aligned but wrench over goggles; not used. Staged GEN2-TITLE-MOTION-1: private WAN A14B halves gen2-title-pip-outbound (289092 -> 289146) and gen2-title-pip-return (289146 -> 289092), 832x480, 16 fps, duration 2, seeds 83271/83272, matching scripts/export_plumber_title.py. Enqueue dry run lists both cells; auto-submit requested, no ArtJob, render or review claimed. Next: review both halves, export, title wiring, device checks. Return ready, not done.

Partial t-026 (2026-12-12 PT): GEN2-TITLE-MOTION-1 rendered and reviewed. WAN jobs 82902 -> ArtImage 289200 (outbound) and 82903 -> 289201 (return), both DONE, 832x480, 33 frames each. Frame review: KEEP both; Pip on model (face, hands, goggles, scarf, overalls, boots planted), garden static, no duplicated limbs or wrench; seam deltas 5.2/6.0 mean RGB vs typical in-clip step 3.9-5.6. Caveat inherited from 289146: wrench recolors silver to brass. Exported with scripts/export_plumber_title.py (58 frames; WebM 503 KB, MP4 623 KB, poster 81 KB) and delivered in silasfelinus/kind_robots#7215 (head eb4eb1e3) with a reviewed hash-pinned manifest and PLUMBER_TITLE_PERFORMANCE enabled. verifySavePlumberCinematics passes; Chromium decoded the WebM at 390x844, 844x390 and 1280x800. Remaining: merge, production deploy and full-page device check. Return ready, not done.

Partial t-026 (2026-12-12 PT): silasfelinus/kind_robots#7215 merged by Silas as 546edcb0e59c78d83df2b8c993cb705aa7bdf690 from exact head eb4eb1e36593b994383df7d158e146dcad54f366; all latest-head checks succeeded (optional Prettier autofix skipped). Production serves /save-the-plumber/cinematics/title-performance.{json,webm,mp4,webp} (200, sizes match manifest). Production Playwright check of /play/save-the-plumber at 390x844, 844x390, 820x1180 and 1280x800: one muted playsinline WebM loop playing (readyState 4, 832 wide), no animated SVG, no horizontal overflow; reduced motion shows the poster with no video. Defect found: at 844x390 the centered cover crop cut off Pip's head and wrench. Fix in silasfelinus/kind_robots#7216 (head 13d80c544a08e1aed780d19969a4a9f1cdc94918) anchors only the title clip at center 12% in short landscape; verified by injecting the crop into production at 844x390, 667x375 and 932x430. All 18 latest-head checks succeeded; the merge was not run because this session's merge permission was denied, so it awaits merge. After it merges and deploys, re-check phone landscape and then t-026 can close.

Final t-026 acceptance pass: #7216 merged 317f5e4c63057598f6ab4e7731f959d58aadc575, all latest-head workflows passed and production image published. Branch worker/save-the-plumber-t026-live-4e98d2 head 468dfe82b0d96d6e27cc407c1962e526d1f0d4cc adds read-only production browser verification of the actual title video and landscape crop at six viewports plus reduced-motion poster, with screenshot artifacts. Production DNS unavailable in this connector session. Close only after actual live workflow passes and screenshots confirm the corrected crop; no release or new feature.

Full original acceptance is satisfied by merged kind_robots#7073 (four reviewed cutscenes), kind_robots#7215 (reviewed WAN title performance, jobs 82902/82903 and ArtImages 289200/289201) and kind_robots#7216 (landscape crop, merge 317f5e4c). Independently confirmed the last PR merged and all exact-head workflows passed. Recovered the prior worker's explicit final production Playwright receipt from task-events/20261212T1750Z-save-the-plumber-t-026-done-pr7216.yaml: at 844x390 and 667x375 the real title video was muted, playing, readyState 4, CSS object-position 50% 12%, with face and wrench fully in frame; 390x844 and 1280x800 had one video, zero horizontal overflow and no animated SVG. Earlier production receipt verifies tablet and reduced-motion still. The wrench recolor caveat is documented and not a blocking defect. The prior done event failed solely because its closed source issue reference was parsed as a PR. The separate live verification harness PR 7218 adds repeatable QA, not an unmet original scope dependency. No public launch claimed.
<!-- note:end t-026 -->

## t-052 — Gen-2 4-c: Cobalt Chapel

<!-- note:begin t-052 -->
Canonical beat sheet: GEN2-WORLDS.md 4-c; new authored course, not a reused placeholder. 4-c Cobalt (blue) | 4-h ⇢ inside the mirror | Dams, underwater floors, current breaks | 2-2, 2-4, 6-3, 8-1, sky-1 | | 6-c Rose (pink) | 6-2 ⇢ the dead glowpipe | Crystal bridges that stay solid unlit; chase rails | 6-2, 6-4, 7-2, 7-4, 8-3, sky-4 | Verify switch and permanent saved effect, cache revisit and chapel-free routes; target 60–90 seconds. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-052-cobalt-d83a6f at 2d858f7d adds the 568-column Cobalt Chapel with four opposing-current basins, Tidecoat checkpoints and water-sealing valve, persistent floors in Kelpglass, Moonpool, Echo Sluice and Reservoir Assault, and a saved current break in Kelpglass. Real-input swim and saved effects regressions added; geometry and scoped diff inspected. Runtime CI pending. Partial t-052; remaining cache revisit, Sky-1 integration, original art and device/route acceptance remain.

Verified kind_robots#6189 merged at 5be025d9 after 19 applicable exact-head checks passed on 312e4c0f (Prettier autofix skipped), including gameplay and branch janitor. Cobalt basins, valve, saved dams and current breaks delivered. Partial scope; remaining cache revisit, Sky-1 integration, original art and device/route acceptance. Production deployment unverified.

App branch worker/save-the-plumber-t-052-cache-48d190 at da6e9418 adds a distinct post-clear sealed hall, one-time 20-token/1-up/Tidecoat vial reward, save/consumption replay and stage plate binding. Conductor branch worker/save-the-plumber-t-052-art-48d190 at 1477a9c2 stages dedicated Krea 2 flood-hall art. Exact scoped diffs inspected; runtime CI pending, no new ArtJob claimed. Remaining Sky-1 integration, artwork delivery and full route/device acceptance. Partial scope.

App #6221 merged 6a3efe8a after 19 applicable exact-head checks on 2ae37968 passed (autofix skipped), including maker-contract and janitor. Conductor #8252 merged 59bb6467; corrected handoff passed, earlier template check superseded. Cobalt cache, Tidecoat vial and stage plate binding shipped. ArtJob 79657 recorded pending. Sky-1 integration and art receipt remain. Partial; return to ready.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-052: Kind Robots branch worker/save-the-plumber-t052-sky-68bc41 head eda9253f6dd2c9ab61f0166e8d66685d92140dd3 extends the actual four-basin Cobalt clear witness to reload its persisted save at the previously discovered sky-1 node, enter through the map, and assert all lower and upper Cobalt rests solid without injecting the 4-c completion flag. Existing Lamplight tests already cover chapel-free and Cobalt-assisted routes. CI pending; no runtime or art changes. Return ready after merge; original art/device evidence remains.

Kind Robots #7205 merged as fa23c26abaa8f7174a3f81e3782252f5f4fc3616. The saved Cobalt Chapel clear witness passed all nine workflows. Original art and device verification remain.

Final t-052 art/device pass: found the runtime stage art selection always used the world opening course for optional stages, so Cobalt's mapped original stage plate was never drawn. Kind Robots branch worker/save-the-plumber-t052-final-9d71b4 head 0f0db6dcbcc6240acb0edfa126d662402b23725c prefers the existing chapel plate with existing world fallback and adds a cabinet visual witness for chapel and cache at phone/tablet/desktop widths, first using a synthetic control and then the actual served WebP. Existing completed gameplay/cache/save/sky proofs unchanged. CI pending, public media provenance and actual delivery/visual receipt remain to be verified; no human verdict gate.

Full t-052 acceptance: Kind Robots PR 7220 merged 7b0eecbf2ee7dc2f844ae9f585f977c59f3f9aeb from e5a541f28bd04c1d3e7e90d5356cfda52c591b31; all 15 latest-head workflows succeeded, including maker and Cobalt device verification 49021513615, and branch janitor. Actual served original plate (1344x768 WebP, sha256 b6bcd8235b680fe5b41c145de89154b8b5fec41e05b7f3f7f36b542fc6e0c496) was drawn in both course and cache on 390x844, 768x1024 and 1440x900. Downloaded artifact 16637400431 and visually inspected all six actual-media screenshots: blue stained-glass flood hall, distinct cache and basin geometry, HUD and foreground cues legible; no clipping. Real input four-basin swim recorded 69.5 seconds in maker run 49023322070 (within 60-90s target); existing merged tests prove permanent valve effect, cache revisit and one-time Tidecoat reward, saved Sky-1 rests and chapel-free routes. The verification used merged cabinet code and served art, not a claim that the new runtime build is deployed. Original scope met for human playtest readiness; no publication or human verdict claimed.
<!-- note:end t-052 -->

## t-048 — Gen-2 4-1: Parade Street

<!-- note:begin t-048 -->
Canonical beat sheet: GEN2-WORLDS.md 4-1; extend Gen-1 spine 4-1 without confusing it with node ID 4-1. 4-1 Parade Street (level, Gen-1 4-1, auto-scroll, 4 min). Introduce auto-scroll on conveyor floats. Mid: the bandstand float. Sub: float interiors, rooms that ride along with the scroll. Secret: the Gear is on a balloon float, reached by a brass-block upper route or a well-timed hop off a stilt-walker. Wildwater, "Parade Reversal": the floats turn round and the scroll reverses. Test: float-hopping past gasket golems. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

Kind Robots #6961 (branch claude/youthful-faraday-ulbexn, head 011c2b7f) adds the 4-1 Parade Street intro beat: a 72-column parade street before the goal with a forced scroll and five conveyor floats rolling slower than the scroll (paradeFloats stage field, float platform kind, autopilot fixed-float fallback). Real-input regression verifyCabinetSavePlumberParadeStreet (wired into maker-contract): parade waits, carries a rider, idle rider caught by scroll and respawns with parade reset, float-hop clear 1149 ticks (19.1 s) with 0 deaths; 4-1 autopilot clear 57.9 s. All 47 maker-contract steps passed locally; CI pending. Partial: bandstand mid, float-interior subs, balloon-float Gear, Parade Reversal, gasket-golem Test, 4-minute length, art and devices remain.

Kind Robots #6961 merged at 070fb73c4be3d1a983ba8efb3bef159e3de07ed7 from exact head 011c2b7f; all 19 latest-head checks succeeded (maker-contract, TypeScript, contract shards 1-4, Chromium cabinet, Prettier autofix skipped). Delivered the 4-1 intro beat: parade street before the goal with forced scroll and five conveyor floats rolling slower than the scroll (paradeFloats, float platform kind, autopilot fixed-float line). Real-input float-hop clear 19.1 s, 0 deaths; idle rider caught by scroll; autopilot 4-1 clear 57.9 s. Partial, return to ready. Remaining: bandstand float mid checkpoint, float-interior sub rooms, balloon-float Gear (brass-block route / stilt-walker hop), Wildwater Parade Reversal, gasket-golem float-hopping Test, 4-minute length, original art and device evidence. Note: full (non-CI) verifySavePlumberLevels fails on a pre-existing 1-3 assertion and full verifySavePlumberGears exceeds 25 min on main too.

Kind Robots worker/save-the-plumber-t048-bandstand-9df2a6 head 2c433b0cd96df4009f1cea55a8728454af78c0d1 implements the central moving bandstand checkpoint: boarding saves convoy offset, death restores deck positions and safe rider spawn; checkpoint pennant follows the deck. Adds actual-input regression for boarding, fall, respawn and finish, preserving prior intro and autopilot test. Scoped diff inspected; CI pending. Partial t-048; remaining subrooms, Gear, Wildwater, Test, pacing, art and devices.

Intent audit 2026-12-09 reconciliation. The task was set to review at 11:32 UTC, but no PR was ever opened. Kind Robots branch worker/save-the-plumber-t048-bandstand-9df2a6 is 1 commit ahead and 5 behind main. Its last commit, at 11:36 UTC, is "Plumber: save progress on the moving parade bandstand". Nothing has happened in 6 hours. Released so a worker can continue from that branch (rebase, open a PR and run CI) or supersede it.

Resumed prior bandstand branch after audit release. Merged current Kind Robots main a6479aa4dca3be2b8f89af7545d590029f37d846 into worker/save-the-plumber-t048-bandstand-9df2a6 without force; new head f2af7cfd3cc1f40cd70fff11d117287eebb2290c. All original patch hunks matched exactly and diff remains the same three files, 89 additions and one deletion. Actual-input checkpoint regression awaits CI; no task closure yet.

Kind Robots #6988 merged at 421ba397a7832dab807bfa1f2a0de1a54b130297 from exact head f2af7cfd3cc1f40cd70fff11d117287eebb2290c. All 13 PR workflows succeeded, including maker-contract 48400477857 job 148648475360 Parade Street regression; branch janitor 48404924893 succeeded and branch absence verified. Bandstand checkpoint complete; partial t-048. Float interiors, balloon Gear, Parade Reversal, gasket-golem challenge, pacing, art and device evidence remain. Return ready.

Kind Robots branch worker/save-the-plumber-t048-interiors-bc7f29 head af8915b5223a277aaf0a5946a6a029d66ff08dc6 adds two optional moving float compartments, deck-local movement, two tokens per compartment with no repeat awards on death, hatch entry and exit, active forced scroll, cutaway fallback and actual-input regression. Scoped three-file diff inspected; CI pending. Partial t-048; balloon Gear, Parade Reversal, gasket-golem Test, pacing, art and devices remain.

Kind Robots #7004 merged 9713a9b8531b92e0eef4714042a61a1862d34b6b from final head 7fb77f56b0b378586eff2fa3b532dabf5143bd0a; all 13 PR workflows succeeded including maker-contract 48424365590, branch janitor 48428514137 succeeded. Two moving float interiors and regression delivered. Partial t-048: balloon Gear, Parade Reversal, gasket-golem Test, pacing, art and devices remain.

Kind Robots branch worker/save-the-plumber-t048-balloon-b9a41e head 3f9c51850049778a272017324d23fdeb0a40a0d7 adds lead-float balloon, two moving brass ledges and deck-relative Golden Gear, checkpoint restoration and real-input upper-route regression. Legacy pilot/static marker preserved. Scoped three-file diff inspected; runtime CI pending. Partial t-048; stilt-walker alternate route, Parade Reversal, gasket-golem Test, pacing, original art and devices remain.

Kind Robots #7017 merged b899c9a75adae42eb3feb749989acb6882ab5c0b from head 2d7a05f1798b92ad0a2d29d1f63f6350f42f97a0. All 13 PR workflows succeeded including maker-contract 48439069818; branch janitor 48443539908 succeeded. Balloon Gear and brass upper route delivered. Partial; stilt-walker alternate route, Parade Reversal, gasket-golem Test, pacing, art and devices remain.

Kind Robots worker/save-the-plumber-t048-stilt-870768 head 1c9b8c72bcc558dfaf9255f4b4de5b43f841ecef adds the 4-1 stilt-walker alternate Gear route: a stilt-walker striding in the hop behind the balloon float, bobbing hat-brim perch moving with the parade and restored with the bandstand checkpoint; a hop off it collects the balloon Gear with no brass step used. Real-input regression added to verifyCabinetSavePlumberParadeStreet (local pass; float-hop clear unchanged 1149 ticks, autopilot 57.9 s). CI pending. Partial t-048; Parade Reversal, gasket-golem Test, pacing, original art and devices remain.

Kind Robots #7032 merged 453a69242c4a7448260e337846774e3b29da847d from head 1c9b8c72bcc558dfaf9255f4b4de5b43f841ecef; 17 latest-head checks succeeded including maker-contract (Parade Street stilt-walker real-input regression), TypeScript, contract shards 1-4 and verify. Stilt-walker alternate balloon-Gear route delivered (bobbing perch in the hop behind the balloon float, checkpoint-restored, no brass needed). Partial; Wildwater Parade Reversal, gasket-golem float-hopping Test, 4-minute pacing, original generated art (walker currently canvas-drawn) and device evidence remain. Return ready.

Kind Robots branch worker/save-the-plumber-t048-reversal-5a9c7e at 552eb4bd5bd006bccd93fca10f3b1a74c43394e0 implements optional Parade Reversal: east-stand Wild Tap, westbound float and camera motion, mirrored trailing-edge hazard, Pearl on the west stand and return to forward traversal. Adds real-input roundtrip regression to existing maker contract. CI and visual verification pending; gasket-golem Test, pacing, original art and devices remain. Partial t-048.

Kind Robots #7044 merged fe2dba1b3eeb9ad48398851683005249e0da48a1 from head 178187a5feb53c18a18c51c4a3103078358aece9; all 13 PR workflows succeeded including rerun maker-contract 48488765407, and branch janitor 48492556336 succeeded. CI fixer added the east-stand boarding hop to the regression. Parade Reversal delivered with westbound floats and scroll, Pearl and normal forward exit. Partial t-048; gasket-golem float-hopping Test, pacing, original art and device acceptance remain.

Kind Robots branch worker/save-the-plumber-t048-golems-8d4f2c at 796b7c11da4663dafd3d63ad7e5364c6c4d07c4a adds two gasket golems patrolling float decks 1 and 3, deck-local offset and armor/stun behavior, carrying with both directions of scroll and checkpoint positioning, and real-input float-hop/wrench regression. Existing isolated mechanics regressions preserved. CI pending. Partial t-048; pacing, original art and device acceptance remain.

Kind Robots #7055 merged b151642dc5844be536c2c439d24b1b27a48a2b3d from exact head 796b7c11da4663dafd3d63ad7e5364c6c4d07c4a; all 13 PR workflows and 18 checks succeeded, optional autofix skipped. Maker-contract run 48496186251 includes real-input float-hopping past gasket golems. Authored encounter shipped. Remaining: course pacing expansion, original art and device acceptance. Return ready.

Kind Robots branch worker/save-the-plumber-t048-pacing-4d71ac at e8942a6140fabde25c2194d91242caf74cf44541 extends Parade Street with six 144-column themed midway acts, varying stair grades, opposing belts, crawl awnings, optional moving-platform prizes, enemies and two checkpoints. Original spine and parade mechanics retained; parade start derived from approach length. Added structural and full autopilot timing regression targeting medium expert pacing (115-205 seconds). CI measurement pending; do not equate autopilot with human first-clear evidence. Original art/device acceptance remains.

KR #7065 merged b54a8e41e6c5ac7e98f20326e8520eba33201b9d from verified latest head 1f09c97a40e3d6e7dbdca5c258569d0cebae8985, all 11 workflows passed, 16 checks successful and optional Prettier autofix skipped. Maker-contract 48513392641 job 149037421140 measured 169.5 s, zero deaths, 1337 columns; real-input float stand-to-goal 19.1 s, all parade mechanics regressions green. Medium expert pacing achieved (previous 57.9 s). This is autopilot expert-route floor, not human first-clear proof. Remaining original art, device and connected real-input acceptance. Return ready.

KR branch worker/save-the-plumber-t048-replay-b73e2a at b6524805350417bfd2eb8447510b3593c4a0dc8f adds connected saved-adventure Parade Street regression: actual World 4 map entry, full original and extended approach with ordinary pilot-generated button frames and all enemies live, moving float hop with golem combat, medium pacing, checkpoint, clear, map unlock and save/reload assertions. No runtime change. CI pending; original art and device evidence remain.

kind_robots#7079 merged at 7ec0969cacb6b9109e3bc6ff0056414924ff8ebe. All 14 latest-head checks passed, including maker-contract. Connected route replay delivered; original art/device acceptance remain.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-048: branch worker/save-the-plumber-t048-art-77f0b2 commit ad0b5f5dc00ef870ebf0489e70e9181a610709e5 stages PARADE-STREET.yaml, five original private Krea 2 prop requests for standard, bandstand and balloon float hulls, stilt-walker upper body, and interior compartment. Existing stage background, tiles and gasket golem art already have requests and are not duplicated. Preserve existing tested geometry and hazard cues. Auto-submit requested, no new receipts or visual review yet. Return ready after merge; review, delivery, runtime binding and device QA remain.

silasfelinus/conductor#8720 merged as 9787421481720009a25169e013ba2aa1d3bd014d. The five private Parade Street prop art requests passed all three workflows. Render review, asset wiring and device verification remain.

Partial t-048: Kind Robots branch worker/save-the-plumber-t048-bind-5a72de head d206dfb8e31da334440fbfd00b0815bbd38d2fe0 binds five DONE Parade Street candidates 82858-82862 / ArtImages 289113-289117 to fixed opt-in delivery paths and uses them on float hulls, the stilt upper body and moving interior cutaway. Existing collision surfaces, animated wheels, deck treads, perch, pennant and loot cues preserved; fallback retained for unloaded art, high contrast, custom and endless. Contract tests added; CI and actual visual review/delivery/device evidence pending. No keeper approval or asset install claimed. Return ready after merge.

Kind Robots #7203 merged as df3e898ccb2fad44d07f40beefdfca8c72e0d06f. The five opt-in Parade Street prop pins passed all thirteen workflows. Keeper review, installation and device verification remain.

Latest maker-contract 49023322070 recorded 169.35s connected actual-input full clear with zero deaths. Branch worker/save-the-plumber-t048-accept-7a15ef head 338129347520c903e8a93c1f994c52c814af9b34 adds the remaining five candidate original and installed-media device witnesses with private-main read-only original fetch, exact pinned delivery receipts and public hash checks, and 15 actual-art cabinet screenshots per phase. Uses existing restricted credential mechanism only on trusted main; no production writes or keeper approval claimed. PR fixture CI pending, then original and installed audit and visual review remain. No new gameplay scope.

PR 7227 merged 1cd06c219a9faabf7dde11e773866f4507ae6f05, all latest-head PR workflows and branch janitor passed. Trusted-main run 49034256520 fetched all five exact private originals and passed all 15 three-size cabinet draws. Downloaded artifact 16642865224 and inspected all 15 captures: hulls, stilt and compartment readable at each size, no visible chroma backgrounds. Installed-media step failed specifically because all five pinned assets return would-write, not already-delivered. Existing source art is ready for curated delivery; no production writes attempted. KR_API_TOKEN absent from local environment and direct DNS unavailable. Original gameplay proof remains green at 169.35s. Return ready pending exact media installation and final receipt audit, not another gameplay or render task.

2026-12-13 PT: Silas approved installing the reviewed World 4 keepers (receipt
art/approvals/2026-12-13-world4-keepers.json; standing approval for reviewed Plumber
art). All five Parade Street keepers (82858-82862 / 289113-289117) written through the
pinned art-deliver route; live SHA-256 matched for every URL. Trusted-main installed-
media cabinet audit run 49162390807 succeeded (actual originals and installed art drawn
at 390/768/1440). Gameplay previously verified (169.35 s connected real-input clear, 0
deaths). Full scope met; done.
<!-- note:end t-048 -->

## t-050 — Gen-2 4-3: Cottongear Coaster

<!-- note:begin t-050 -->
Canonical beat sheet: GEN2-WORLDS.md 4-3; extend Gen-1 spine 4-2 without confusing it with node ID 4-3. 4-3 Cottongear Coaster (level, Gen-1 4-2, auto-scroll, 4.5 min). Combine: the boots weigh a car down so it takes the lower track at forks, and it rides light without them. Mid: the station. Sub: a maintenance tunnel. Secret: the Gear is at the broken loop's apex. Wildwater, "Spun Sugar": the tracks dissolve into candy-floss clouds she bounces between. Test: a five-fork switch sequence at speed. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

First slice in silasfelinus/kind_robots#6986 (branch claude/youthful-faraday-alsllb, head 0827a5ed). Gen-1 code 4-2 spine extended with a coaster yard: Ballast Boots prize shelf, weighed Cotton Line fork (boots take the lower track through a roofed maintenance tunnel, a light car climbs the broken loop), Golden Gear moved to the loop apex snapped rail, Cottongear Station mid checkpoint, Sugar Line to goal. Real-input test verifyCabinetSavePlumberCottongear passes; autopilot clears 4-2 in 74.9 s with 0 deaths. Auto-merge enrolled. Remaining after merge: five-fork Test, Spun Sugar Wildwater, 4.5 min timing, coaster art, device evidence.

Partial: silasfelinus/kind_robots#6986 merged (squash e8478ffa, head 1eae02a0) after TypeScript, Contract verifiers and maker-contract passed on the latest head. Gen-1 4-2 spine now ends in the Cottongear yard: Ballast Boots prize shelf, weighed Cotton Line fork (CartLine.switch.weighed; booted rider takes the lower track through the roofed maintenance tunnel, light car climbs the broken loop), Golden Gear moved to the loop apex snapped rail, Cottongear Station mid checkpoint, Sugar Line to goal. verifyCabinetSavePlumberCottongear is in save-plumber-maker-contract CI; autopilot clears 4-2 in 74.9 s with 0 deaths. Remaining: five-fork switch Test at speed, Spun Sugar Wildwater with Pearl, measured 4.5 min first clear, original coaster car and loop art (cars still draw as orchard carts), device evidence.

Partial: silasfelinus/kind_robots#6987 merged (squash 6c5c3199, head 90d12def) via auto-merge after TypeScript, Contract verifiers, verify and maker-contract passed on the latest head. Five-fork switch Test at speed: CartLine.forks (weighed forks decided per fork as the cart arrives: booted rider aboard drops low, airborne/bootless rides the line) and CartSnag.fork; Sugar Line rebuilt as the Test (speed 1.7, forks heavy/light/heavy/heavy/light, signed with the clear track, hanging bough over heavy forks, low bough under light forks), station Ballast Boots before boarding. verifyCabinetSavePlumberCottongear covers clean read (0 hits, clears), wrong read and bootless hits; all 49 maker-contract scripts pass. Remaining: Spun Sugar Wildwater with Pearl, measured 4.5 min first clear, original coaster car and loop art, device evidence.

KR branch worker/save-the-plumber-t050-sugar-3c5e91 at 9c5dc3b79d974acecf9f257b394b6946cd459e6d adds Spun Sugar optional Wild Tap at Cottongear Station: Sugar Line rails, cart deck and snags vanish while 19 bouncing candy-floss clouds span the gap, Pearl at far platform restores normal track and removes clouds. Existing five-fork Test unaffected outside Wildwater. Real-input cloud-by-cloud crossing and clear regression added; CI pending. Temporary canvas cloud visuals; timing, original art and device acceptance remain.

KR #7068 was merged by another worker/automation at 16:59 UTC, squash 96ca8b8bf44a1eb52d7da4c2532bb5dd1181071c from head fe2c1ef102f8c6250dbc9a82735dba9fd746ae65 (format-only amendment). Maker-contract 48532833873 job 149104801804 explicitly reports Cottongear Coaster all checks passed. Twelve PR workflows succeeded; Layout Contract 48532833697 reported failure, investigate separately rather than representing all checks green. Branch janitor succeeded. Spun Sugar implemented and gameplay verified; pacing, original art and device evidence remain. Return ready.

KR branch worker/save-the-plumber-t050-pacing-7c2f9a at efe65ccdb96a66e0a67a0e8d6eb99d4331c73768 adds five 152-column fairground maintenance acts after the Gen-1 scrolling spine and before the weighed coaster yard, with rising terraces, crawl tunnels, open three-column pits, prize platforms, opposing belts, foes and two checkpoints. All existing coaster and Spun Sugar coordinates shift together. Course grows 709 to 1469 columns. Added structural and full autopilot 115-205 s pacing test; CI pending. Original art/device/connected real-input acceptance remain.

KR #7093 merged 566bbe38d2074ffe8b1449bf1c38a3a4308cf78d from exact head 42182bccef2de36c824a8d2c4b1f86bc4e9c1ada. All 13 workflows successful including branch janitor; 18 checks successful, optional autofix skipped. Maker-contract 48660139072 job 149558533247 measured 190.5 s, 1 death, 1269 columns; all Cottongear regressions passed. Five maintenance acts retained after CI reduced width from 152 to 112 each. Medium pacing met, not deathless or full connected real-input acceptance. Branch absent. Remaining connected replay, original art and device evidence; return ready.

Partial delivery merged in silasfelinus/kind_robots#7093 (reviewer session_01L5NKxcYdhzHhpZETWKbM81, latest-head checks green). Remaining per PR: original art, device verification and connected real-input acceptance.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-050: Kind Robots branch worker/save-the-plumber-t050-replay-8c5e71 head e63d7b3f3f40a755084bd9c966e31a0aac7e99a3 extends actual map-entry regression through the whole approach with live foes and ordinary pilot input, weighed Cotton Line, station checkpoint, five-fork Sugar Line, goal, map unlock and save/reload. No runtime changes. CI execution and measured connected time pending; original art and device acceptance remain. Return ready after verified green merge.

Kind Robots #7198 merged f69f0bea5e4d79b4075bd4b865bc2349fe9b46b8 from exact head 0405bb0f338fa3518817b5b1706fcc92b12ce4b6; all 10 workflows including branch janitor succeeded, 15 checks passed and optional autofix skipped. Maker-contract 48951206647 job 150558627901 measured connected real-input clear 150.90 s, 0 deaths (autopilot 190.5 s, 1 death, 1269 columns). Connected replay delivered; original art and device verification remain. Partial t-050.

Partial t-050: branch worker/save-the-plumber-t050-art-ae93f2 commit e398d410eb78d6e7556edc19682780038cb3c421 stages COTTONGEAR-COASTER.yaml, six private auto-submit Krea 2 candidates for Cotton Line and Sugar Line car hulls, maintenance tunnel, broken-loop distant framework, station canopy and Spun Sugar cloud. Reuses existing 4-2 Gen-1 stage background and World 4 terrain. Actual ride surfaces, track/fork cues, bounce and collision remain code-owned. No gameplay changes, art job IDs or visual approval claimed. Return ready after green merge; render review, runtime binding, delivery and device checks remain.

Conductor #8737 merged bd97a269985d2b805b4445875b2f5489f8ec3ae3 from recorded head ab3f63bace0bf3dd20fd66542abfb3ffad925c6f; all 17 latest-head checks passed. Verified six-subject COTTONGEAR-COASTER.yaml present on main. Render receipts, visual review, runtime wiring, delivery and device evidence remain. Partial t-050.

Partial t-050: Kind Robots #7207 merged 063964c51499f2142fc8ace829819d2544d77eeb from head 42a8635e1ac1ac3fd63a1c4547d62281686aa457 via auto-merge after required checks passed. Wires the six DONE COTTONGEAR-COASTER renders (jobs 82884-82889, images 289182-289187) as opt-in COTTONGEAR_DELIVERY_CANDIDATES and stage 4-2 art slots, namely Cotton/Sugar Line car hulls per line, maintenance tunnel wall under the authored roof, broken-loop framework behind the apex (cover-cropped), station canopy, and Spun Sugar clouds. All slots keep code-drawn fallbacks; no collision, rail, fork or bounce change. verifySavePlumberArt, Cottongear and Windfall regressions passed locally. Remaining are visual review of the renders, curated media delivery and device evidence. Stale branch worker/save-the-plumber-t050-art-ae93f2 (PR #8737 merged, main strictly ahead) still exists; deletion was not permitted from this session.

Branch worker/save-the-plumber-t050-art-verify-8fb03a head 189eea9ccc7b4a660dd41bc99830cc4d00a34869 adds Cottongear final art evidence pipeline for six pinned DONE originals 82884-82889 / 289182-289187. Cabinet witness covers both cars, tunnel, loop, station and Spun Sugar cloud at three device sizes with synthetic control and trusted-main original and installed-image audits. Actual delivery and visual acceptance remain unverified; no production writes or human approval claimed. Existing gameplay unchanged. CI pending.

Merged 3abf36f0 from afa404b8; all latest-head PR workflows and janitor passed. Main audit 49037710073 passed 18 actual original-art cabinet draws across three device sizes but failed installed-media audit: all six assets would-write. Artifact 16643612323. Remaining visual curation and actual installation plus installed evidence; no new generation needed.

Partial t-050. Conductor

2026-12-13 PT: Silas approved installing the reviewed World 4 keepers (receipt
art/approvals/2026-12-13-world4-keepers.json). All six Cottongear Coaster keepers
(82884-82889 / 289182-289187) written through the pinned art-deliver route; live SHA-256
matched for every URL. Trusted-main installed-media cabinet audit run 49162392949
succeeded (actual originals and installed art drawn at 390/768/1440). Gameplay
previously verified (150.90 s connected real-input clear, 0 deaths; five-fork Test, Spun
Sugar Wildwater). Full scope met; done.
<!-- note:end t-050 -->

## t-049 — Gen-2 4-2: Strongman Alley

<!-- note:begin t-049 -->
Canonical beat sheet: GEN2-WORLDS.md 4-2; new authored course, not a reused placeholder. 4-2 Strongman Alley (level, new, 4 min). Introduce Ballast Boots: high-striker bells she rings by landing, seesaws, cracked floors and belts that cannot push her. Mid: the weigh-in tent. Sub: an under-stage basement through a cracked floor. Secret: the Gear tops the tallest high-striker. Pour Springstep from the Thermos to make the jump after ringing it, which teaches power swapping. Wildwater, "Big Top Gravity": gravity triples and every jump is tiny, but the boots smash through anything. Test: a seesaw launch chain using a gasket golem as the counterweight. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

Partial delivery merged: silasfelinus/kind_robots#6985 (squash 165fa737, all required checks green; TypeScript fix by CI fixer reviewed). Node 4-2 now plays new course 4-alley Strongman Alley (340 cols): Ballast Boots intro before the belts, belts no longer push a booted heroine (engine beltUnder), cracked strongman-stage boards a boots slam breaks into an optional under-stage basement with one-way hatch back up, weigh-in tent mid checkpoint, gasket golems, Golden Gear atop the tallest high-striker reachable only with Springstep (boots banked in reserve). Real-input test verifyCabinetSavePlumberStrongmanAlley.test.ts in maker-contract; map-entry autopilot expert clear 31.23 s, 0 deaths. Remaining: high-striker bells rung by landing, seesaws, gasket-golem seesaw-launch Test, Big Top Gravity Wildwater/Pearl, full 4-minute length, original art/cues, device captures.

Partial delivery merged: silasfelinus/kind_robots#6994 (squash 99e47a73, all required
checks green). High-striker bells rung by a Ballast Boots landing (new StageDef.strikers
+ PlumberRun.ringStriker): a practice striker on the midway before the belts, and the
tallest striker's bell now raises the high ledge, so the Gear route is ring, then pour
Springstep, then climb. A second boots stall past the weigh-in tent keeps the Gear
reachable after a checkpoint respawn. Canvas striker as a fallback until original art
arrives. Real-input checks in verifyCabinetSavePlumberStrongmanAlley.test.ts; expert
clear unchanged at 31.23 s. Remaining: seesaws, the gasket-golem seesaw-launch Test, Big
Top Gravity Wildwater/Pearl, full 4-minute length, original art/cues, device captures.

Partial delivery merged: silasfelinus/kind_robots#7007 (squash 5d5ec19f, head 58044336;
16 checks green at merge, maker-contract still running). StageDef.seesaws: one-way plank
ends flipped by a Ballast Boots landing (or a tossed gasket golem landing) on the raised
end, launching the heroine (SEESAW_LAUNCH) or tossing a golem on the other end. Golem
catapult Test past the Gear mast (cols 300-317, boots stall at 300): boots landing
tosses the golem, it lands on the raised east end and launches her to the row-8 prize
ledge. Real-input checks in verifyCabinetSavePlumberStrongmanAlley.test.ts; expert clear
31.45 s. Catapult is an optional branch. Remaining: Big Top Gravity Wildwater/Pearl,
full 4-minute length, original seesaw/striker art and cues, device captures.

KR worker/plumber-t049-bigtop-fq7s at 8c7b39e13893328784eb70417d7b064d054c8561 adds the Big Top Gravity Wildwater/Pearl between the strongman stage and the weigh-in tent: fresh Ballast Boots, the Wild Tap (boots only), a three-high crate wall and the Pearl's crate cage. Wildwater triples her gravity (hop rises 2 rows vs 4+), boots smash crates walked into or landed on, Pearl/death restores gravity; golem moved 180 -> 222. Real-input checks added to verifyCabinetSavePlumberStrongmanAlley.test.ts (passes locally; expert clear 31.72 s). Remaining: full 4-minute length, original seesaw/striker/Big Top art and cues, device captures. Return to ready after green merge.

KR #7052 merged 0797ab68bd375048f8221eee65b71d9127fbaf0d at verified head 8c7b39e1 (18 successful checks, one skipped autofix; branch absent). Big Top Gravity Wildwater/Pearl shipped: boots-only tap triples gravity, boots smash crate wall and Pearl cage side-on or on landing, Pearl/death restores gravity. Real-input checks in verifyCabinetSavePlumberStrongmanAlley.test.ts; expert clear 31.72 s. Remaining: full 4-minute length, original seesaw/striker/Big Top art and cues, device captures.

KR #7067 merged 2af2b42d2ad77df0ac63d80cde8d631675212538 via auto-merge from exact head 8b3038067ac6387c44167a4c1467d9d1c2da6894; required TypeScript, Contract verifiers and verify plus contract shards 1-4, Changed-file Prettier, layout-contract and cabinet-viewport succeeded (maker-contract still running at merge; passed locally). Strongman Alley grows from 340 to 706 columns with four authored fairground finale acts east of the golem catapult: Ring-Toss Row (stall roofs over sawdust pits), Barker Belts (opposing belts, fresh Ballast Boots, golems), the Funhouse (second checkpoint, cracked boards over a mirror hall of tokens, one-way hatch) and the Ferris Steps before the gate. Real-input checks in verifyCabinetSavePlumberStrongmanAlley.test.ts; deathless expert clear 66.47 s (was 31.72 s). Partial, return to ready. Remaining: more length toward the 4-minute first clear, original seesaw/striker/Big Top/finale art and cues, device captures.

KR #7074 squash-merged 23a4f39f9524bd7daa01d84b1e1823b1678341c5 from exact head 586ecbb286a0bd375291dfa08d9873ed1fd5ae21; all 17 latest-head checks succeeded (maker-contract job 149424035907, TypeScript, contract shards 1-4, Changed-file Prettier, layout/cabinet-viewport, Chromium cabinets; Prettier autofix skipped). Sideshow encore: five authored 120-column acts between the Ferris Steps and the gate (Carousel Rise, Dunk Tank Row, Tightrope Trestles with the third checkpoint, Calliope Belts with fresh boots, Coconut Shy). Course 706 -> 1306 columns. Real-input pilot regression for the encore; full map-entry expert clear now asserted in the 115-205 s medium pacing band, measured 123.55 s in CI, 0 deaths (was 66.47 s). Autopilot floor, not human first-clear proof. Remaining: original seesaw/striker/Big Top/finale/encore art and cues, device captures. Partial t-049.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-049: branch worker/save-the-plumber-t049-art-3cb9a1 commit 53604ae34159998a78414b6a0fe0df18a09e092d stages STRONGMAN-ALLEY.yaml, nine private Krea 2 requests covering original stage backdrop, striker mast, separate seesaw plank and pivot, weigh-in canopy, Big Top Gravity, finale, funhouse and encore. Existing terrain, enemies and powerup art reused; no mechanics or pacing changes. Auto-submit requested; no job IDs or visual review claimed. Return ready after merge; review, runtime bindings and device verification remain.

silasfelinus/conductor#8721 merged as 31ffe27e4680f2f5f03a3023536220eb47814721. Nine private Strongman Alley art requests passed all three workflows after prompt repairs. Render review, asset wiring and device verification remain.

Partial t-049: silasfelinus/kind_robots#7230 (branch claude/youthful-faraday-hmqkg2, head 345d9d5b82e1ac133b4094dc20a2f1dce2bd3969, squash auto-merge enrolled on required TypeScript, Contract verifiers and verify) wires the nine DONE STRONGMAN-ALLEY renders (jobs 82863-82871, images 289118-289126) as opt-in STRONGMAN_DELIVERY_CANDIDATES and 4-alley art slots: act backdrops (midway, finale, encore) crossfading at columns 330 and 662, Big Top Gravity plate, mirrored Funhouse hall panels, weigh-in canopy behind the roof, striker mast, rotated seesaw plank and pivot. All slots keep code-drawn fallbacks; no collision, bell, seesaw, crate, belt or pacing change. verifySavePlumberArt, verifySavePlumberPreview and verifyCabinetSavePlumberStrongmanAlley (123.55 s, 1306 columns) pass locally. verifySavePlumberLevels fails identically on unmodified main (expects ['1-3']). Return ready after verified merge; visual review of renders, curated delivery and device evidence remain.

KR #7230 squash-merged e56484b963734e124aeaf24863bed1c3a41f60f3 via auto-merge from exact head 345d9d5b82e1ac133b4094dc20a2f1dce2bd3969; required TypeScript, Contract verifiers and verify plus maker-contract, contract shards 1-4, Changed-file Prettier, layout-contract and cabinet-viewport succeeded (Prettier autofix skipped; an unrelated Rainbow cabinet Chromium job still running at merge). Nine STRONGMAN-ALLEY renders (jobs 82863-82871, images 289118-289126) are wired as opt-in STRONGMAN_DELIVERY_CANDIDATES and 4-alley slots with code-drawn fallbacks: act backdrops crossfading at columns 330 and 662, Big Top plate, mirrored Funhouse panels, weigh-in canopy, striker mast, rotated seesaw plank and pivot. Partial t-049. Remaining: visual review of the renders, curated media delivery and device evidence.

Partial t-049: silasfelinus/kind_robots#7276 (branch claude/youthful-faraday-p5vbbg, head 12875a3df43edbfe53916b55f943d5034736d032, squash auto-merge enrolled) adds Strongman Alley original-art evidence on the Cottongear/Parade pattern: save-plumber-strongman-cabinet workflow, trusted-main read-only fetch of the nine pinned DONE originals 82863-82871 / 289118-289126, cabinet witness of all nine slots (midway/finale/encore backdrops, striker mast, seesaw plank and pivot, weigh-in tent, Big Top Gravity, Funhouse panels) at 390, 768 and 1440 widths, and installed-media audit against dry-run delivery receipts. Synthetic fixture passed locally, 27/27 draws, no page errors. No gameplay, runtime or production writes; no keeper verdict claimed. After merge, the trusted-main run supplies original captures for visual review. Installed audit is expected to fail with would-write until curated delivery. Return ready after verified merge.

kind_robots#7276 squash-merged e6b42a7b7691d533596d1de331921fb8b28354fa from exact head 12875a3df43edbfe53916b55f943d5034736d032 via auto-merge; all required checks succeeded including strongman, TypeScript, contract shards 1-4, Contract verifiers and Changed-file Prettier (non-required Chromium cabinet job still running at merge). Trusted-main run 49107785590 fetched all nine pinned originals 82863-82871 and passed all 27 actual-art cabinet draws at 390/768/1440; artifact 16674025219 inspected. Installed-media audit failed as expected: all nine would-write, not already-delivered. Agent visual review recorded in art/STRONGMAN-ALLEY.yaml: seven KEEP (three act backdrops, plank, weigh-in tent, Big Top, Funhouse); striker mast 82864 and seesaw pivot 82866 REJECT for enclosed magenta chroma surviving the border-connected key (mast also duplicates the code-drawn bell). Two private auto-submit replacements queued in art/STRONGMAN-ALLEY-FIXES-1.yaml with solid closed silhouettes. Remaining: review and rebind the two replacements, curated delivery of keepers and installed/device evidence. Return ready.

Done t-049. Final pieces: (1) KR #7290 squash-merged 97ca412b: strongmanStrikerMast and
strongmanSeesawPivot rebound to the reviewed KEEP replacements (jobs 83647/83648, images
289308/289309) in savePlumberArtDelivery.ts, the originals fetch script and
verifySavePlumberArt. (2) Curated install of all nine Strongman keepers under the
owner's standing approval (2026-12-13 PT): seven earlier (Backdrop, SeesawPlank,
WeighInTent, BigTop, Finale, Funhouse, Encore), then mast and pivot once production
served 450e25a1; every written URL matched its source SHA-256 live. (3) Trusted-main
save-plumber-strongman-cabinet run 49169912737 (main e6a096b0) succeeded: it fetched the
nine originals, drew them at 390/768/1440, audited installed media against the pinned
receipts, then drew the installed art at all three widths. Every authored beat is
verified by real-input regression in verifyCabinetSavePlumberStrongmanAlley: Ballast
Boots intro, strikers rung by landing, seesaws, weigh-in tent mid, under-stage basement,
Gear atop the tallest striker via Springstep swap, Big Top Gravity Wildwater/Pearl,
gasket-golem seesaw Test. Connected expert clear 123.55 s, 0 deaths.
<!-- note:end t-049 -->

## t-051 — Gen-2 4-h: Mirror Ticket Hall

<!-- note:begin t-051 -->
Canonical beat sheet: GEN2-WORLDS.md 4-h; extend Gen-1 spine 4-3 without confusing it with node ID 4-h. 4-h Mirror Ticket Hall (Hush House, Gen-1 4-3, 4.5 min). Exit logic: every time she turns around, the room mirrors left to right. The true exit appears only in reflections. Mid: the ticket window. Sub: a hall-of-mirrors loop. Secret (⇢ 4-c): a cracked floor-mirror, broken with Ballast Boots, drops her into the mirror side, where the Bypass Valve stands. Wildwater, "Hall of Two": a mirror twin copies her moves on the other side, and both must stand on plates at once. Test: a corridor that must be crossed with exactly six turns. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

Kind Robots branch worker/save-the-plumber-t051-mirror-f782c1 head 7a8bad604c862ace7a44da680f144c3b5421dfb4 inserts a 32-column reflection chamber in the existing 4-3 spine, with arrival checkpoint, mirrored one-way ledges and true exit indicated only in one mirror. Direction reversal swaps the collision geometry and active exit; false mirror does not clear. Preserves existing secret coordinates and autopilot legacy route. Adds actual-input regression to maker-contract CI. Scoped four-file diff inspected; runtime CI pending. Partial t-051; ticket-window midpoint, hall-of-mirrors loop, boots/cracked mirror secret, six-turn test, Wildwater twin, pacing, original art and devices remain.

Kind Robots #7015 merged 8e08eda1571c37b222a4ef34151143c8be9b4d58 from head 7a8bad604c862ace7a44da680f144c3b5421dfb4. All 13 PR workflows succeeded including maker-contract 48436679528; branch janitor 48441342966 succeeded. Reflection chamber and exit delivered. Partial; six-turn Test, ticket-window midpoint, hall loop, cracked mirror secret, Wildwater twin, pacing, art and devices remain.

KR branch worker/save-the-plumber-t051-six-turns-9e51da at 49dd92effd1eea25c20b121911577ebc669f0c53 implements the authored six-turn Test in Mirror Ticket Hall: alternating east/west ticket mirrors, premature turns reset the sequence, reflected exit requires six valid turns, visible progress and cues, existing reflected collision geometry and autopilot route preserved. Real-input regression rejects an early reflected exit and a wrong turn, traverses six marked turns and clears. CI pending. Remaining ticket-window midpoint, hall loop, cracked mirror secret, Hall of Two Wildwater, pacing, art/device acceptance.

KR #7101 merged d24a55b5538238460e0acfb5e265d1859f768f42 from exact head 60d7a0af1e3c1f5830d6d0bc70a7ea3765de6ccf. All 13 workflows passed; 18 successful checks, optional autofix skipped. Six-turn Test delivered; maker-contract 48662308168 passed. Remaining midpoint, hall loop, cracked mirror secret, Hall of Two, pacing, original art/device evidence.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-051: Kind Robots branch worker/save-the-plumber-t051-ticket-99c2e8 head df254fcc4f239ddfd158461aaf3650c5574ac85b adds the authored midpoint ticket-window checkpoint at safe existing approach column 200, original collision geometry unchanged, visible ticket-window cue, and real-input checkpoint/fall/respawn regression. CI execution pending. Remaining hall loop, cracked mirror secret, Hall of Two Wildwater, pacing, original art and device acceptance. Return ready after verified green merge.

Kind Robots #7200 merged 073a0aa93e7897d06eef29185046a0e50a334933 from exact head c407c91dd3b2fd73897cc90e3023649745d3e3c7; all 14 workflows including maker-contract 48950201963 and branch janitor succeeded. 19 checks passed and optional autofix skipped. Midpoint ticket-window checkpoint and respawn regression delivered. Hall loop, cracked mirror secret, Hall of Two Wildwater, pacing, art and device evidence remain. Partial t-051.

Partial t-051: Kind Robots branch worker/save-the-plumber-t051-crack-c3f92a head ac6f62a20a343b1ea90237f5d22adf0d4277be14 replaces the exposed secret valve with a sealed three-cell floor mirror near the midpoint, nearby collectible Ballast Boots, safe lower pocket and revealed Bypass Valve. Existing jump/Down hard landing is the only opening mechanic; ordinary traversal and six-turn test preserved. Structural and localized real-input map secret/save assertions added; no full connected secret-route replay or CI result claimed yet. Remaining hall loop, Hall of Two Wildwater, pacing, original art/device verification. Return ready after verified green merge.

Kind Robots PR 7217 merged as 9a7707c70ba223249ab8b17a858e93aeebcbd591 from 7f328a6dcc14d427f09580805886cf70a8086af1. All 14 latest-head workflows passed including maker-contract 49023322070 and branch janitor. Ballast Boots mirror slam, Cobalt bypass and save/exit witness delivered; reachability tests explicitly open the already-earned mirror for their geometric witness. Remaining hall loop, Hall of Two Wildwater, full connected clear and pacing, original art and device evidence. Partial, return ready.

Partial t-051: branch worker/save-the-plumber-t051-twin-5d19ae head afcba77477aebd4080551763dfc2cea885d815bb adds the authored Hall of Two Wildwater tap, reflected heroine twin, simultaneous grounded pressure plates with a brief hold to unlock the Pearl, visible progress and reset on stage reload, plus localized ordinary-input regression. Existing six-ticket exit and secret logic untouched. CI pending; hall loop, connected route and pacing, original art/device evidence remain. Return ready after verified merge.

Kind Robots PR 7235 merged d389bfdc61507325adc8ff07642a434b8fa82c8c from 28099e4421e635b47e2af05031bf1a01e66ea7d1. All thirteen latest-head PR workflows succeeded including maker contract 49037833472. Hall of Two reflected heroine, paired grounded plates, progress and Wild Pearl collection delivered. Remaining hall-of-mirrors loop, connected clear and pacing, original art and device acceptance. Partial, return ready.

Partial t-051: branch worker/save-the-plumber-t051-loop-1f7b9e head 5acc7f59f9384dfedc61b075ed0d8f9983974d4a adds a sealed optional mirror gallery with paired portals at opposite sides of the reflection hall, symmetric high token ledges and a two-way loop without bypassing ticket exit logic. Existing pipe mechanism reused; localized actual-input round-trip test and no-free-ticket/clear checks. CI pending; full connected route/pacing and original art/device acceptance remain. Return ready after verified merge.

KR #7247 squash-merged f8845c449f1308202b6461162a8ee4549ed11ac2 from exact head d9c93d658421dbc0aacc6ad633ad299955e0b1df. Seventeen latest-head checks succeeded, optional Prettier autofix skipped; maker-contract and cabinet viewport passed. Mirror gallery and paired two-way doors verified by CI. Partial: connected clear/pacing, original art and device acceptance remain.

Partial t-051: conductor#8784 stages projects/save-the-plumber/art/MIRROR-TICKET-HALL.yaml, six private auto-submit Krea 2 requests (seeds 83591-83596): symmetric reflection chamber backdrop, ticket-window booth, cracked floor-mirror panel, hall-of-mirrors gallery loop backdrop, standing mirror prop and Hall of Two pressure plate. Stage 4-3 keeps its existing Gen-1 plate and World 4 tiles; mirrored collision, six-turn logic, exit, twin, plates, portals and break remain code-owned. Changed-art live preflight 6/6 passed. No job IDs or visual approval claimed. Remaining: render review, Kind Robots slot wiring, delivery, connected clear/pacing and device evidence.

Partial t-051 (art wiring). Agent frame review of the six DONE MIRROR-TICKET-HALL renders recorded in art/MIRROR-TICKET-HALL.yaml: KEEP chamber 83632/289285, floor panel 83634/289287 (no painted fractures; crack stays code-drawn), gallery loop 83635/289288, standing mirror 83636/289289 (sealed scrollwork keyed with pocketArea 12); REJECT ticket booth 83633/289286 (light-magenta enclosed window survives keying) and Hall of Two plate 83637/289290 (magenta spill under plinth, photoreal). Kind Robots #7289 squash-merged 609ff65c5ef08e9027f6efe13fc040103ad219b2 via auto-merge from head 1742d88c686e49a8c8a58919c4f0da11b8b6bd8b; required checks green (TypeScript, Contract verifiers, shards 1-4, Changed-file Prettier, cabinet-viewport, layout-contract, verify). Pins the four keepers as opt-in MIRROR_HALL_DELIVERY_CANDIDATES; stage 4-3 draws chamber behind the final hall, gallery inside the sealed loop, standing mirror at both turn points and the panel under the code-drawn crack, with code-drawn fallbacks. Local Chromium cabinet captures with the real originals at 390x844 and 1440x900 drew all three scenes with no page errors (fixture, not production or physical devices). No production writes. Remaining: booth and plate rerenders if wanted, owner-approved curated media install, trusted-main cabinet/installed evidence, connected clear and pacing. Stray branch worker/save-the-plumber-t051-mirror-art-k7q2 (same commit) could not be deleted from this session (proxy 403); branch janitor may remove it.

Done t-051. Final pieces: (1) curated install of the four reviewed keepers
mirrorReflectionHall, mirrorCrackedFloor, mirrorGalleryLoop and mirrorStandingFrame
(jobs 83632/83634/83635/83636, images 289285/289287/289288/289289) via art-deliver
curated write under the owner's standing approval; every written URL matched its source
SHA-256 live. (2) KR #7292 squash-merged 776f3643: the 16-booth Reflection Arcade before
the hall, plus a connected clear from map node 4-h (predictive pilot through approach
and arcade, ordinary input for six ticket turns and the reflected exit) at 122.78 s with
0 deaths, inside the 115-205 s band. (3) KR #7293 squash-merged 450e25a1: save-plumber-
mirror-cabinet workflow. Trusted-main run 49168089297 succeeded: it fetched the four
pinned originals, drew them at 390/768/1440 in Chromium, audited installed media against
the pinned receipts, then drew the installed art at all three widths. Every authored
beat is delivered and verified by real-input regression: reflection exit logic, ticket-
window mid, hall-of-mirrors loop, cracked-mirror Bypass Valve, Hall of Two
Wildwater/Pearl, six-turn Test. The ticket booth and Hall of Two plate stay code-drawn
per the REJECT verdicts; rerenders were optional.
<!-- note:end t-051 -->

## t-054 — Gen-2 4-4: Big Top Rigging

<!-- note:begin t-054 -->
Canonical beat sheet: GEN2-WORLDS.md 4-4; new authored course, not a reused placeholder. 4-4 Big Top Rigging (level, new, vertical, 4.5 min). Subvert trampolines: Ballast Boots kill a bounce, so she switches between heavy and light while climbing the tent. Mid: the trapeze platform. Sub: inside a tent pole. Secret: the Gear is on the high wire. Wildwater, "Tent Collapse": the canvas drops into one huge trampoline sheet. Test: trapeze swings timed to a chime. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

KR branch worker/save-the-plumber-t054-rigging-8d13bc at b27f17e0332f283a358f6d0c8fe1f5dfbeb58be7 introduces node-bound Big Top Rigging (4-4, course code 4-rigging), five ascending tiers, four Ballast-sensitive trampolines, light-power vials and midpoint checkpoint. Ballast Boots suppress bounce only for marked springs, visible heavy/light cue. Real-input regression collects boots, walks across trampoline, switches to lighter power, bounces and lands on next tier. CI pending; remaining full connected clear, trapeze, pole subroom, high-wire Gear, Tent Collapse, pacing, art/device evidence.

Owner-directed review takeover: kind_robots#7111 merged 3960437b4b44af7bb3e3e8595cee815e49b7457b from exact head faa63f459d4f39326e75d160f724660d76b31f78; all 13 workflows and 18 checks passed, optional autofix skipped. Maker run 48683305353 job 149639511534 passed the real-input heavy/light trampoline and first-tier ascent regression. Worker branch absent after merge. Partial foundation only; full connected ascent, trapeze, tent pole subroom, high-wire Gear, Tent Collapse, timed test, pacing, delivered art and device evidence remain. Return to ready, not done.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-054: Kind Robots branch worker/save-the-plumber-t054-highwire-9e73cf head dbedbdb57ddbbd0191947844388e5cd61e7306c7 adds the optional high-wire Golden Gear on a one-way summit ledge, registers its course for save validation, and adds a localized real-input jump witness plus structural checks. Connected climb, trapeze, tent pole subroom, Tent Collapse, timed test, pacing, art and device acceptance remain. CI pending; return ready after verified merge.

Kind Robots #7209 merged as 46e1e95100d909a86234abe64af5599c1e57306e. The optional high-wire Golden Gear and jump witness passed all twelve workflows. The connected climb, remaining encounters, art and device checks remain.

Partial t-054: branch worker/save-the-plumber-t054-climb-2c8b1f head 4d3d7f19c915992404e139a25f12d8443b5d6433 adds the Tent Collapse Wildwater tap and continuous ballast-sensitive canvas trampoline, visible state, Pearl registration and cleanup on completion/death. Extends the existing first-tier input witness through all five tiers to the high-wire Gear and exit without teleportation; separate localized Tent Collapse input witness. CI pending; do not infer the connected route passes until maker contract succeeds. Trapeze platform/chime, tent pole subroom, pacing, original art and device evidence remain. Return ready after verified merge.

Merged 9f8c1afc from e981e902; all latest-head workflows and janitor passed including maker 49041035025. Connected five-tier route, Gear, exit and Tent Collapse delivered. Trapeze/chime, pole room, pacing and original art/device evidence remain.

Kind Robots worker/save-the-plumber-t054-pole-b8e4d9 head fa1e3f89e8ef97626057d8105715c512b10b7e6c adds the sealed tent-pole subroom, paired entry/return at the midpoint, alternating ledges and token rewards, with real-input entry and return in the existing connected course clear test. Scoped two-file diff. CI pending. Partial: trapeze/chime, pacing and original art/device acceptance remain. Return ready after verified merge.

KR #7255 merged 4753e96741e1dbca536c26923c0d53d9ec5b1303 from exact head b68110fa5f6156eeb3f3154d53e860509fae3616. All latest-head checks succeeded (optional autofix skipped), including maker-contract and branch prune. Tent-pole chamber and connected input round-trip delivered. Partial; trapeze/chime, pacing and art/device evidence remain.

KR worker/save-the-plumber-t054-trapeze-fc739a head 4b67cbd0ba027efe741bdb89dc851d713526feb2 adds a rideable midpoint pendulum with live collision, endpoint chimes and visible timing cue. Localized ordinary-input boarding and riding regression exercises movement and chime; connected five-tier regression retained. CI pending. Partial: measured pacing, original art and device evidence remain. Return ready after verified merge.

KR #7272 merged ab10ef5170f488f29a805bb376fce88be9b025c6 from exact head 0a2f96416d0f4bc614a5ebe77bce26fab6fc3d68. Rideable trapeze, chimes and boarding regression delivered. Partial: connected pacing, original art and device acceptance remain.

KR #7280 merged 171b64c5e4679a96e547f659eb5baafa6f0c36bd from exact head 26b25de7e88161cd04cf510417aad2c0f41dba32; all 18 latest-head checks succeeded, including maker-contract and contract shards 1-4; Prettier autofix was skipped. Connected pacing delivered: the summit no longer ends 4-4. She hops the tent-pole roof and crosses eleven themed acts, each a sandbag staircase down to the sawdust and then a Ballast-Boots-then-light trampoline climb back to the high rigging. Checkpoints sit at acts 3, 6 and 9. All prior tier, pole, trapeze, Gear and Tent Collapse coordinates are unchanged. Real-input connected clear: 130.2 s (previously 14 s), 0 deaths, 1277 columns, asserted in the 120-240 s window. This is an expert-route floor, not a human first clear. Partial: original art and device acceptance remain. Return ready.

Closed 2026-12-13 by the Plumber roadmap closer. KR #7297 squash-merged
5936247360609205b5d4a5dd7eaefa40e94ab897: five reviewed BIG-TOP-RIGGING keepers (images
289485 tent interior, 289486 tent-pole interior, 289487 trapeze bar, 289489 trampoline
drum, 289490 Tent Collapse sheet) drawn on stage 4-rigging with code fallbacks;
installed in production after deploy, live SHA-256 MATCH on all five. Device evidence:
save-plumber-rigging-cabinet run 49174547818 on main succeeded (originals and installed
media drawn at 390/768/1440, installed receipts verified). Gameplay delivered earlier
(#7255 pole, #7272 trapeze/chime, #7280 connected pacing 130.2 s, 0 deaths). All beats,
art/cues and device evidence complete.
<!-- note:end t-054 -->

## t-057 — Gen-2 5-1: Ropeway Home

<!-- note:begin t-057 -->
Canonical beat sheet: GEN2-WORLDS.md 5-1; extend Gen-1 spine 5-1 without confusing it with node ID 5-1. 5-1 Ropeway Home (level, Gen-1 5-1, vertical, 4 min). Introduce cable-car lifts up a cliff of hanging homes. Mid: the cable station. Sub: cliffside homes through their front doors. Secret: the Gear is reached by running along the cable itself. Wildwater, "Cables Snap Loose": the cables whip like skipping ropes, giving a rhythm climb. Test: lift timing while umbrella mites rain on her. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

KR branch claude/zealous-heisenberg-ego948 at d27b0816bab5ffcd9df6842dd0a2435ee3c3a847 makes node 5-1 play Ropeway Home: the Gen-1 street spine (Gen-1 goal removed, brass switch blocks and Gear kept, lifted 21 rows) is the foot of a cliff of hanging homes. New StageDef.cableCars / platform kind 'cable' with an eased dock-to-dock schedule; three cars carry her to the first home porch, the cable station mid checkpoint and up a shaft to the summit goal on the cliff top. Misses land on a porch or the valley floor, never a pit; plain and Springstep jumps rise 5.1/7.3 rows against 11-row climbs. Real-input regression verifyCabinetSavePlumberRopeway (boarding, riding, checkpoint, summit clear in 2053 ticks, 0 deaths) wired into maker-contract; overworld, maker, movement replay, Rigging, Parade Street and inventory suites pass locally; tsc, Prettier and ESLint clean; canvas render checked in Chromium. Partial t-057: cliffside home subrooms, cable-running Gear, Cables Snap Loose Wildwater/Pearl, umbrella-mite rain Test, 4-minute pacing, original art and device evidence remain. CI pending.

KR #7164 squash-merged 18cf3284355ef715491a2321348b14656103cb69 from exact head d27b0816bab5ffcd9df6842dd0a2435ee3c3a847; all latest-head checks succeeded (TypeScript, Contract verifiers, verify, contract shards 1-4, maker-contract incl. new Ropeway regression, layout-contract, cabinet-viewport, Chromium cabinets, Changed-file Prettier; autofix skipped). Node 5-1 plays Ropeway Home: Gen-1 spine at the foot of a cliff of hanging homes, three cable cars (StageDef.cableCars) to the first porch, the cable station mid checkpoint and the summit goal. Partial; return to ready. Remaining: cliffside home subrooms through front doors, cable-running Gear secret, Cables Snap Loose Wildwater/Pearl, umbrella-mite rain Test, connected 4-minute pacing, original art/cues and device evidence.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Closed 2026-12-13 by the Plumber roadmap closer (the 2026-12-11 HOLD paragraph above is
stale: status was ready and t-025 was not in depends_on). KR #7296 merged 3f3be2d4:
front-door hanging homes with two enclosed rooms, cable-running Gear on the haul cable,
Cables Snap Loose skipping-rope rhythm climb to the Pearl, umbrella-mite rain Test over
a seven-car gorge, station checkpoint/respawn, new cues cableBell and ropeWhip. Real-
input connected clear from map node 5-1: 122.20 s, 0 deaths, 600 columns (115-205 s
band). KR #7298 merged d78f951d: four reviewed ROPEWAY-HOME keepers (images 289491 cliff
backdrop, 289492 home interior, 289493 cable car, 289494 station booth) with code
fallbacks; installed in production, live SHA-256 MATCH on all four. Device evidence:
save-plumber-ropeway-cabinet run 49178254202 on main succeeded (originals and installed
media drawn at 390/768/1440, receipts verified). All beats, cues, art and device
evidence complete.
<!-- note:end t-057 -->

## t-107 — Golden Gear modifier unlocks and sandbox play

<!-- note:begin t-107 -->
Silas, 2026-12-12 PT: add special unlockable mods such as high gravity, big head and no damage, unlocked by existing collectibles such as Golden Gears. Use unique Gear discoveries in the persistent album, not a spendable currency or repeated farming. Initial suggested thresholds: 3 Big Head (cosmetic only, fixed hitbox), 6 Heavy Gravity, 9 Low Gravity, 12 No Damage (contact damage only; pits and genuine fail states remain). Tune as needed against the existing campaign. Add a discoverable compact modifiers pane with locked descriptions, thresholds, active indicator and reset; permit compatible combinations, make gravity options mutually exclusive. Default off; apply changes only before a course starts. Keep modified attempts separate from normal campaign records, Gear unlocks, quest/achievement rewards and leaderboard eligibility, with an isolated replay/sandbox path and no save contamination. Verify locked/tampered options, old-save compatibility, deterministic physics, recovery from death, normal-mode parity, phone/tablet/desktop and explicit unranked labels. No new art generation unless necessary; no release gate inferred.
Closed 2026-12-14 PT: modifiers, pane, unlocks (Big Head 3 / Heavy 6 / Low 9 / No Damage 12 unique Gears), unranked isolation and tests shipped in kind_robots#7299. Tuned against the Gen 1 campaign in kind_robots#7307: a jump-arc geometry scan of all 32 stages showed Heavy at 1.25 broke the running-jump gaps in 1-4, 2-3, 4-2, 8-2, 8-3 and 8-4; Heavy is now 1.1 (jump peak 4.6 tiles vs 5.1, every authored gap clears) and the modifier test guards it below 1.15. The autopilot was not used as evidence because its jump planning assumes normal gravity.
<!-- note:end t-107 -->

## t-060 — Gen-2 5-3: Airship Sorting Yard

<!-- note:begin t-060 -->
Canonical beat sheet: GEN2-WORLDS.md 5-3; extend Gen-1 spine 5-3 without confusing it with node ID 5-3. 5-3 Airship Sorting Yard (level, Gen-1 5-3, auto-scroll, 5 min). Subvert falling cargo: crates are the only floor on an airship deck, and they rest a moment before falling. Mid: the sorting crane. Sub: the cargo hold. Secret: the Gear is in a crate she must carry off the ship onto the next one. Wildwater, "Cargo Rains Up": crates fall upward. Test: the final sorting chute. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (kind_robots#7300, merged cd9446e3): Gen-1 5-3 spine extended at col 440 into two moored airships whose crate decks rest then fall, the sorting crane mid checkpoint with swinging hook, the bow-hatch cargo hold sub, the Gear parcel carried from the hold across ship one and the crane to ship two's sorting bay, Cargo Rains Up Wildwater lifting crates to the rigging-walk Pearl, and the final sorting chute Test to the bin goal; ordinary-input replays for the connected clear (137.67 s), secrets, respawn and return. Original art (kind_robots#7308, ledger AIRSHIP-SORTING- YARD, all five KEEP): sky backdrop, cargo hold interior, deck crate, Gear parcel and crane hook delivered to production (live SHA MATCH each); cabinet audit run 49186799862 green, including pinned originals and installed media at 390/768/1440 widths.
<!-- note:end t-060 -->

## t-053 — Gen-2 4-f: Calliope Keep

<!-- note:begin t-053 -->
Canonical beat sheet: GEN2-WORLDS.md 4-f; new authored course, not a reused placeholder. 4-f Calliope Keep (fortress, new, 5 min). Platforms move only on the beat. Mid: the organ loft. Sub: the bellows room. Secret: the Gear is behind an off-beat door. Wildwater, "Music Box": the keep winds down like a music box, and platforms move only while she moves. Mid-boss The Calliope: its pipes light in sequence before each volley of note-shaped steam puffs. Stomp its keys to play the volley back at it. Test: a beat corridor at double tempo. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

KR branch worker/save-the-plumber-t053-beat-19a6f3 at d8d01c26545c36b9d3494eb837d870da7cb19313 creates distinct node 4-f Calliope Keep foundation: eight piston crossings with discrete beat changes, normal and double tempo separated by organ loft checkpoint, audio and visible countdown cues, CI structural and live update cadence regression. No full clear or final boss claimed. Remaining actual-input traversal, bellows room, off-beat Gear, Music Box Wildwater, Calliope boss, pacing, original art/device acceptance.

KR #7105 merged b60916c3fecc54a93c00700665dcd8af1b6118d3 from exact head 87141a6051abf84aa4d91f8bafc06ebd2db750a9; all 13 workflows passed, 18 checks successful and optional autofix skipped. Maker-contract 48669491863 passed. Beat-platform foundation delivered. Remaining full traversal, bellows room, off-beat Gear, Music Box, Calliope boss, pacing, art/device evidence.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-053: branch worker/save-the-plumber-t053-musicbox-81e45c head 9aeae8ab2c17a09dcf3efd6fe2060bdda09e35df adds Music Box Wildwater with a paused beat clock while the heroine stands still, movement-driven piston timing, phase-continuous resumption, audio/countdown alignment and persistent Pearl registration. Extends existing cadence test with actual-input tap, idle, crossing, Pearl and resume checks. CI pending. Bellows room, off-beat Gear, Calliope boss, full connected traversal/pacing, art and device acceptance remain. Return ready after verified merge.

KR #7242 verified merged 546188fd3e7fc7fe6d2ef2f52c084c4f7e5d8753 from exact head 1071668f57e5cd19b99c39da306c60e5f4555c4f; all latest-head checks succeeded (optional Prettier autofix skipped), including maker-contract and branch prune. Music Box Wildwater delivered. Partial: bellows room, off-beat Gear, boss, full connected traversal/pacing, original art and devices remain.

KR worker/save-the-plumber-t053-bellows-a19c7e head 43059947b96639e85c1664aa73f1d8bce1d9fa7b adds the organ-loft approach door and sealed bellows service chamber with two timed steam vents, tokens and raised ledges. Localized real-input fixture exercises both vent crossings in each direction and returns without damage or course clear. Existing Music Box and tempo tests preserved. CI pending. Partial: off-beat Gear, Calliope mid-boss, connected traversal/pacing, art and device acceptance remain. Return ready after verified merge.

KR #7267 merged 430678100b8e80a623a086b7efd162d3b21c89d9 from exact head c8e23cb929d3a6795b698e92dae41a786967da3d. Bellows room and input regression delivered. Partial: off-beat Gear, mid-boss, connected traversal/pacing, art and device acceptance remain.

KR worker/save-the-plumber-t053-offbeat-6c4d12 head 0ab575d4357effa0e316773a20559b9fbde0baea adds sealed Gear chamber, an entrance that opens between beats with visible timing cue, and unconditional return. Localized input regression checks locked and open entrance, Gear collection and return. Bellows and Music Box regressions retained. CI pending. Partial: mid-boss, connected traversal/pacing, art and device acceptance remain.

Reconciled 2026-12-13 by scheduled Conductor agent: KR #7278 merged 56a55e9b0fdfd8b1e568e582958d15bc11db37ab at 13:38 UTC from exact head d900ab5486d98010c7d39265326ec0873e7b68e2; 19 latest-head checks succeeded, one skipped. Off-beat Gear chamber delivered. The claim sat in review about 5 hours after the merge. Partial t-053, return to ready. Remaining: The Calliope mid-boss, double-tempo beat corridor Test, connected traversal/pacing, original art and device acceptance.

KR worker/save-the-plumber-t053-boss-7ae91f head cabe95f7cb609d05ba4fcfc79672a24fabc987f0 adds The Calliope mid-boss arena with sequential pipe warning lights, moving note volleys, stompable keys that reflect the notes, exclusive returned-note damage and a localized ordinary-input three-hit clear witness. Preserves existing optional rooms and keeps gate and camera scoped to main arena. CI pending. Partial: connected traversal/pacing, original art and device acceptance remain.

Reconciled 2026-12-13 by the Plumber roadmap closer: KR #7282 merged
740a0a93da8ebf69078bca92275c03431f181a47 at 20:36 UTC from head
8f6c8993ec476673c69ce8e36e1926006ad60189. The Calliope mid-boss arena and ordinary-input
three-hit witness delivered. Partial t-053, return to ready. Remaining: double-tempo
beat corridor Test, connected traversal/pacing, original art and device acceptance.

Closed 2026-12-14 PT. Course: beat platforms with audio/visible countdown cues and the
Music Box Wildwater, bellows room sub (#7267), off-beat Gear door (#7278), The Calliope
mid-boss with lit-pipe tells and key-stomp volley returns (#7282), and the double-tempo
beat corridor Test plus connected ordinary-input traversal through the organ-loft
checkpoint (#7304, merged by Silas): measured clear 171.13 s; four pre-boss pits run at
the normal beat. Original art (#7309, ledger CALLIOPE-KEEP, four KEEP): organ-loft
backdrop, bellows-room interior in both pipe rooms, painted organ front for The
Calliope, beat-piston platform; delivered to production (live SHA MATCH each) and
cabinet audit run 49193521808 green at 390/768/1440 widths.
<!-- note:end t-053 -->

## t-058 — Gen-2 5-2: Windmill Platform

<!-- note:begin t-058 -->
Canonical beat sheet: GEN2-WORLDS.md 5-2; extend Gen-1 spine 5-2 without confusing it with node ID 5-2. 5-2 Windmill Platform (level, Gen-1 5-2, 4.5 min). Introduce the Bellows Glider in wind corridors. Mid: the miller's deck. Sub: windmill interiors whose gear rooms rotate. Secret (⇢ sky-3): ride the updraft above the top sail into the cloud bank, where the Bypass Valve sits on a cloud island. Gear: inside the sail hub. Wildwater, "Tailwind": every corridor reverses into a tailwind and the course becomes a high-speed glide race. Test: a crosswind glide over a gap, with paper kites. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7306): Gen-1 5-2 spine extended with wind corridors, the miller's deck checkpoint, windmill interiors whose gear wheels turn her to the loft, the Gear inside the sail hub, the updraft above the top sail into the cloud bank with the Bypass Valve (to sky-3) on a cloud island, Tailwind glide-race Wildwater, and the crosswind gap Test with paper kites; connected ordinary-input clear 119.72 s, 0 deaths. Bellows Glider power (#7311): hold to glide, tap to pump lifts that drain a pressure gauge, refill on ground or in updrafts, mite rain soaks it for 3 s, paper kites tangle it, no carrying while gliding; Windmill hands it out and its regression witnesses every rule, plus a dedicated Bellows lab test. Original art (#7310, ledger WINDMILL-PLATFORM, five KEEP): country backdrop, gear-room interior, tower, rotating sail blades, cloud island; delivered (live SHA MATCH each) and cabinet audit run 49193517959 green at 390/768/1440 widths. Glider pickup/pose art is not yet painted (code-drawn).
<!-- note:end t-058 -->

## t-059 — Gen-2 5-h: The Becalmed Inn

<!-- note:begin t-059 -->
Canonical beat sheet: GEN2-WORLDS.md 5-h; new authored course, not a reused placeholder. 5-h The Becalmed Inn (Hush House, new, 4.5 min). Exit logic: no wind blows indoors, so the glider is dead weight except at open windows. Weathervanes over the doors point to the true route, but only while a window is open. Mid: the dining room. Sub: the bell tower. Gear: the far side of a window draught. Normal exit only. Wildwater, "Storm Indoors": the windows burst and the furniture flies as platforms. Test: a window relay crossing four rooms on one breath of the glider. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7302): Hush House where no wind blows indoors, weathervanes over doors pointing the true route only while a window is open, Dining Room checkpoint, bell-tower sub, the Gear across a window draught, normal exit only, Storm Indoors Wildwater with flying furniture platforms to the Pearl, and the four-room window relay Test; connected ordinary-input clear 126.07 s, 0 deaths. #7316 makes it a Bellows Glider course as the beat sheet requires: draughts push the glider and pumps bite only inside a draught (witnessed both ways). Original art (#7313, ledger BECALMED-INN, five KEEP): dining-room backdrop cropped to its painted band, bell-tower interior, door weathervanes, open windows, sliced flying furniture; delivered (live SHA MATCH each) and cabinet audit run 49193519882 green at 390/768/1440 widths.
<!-- note:end t-059 -->

## t-055 — Gen-2 4-castle: Clocktop Big Wheel

<!-- note:begin t-055 -->
Canonical beat sheet: GEN2-WORLDS.md 4-castle; extend Gen-1 spine 4-4 without confusing it with node ID 4-castle. 4-castle Clocktop Big Wheel (castle, Gen-1 4-4, 6 min). Ride the wheel's gondolas up to the clock. Mid: the top gondola. Secret: the Gear is on the hub. Wildwater, "Clock Stops": everything freezes except her, and frozen enemies become platforms until the clock restarts. Boss Tick-Tock Duchess: her chimes count down, and the fourth chime is always the swing. In phase two she rewinds the enemies. In phase three the wheel spins free. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

KR branch worker/save-the-plumber-t055-clocktop-b6e3f1 at 97e4cf636e692758181a868d03b1e88e29ab78b9 inserts a 40-column wheel chamber before the original Gen-1 castle gate, six rideable elliptical gondolas, brass hub/spokes and upper dock checkpoint. Preserves old course, gear and arena coordinates relative to shifted gate. Adds real-input boarding and ascent regression in a local encounter fixture with only initial spawn relocated, not a connected replay. CI pending. Partial t-055: hub Gear relocation, Clock Stops Wildwater, Duchess phase changes, mandatory full traversal, pacing, original art and device acceptance remain.

KR #7152 merged b0494f0853158d14d5d482dac7fb391eca26df74 with 18 latest-head checks passed and formatter skipped. Real-input gondola and upper dock checkpoint verified. Partial; hub Gear, Wildwater clock stop, Duchess phases, connected traversal, pacing, art and device acceptance remain.

KR branch worker/save-the-plumber-t055-duchess-2bd831 at c2f195d4c3b3e94aa39dd4a7689effdc86ca7617 adds explicit Duchess four-chime countdown and visible warning lights; phase two introduces two arena clockwork rollers that move then rewind to their spawn marks on the third warning, without reviving defeated enemies or duplicating rewards. Fourth chime remains the swing. Input-driven arena test earns first hit and checks both swings, intervening foe movement and reset. Prior #7152 verified maker run 48760174728 and merged b0494f08, branch gone. Partial t-055; phase-three free wheel, hub Gear, Clock Stops Wildwater, full connected traversal, pacing and art/device acceptance remain. CI pending.

Reviewer merged kind_robots#7163 (squash 9b41ee8) after all latest-head checks completed green: Duchess four visible chimes, fourth-chime swing and phase-two clockwork rollers that rewind on the third warning, with an input-driven arena regression. Partial t-055 scope: free-spinning phase three, hub Gear, Clock Stops Wildwater, connected traversal, pacing, original art and device acceptance remain.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Partial t-055: branch worker/save-the-plumber-t055-finale-8c7e2d head 45bf2a1021c0e53a539ed5ff6c07e72aea67fcc2 releases a faster four-deck wheel inside the boss arena when the second hit earns phase three, with real moving collision platforms and visual spokes/chime guidance. Extends ordinary-input boss witness to the earned third phase and moving decks. CI pending; hub Gear, Clock Stops, connected castle clear/pacing and original art/device acceptance remain. Return ready after verified merge.

KR #7244 verified merged b6796a09d59083d1ae91dabfa9c20982f029747a from exact head f3875251fca9440c428877b4a0586222daa2a538; all latest-head checks succeeded (optional Prettier autofix skipped), including maker-contract and branch prune. Partial. Duchess finale wheel and actual-input third-phase regression delivered. Remaining hub Gear, Clock Stops, connected castle clear/pacing and original art/device acceptance.

KR branch worker/save-the-plumber-t055-hub-df710c head ad4f8360a94e8ce03f58e696fccf814823d03fe2 relocates the single Golden Gear from legacy approach onto a small hub ledge inside the working wheel. Adds structural uniqueness/location checks and localized ordinary-input descent from the upper dock to collect the Gear. Existing wheel ride and boss tests preserved; CI pending. Partial: Clock Stops, full connected clear/pacing, art and device acceptance remain. Return ready after verified merge.

KR #7263 merged 00d9d1af91f3286d6979b2648f6056f3cd753244 from exact head 17f2cbebdafc97719a9c1bca304290528ad32551. All latest-head checks passed, optional autofix skipped, including maker-contract and branch prune. Hub Gear and input collection witness delivered. Partial: Clock Stops, full connected castle clear/pacing and original art/device acceptance remain.

KR worker/save-the-plumber-t055-clockstop-e9b3c2 head fb1576a934794a70309e583cf87919867c4cbe62 adds Clock Stops tap, frozen foe collision platforms, paused machinery and hazard movement, Pearl gated on frozen platform landing and cleanup/resume. Localized ordinary-input regression submitted. CI pending. Partial: connected castle clear/pacing and original art/device evidence remain.

Reconciled 2026-12-13 by the Plumber roadmap closer: KR #7285 merged
0ef160ece2ad4ac9d9727a62173d82ae3a1300f8 at 21:25 UTC from head
088130cc4dde1d3c4323072fbbf3dce15299e62d. Clock Stops Wildwater (frozen foe platforms,
paused machinery, Pearl) delivered. Partial t-055, return to ready. Remaining: connected
castle clear/pacing and original art/device evidence.

Closed 2026-12-14 PT. Course: wheel chamber with rideable gondolas and upper-dock
checkpoint (#7152), Tick-Tock Duchess four-chime countdown with the fourth chime always
the swing and phase-two rewinding rollers (#7163), phase-three free-spinning wheel decks
(#7244), Gear on the hub (#7263), Clock Stops Wildwater with frozen-foe platforms and
the Pearl (#7285), clockwork galleries plus the connected ordinary-input castle clear
from the map (#7301): 203.98 s, 0 deaths, asserted in the 180-360 s band, top gondola
mid reached on the way. Original art (#7318, ledger CLOCKTOP-BIG-WHEEL, four KEEP):
wheel interior backdrop, clockwork gallery behind all 31 bays, gondola sprite for the
wheel and free-wheel decks, clock face behind the hub; delivered to production (live SHA
MATCH each) and cabinet audit run 49198434587 green at 390/768/1440 widths.
<!-- note:end t-055 -->

## t-062 — Gen-2 5-4: Lightning Rod Run

<!-- note:begin t-062 -->
Canonical beat sheet: GEN2-WORLDS.md 5-4; new authored course, not a reused placeholder. 5-4 Lightning Rod Run (level, new, vertical, 4.5 min). Combine a storm-tower climb with lightning strikes, each telegraphed by a humming rod. The boots attract strikes, so wearing them is a risk. Mid: the transformer landing. Sub: the tower's coil room. Secret: the Gear is on the top rod, reached in the gap between two strikes. Wildwater, "Charged": she is magnetized to every metal surface and walks walls and ceilings. Test: a climb of four rods in a strike sequence. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7315, stage 5-rod at node 5-4): vertical climb of two 16-storey iron towers with 54 humming rods (60-tick hum glow, floor patch and rodHum cue before each 16-tick strike); Ballast Boots draw strikes from 5 tiles instead of 2 and still hold her in gallery gusts; transformer landing mid checkpoint; coil room sub; Gear on the top rod between two strikes; Charged Wildwater walking iron walls and ceilings to the Pearl; four-rod strike-sequence Test. Connected ordinary-input clear from the map 172.10 s, 0 deaths, in the 135-270 s band, with respawn, secret, Wildwater and Test replays (verifyCabinetSavePlumberLightningRod). #7317 keeps the rodHum note within the 0.5 s audio cap. Original art (#7321, ledger LIGHTNING-ROD-RUN, five KEEP): storm-towers sky, coil-room interior cropped inside its frame, painted rods on all 54 rods, transformer on the landing, storm girders; delivered (live SHA MATCH each) and cabinet audit run 49206150061 green at 390/768/1440 widths.
<!-- note:end t-062 -->

## t-022 — Gen-2 Worlds 2–4: campaign segment acceptance

<!-- note:begin t-022 -->
Former umbrella delivery scope is delegated to individual course and world acceptance tasks below; retain this stable checkpoint for campaign-level progression and verify the connected three-world route and receipts. Original directive is preserved in Git history. Do not duplicate course authoring.
Closed 2026-12-14 PT. Connected campaign segment (#7334, verifyCabinetSavePlumberCampaignSegment in maker-contract run 49219985099 job 151419256111): one save from w2-start with World 1 cleared walks the map by real presses through all 21 normal-road courses of Worlds 2-4 with ordinary input, each castle's WORLD N CLEAR! interlude and one-press warp, ending at w5-start; it reloads from the serialized save after every course and warp. World 2 1156.73 s, World 3 1221.02 s, World 4 1071.18 s, total 3448.93 s, 0 deaths. Map progress, score, lives, tokens, power, reserve, Tool Roll, pearls, clears, Gears and album persist; nothing unlocks early; the normal road needs no secret or side node; earlier worlds stay complete; Halfway There earned at 4-castle. Shared driver table savePlumberCampaignRoutes.ts now feeds the World 2/3 replays. Receipts: fresh trusted-main per-course audits for World 2 (Wharves 49218308750, Kelpglass 49218311189, Boneyard 49218313845, Moonpool 49218318923, Bulwark 49218321440, Drydock 49218324203) passed; stale Lighthouse/Lantern audits fixed (9-argument drawImage hook only, no game change) and passed on main (49221651755, 49221651928, 49221651771); new read-only aggregate audit save-plumber- worlds-2-4-receipts run 49221651886 job 151424417041: all 71 World 2-4 keepers installed and served. No world-boundary progression bug found. Noted, not fixed: the Dry Run (deathless-world) achievement counts deaths only in memory, so a player who saves and reloads between courses never earns it; needs a design call and a save field.
<!-- note:end t-022 -->

## t-056 — Gen-2 Clockwork Fair: world integration and acceptance

<!-- note:begin t-056 -->
Verify every Clockwork Fair course task and the full connected map; finish hub nodes 4-s Prize Booth, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Record actual full-world timing, deterministic replays, phone/tablet/desktop captures and art delivery receipts; no human approval gate.
Closed 2026-12-14 PT. World 4 integration (#7326, maker-contract run 49211000330 job 151390440411): connected saved-adventure replay by real map presses and ordinary input through 4-1 169.35, 4-2 123.55, 4-3 150.82, 4-h 122.40, 4-f 171.13, 4-4 129.02, 4-castle 204.92 s = 1071.18 s, 0 deaths, reload after every course; normal route needs no secret, chapel or booth; The Calliope (three returned volleys) and the Duchess beaten by input. Alternate route: forked save breaks the 4-h cracked floor-mirror with Ballast Boots (23.65 s), clears Cobalt Chapel's four basins (69.55 s, 0 deaths, persisted), returns and finishes 4-h, 4-f, 4-4 and the castle: 8/8 stages, 1/1 secret; every authored World 4 path is one arrow press both ways (fixes 4-h being stranded once the 4-c secret opened). 4-s Prize Booth built: tickets buy Ballast vial (20), Plumb Bob (15, new Tool Roll item marking unfound valves/Gears/Pearls for one map walk) and Spare Heart (15); opens on 4-2's normal clear, never counts as a stage, refuses on a full Tool Roll or too few tickets; Ticket Barker hosts before the castle, the repaired Tick-Tock Duchess after, with stable jokes and no refund or duplicate prize on reload. Castle plays the WORLD 4 CLEAR! interlude, earns the halfway feat and warps to w5-start with World 5 open and earlier clears kept. Art receipts: trusted-main audits Parade 49211021698, Strongman 49211023903, Cottongear 49211026101, Mirror 49211028736, Calliope 49211031090, Rigging 49211033358, Clocktop 49211035452 (37 installed hashes) and Cobalt Chapel 49216093112 after #7330 fixed its drawImage hook, all at 390x844, 768x1024, 1440x900. Browser/deterministic evidence, not physical-device play. Booth and Plumb Bob are code- drawn. Noted for later worlds: #6920 one-press map gaps outside World 4 (2-4 to 2-h, 5-2 to 5-b, 6-1 to 6-2, some after secret exits).
<!-- note:end t-056 -->

## t-063 — Gen-2 5-castle: Thunder Station

<!-- note:begin t-063 -->
Canonical beat sheet: GEN2-WORLDS.md 5-castle; extend Gen-1 spine 5-4 without confusing it with node ID 5-castle. 5-castle Thunder Station (castle, Gen-1 5-4, 6 min). Mid: the signal house. Secret: the Gear is on the storm mast. Wildwater, "Eye of the Storm": dead calm with zero gravity, and everything floats. Boss Admiral Gust: his sails fill and creak before each gale. In phase two the station rotates. In phase three the fight moves inside the eye. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7314): Gen-1 5-4 extended in place (splice col 400, 1492-col insert) with storm galleries, the signal house mid checkpoint, the Gear on the storm mast, Eye of the Storm Wildwater (dead calm, zero gravity) to the Pearl, and boss Admiral Gust: sails creak three times before each gale, phase two rotates the deck square, phase three is fought weightless inside the eye. Connected ordinary-input clear 205.48 s, 0 deaths, with secret, Wildwater and respawn replays (verifyCabinetSavePlumberThunderStation). Original art (#7319, ledger THUNDER-STATION): storm sky over the extension, signal house interior, storm mast behind the Gear ladder, storm gauge as the Wildwater tap; delivered (live SHA MATCH each) and cabinet audit run 49209991387 green at 390/768/1440 widths. #7323 keeps Admiral Gust's established storm- cloud boss stills (idle and tell, already installed and used on the map, intros and cast) instead of the second design 289529, which delivery refused to overwrite; that render is not installed.
<!-- note:end t-063 -->

## t-065 — Gen-2 6-1: Silica Steps

<!-- note:begin t-065 -->
Canonical beat sheet: GEN2-WORLDS.md 6-1; extend Gen-1 spine 6-1 without confusing it with node ID 6-1. 6-1 Silica Steps (level, Gen-1 6-1, 4 min). Introduce reflection guidance: some platforms show only in the pool's reflection, and Bottled Storm ricochets off crystal faces. Mid: the quartz arch. Sub: the drip cave. Secret: the Gear is visible only in reflection, so she jumps "blind" by reading the pool. Wildwater, "Through the Pool": she steps into the reflection and plays the course upside down. Test: a ricochet puzzle under a time limit. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7325): Gen-1 6-1 extended in place (insert spliced at col 370, Gen-1 finish follows, old Gear removed). Reflection guidance: 15 crystal step bays plus the mirror pool whose stones are solid ledges drawn only in its reflection; Bottled Storm gusts ricochet off crystal faces into prism locks (one-face yard lock, two-face bay with a decoy face); quartz arch mid checkpoint; drip cave sub via the arch-deck pipe; the Gear drawn only in the pool's reflection and taken blind; Through the Pool Wildwater reuses reversed gravity to walk the crystal roof's underside to the Pearl; Test routes three prisms through five faces and a decoy, each lit 5.5 s, the door open only while all three are lit. New cues crystalPing and prismRing within the audio caps. Connected ordinary-input clear from the map 145.12 s, 0 deaths, in the 120-240 s band, with drip cave/heart, Pearl, Gear, pool death respawning at the quartz arch and return- to-map replays (verifyCabinetSavePlumberSilicaSteps); 6-2 and 6-b open afterwards. Original art (#7329, ledger SILICA-STEPS, five KEEP): cavern backdrop over the insert, drip cave interior cropped inside its frame, crystal faces (mirrored per orientation), prisms with code-drawn glow and timer ring, quartz arch over the mid flag; delivered (live SHA MATCH each) and cabinet audit run 49217617779 green at 390/768/1440 widths.
<!-- note:end t-065 -->

## t-066 — Gen-2 6-2: Glowpipe Caverns

<!-- note:begin t-066 -->
Canonical beat sheet: GEN2-WORLDS.md 6-2; extend Gen-1 spine 6-2 without confusing it with node ID 6-2. 6-2 Glowpipe Caverns (level, Gen-1 6-2, 4.5 min). Combine crystal bridges that stay solid only while the glowpipes pulse with reflections. Mid: the miners' lamp room. Sub: a lower mine. Secret (⇢ 6-c): carry a glowstone (Pocket Lift) to the dead glowpipe at a dead end. Lit, it reveals the Bypass Valve. Gear: a bridge run of three pulses. Wildwater, "Blackout Beat": the light pulses to the music, so she plays by rhythm. Test: a pulse bridge with a puddle mimic at its far end. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7328): Gen-1 6-2 extended in place (867-column insert at col 388, Gen-1 finish follows, old Gear and secret removed). Twenty pulse-gallery bays of crystal bridges solid only while their glowpipes pulse (the existing 180-of-270-tick cycle), eight of them drawn only as reflections in still pools; miners' lamp room mid checkpoint with Pocket Lift vial; lower mine sub through a pipe door with ore carts, a puddle mimic, tokens and a heart; secret to 6-c: only Pocket Lift carries the glowstone to the dead glowpipe at the spur's dead end, lighting it reveals the Bypass Valve (map Down refused until lit); Gear across three 24-tile sections needing three distinct pulses; Blackout Beat Wildwater with bridges standing only on a 50-tick beat of the 144 bpm Wildwater score and her light shrinking between pulses, Pearl on the last post; Test: 18-tile pulse bridge with a puddle mimic at the far end. Cues: pulses follow the existing bridge timing and the Wildwater score; no new sound cues were needed. Connected ordinary-input clear from the map 162.95 s, 0 deaths, in the 135-270 s band, plus secret, Pearl, Gear, lamp-room respawn and return-to-map replays (verifyCabinetSavePlumberGlowpipe). Original art (#7333, ledger GLOWPIPE-CAVERNS, five KEEP): cavern backdrop over the insert, lamp room interior (dimmed for the lower mine), all 44 glowpipes dimmed when unlit, glowstone, dead glowpipe that relights; delivered (live SHA MATCH each) and cabinet audit run 49221985252 green at 390/768/1440 widths.
<!-- note:end t-066 -->

## t-061 — Gen-2 5-f: Gondola Keep

<!-- note:begin t-061 -->
Canonical beat sheet: GEN2-WORLDS.md 5-f; new authored course, not a reused placeholder. 5-f Gondola Keep (fortress, new, 5 min). Wind direction changes room by room. Mid: the winch room. Sub: an outside walkway. Secret: the Gear is upwind, reachable only with Ballast Boots. Wildwater, "Dead Calm": all wind stops, the glider routes fail, and the keep becomes a precise jump course. Mid-boss The Weathercock: its tail rattles before it spins and changes the wind. The boots hold her in place, and Bottled Storm jams its pivot. Test: crossing the windmill blades. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7327, stage 5-f): fortress whose wind direction changes room by room (windRooms), updraft hall, winch room mid checkpoint with a gondola car, outside walkway sub where the Gear sits upwind against a steady gale and is reachable only with Ballast Boots; Dead Calm Wildwater stops all wind and updrafts so the glider route fails and a precise step path leads to the Pearl; mid-boss The Weathercock rattles its tail before it spins and reverses the wind, Ballast Boots hold her in place and Bottled Storm jams its pivot for the stomp; Test: crossing the windmill blades. New cues tailRattle, vaneSpin, pivotJam, deadCalm within the audio caps. Connected ordinary-input clear from the map 179.57 s, 0 deaths, in the 150-300 s band (yard/updraft 9.1, winch/walkway 7.7, wind rooms 132.7, Weathercock 20.1, Test 9.4 s); respawn from the winch checkpoint 178.6 s with 1 death; Dead Calm Pearl, walkway Gear, Weathercock and Test witnesses (verifyCabinetSavePlumberGondolaKeep). Original art (#7332, ledger GONDOLA-KEEP, five KEEP): sky backdrop, winch room interior, painted Weathercock body with code-drawn tells, gondola cars in the winch room and nine wind-room wells, rotating windmill blades in the Test; delivered (live SHA MATCH each) and cabinet audit run 49224540897 green at 390/768/1440 widths. Playtest note: the 18 wind rooms alternate two authored patterns to reach the band and may read as repetitive.
<!-- note:end t-061 -->

## t-067 — Gen-2 6-c: Rose Chapel

<!-- note:begin t-067 -->
Canonical beat sheet: GEN2-WORLDS.md 6-c; new authored course, not a reused placeholder. 6-c Rose (pink) | 6-2 ⇢ the dead glowpipe | Crystal bridges that stay solid unlit; chase rails | 6-2, 6-4, 7-2, 7-4, 8-3, sky-4 | Verify switch and permanent saved effect, cache revisit and chapel-free routes; target 60–90 seconds. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-067-rose-48cd3a at b29ce06e replaces 72-column Rose prototype with 670-column course, six timed crystal spans, six checkpoints, permanent pink rails and persistent effects in Glowpipe Caverns, Chimney Lantern Chase and Sky Siphon. Real-input timing and saved dark-phase regressions added; scoped diff and stage geometry inspected, CI pending. Partial: remaining cache revisit, unbuilt 6-4/7-4/sky-4 integration, artwork and full device/route acceptance.

2026-11-29 PT: kind_robots#6201 merged at 14e17ba5 after all 18 applicable exact-head checks on 6a714c81 completed successfully (Prettier autofix skipped), including Contract verifiers, cabinet-viewport and Chromium saves. 670-column Rose course, timed crystal spans and persistent pink rails delivered. Remaining: cache revisit, 6-4/7-4/sky-4 integration, artwork and device/route acceptance. Partial; returned to ready.

App branch worker/save-the-plumber-t-067-cache-bf704c at 996079f2 adds a post-clear reward room with two permanently powered pink bridge spans, one-time 20 tokens/1-up/Sailwing vial, save/consume/revisit regressions and dedicated stage plate binding. Conductor branch worker/save-the-plumber-t-067-art-bf704c at a60c8973 stages original Krea 2 crystal nave art. Scoped diffs inspected; runtime CI and render receipt pending. Remaining 6-4/7-4/sky-4 course integrations and artwork delivery. Partial scope.

Verified merged kind_robots#6227 at 1ed42605; exact head 996079f2 has 19 successful checks and one skipped check. Conductor#8255 merged at 45e252ba with applicable validation successful; art prompt staged, not proof of delivery. Rose cache and Sailwing vial shipped; remaining 6-4/7-4/sky-4 integrations, art and device acceptance. Reviewer reconciliation; production deployment unverified.

HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the
animation created."): status set to waiting and t-025 (Gen-2 animation) added to
depends_on, so resolve_deps releases this task when t-025 is done. Work in place is
preserved; resume from the latest paragraph above. If Silas lifts the hold sooner,
remove t-025 from depends_on and set status ready.

Closed 2026-12-14 PT. Course (#6201): 670-column Rose chapel with six timed crystal
spans and six checkpoints; clearing it permanently powers pink rails that stay solid
unlit. Cache (#6227): post-clear reward room with two powered spans and a one-time 20
tokens / 1-up / Sailwing vial, consumed and revisited. #7337:
verifyCabinetSavePlumberRoseChapel earns the 6-2 glowstone secret from the map, walks to
6-c and clears it with ordinary input in 67.0 s, 0 deaths (target 60-90 s), saves the
switch, revisits the cache (paid once, next visit plays the chapel) and returns to the
map. Rail effect witnessed by ordinary input in 6-2 (cols 87-91, unaffected by the #7328
insert), 7-2 and 8-3: with Rose cleared she crosses the unlit rail, without it she
falls; normal routes clear either way (chapel-free). Fixed a #6201 bug: 7-2 and 8-3
rails sat at the pit floor (row 21), trapping her; they now span the pits at the walking
surface (row 14). Art: crystal nave ArtImage 283049 (job 79710, art-prompts.yaml save-
the-plumber-stage-6-c-rose-chapel) reviewed KEEP, already served byte-for-byte at
stages/6-c-rose-chapel.webp and wired as chapel and cache backdrop; save-plumber-rose-
cabinet.yml passed on main including the read-only installed check, drawing at
390/768/1440. Future obligations recorded on t-071 (6-4), t-079 (7-4) and t-092 (sky-4):
add switchBlocks: roseRails(...) at the walking surface using ROSE_CHAPEL_CODE /
roseRailsPowered; the Rose test fails once any is built without it.
<!-- note:end t-067 -->

## t-064 — Gen-2 Cloudrail Commons: world integration and acceptance

<!-- note:begin t-064 -->
Verify every Cloudrail Commons course task and the full connected map; finish hub nodes 5-b Kitemaker's Loft, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Record actual full-world timing, deterministic replays, phone/tablet/desktop captures and art delivery receipts; no human approval gate.
Closed 2026-12-14 PT. World 5 integration (#7339, merged cf569bfd, 21 checks green incl. maker-contract): connected saved-adventure replay by map presses and ordinary input through 5-1 119.20, 5-2 120.75, 5-h 126.07, 5-3 135.70, 5-f 178.12, 5-4 178.13, 5-castle 206.88 s = 1064.85 s, 0 deaths, deterministic, Bellows Glider kept across reload; normal route needs no secret or chapel. Alternate route: 5-2 secret exit (120.98 s, 0 deaths) opens the sky-3 Cloudwell link, walked there and back with reloads, then the rest of the world at the same times: 7/7 stages, 1/1 secret. Castle plays WORLD 5 CLEAR naming World 6 and warps to w6-start with 6-1 reachable. 5-b Kitemaker's Loft built: hold the kite ribbon, reel with Up/Down through seeded rings; 8+ rings pays a Bellows vial, 16+ adds a Spare Heart, once per World 5 stock (new validated kitemaker save field; revisits are free practice, stock refills after the next 5-h clear, no duplicates on reload); never counts as a stage. The repaired Admiral Gust hosts after 5-castle using only the established bosses/admiral-gust-idle.webp, gentler rings and four rotating jokes. Map fix: 5-b moved below 5-2, so every authored World 5 path is one press each way (5-2 to sky-3 stays shut until its secret, as intended). Tests verifyCabinetSavePlumberKitemaker and verifyCabinetSavePlumberWorldFive in maker-contract. Art receipts: read-only verifyPlumberWorldFiveInstalled + save-plumber-world-5-receipts.yml (main run 49248773989 green, all 35 World 5 keepers installed and served); trusted-main cabinet audits ropeway 49230079672, windmill 49230082316, inn 49230085151, airship 49230088346, gondola 49230092524, lightning 49230095498, thunder 49230098321, all green at 390/768/1440 widths. Browser/deterministic evidence, not physical-device play. The loft, kite and rings are code-drawn (no painted loft art). sky-3 Cloudwell itself is unbuilt (t-091 scope).
<!-- note:end t-064 -->

## t-068 — Gen-2 6-h: Hall of Hums

<!-- note:begin t-068 -->
Canonical beat sheet: GEN2-WORLDS.md 6-h; new authored course, not a reused placeholder. 6-h Hall of Hums (Hush House, new, 4.5 min). Exit logic: each door hums a pitch, and the exit is the door that answers the note the chipped haunt sings. Crouch-walk on quiet floors to keep the wallpaper shades asleep. Mid: the organ alcove. Sub: the whispering gallery. Secret (⇢ sky-4): one wall gives no echo. Hit it with Bottled Storm to find the Bypass Valve. Wildwater, "Hush Breaks": every haunt sings at once and the house becomes a chase. Test: a three-note door sequence while a shade stalks her. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Closed 2026-12-14 PT. Course (#7336, merged c5e7397d): Hush House at 6-h reusing the house rooms; each door hums a pitch (DO/RE/MI/SOL/LA with its own colour and cue) and the exit is the door matching the chipped haunt's note while a plain haunt sings a decoy; upright walking or hard landings wake the wallpaper shades on that quiet floor, crouch-walking stays silent; Organ Alcove mid checkpoint with a pipe climb to the loft; sealed Whispering Gallery sub with the Gear behind a storm vent; secret: the Listening Room's no-echo wall opens to the Bypass Valve with a Bottled Storm gust (wired like 3-3 to sky-2; sky-4 itself is t-092); Hush Breaks Wildwater wakes every haunt and shade into a chase to the Pearl in the loft; Test: the Score Room sings LA-DO-MI and the next two rooms must be answered from memory while a shade stalks her. New cues all 0.5 s or less. verifyCabinetSavePlumberHallOfHums (maker-contract): connected first clear from the map 154.73 s, 0 deaths, 0 shade wakes, road to 6-3 opens; secret route 91.27 s, 0 deaths; respawn at the Organ Alcove; Test witness with a wrong door returning to the Score Room; Hush Breaks to the Pearl 5.93 s, 0 hits. Original art (ledger HALL-OF-HUMS, conductor #8862: 4 KEEP, 1 REJECT): gallery backdrop across the hall rooms (darker in the whispering gallery), organ alcove behind the loft and mid checkpoint, humming door with code-drawn pitch tint and rings on top, teacup haunt for all haunts with a drawn chip and CHIPPED label on the true singer; the wallpaper shade render 289692 was faceless and is not installed (shade stays code-drawn). Wiring #7343 (dc46d959); delivered props/hall-of-hums-{gallery,organ-alcove,door,haunt}.webp, live SHA MATCH each; cabinet audit save-plumber-hall-of-hums-cabinet run 49256869745 green at 390/768/1440 widths. Browser/deterministic evidence, not physical-device play. Pre-existing nit: on the lowest door the DO note label overlaps the down-door hint.
<!-- note:end t-068 -->

## t-069 — Gen-2 6-3: Echo Sluice

<!-- note:begin t-069 -->
Canonical beat sheet: GEN2-WORLDS.md 6-3; extend Gen-1 spine 6-3 without confusing it with node ID 6-3. 6-3 Echo Sluice (level, Gen-1 6-3, water, 5 min). Subvert noise: gates open to sound (pound, Ballast landing, Bottled Storm), but noise wakes puddle mimics. Mid: the sluice control. Sub: a flooded gallery for the Tidecoat. Secret: the Gear is behind the quietest gate, opened by a single dropped crate. Wildwater, "Sound Made Solid": her footsteps leave solid ring-waves she can stand on. Test: a noise-gate sequence over open water. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
2026-12-14 PT handoff: kind_robots#7338 is a DRAFT on worker/save-the-plumber-t069-fd1c (head 7614a51f, main merged at 39e12e6b), not merged, auto-merge off. It extends Gen-1 6-3 in place (splice at col 286, 1358 cols): yard, lock steps, culvert, spill locks, bell chain, bell tower, long shot, aqueduct, cistern, loft, marsh, drain shafts, Wildwater bay, Test; normal exit to 6-f. Noise gates lift on a Ballast landing, Bottled Storm gust or Tala's pound and wake nearby puddle mimics. Mid: sluice control checkpoint. Sub: Tidecoat flooded gallery. Secret: Gear behind the hush gate (one dropped crate, loud noise shuts it). Wildwater Sound Made Solid: landings leave solid ring-waves that climb to the Pearl. Test: noise-gate sequence over open water. verifyCabinetSavePlumberEchoSluice (in maker-contract): connected first clear from the map 162.87 s, 0 deaths, two heroines, plus every secret/respawn/return replay; passes after the main merge. Gears test updated for noise/hush gates. Remaining: run the shared suites (Preview, Overworld, Maker, MovementReplay, Art, Audio, CampaignSegment, Glowpipe, SilicaSteps, ScalePlates, CarryLantern, Springfruit share sluice/crate/gust code) plus a 6-3 Levels autopilot check and Gears --secret-exits-only; mark #7338 ready, enable auto-merge, see CI green; art ledger ECHO-SLUICE.yaml (seeds 83841-83845) not started; then render review, wiring, delivery and close.

Verified gameplay PR kind_robots#7338 merged at ffc085a5 and maker-contract run 49249664026 passed, including Echo Sluice and shared regression suites. Five original Krea 2 assets authored on conductor worker/save-the-plumber-t069-art-c7e9b52a using reserved seeds 83841-83845. Ledger CI, generated-art review, delivery wiring and live cabinet verification remain; not done.

Conductor PR #8872 merged with all three workflows successful. ArtJobs 83731–83735 recorded DONE in the main ledger. Partial progress only. Review five rendered assets, wire keepers, deliver and verify cabinet.

2026-12-14 PT (scheduled Conductor agent session 20261214T1350Z-t069-artreview-k7): Frame-reviewed all five ECHO-SLUICE Krea 2 renders (ArtImages 289839-289843) via the authenticated file route. All five are KEEP, with verdicts recorded per cell in the ledger. kind_robots#7351 (worker/save-the-plumber-t069-art-wire-k7) wires them as opt-in ECHO_SLUICE_DELIVERY_CANDIDATES. It adds the aqueduct fade over the 6-3 insert, the flooded gallery inside its sealed room (translucent over the water cells), painted closed noise gates (plate at the bottom, ribs repeated to the top), stacked padded hush-gate panels, and the lever pedestal over the control wheel with a state indicator. Code fallbacks stay for unloaded art, high contrast, custom levels and endless. It also adds the Echo Sluice cabinet workflow, originals fetch, installed check and browser capture, plus verifySavePlumberEchoSluiceArt in test:arcade-engine. The browser capture passes at phone, tablet and desktop with the real originals. Auto-merge is enrolled. Remaining: merge #7351; main-branch originals and installed checks; admin delivery of the five opt-in keepers and live cabinet verification. Partial t-069, back to ready.

2026-12-14 PT (scheduled Conductor agent session 20261214T1505Z-t069-deliver-q9):
Delivered the five ECHO-SLUICE keepers. Production /api/version reported d192f7da (the
#7351 merge). The art-deliver dry-run returned would-write for all five keys, and the
curated write returned written for ArtJobs 83731-83735 / ArtImages 289839-289843 at
/images/arcade/save-the-plumber/props/echo-sluice-{backdrop,flooded-gallery,noise-
gate,hush-gate,control}.webp. Each live URL's bytes and SHA-256 match the receipt. The
first push run of the Echo Sluice cabinet workflow (49305828418) failed because the keys
were not yet delivered. The dispatched main run 49314575900 passed: originals at
390/768/1440, installed media against pinned receipts, and installed art at
390/768/1440. Gameplay came from kind_robots#7338 (first clear 162.87 s, 0 deaths, all
secret/respawn/return replays; maker-contract 49249664026). Device evidence is headless-
browser capture only, not physical-device play.
<!-- note:end t-069 -->

## t-070 — Gen-2 6-f: Quartz Keep

<!-- note:begin t-070 -->
Canonical beat sheet: GEN2-WORLDS.md 6-f; new authored course, not a reused placeholder. 6-f Quartz Keep (fortress, new, 5 min). Ricochet halls. Mid: the cutting room. Sub: a geode vault. Secret: the Gear is behind a three-bounce ricochet. Wildwater, "Crystal Growth": crystals grow where she lands, leaving ledges for the rest of that section. Mid-boss The Echo Warden: it tilts before ringing and repeats her last three actions back at her as shockwaves. Vary your moves and it hits itself. Test: the echo corridor. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
2026-12-14 PT slice 1: kind_robots#7335 merged at cc753624 (head b0beafad, 18 checks successful, Prettier autofix skipped) makes node 6-f play Quartz Keep: 14 ricochet halls (one-face, two-face with decoy, back-west layouts; crystal doors opened only by prisms), cutting room mid checkpoint, floor pipe to the sealed geode vault, and the Gear behind a three-bounce ricochet that no jump shot can shortcut. verifyCabinetSavePlumberQuartzKeep.test.ts: connected map clear 86.9 s, 0 deaths, two heroines; vault Gear, respawn and return replays. Remaining: The Echo Warden mid-boss, Crystal Growth Wildwater/Pearl, the echo corridor Test (bringing the clear into the 150-300 s fortress band), original art and device evidence. Partial; stays ready.
2026-12-14 PT handoff audit (no code since slice 1): mid-boss pattern is a StageDef field (like Gondola Keep's weathercock) with a case 'boss' spawn block, an updateBoss branch (wait/walk/tell/burst/recover/hurt/defeat, playPlumberCue, hitBoss), midArenaEnd and an open...Wall() on defeat, plus a render branch; Echo Warden needs the same plus cues of 0.5 s or less. Ducking already shortens the hitbox, so high shockwaves can be ducked and low ones jumped. Sketch: record her last 3 jump/duck actions in the arena; idle, tilt (tell + cue), ring; if 3+ varied actions since the last ring it backfires for a hit (3 HP), else one shockwave per recorded action. Crystal Growth: model on Dead Calm's {from,to} section rule; a landing plants a 2-wide crystal that grows 2 rows once she leaves it, building ledges to a Pearl out of plain-jump reach, shattering on leaving the section, Pearl or death. Echo corridor Test: fixed-cadence echo bells that tilt before ringing, with a localized witness. Halls take about 5.5 s each; Warden ~30 s plus a 3-part corridor ~40 s puts the clear near 165 s. The existing test pilots the whole clear; pilot only to the arena gate and script the fight, Test and goal walk with ordinary input as Gondola Keep does, and update the slice-1 assertion stage.gate === null. Art seeds reserved 83861-83865 for QUARTZ-KEEP.yaml (keep interior, cutting room or geode vault, Echo Warden bosses/<slug>-idle.webp).

Five original Krea 2 assets authored with reserved seeds 83861-83865 on worker/save-the-plumber-t070-art-91a7f0c2. Partial art preparation only; Echo Warden encounter, Crystal Growth Wildwater, echo corridor Test, art delivery and full timed verification remain.

Conductor PR #8873 merged with all three workflows successful. ArtJobs 83736–83740 recorded DONE in the main ledger. Partial progress only. Implement Echo Warden, Crystal Growth and corridor Test; review/deliver art and verify full timing.

Echo Warden gameplay slice committed at 34b45850 on kind_robots worker/save-the-plumber-t070-warden-b6a1e94f: authored arena, three-action history, readable tilt, repeated-action shockwaves, varied-action backfires, east wall unlock, pilot and regression tests. CI pending; Crystal Growth, corridor Test, timing and art delivery remain.

2026-12-14 PT (scheduled Conductor reviewer session 20261214T1643Z-recon-w6-bmxfww):
Verified kind_robots#7349 (Echo Warden action-echo encounter) merged 2026-12-14T12:30Z
at c83c3802. The claim had sat in review with no open PR. Partial delivery; Crystal
Growth, the corridor Test, measured timing and art delivery remain. Back to ready.

2026-12-14 PT (scheduled Conductor agent session 20261214T1643Z-recon-w6-bmxfww):
kind_robots#7352 merged at 4beb8102 (head e001dfb8), with required checks green. It adds
the Crystal Growth Wildwater. The tap is in the cutting room. Each landing there plants
a 2-wide crystal that grows 2 rows once she is horizontally clear of it, so a straight-
up hop grows nothing. The crystals shatter on leaving the room, the vault pipe, the
Pearl or a death. The Pearl (row 11) is out of reach of a plain jump and of one crystal;
two stacked crystals reach it. The Quartz Keep regression adds an input-replay witness
(two crystals to the Pearl in 8.2 s; the connected clear is unchanged at 109.17 s).
Remaining: the echo corridor Test (bringing the clear into the 150-300 s fortress band),
art delivery and device evidence. Local note: verifySavePlumberLevels '1-3 is cleared by
the autopilot' fails identically on unmodified main, so it is unrelated to this slice.
Partial, back to ready.
2026-12-14 PT (scheduled Conductor agent session 20261214T174300Z-t070-corridor-k7q):
kind_robots#7353 merged at 2a5a202a (head 7fdacfd7). The required TypeScript, Contract
verifiers and verify checks passed, along with 17 checks in all. It adds the echo
corridor Test: StageDef.echoBells are bells on a fixed cadence that tilt for 0.5 s (a
rocking bell, a lit band at the coming height and a DUCK/JUMP label), then ring a
shockwave both ways that dies at its chamber walls. There are 13 bell chambers past the
Warden: 4 low peals (jump), 4 high peals (duck) and 5 changing peals, where each tilt names
the next height. Two halls moved ahead of the cutting room so it stays mid-course. The
Quartz Keep regression adds layout checks, localized witnesses (stand, hop or duck for
each height; changing peals named by their tilt; rings confined to their chamber) and the
connected clear from the map for two heroines: 154.13 s, inside the 150-300 s fortress
band, with the cutting room at 47.38 s, 0 bell hits and 0 deaths. All 74 npx tsx steps of
save-plumber-maker-contract pass locally. Remaining: original art delivery (seeds
83861-83865, QUARTZ-KEEP.yaml), including painted bells to replace the canvas fallback,
and device evidence. Partial, back to ready.

Reviewed all five original Quartz Keep paintings at full size and prepared opt-in wiring and cabinet checks. Two connected clears at 154.13 s, 0 deaths. Browser fixture verified all five at 390, 768 and 1440 px. Pending PR verification, installed art receipts and installed cabinet verification.

#7359 merged ea91952e; 23 latest-head checks successful/skipped. Connected 154.13 s clears and painted fixture pass; remaining installed original asset SHA and installed cabinet verification.

Kind Robots 118ea082 adds read-only exact pinned media preflight on main pushes, installed SHA and cabinet verification when all five are installed, and an explicitly approved manual non-overwriting delivery path. Five mocked receipt/approval scenarios added; CI pending. No real production writes or installed acceptance claimed. Existing fixture PR only exercised credential-free images; live receipt steps were skipped. Actual media delivery and installed captures remain required for closure.

Kind Robots #7380 merged 110ab23a, 16 latest-head checks successful/skipped. Receipt guards and fixture verification passed. Main preflight/actual installation and installed capture evidence still required; partial, back to ready.

Owner explicitly approved installation of the five reviewed Quartz Keep originals and standing routine curated installations in current session (2026-12-15 UTC): "Yes approved, and always". No repeated approval for traceable, non-overwriting internal game art; public game release and destructive changes remain separate. KR d2569267 changes existing exact-pinned workflow to deliver on main push after merge, then verify SHA and device captures. Manual audit stays read-only and explicit manual delivery guard remains. Connector has no workflow dispatch action; local KR_API_TOKEN absent, DNS unavailable. No installation or closure claimed until actual receipt and installed capture checks succeed.

KR #7396 merged e49b5a6d; all 14 latest-head checks success/skipped. Main run 49497745976 job 152380038364 verified exact installed SHA256 for all five ArtJobs 83736-83740 / images 289844-289848 and original canvas evidence at 390x844, 768x1024 and 1440x900; both original and installed capture steps succeeded. Earlier #7353 verifies 154.13 s connected clears, no deaths, cutting room checkpoint, vault Gear/respawn/return, Echo Warden, Crystal Growth Pearl and corridor. Original acceptance met; close, no further polishing.
<!-- note:end t-070 -->

## t-071 — Gen-2 6-4: The Long Drop

<!-- note:begin t-071 -->
Canonical beat sheet: GEN2-WORLDS.md 6-4; new authored course, not a reused placeholder. 6-4 The Long Drop (level, new, descent, 4 min). Introduce a course that goes down. The camera frames below her. The Bellows Glider slows the fall, and Ballast Boots break through crystal floors. Mid: a mid-shaft ledge. Sub: a side cave entered mid-fall. Secret: the Gear is in that cave, entered by gliding against the shaft wind. Wildwater, "Falling Up": gravity reverses and she falls back up the shaft through routes she passed. Test: a choice between gliding and dropping through a field of mimic puddles. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Rose Chapel obligation (recorded 2026-12-14 PT when t-067 closed, kind_robots#7337): 6-4 The Long Drop must add switchBlocks: roseRails(...) spanning its chase gaps at the walking surface, gated by roseRailsPowered (ROSE_CHAPEL_CODE / ROSE_RAIL_NODES in savePlumberLevels.ts), with an ordinary-input witness that the rail carries her only after 6-c is cleared; verifyCabinetSavePlumberRoseChapel fails until this course is wired.
2026-12-14 PT handoff audit (no code yet): build as a new course code (e.g. '6-drop', LONG_DROP_NODE_ID='6-4') registered via NODE_COURSES like 5-windmill/5-airship, then WILDWATER_COURSE_CODES and GEAR_COURSE_CODES; overworld layout already has '6-4': [310, 78]. The '6-4' StageDef in WORLD_SIX is the Gen-1 castle played at 6-castle, so do not reuse it. Template: 6-h Hall of Hums (kind_robots c5e7397d) for the block layout, music cues, overworld hook and maker-contract wiring. Camera: tall stages already follow vertically (cameraTargetY in savePlumberPreview.ts, 55% framing); smallest change is a StageDef descent flag lowering that to about 0.3. Falling Up can reuse WildwaterDef.throughPool {from,to,roof} gravity reversal (6-1). Crystal floors do not exist: smallest addition is a crystalFloors span field broken only on the power==='ballast' landing slam (landingSpeed >= BALLAST_SLAM). Existing pieces: '~' wind columns/windAt, '7' Bellows Glider and '5' Ballast Boots pickups (one power at a time, so add swap points), 'i' puddle mimic, 'K', 'E', '*'. Rose rails: roseRails/roseRailsPowered near the Rose Chapel block; update verifyCabinetSavePlumberRoseChapel, which asserts 6-4 is unbuilt. Art seeds reserved 83881-83885 for LONG-DROP.yaml. Whole beat sheet remains.

Prepared five original Krea 2 Long Drop assets with reserved seeds 83881-83885 on worker/save-the-plumber-t071-art-28cbe71a. Partial art intake only; course construction, Rose rails, Falling Up, replays and delivery remain.

2026-12-14 PT (scheduled Conductor reviewer session 20261214T1643Z-recon-w6-bmxfww):
Verified conductor#8874 (Long Drop asset ledger, seeds 83881-83885) merged
2026-12-14T12:07Z at 5fa3a260. The claim had sat in review with no open PR. Partial art
intake only; course construction, Rose rails, Falling Up, replays and delivery remain.
Back to ready.

Long Drop first gameplay slice at kind_robots ab77252d: separate 6-drop code bound to 6-4, ten descending terraces, downward camera framing, Bellows windward Gear shelf, three shatterable crystal floors, inspection checkpoint and two optional Rose rails. Added map-entry/clear/rail input witnesses and updated the Rose Chapel contract. ArtJobs 83741-83745 DONE. CI pending; validate gameplay, Falling Up, glider-only Gear route, mimic Test, timing, art installation and device evidence before closure.

Verified kind_robots#7355 merged as 3a92426e with all 14 PR workflows green on 03e5d53f.
Initial descent only. The Gear can be collected from below, so fix the windward shelf
and verify both routes before acceptance. Falling Up, mimic Test, timing, art and device
checks remain.

Long Drop raised windward shelf (ordinary route misses the Gear; glider route reaches it), Falling Up sealed ceiling gravity reversal and Pearl, registry and input witnesses at 08dda659. Remaining final mimic Test, connected timing, art/device acceptance. CI pending; partial delivery only.

#7362 merged 0325aff6; 18 latest-head checks successful/skipped. Glider-only Gear and Falling Up witnesses delivered; final mimic Test, connected timing and art/device remain.

Kind Robots 8183191a adds an 80-column final descent: upper glide deck, lower three-mimic field and shared finish. Extends connected map-input tests to distinguish ordinary drop versus glide and require both to return to the map. Partial pending CI, measured timing acceptance, original art delivery and installed device checks. No local execution claimed.

2026-12-14 PT reconciliation: kind_robots#7369 merged 2026-12-15T02:03Z at 866e9748 (head b3800226; 18 latest-head checks successful, Prettier autofix skipped). It adds the Long Drop final Test, an 80-column descent with an upper one-way glide deck above three puddle mimics and a shared lower goal. The connected map-input regression proves the glide reaches the deck, both routes rejoin the lower finish, the lower route jumps the mimics, and the run returns to the map. Remaining: measured timing acceptance, original art delivery and installed device verification. Partial; back to ready.

2026-12-15 PT (scheduled Conductor agent session 20261215T0550Z-t071-art-review-4wdv): Frame-reviewed all five LONG-DROP ArtImages via the authenticated file route; verdicts recorded per cell. KEEP side cave 289878, crystal floor 289879, wind vent 289880 and mid ledge 289881. REJECT shaft backdrop 289877: it paints three timber ledges into the open central band, which read as false platforms behind real collision. Queued art/LONG-DROP-FIXES-1.yaml (one Krea 2 cell, seed 83923, stronger empty-centre prompt). kind_robots#7384 registers the four keepers as opt-in LONG_DROP_DELIVERY_CANDIDATES with a regression in verifyCabinetSavePlumberLongDrop.test.ts. Local run of that test measures the connected clear at 83.8 s ordinary and 84.2 s with Rose rails (0 deaths), which is under the 4-minute beat-sheet length. Remaining: review the shaft re-render, runtime drawing of the backdrops and props, admin delivery, and installed device verification.

2026-12-15 PT: kind_robots#7384 merged at a056464e; all 18 latest-head checks on 3d254b46 successful (Prettier autofix skipped). conductor#8901 merged with the ledger verdicts and LONG-DROP-FIXES-1. The four Long Drop keepers are opt-in delivery candidates. Partial; back to ready. Remaining: review the LONG-DROP-FIXES-1 shaft re-render, runtime drawing of the backdrops and props, admin delivery, and installed device verification.

Kind Robots 5d59925c extends the descent to twenty terraces, thirty-two jumpable inspection ribs and five crystal floors; midpoint is relocated and earlier windward cave, Falling Up, Rose rails and final mimic routes retained. Connected ordinary-input regression now requires a 150-240 s expert clear and middle checkpoint. CI must measure actual timing, not claimed locally. Remaining art review/delivery/runtime and installed acceptance.

KR #7385 merged e91c5130; all applicable head checks passed. Connected timing regression, terraces and ribs landed. Remaining art review/delivery/runtime and device acceptance.

KR b9b18a56 wires all four previously reviewed Long Drop keepers into actual course rendering: cave backdrop, vent, intact brittle slabs and checkpoint ledge; geometry and high-contrast/Maker isolation preserved. Tests assert pinned routes and solid geometry. CI pending, no local execution or installed-media acceptance claimed. Replacement shaft ArtImage 290053 is rendered but still requires frame review and delivery. Timing already verified 193.78/194.18 seconds; do not repeat that work.

KR #7395 merged b3386f33, runtime wiring of four reviewed keepers delivered. Timing already verified 193.78/194.18 s zero deaths. Remaining replacement shaft image 290053 review, wiring, five pinned installs and installed device evidence. No repeat timing work.

KR 472e0e2a reuses the successful Quartz Keep pinned receipt, original fetch and cabinet acceptance scripts for four reviewed Long Drop keepers. Main push installs only those four after original cabinet checks and verifies served SHA and installed visible canvas draws at 390/768/1440 widths; PR is credential-free. Replacement shaft 83776/290053 is fetched read-only into a private Actions review artifact, not delivered before visual review. Local token absent and kindrobots.org DNS resolution failed in sandbox. Existing timing accepted; no repeat pacing work. Remaining replacement shaft visual review, wiring and delivery plus successful actual installation/device receipts; no closure claimed.

KR #7406 merged 885897b7; main 49541674348 job 152532214349 succeeded, four installed SHA receipts 83742-83745/289878-289881 and visible draws at all three widths. Artifact 16879868529 downloaded and replacement shaft 83776/290053 visually inspected: central half unobstructed with pipes and braces only on far walls, approved for background only. Remaining pin/wire/install fifth keeper and device receipt.

KR 6c7b309d pins reviewed 83776/290053, uses it as painted-only shaft stage backdrop, includes fifth keeper in existing verified receipt and cabinet checks, and retains the rejected image exclusion. Main workflow will verify all five and install missing non-overwriting media. If running server does not yet recognize the new pin, rerun after normal deployment; no deployment forced. Actual installed acceptance must succeed before closure. Visual review used downloaded Actions artifact 16879868529.

KR #7418 merged 977941eb. Main original cabinet verification passed; first install preflight HTTP 400 before server recognized new pin. Reran only failed main job after normal container publication, no forced deploy. Run 49644892582 attempt job 152917508139 succeeded: exact installed SHA256 of all five assets 83776/290053 and 83742-83745/289878-289881, including shaft cb6155f4bd1e78a6655707d98c8b80406bda831d5ebc4ff754b433c269503340; original and installed cabinet visible draws at 390x844, 768x1024, 1440x900. Prior accepted connected clears 193.78/194.18 s, zero deaths, windward Gear, Ballast floors, Falling Up Pearl, mimic choice and saved Rose rails. All original acceptance met; close.
<!-- note:end t-071 -->

## t-074 — Gen-2 7-1: Neon Tiles

<!-- note:begin t-074 -->
Canonical beat sheet: GEN2-WORLDS.md 7-1; extend Gen-1 spine 7-1 without confusing it with node ID 7-1. 7-1 Neon Tiles (level, Gen-1 7-1, 4 min). Introduce rooftop speed: momentum on tiles, with sign letters as blinking platforms. Mid: the noodle-stand roof. Sub: attic laundries. Secret: the Gear is up a brass-block high road, or reached with a full-speed long jump. Wildwater, "Neon Rush": the signs come alive and slide, giving a forced-speed rhythm sprint. Test: a blink-timed sign run at full speed. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

First Neon Tiles gameplay slice committed at kind_robots 1caa167e on worker/save-the-plumber-t074-neon-8d2e1c6a: retain Gen-1 spine, extend by six 40-column glazed rooftop modules, use shared momentum physics and pulse bridge collision with readable neon letter signs, add input witnesses for lit/dark support, momentum and complete extension. CI pending. Full connected timing, noodle-stand midpoint, attic/alternate Gear route, Neon Rush and authored Test, art installation and device evidence remain. Partial only.

#7360 merged 685eea1c; 20 latest-head checks successful/skipped. Rooftop momentum and blink platforms delivered; midpoint, attic/Gear, Neon Rush, timing and art/device remain.

2026-12-15 PT (scheduled Conductor agent session 20261215T0650Z-t074-neon-2yydbf): kind_robots#7388 (branch claude/youthful-faraday-2yydbf, head 0fa8dde6) adds the Mid and Sub beats on the rooftop extension. Mid: a one-way noodle-stand awning on the NOODLE module, with the midpoint lantern on the roof just past it. Sub: a sealed brass attic laundries chamber above the MARKET module, entered by a pipe on a head-height one-way water-tank ledge so the walking route stays clear, with laundry-line ledges, 14 tokens and a return pipe. Real-input witnesses cover midpoint reach and respawn after a dark-sign fall, plus tank ledge, pipe entry, 9 attic tokens and the return to the roof pipe. 78 of 79 maker-contract tests passed locally; the long Gears test was re-run separately. Auto-merge enrollment was refused by this scheduled session's permission classifier. Remaining after merge: the Gear high road or long jump (the Gen-1 cloud-chamber Gear is untouched), Neon Rush, the blink-timed Test, connected timing, and art/device evidence. Partial; return to ready after #7388 merges.

KR #7388 merged 71232546 and Conductor #8906 merged 1f504627; green checks. Midpoint and attic landed. Remaining Gear high road, Neon Rush, blink Test, connected timing and art/device.

2026-12-15 PT (scheduled Conductor agent session 20261215T0848Z-t074-gear-53xhoa): kind_robots#7400 merged as 933c7766 (squash auto-merge; required checks green, cabinet-viewport re-run after a runner apt 403). It adds the secret Gear. NEON_HIGH_ROAD over the LANTERN module has three brass steps, 3 rows apart, climbing from the glazed roof to a 7-tile brass high road with tokens. The Gear's brass perch sits 9 tiles across the lantern gap, so a walking jump falls short back to the roof and only a full-speed long jump lands it. The single 7-1 Gear moved off the Gen-1 cloud chamber; that chamber, its rope shaft and its tokens are unchanged. Real-input witnesses in verifyCabinetSavePlumberNeonTiles cover the climb, the walking-jump miss and the running-jump take with zero deaths. The Gears plain-move reachability check passes for 7-1, and the late-gear height average holds at 15.4 vs 12.1. The post-merge maker-contract run fails in verifyCabinetSavePlumberGeodeFilter (21 !== 10 at line 179). That failure reproduces on c5ae1560, before this merge, so it is pre-existing and unrelated; open KR #7394 touches Geode Filter. Remaining: Neon Rush, the blink-timed Test, connected timing, and art/device evidence. Partial; back to ready.

2026-12-15 PT (scheduled Conductor agent session 20261215T1045Z-t074-rush-106fid): kind_robots#7403 (branch claude/youthful-faraday-106fid, head 2222433b14f0c00c8c2df0788b45cafdf95b4e33, squash auto-merge enrolled) adds the Wildwater "Neon Rush". The tap stands on the NIGHT roof before the first sign and the Pearl on the MOON roof past the last. While it runs, the six letter signs light only under marquee bands sliding east at full sprint pace (4.2 px/tick), one band every two beats of the Wildwater score, 48 px long; collision, sign drawing and the light pass share one clock. Real-input witnesses in verifyCabinetSavePlumberNeonTiles: one sprint from the tap rides a band over all six signs to the Pearl in 804 ticks with zero deaths; resting on the MARKET roof and rejoining a band on the beat also takes the Pearl; a walker falls through a dark sign and the fall ends the rush. Wildwater, MovementReplay, Maker, Art, Glowpipe and Preview verifiers pass locally. Remaining: the blink-timed Test, connected timing, and art/device evidence. Partial; back to ready.
2026-12-15 PT (scheduled Conductor agent session 20261215T1245Z-t074-test-7fh9v9): kind_robots#7410 (branch claude/youthful-faraday-7fh9v9, head d083e887, squash auto-merge enrolled) adds the blink-timed Test. A 70-column NEON_TEST module follows the MOON roof: a 16-tile glazed run-up, then one 42-letter sign ("NIGHT MARKET * OPEN TILL THE LANTERNS FADE") on the shared crystal-bridge clock (lit 180 of every 270 ticks), with the goal moved to the far roof. A walk takes longer to cross the sign than one lit phase lasts, so only a full sprint set out on the blink crosses. A sprint from the bank works within 0-14 ticks of lighting; a flying start off the run-up has about 26 ticks of slack; no walking jump timing crosses. Neon Rush still covers the six original signs, and its Pearl stays before the goal. Real-input witnesses in verifyCabinetSavePlumberNeonTiles: a walker and a hopping walker fall; a bank sprint on the blink crosses with zero deaths; a sprint 40 ticks late falls; a timed flying start crosses and an early one falls. The rooftop strip now clears through the Test in 37.02 s with zero deaths. 77 of 79 maker-contract scripts passed locally: the Preview test failed only because the yaml package is missing locally, and the long Gears run was still going. Remaining: connected timing and art/device evidence. Partial; back to ready.
2026-12-15 PT (scheduled Conductor agent session 20261215T1443Z-t074-connected-x39uou): connected timing. reportSavePlumberClearTimes showed the 7-1 pilot could not clear from spawn (20 deaths, 600 s cap, all on the Test sign) because it hopped every crystal bridge like a gap and never sprinted. kind_robots#7413 (branch claude/youthful-faraday-x39uou, head 8738b2af, merged 2026-12-15T15:09:05Z as bad39a45; required checks green) adds pilotLongBridge: for a blinking sign of 24+ tiles outside Neon Rush, the pilot settles 2-4 tiles back on the bank and sprints (right+B) from a fresh lit phase. Measured connected expert-pilot clear from spawn: 79.7 s, 0 deaths (an expert floor that skips the attic, Gear and Wildwater, against the 4-minute human beat-sheet target). The other 31 stages are tick-identical before and after. verifyCabinetSavePlumberNeonTiles adds the connected witness. Remaining: art/device evidence. Partial; back to ready.
2026-12-15 PT (scheduled Conductor agent session 20261215T1550Z-t074-neonart-31806): art audit. 7-1 draws only the shared World 7 sky7/vista7 plates; the rooftop extension has no level-specific art and no ledger. Queued art/NEON-TILES.yaml, five public auto_submit Krea 2 cells: night-market rooftops backdrop (fade over the extension), attic laundries interior, noodle-stand awning, rooftop water tank and a paper-lantern string. Letters, sign blink, Neon Rush bands and the Test stay code-owned; every prompt and negative excludes lettering. Ledger authoring and changed-art contract checks pass. No ArtJob IDs or renders claimed. Remaining: frame review of the five renders, a kind_robots delivery PR (NEON delivery candidates plus draw hooks, as Glowpipe 6-2 did), and phone/tablet/desktop device evidence in play. Partial; back to ready.
2026-12-15 PT (scheduled Conductor agent session 20261215T1843Z-t074-neonreview-b72uju): frame review of NEON-TILES. KEEP 290115 rooftops backdrop, 290116 attic laundries, 290117 noodle awning and 290118 water tank; review notes are in the ledger. Two small, illegible pseudo-glyph marks were noted (a faint banner on the backdrop and a neon loop in the attic window); neither reads as text at game scale. The lantern string (job 83869) was still RUNNING, so it was not reviewed. kind_robots#7414 (branch claude/youthful-faraday-b72uju, head 21dfd56f, squash auto-merge enrolled) registers the four keepers as opt-in NEON_TILES_DELIVERY_CANDIDATES with a test witness. Remaining: review the lantern string, add the draw hooks that wire the keepers into 7-1 (as #7395 did for Long Drop), and phone/tablet/desktop device evidence. Partial; back to ready.
2026-12-15 PT (scheduled Conductor agent session 20261215T1950Z-t074-hooks-jsvmdf): KEEP 290119 lantern string (job 83869; review in the ledger), so all five NEON-TILES keepers are reviewed. kind_robots#7416 (branch claude/youthful-faraday-jsvmdf, head d5ea15a2) registers the lantern string as the fifth opt-in delivery candidate and adds the 7-1 draw hooks: the rooftops plate fades in over the extension (12 columns, capped at 0.8 alpha); the attic laundries fill the Sub chamber inside its walls; the awning and water tank stand on the roof behind their authored one-way ledges; and lantern strings hang 8 rows above the signs, skipping the LANTERN module so nothing sits in the Gear long-jump gap. The NeonTiles verifier asserts the slots and the 7-1-only scope. NeonTiles, LongDrop, EchoSluiceArt, Preview and Maker verifiers pass locally. #7416 merged as d5fa429f after all latest-head checks passed (squash with expected head SHA; auto-merge enrollment had been refused by the session permission classifier). Remaining: admin curation delivery of the five keepers, and phone/tablet/desktop device evidence in play. Partial; back to ready.

KR #7422 merged 6795c70c (squash auto-merge, required checks green; main merged in after #7418 to keep the Long Drop shaft). Adds a neon-tiles batch to the shared pinned-art fetch, delivery receipt and cabinet capture scripts, plus the Neon Tiles workflow. Main run 49650238060 succeeded. It read originals 83865-83869/290115-290119. Dry-run reported would-write, then a non-overwriting curated install under the standing approval reported already-delivered. Exact installed SHA256: rooftops 90a8b1eb64bae3e79f0862d0d27f17d1c40aca82ee45b527926096cb5d45312f, attic 98a4db883b3cda1dd468437bda0164e158d03d8c06f9cd30d94d8e1b74319817, awning 55f17f689ccdbdde23394d63eed3878add645fd02c31e3ec0538db3d3166e75f, tank 5c93034743e78b3fd3420cb5630ff23ac33e3b672fd99ec917db447ad8663579, lanterns 7c05cce5e6804da2aca58ae86fee0aefcd01224ff76aeb18cb72d40384e54870. Original and installed art drew visibly in the 7-1 cabinet at 390x844, 768x1024 and 1440x900 (artifact plumber-neon-tiles-cabinet; installed captures were visually checked). Together with the merged momentum, Mid, Sub, Gear, Neon Rush, Test and connected-timing slices, every original 7-1 requirement is met. Close.
<!-- note:end t-074 -->

## t-072 — Gen-2 6-castle: The Geode Filter

<!-- note:begin t-072 -->
Canonical beat sheet: GEN2-WORLDS.md 6-castle; extend Gen-1 spine 6-4 without confusing it with node ID 6-castle. 6-castle The Geode Filter (castle, Gen-1 6-4, 6 min). Mid: the filter bed. Secret: the Gear is in a prism alcove. Wildwater, "Prism Split": she splits into three coloured copies under one control, each lighting a different bridge. Boss Prism Mole: light bends toward the spot it will burrow up through. It digs faster in each phase, and in the last phase it splits the light four ways. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

Authored five original Krea 2 castle assets on worker/save-the-plumber-t072-art-d14e81c6, seed block 83901-83905 following the World 6 ledgers: filter-castle backdrop, inspection bed, prism alcove, tintable bridge and burrow marker. Reuse existing Prism Mole base art. Partial art intake only; course, boss, Wildwater, replays and delivery remain.

Verified conductor#8882 merged as d17e36d with all three checks green. The reviewer
event in #8883 was consumed without returning the task to ready. Castle art ledger only.
Course, boss, Prism Split, replays, installation and device checks remain.

Geode Filter extended castle approach, filter-bed checkpoint, sealed prism alcove and escalating Prism Mole dig/tell cadence plus four final shockwave lanes; layout and real-frame phase witnesses at 084954e6. Remaining Prism Split, connected clear/secret/respawn/timing, art/device acceptance. CI pending; partial delivery only.

Kind Robots #7363 merged as 0c6294bb, all 19 latest-head checks successful or skipped. Castle approach, prism alcove and escalating Prism Mole shipped. Prism Split, connected clear/secret/respawn/timing and art/device acceptance remain.

Kind Robots 941634bb implements Prism Split: three synchronized colored reflections light ascending bridges at matching plates, require all three before the Pearl, and clear on Wildwater end. Two-heroine localized ordinary-input regression added. Partial pending CI, full connected clear/secret/respawn/timing and original art/device acceptance. No local gameplay execution claimed.

Kind Robots #7379 merged 9262c95e; all 20 latest-head checks successful/skipped after unrelated cabinet rerun. Prism Split ordinary-input regression delivered. Remaining connected map clear, secrets/respawn/timing and art/device acceptance. Partial, back to ready.

Kind Robots accd89de adds map-entry connected input replays for two heroines, optional prism-alcove Gear entry and exit, checkpoint, actual boss clear, normal path without Rose Chapel, timing output and map return. Pending CI; remaining timing acceptance, respawn and art/device evidence. No local execution claimed.

KR #7389 merged 5d291552 after review event 49485858917 succeeded and all applicable head checks passed. Connected castle clear and Gear route tests landed. Remaining timing acceptance, respawn and art/device.

KR c61af622 adds actual-input boss-death/checkpoint recovery and re-clear test, and repairs missing Long Drop and Geode Filter test-only PR triggers for Maker gameplay CI. Previous #7389 merged with applicable checks green but did not trigger Maker gameplay workflow; connected timing remains unmeasured by that workflow. #7385 Maker log 152331845863 verifies Long Drop 193.78/194.18 s, zero deaths. No local execution, no art delivery or timing acceptance claimed.

KR #7394 merged c19bc3b5. Maker run 49500005391 job 152387761195 successful, including boss-death checkpoint respawn and re-clear; connected heroine 0 82.78 s and heroine 3 88.35 s, zero deaths. Castle expert target approximately four minutes; route expansion needed, then original art wiring/install/device verification. No repeat respawn work.

KR 33e8e583 adds paired filtration galleries with alternating inspection obstacles, ledges and token routes, retaining original spine, filter-bed midpoint, prism alcove, Prism Split and boss. Connected two-heroine ordinary-input test now requires 180-300 s zero-death clear and preserves prior respawn/secret/World 7 witnesses. Previous verified clear was 82.78/88.35 s. CI must measure new times; no local execution or art/device acceptance claimed. Remaining artwork review, wiring, installation and device checks.

KR #7405 merged 36276b5f; Maker job 152492043250 measured actual two-heroine connected clears 220.00 and 224.73 seconds, zero deaths, secret and respawn witnesses passed. Pacing accepted. Remaining original art review/wiring/installation and device evidence.

KR e502c967 prepares read-only trusted-main retrieval of five already-rendered original ArtJobs 83768-83772 / ArtImages 290008-290012, lossless review artifact, with job identity and same-origin redirect guards. Sandbox DNS failed and KR_API_TOKEN absent; no direct visual review possible yet. PR checks syntax and existing redirect guards without credentials. After green merge download actual artifact, review, wire and deliver only approved keepers with exact receipts and cabinet checks. No new ArtJobs or gameplay work; castle timing already accepted at 220.00/224.73 s.

KR #7419 merged e67ddafe after all applicable latest-head checks passed at 4552f6f3, including geode-filter. Trusted-main original retrieval landed; inspect resulting artifact and review, wire and install only keepers, verify served hashes and cabinet captures. No repeat timing or new art generation.

KR 0cc5afd8 pins five visually inspected originals from actual downloaded artifact 16928874468 (ArtJobs 83768-83772 / ArtImages 290008-290012). Runtime backdrop and bed crop painted floor lines, alcove crop fits existing walls, bridge sprites only on lit collision, and burrow marker preserves original shockwave tells. Adds pinned receipt tests and five real visible cabinet draws at 390/768/1440; trusted main fetches originals then verifies non-overwriting installed assets. No changes to physics, timing or boss logic. CI pending, actual install not claimed. Long Drop main acceptance failure HTTP 400 at dry-run; existing job rerun requested successfully after container publication, no deployment forced.

KR #7424 merged a3c9a172; all latest-head PR workflows passed. Main Geode Filter run 49665099464 job 152985649948 succeeded: all five reviewed originals ArtJobs 83768-83772 / ArtImages 290008-290012 already delivered, installed hashes verified, real cabinet draws passed at 390x844, 768x1024 and 1440x900. Prior #7405 measured 220.00/224.73s zero deaths, #7394 respawn, #7389 connected map and Gear, #7379 Prism Split. Full course scope verified; release t-073 integration, no new art or pacing work. Container publication succeeded; live app image version not independently verified.
<!-- note:end t-072 -->

## t-073 — Gen-2 Crystal Underworks: world integration and acceptance

<!-- note:begin t-073 -->
Verify every Crystal Underworks course task and the full connected map; finish hub nodes 6-b Prospector's Cabin, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Record actual full-world timing, deterministic replays, phone/tablet/desktop captures and art delivery receipts; no human approval gate.

KR d4c5d13a moves the Silica Steps and Prospector's Cabin map nodes so the cabin branch no longer intercepts the Glowpipe road, and the incoming sky warp no longer intercepts entry to Silica Steps. Adds directional regression for every open path departing the World 6 map with normal-only and fully unlocked progress. Geometry simulation confirmed all local edges; actual Maker CI pending. Partial integration only: cabin gameplay/reward persistence and host, connected full-world input replay, sky-2 downspout conflict on the sky map, art and device acceptance remain. Return ready after verified merge.

#7434 merged 381a8af2, latest-head 15 checks successful/skipped including Maker, TypeScript and real cabinet. Remaining bounded closure plan: (1) fix sky-2 downspout direction collision and regression, (2) playable Prospector's Cabin echo-chime bonus with persistent rewards and repaired Prism Mole host, (3) full saved-adventure World 6 normal/alternate route replay with timing, persistence, completion and World 7 warp, (4) consolidated read-only delivered art receipts and real cabinet phone/tablet/desktop map/cabin acceptance. Keep t-073 as umbrella and finish all four slices; no new scope, no course reopening. Owner requests PR-sized work not serial idle bookkeeping.

Two independent PR slices ready from the same claim: b41ea255 fixes overlapping sky-2/sky-4 exit headings and World 8 trailhead arrival; b11f8703 implements Prospector's Cabin with seeded three-round echo gameplay, accessible pitch and visual cues, persistent rewards, stock restock, post-castle Prism Mole host, and ordinary-input save/reward tests. Both must pass CI and merge before returning the umbrella ready. Remaining full connected World 6 replay and art/device acceptance. No new course tasks or human gate.

#7439 merged bf8842f0 and #7440 merged 84bcbd95. Verified exact latest heads b41ea255 and 6fa1e0e8: all check runs completed success or skipped (20 and 17 respectively), including Maker, Chromium and TypeScript. Main cabin merge container publication run 49694428332 succeeded. Both navigation and cabin slices delivered. Remaining only (1) full connected normal and alternate World 6 saved-adventure replay including timing, collectibles, persistence and World 7 warp, (2) consolidated read-only art receipts and map/cabin device acceptance. No new features, no course reopening. Return ready immediately for these final two slices; no human gate.

KR fc91cabb adds connected ordinary-input World 6 normal/alternate saved-adventure acceptance, deterministic normal route replay, measured course/total timing logs, earned secret exits and Rose Chapel, cabin stock/reward revisit before and after Prism Mole, castle Gear and World 7 transition. Uses existing accepted per-course input drivers; no fixture clears after initial previous-world save. Maker CI must actually run the new replay; results not yet claimed. Remaining consolidated art/device acceptance, and any genuine replay failures. Return ready after green merge.

Second final acceptance PR at KR 92be9477: consolidate read-only World 6 course-art, sky and vista receipts plus Rose Chapel original, verify shipped map still and both animation formats, actual cabinet captures for still fallback, moving map and repaired Prism Mole cabin at phone/tablet/desktop sizes. PR uses shipped map assets and synthetic host only; trusted main checks served map bytes and real host. No production mutations. Both this and #7444 must pass latest-head CI and merge, then trusted-main actual installed-media audit/captures must pass before closing t-073. No further planned feature work.

Final acceptance complete: KR #7444 merged 7b98c691 (head 8477ad04, 14 latest-head checks success/skipped), #7445 merged 4f1e241e (head 5cd6cf02, 15 latest-head checks success/skipped). Maker job 153096787015 ran two identical real-input normal roads, 1204.8167 seconds (20m 4.82s), zero deaths, no secret dependencies, W7 arrival; alternate road earned both exits, 8/8 stages, cabin rewards before/after boss, persistent stock and W7 arrival, zero deaths. Trusted-main acceptance run 49706352100 job 153115833321 completed success: all 37 pinned originals installed and served, Rose Chapel 79710/283049, served map WEBP/WEBM/MP4 and Prism Mole, nine actual cabinet captures at 390x844, 768x1024, 1440x900; artifact 16957237963. All five integration PRs merged (#7434 #7439 #7440 #7444 #7445); no remaining World 6 acceptance. Production container run for 4f1e241e superseded/cancelled, not a live deployment claim. Close t-073.
<!-- note:end t-073 -->

## t-075 — Gen-2 7-2: Chimney Lantern Chase

<!-- note:begin t-075 -->
Canonical beat sheet: GEN2-WORLDS.md 7-2; extend Gen-1 spine 7-2 without confusing it with node ID 7-2. 7-2 Chimney Lantern Chase (level, Gen-1 7-2, chase, 4.5 min). Introduce the pursuer: a soot tide rises from the chimneys while chimney spirits arc soot across the climb. Mid: the bell roof, where the tide pauses. Sub: a flue climb. Secret: the Gear is a short detour that costs exactly the slack the tide allows. Wildwater, "Lanterns Fly": every paper lantern lifts off, and she rides the swarm upward ahead of the soot. Test: the last climb, where the tide speeds up. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

Chimney Lantern Chase gameplay slice d79d0b5c on worker/plumber-t075-chimney-3eaf62: six ascending roofs, rising soot hazard, bell checkpoint with respite, faster final rise, ordinary-input climb and idle-death witnesses. Retains earlier Rose rails. CI pending; connected clear/timing, lantern Wildwater, flue/Gear route, art and device acceptance remain.

#7364 merged d6d41fa6; 20 latest-head checks successful/skipped. Rising soot and bell respite delivered; flue/Gear, Lanterns Fly, connected timing and art/device remain.

2026-12-15 PT (scheduled Conductor agent session 20261215T1150Z-t075-flue-3zsw): kind_robots#7409 merged as 1944c6d4 (head dde36c1d; all 15 latest-head checks successful, Prettier autofix skipped). It adds the flue (Sub) and the Gear detour (Secret). CHIMNEY_FLUE is a capped brick stack on the second chase roof (cols 482-487) with four zigzag one-way soot ledges (rows 16/13/10/7) and the only 7-2 Gear at (486,6). Its open hearth keeps the ordinary run unchanged, and the inherited Gen-1 Gear at (227,5) was removed. Real-input witnesses for heroines 0 and 3: climb the ledges, take the Gear, drop back and reach the bell with 0 deaths after a 1 s dawdle. A 2 s dawdle is caught by the tide; the measured slack edge is 1.5-1.75 s. The ordinary pilot clear is unchanged at 13.37 s and skips the Gear. Remaining: the Lanterns Fly Wildwater/Pearl, the connected full-course clear and timing, original flue/soot art, and device acceptance. Partial; back to ready.

2026-12-15 PT (scheduled Conductor agent session 20261215T2250Z-t075-lanterns-v8qmhm): kind_robots#7433 (branch claude/youthful-faraday-v8qmhm, head 2b32eda1, squash auto-merge, merged 2026-12-15T23:12:50Z as c950e7ac) adds the Lanterns Fly Wildwater and Pearl. A Wild Tap on the first chase roof (col 446) sends the roof lanterns up in two rising swarms (new WildwaterDef.lanternsFly; they lift her like spillway sheets and draw as rising paper lanterns). The first swarm carries her to a Wildwater-only perch at row 8. The second carries her to a perch at row 3, level with the flue's capped crown, where the Pearl waits. Real-input witnesses for heroines 0 and 3 in verifyCabinetSavePlumberChimneyChase: the column is plain air before the tap, then tap, both swarm crests, Pearl (5.87 s from the tap), perches retract, and the bell reached ahead of the soot with 0 deaths. The ordinary pilot clear is unchanged (13.37 s, Gear skipped), and the flue Gear slack witnesses are unchanged. Locally 77 of 79 maker-contract scripts passed: Preview needs the missing yaml package, and the long Gears run hit the 20-minute local timeout. Remaining: the connected full-course clear and timing, original flue/soot/lantern art, and device acceptance. Partial; back to ready.

KR 1fc0da7c adds connected map-to-map ordinary-input timing and bell split for two heroines and fixes the missing Maker path trigger for Chimney/Neon tests. Conductor d95dd262 stages five original Krea 2 prompts, reusing shared World 7 art. Partial only: actual CI timing determines pacing correction; art jobs/render review/installation and device acceptance remain. Both PRs must pass applicable checks before merge. Return ready after partial delivery.

KR #7456 merged 87d88a0312f32748959f4759810f608b78795a3d; exact head c8d57e71 all 13 checks success or skipped. Connected ordinary-input route clears in 58.75 s for heroines 0 and 3 with no deaths, tide starts at 45.28 s and bell at 53.17 s. Normal exit, next node and persistence verified. Pacing falls materially short of the intended course profile; meaningful route expansion and original art/device acceptance remain. Partial, not done.

KR 769ad820 adds twelve 96-column varied rooftop approaches (1152 columns), mandatory elevation jumps, token balconies, elevated chimney spirits and two recovery flags before the original timed tide section. Inherited spine/Rose coordinates and relative flue, lantern and bell timing preserved. Connected replay asserts 140–300 seconds and pre-chase traversal, gear reachability seed budget adjusted. No measured new clear time until Maker CI. Partial: verify target pacing, art/device acceptance and remaining authored beats.

KR #7473 merged db9be8b3d978a07b4da08b157d4afa9fd6f5cda2; latest head e8e36a9db6cd2f3e07d60278dfbac375966789fd all 15 checks green or skipped. Twelve rooftop approaches and connected pacing regression delivered. Original art/device acceptance and any outstanding beat acceptance remain. Partial only.

2026-12-16 PT (scheduled Conductor agent session 20261216T1400Z-t075-backdrop-x4k2): Live ArtJob status for the CHIMNEY-LANTERN-CHASE ledger: only the rooftop skyline 83976 is DONE (ArtImage 290185); flue facade 83977, bell roof 83978, soot crest 83979 and rising lantern 83980 are still PENDING. Frame-reviewed 290185 via the authenticated file route: KEEP (no text, people or creatures; near roofs fill the lower half), verdict recorded in the ledger. kind_robots#7487 (branch claude/youthful-faraday-22tz36, head fac0333c) pins it as the opt-in CHIMNEY_CHASE_DELIVERY_CANDIDATES.chimneyChaseRooftopBackdrop and fades it in at alpha 0.8 over the 7-2 chimney district and chase only (chimneyRooftopsFade). verifyCabinetSavePlumberChimneyChase passes locally with the new art assertions (connected replay 169.33 s, 0 deaths, heroines 0 and 3). Auto-merge enrollment was not permitted in this session, so the PR awaits normal review/merge; the keeper is not yet delivered to the image share (art-deliver after merge). Remaining: merge #7487 and deliver the keeper, review and wire the four pending props, device acceptance. Partial; back to ready.

2026-12-16 PT (scheduled Conductor agent session 20261216T1550Z-t078-bellloft-vxgv,
reconciliation only): kind_robots#7487 merged 2026-12-16T14:36:44Z as 9c57ec8d (head
175249b8), so the reviewed rooftop skyline 290185 is wired in code. Live ArtJob check at
15:50 UTC: flue facade 83977, bell roof 83978, soot crest 83979 and rising lantern 83980
are still PENDING (queue depth 68). Media-share delivery of 290185 needs an
APPROVED_CURATED_ART_DELIVERY receipt from Silas for that exact image; none inferred, no
production write. Remaining: approved delivery of 290185, review and wire the four props
once rendered, device acceptance.

2026-12-16 PT (scheduled Conductor agent session 20261216T2250Z-t075-props-): ArtJobs
83977-83980 DONE. Frame review: KEEP bell roof 290285, soot crest 290286 and rising lantern
290287; REJECT flue facade 290284 (upper centre is a solid wall, not an open flue), requeued
as chimney-chase-flue-facade-r2 in the CHIMNEY-LANTERN-CHASE ledger. kind_robots#7510
(branch claude/youthful-faraday-ebhili, head dfe76c4f, squash auto-merge enrolled) adds the
three keepers as opt-in delivery candidates and wires the belfry behind the bell flag, the
soot crest on the code-owned tide line (code wave fallback, high contrast unchanged) and
the painted lantern over the Lanterns Fly swarms; collision and timing unchanged.
verifyCabinetSavePlumberChimneyChase passes locally (connected 169.33 s, 0 deaths,
heroines 0 and 3). Remaining: merge #7510, review and wire the flue retry, approved media
delivery of the keepers, device acceptance. Partial; back to ready.

kind_robots#7510 squash-merged 2026-12-16T23:33:45Z as 480afac9 from head dfe76c4f; all
latest-head checks completed success or skipped, including maker-contract, TypeScript,
contract shards 1-4 and Contract verifiers. Bell roof, soot crest and rising lantern wired.
Remaining: flue retry review and wiring, approved media delivery, device acceptance.

2026-12-17 PT (scheduled Conductor agent session 20261217T0050Z-t075-flue-r2-lf5a): flue
retry 84022 DONE as ArtImage 290311. Frame review KEEP (open green centre between straight
brick columns under a bronze cap), recorded in the CHIMNEY-LANTERN-CHASE ledger.
kind_robots#7532 (branch claude/youthful-faraday-lf5add, head a5b3f503) adds it as opt-in
candidate chimneyChaseFlueFacade and draws it keyed over the flue walls and cap after the
tiles. Collision and timing are unchanged. verifyCabinetSavePlumberChimneyChase passes
locally (connected 169.33 s, 0 deaths, heroines 0 and 3). Auto-merge enrollment was blocked
in this session, so the PR awaits normal review/merge. Remaining: merge #7532, approved media
delivery of the 7-2 keepers, device acceptance. Partial; back to ready.

2026-12-17 PT (scheduled Conductor agent session 20261217T0850Z-pivctp, reconciliation
only): kind_robots#7532 squash-merged 2026-12-17T01:36:49Z as d169cdff from head a5b3f503;
latest-head checks 19 success, 1 skipped. Flue facade 290311 is wired. Remaining: approved
media delivery of the 7-2 keepers (needs an explicit APPROVED_CURATED_ART_DELIVERY receipt),
device acceptance after deploy. Stays ready.

KR 664b2e1f extends existing exact-pinned delivery guard, original fetcher and real cabinet visual witness with all five agent-reviewed 7-2 keepers (83976/290185, 83978/290285, 83979/290286, 83980/290287, 84022/290311). New workflow follows completed Neon Tiles pattern: synthetic PR checks, trusted main original captures, non-overwriting approved install, installed-byte receipts and three-device captures. Owner standing approval recorded 2026-12-13 and current explicit request to do art. No production receipt yet; only close after actual green merge and trusted main installed captures.

KR #7589 squash-merged dd112f9c6989058924f68a2f09fced9228d5d082 from head f9403588 after all 15 checks succeeded/skipped. Trusted main workflow 50144955522 job 154626980863 succeeded: all five pinned originals fetched, non-overwriting install performed and all five live SHA-256 receipts matched; actual original and installed cabinet captures at 390x844, 768x1024, 1440x900 all drew five assets. Artifact 17158088967. Prior two-heroine connected replay 169.33 s, zero deaths. All t-075 scope verified, no public release.
<!-- note:end t-075 -->

## t-077 — Gen-2 7-h: The Paper Lantern Teahouse

<!-- note:begin t-077 -->
Canonical beat sheet: GEN2-WORLDS.md 7-h; new authored course, not a reused placeholder. 7-h The Paper Lantern Teahouse (Hush House, new, 4.5 min). Exit logic: shadows on the paper screens show the true layout, and sliding a screen redraws the rooms. Tea-kettle knights patrol. Mid: the tea room. Sub: the garden pavilion. Gear: in a room seen only in shadow. Normal exit only. Wildwater, "Shadow Play": she becomes a shadow walking along the screens. Test: a screen-sliding puzzle under a kettle's whistle timer. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

Build a scoped shadow-screen room and garden foundation with ordinary-input witnesses; inspect existing implementation first. Parallel with Bazaar review, no overlapping task claims.

KR #7449 head 1f6c1345 adds a separate 7-h course with eight shadow-screen rooms, tea checkpoint, garden, shadow Gear, X sliding and timed final exit. Ordinary input connected route witnesses for two heroines, including timer expiry and retry, registered in Maker CI. Partial only: knights, Shadow Play Wildwater/Pearl, full-length timing, art/device acceptance remain. Do not close until all authored beats verified; return ready after green merge.

KR #7449 merged 93eb4b3b; exact head 35957b59 all 17 checks success or skipped including Maker, TypeScript and Chromium. Shadow-screen room foundation, checkpoint, garden, Gear and timed final exit delivered. Remaining tea-kettle knights, Shadow Play/Pearl, full pacing and art/device. Return ready; partial only.

KR 013dd2b8 adds two reachable patrol balconies with existing tea-kettle knights, optional token ledges and real-input patrol witnesses alongside the existing connected screen replay. Partial scope only; Shadow Play/Pearl, pacing, art and device acceptance remain. No local execution; Maker CI required.

Kind Robots #7459 merged fb858b26 after all 15 latest-head checks completed green or skipped. Patrol balconies and actual-input tests landed. Shadow Play/Pearl, pacing, art and device acceptance remain.

KR 4dd89780 adds Shadow Play Wildwater in the Moonlit Veranda: three temporary shadow ledges, silhouette rendering with high-contrast fallback, Pearl registration and connected ordinary-input two-heroine replay through the reward and normal exit. Partial: pacing and original art/device evidence remain. No local execution claimed; Maker CI required.

KR #7470 merged bd8a5285a7a2ebbb7f2c67ef3bb607984cef617c; exact head c7b3f2487cdbb384bfb02e94bbed1455b2a7b499 all 16 checks completed success/skipped/neutral. Shadow Play and Pearl connected replay landed. Pacing and art/device acceptance remain; partial only.

2026-12-16 PT (scheduled Conductor agent session 20261216T2045Z-t077-pacing-k3q9): Pacing. kind_robots#7493 squash-merged via auto-merge as 0eafbec9b386e9c22e260cd5e105ac1d56f17249 from exact head b0a732e3; 15 checks succeeded (TypeScript, maker-contract incl. Gears, contract shards 1-4, Chromium cabinet, layout/viewport, Prettier) and one skipped. 7-h grows from eight 128-column rooms to twelve 256-column rooms with the sliding screen centred (TEAHOUSE_SCREEN_OFFSET 128), adding Parasol Cloakroom, Ink Brush Study, Lacquer Stair Hall and Incense Loft; the Tea Room checkpoint moves to room 5 of 12. Every room has 6-8 one-tile folding screens across both halves (MazeRoom.hops), each with an optional lacquer token shelf. Patrols, garden, Shadow Cabinet Gear and Shadow Play/Pearl keep their screen-relative layout, now looked up by room name. The kettle whistle scales 540 -> 900 ticks (measured expert crossing 713 ticks, about 3 s slack as before). Real-input connected replay for heroines 0 and 3: 229.8 s (was 101 s), 0 deaths, 52 screen hops, asserting 210-300 s and a tight whistle crossing. Measured first-clear time is that expert replay; the 270 s profile allows slower first clears. Remaining: original Teahouse art and phone/tablet/desktop device acceptance. Partial t-077, back to ready.

2026-12-17 PT (scheduled Conductor agent session 20261217T1705Z-t077-art-xwf5j8): Teahouse
art. ArtJobs 84076-84080 DONE; frame-reviewed from authenticated 480px thumbnails. KEEP
sliding screen 290367, garden pavilion 290368, shadow cabinet 290369 and whistle kettle
290370; REJECT paper halls 290366 (human silhouettes on the screens and a receding corridor
view), requeued as teahouse-paper-halls-r2 in the PAPER-LANTERN-TEAHOUSE ledger.
kind_robots#7581 (branch claude/youthful-faraday-xwf5j8, head 82946c63, squash auto-merge)
merged 2026-12-17T17:07:40Z as 32f07997; all required latest-head checks success. It adds
opt-in TEAHOUSE_DELIVERY_CANDIDATES: the painted screen replaces the code panel and slides
with it, the cabinet stands behind the hidden Gear (drawn before pickups), the kettle sits by
the final Whistling Screen, and the garden pavilion fades in over the Garden Pavilion room
only. Code drawing remains the fallback and in high contrast; collision and timers are
unchanged. verifyCabinetSavePlumberTeahouse passes locally (connected 229.82 s, 0 deaths,
heroines 0 and 3) with new keeper assertions. Remaining: review and wire the halls retry,
approved media delivery of the keepers (APPROVED_CURATED_ART_DELIVERY receipt), device
acceptance. Partial; back to ready.

KR c44bde76 pins reviewed paper halls retry 84082/290382 and uses it as the 7-h base plate behind the Garden Pavilion overlay. All five reviewed keepers registered; dedicated guarded delivery and original/installed three-width browser verification follows proven 7-2 workflow. CI pending, no production receipt yet. Close only on green merge and live installed hashes/device captures.

KR #7596 merged, all 16 exact-head workflows successful including gameplay. Prior connected replay 229.82s, zero deaths; all authored puzzle/secret beats accounted for. Main acceptance run 50166833179 succeeded after registry retry: five exact live installed SHA-256 receipts (84082/290382, 84077–84080/290367–290370) and 390/768/1440 original+installed canvas witnesses. Prior course gameplay and art acceptance scope complete; no public release or human approval inferred.
<!-- note:end t-077 -->

## t-079 — Gen-2 7-4: Laundry Line Leap

<!-- note:begin t-079 -->
Canonical beat sheet: GEN2-WORLDS.md 7-4; new authored course, not a reused placeholder. 7-4 Laundry Line Leap (level, new, chase plus auto-scroll, 4.5 min). Combine: the Umbrella Dragon's shadow chases her across laundry lines, and it snaps its canopy shut before each dive. Mid: a water-tower roof. Sub: a drying loft. Secret: the Gear hangs from a dive-cut line. Wildwater, "Washday Wind": the laundry inflates into floating sails. Test: three dive dodges on a single line. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
Rose Chapel obligation (recorded 2026-12-14 PT when t-067 closed, kind_robots#7337): 7-4 Laundry Line Leap must add switchBlocks: roseRails(...) spanning its chase gaps at the walking surface, gated by roseRailsPowered (ROSE_CHAPEL_CODE / ROSE_RAIL_NODES in savePlumberLevels.ts), with an ordinary-input witness that the rail carries her only after 6-c is cleared; verifyCabinetSavePlumberRoseChapel fails until this course is wired.
2026-12-16 PT (scheduled Conductor agent session 20261216T0655Z-t079-laundry-2z7d1t): first authored slice. kind_robots#7466 merged as 282e1f16 (squash auto-merge, head 2d150127, every latest-head check green including maker-contract). Map node 7-4 now plays a new node course LAUNDRY_LINE_LEAP (code 7-laundry); Gen-1 7-4 Market Clock Spire stays at 7-castle. Eleven tenement roofs on one walking row, a one-way laundry line three rows up over every gap (4-5 tile hops and 9-10 tile line-only gaps), Mid water-tower roof with checkpoint on the deck, Sub drying loft (sealed room above the roofs via a head-height chimney-ledge pipe, washing-line ledges, tokens, return pipe) and Rose rails across every gap at the walking surface gated by roseRailsPowered, which satisfies the Rose Chapel obligation; verifyCabinetSavePlumberRoseChapel now lists 7-4 as built. New verifyCabinetSavePlumberLaundryLine.test.ts: real-input map replays clear on the lines (heroine 3) and on powered rails (heroine 0), 41.53 s, 0 deaths, map return opens 7-castle; the widest gap carries her only with the 6-c clear; loft pipe round trip. Remaining: the Umbrella Dragon shadow chase with canopy-snap dive tell, forced scroll, Gear on a dive-cut line, Washday Wind sails and Pearl, the three-dives-on-one-line Test, connected 4.5 min timing, original art and device evidence. Partial t-079, back to ready.

KR 12a05f07 adds late-course forced scrolling, a closing-canopy telegraph, fixed dive target, timed impact and dodge, plus connected and isolated real-input witnesses. Original roof, Rose rails, checkpoint and drying loft retained. Remaining dive-cut Gear, Washday Wind/Pearl, three-dive Test on a single line, pacing and art/device acceptance. Maker CI required; partial only.

Reconciled kind_robots#7478, merged b43d938a1502f6a4dd6f0ee3e12d4fe374f3eab6 from exact head 3c894c68aee3541fec056c361e682b7e585ad18f; all 22 check runs completed success or skipped/neutral. Umbrella Dragon pursuit, closing-canopy warning, forced scroll and dodge regression landed. Partial only: dive-cut Gear, Washday Wind/Pearl, three-dive single-line Test, pacing, original art and device acceptance remain. Return ready for independent pickup.

2026-12-16 PT (scheduled Conductor agent session 20261217T0250Z-t079-dragon-): dive-cut Gear secret. kind_robots#7543 merged as c313bd66 (squash auto-merge, head 4eb33ab9; every latest-head check completed success or skipped, including maker-contract, TypeScript, contract shards 1-4 and verify). LAUNDRY.gearLine hangs the single Golden Gear from a non-solid washing line ten rows above the last roof, out of jump reach; an Umbrella Dragon dive struck under the line cuts it and the Gear drops onto the roof ahead of her. verifyCabinetSavePlumberLaundryLine adds real-input witnesses (jump cannot reach it, off-line dive leaves it, lure-dodge-collect with 0 deaths); connected clears unchanged at 41.68 s and leave the line intact. Remaining: Washday Wind sails and Pearl, the three-dives-on-one-line Test, connected 4.5 min pacing, original art and device evidence. Partial t-079, back to ready.

2026-12-16 PT (scheduled Conductor agent session 20261217T0350Z-t079-washday-k3): Wildwater "Washday Wind" and its Pearl. kind_robots#7544 merged as 3075de3d (squash auto-merge, head 3ebc017f; every latest-head check completed success or skipped, including maker-contract, TypeScript, contract shards 1-4 and verify). WildwaterDef.washdayWind adds bobbing, bouncy sail springs that fold on the Pearl or a death. LAUNDRY.washday puts the Wild Tap on roof 1 (col 63) and nine sails every 9 columns at row 16, from the first wide gap (col 76) to the third (col 148). The Pearl is at col 151, row 8, higher than any roof jump. The sails are code-drawn for now. verifyCabinetSavePlumberLaundryLine adds real-input witnesses: tap, a run-up jump, all 9 sails bounced, Pearl collected with 0 deaths, a roof jump peaks below the Pearl, and a death folds the sails. The connected clears are unchanged at 41.68 s. Remaining: the three-dives-on-one-line Test, connected 4.5 min pacing, original art (including the sails) and device evidence. Partial t-079, back to ready.

KR 67651d9a adds a final 24-tile raised laundry line beyond the forced-scroll escape, requires three consecutive on-line canopy dive dodges before the exit, resets incomplete progress on a hit or leaving the line, and shows a progress cue. Connected powered and unpowered replays now play the Test; negative witness checks that standing at the goal cannot bypass it and stepping off resets progress. Three-file scoped diff. Connector-only, local tests not run; Maker and TypeScript CI required. Partial: connected pacing, original art and device acceptance remain; return ready after green merge.

KR #7547 merged 4d1ad6690f8966a1145c2a5db5422186774d65a4 from exact head 719fa661c24fe4655b1cc60a3e4416f6389955ae; all 17 checks completed success or skipped, including Maker. Three-dive final Test delivered. Partial; remaining connected pacing, original art and device acceptance. Return ready.

KR 3cb1c311 adds eight roofs before the water tower and eight in the post-loft chase, 26 total gap crossings. Preserve Washday Wind coordinates, midpoint checkpoint, loft, Gear and three-dive final Test. Connected real-input routes assert at least 90 seconds, six dives, all lines crossed in the unpowered run, zero deaths and map return. Scoped two-file diff, connector-only, actual CI timing pending. Partial; art and device acceptance remain.

KR #7556 squash-merged as 7a697178af3d1540fea6a0522f4e9f81b694e2e3 from exact head 3cb1c3113f487cf3c7a231cc7adf33d5afac495c. All 16 check runs completed success or skipped, including maker-contract, TypeScript and Chromium; rooftop expansion and connected pacing regression landed. Partial: actual timing receipt, original art and device acceptance remain.

KR 3f570559 pins four visually reviewed Laundry Line Leap assets 84058–84061/290348–290351. Course-only rooftop and loft plates switch on the active sealed pipe chamber; decorative washing strips follow authored ledges, and keyed sails follow original bobbing spring geometry without modifying collision or cues. Provenance, course isolation and slot contracts added to the existing connected replay verifier. Partial, CI and delivery/device evidence pending.

KR #7599 merged, all 16 exact-head workflows successful including gameplay. #7556 gameplay run 50012799339 recorded both connected routes at 111.02s, zero deaths, Gear found; authored final Test and secret witnesses previously merged. Main acceptance run 50182090738 succeeded: four exact installed SHA-256 receipts 84058–84061/290348–290351 and original+installed browser witnesses at 390/768/1440. Prior course gameplay and art acceptance scope complete; no public release or human approval inferred.
<!-- note:end t-079 -->

## t-080 — Gen-2 7-castle: Market Clock Spire

<!-- note:begin t-080 -->
Canonical beat sheet: GEN2-WORLDS.md 7-castle; extend Gen-1 spine 7-4 without confusing it with node ID 7-castle. 7-castle Market Clock Spire (castle, Gen-1 7-4, 6 min). Mid: the clock face. Secret: the Gear is on a pendulum. Wildwater, "Hands Move": the clock hands become platforms that turn in real time. Boss The Umbrella Dragon: it snaps its canopy shut right before it dives. In phase two it rains from above. In phase three it fights in the bell cage. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

KR bf0ad3f2 adds the moving pendulum Gear within the existing clock chamber, an additional midcourse checkpoint, and localized controller-input regression in Maker CI. Inherited normal route and boss retained. Partial only: Hands Move/Pearl, Umbrella Dragon phase and finale upgrades, full connected timing, art and devices remain. No local execution claimed; return ready after green merge.

Kind Robots #7465 merged 58ede28c after all 16 latest-head checks completed success or skipped. Pendulum Gear and mid-course checkpoint landed with ordinary-input regression. Hands Move/Pearl, boss phases, full pacing, art and device acceptance remain.

KR 07458caa adds Hands Move at the existing 7-4 clock face: two differently paced rotating hand-tip decks, an ordinary-input tap and boarding route to a high Pearl, and platform removal on Pearl or death. Preserve existing pendulum Gear, normal route and boss. Localized real-input regression covers activation, riding, height and Pearl, plus no-hand and death cleanup witnesses. Scoped three-file diff; connector-only, no local execution. Maker and TypeScript CI pending. Partial: phase-three boss, connected pacing and art/device acceptance remain; return ready after green merge.

KR #7553 merged 10e3a6519d3aa3d18eecc87c314f15dc2c2dc961 from exact head 37b0fe8da852eb2e19538cff1aed7cc48a3f6b45; all 16 checks completed success or skipped. Maker log confirms Hands Move minute hand to Pearl in 3.28s without deaths; ordinary-jump and death cleanup witnesses pass. Partial: three-phase boss, connected pacing, art and device acceptance remain. Return ready.

KR b87a2f51 preserves first canopy dive, adds overhead telegraphed rain volleys with recover window in phase two and faster bounded bell cage dives in phase three. Phase-specific HUD cues and pilot response; isolated real-input arena witness enters through gate, defeats all three phases and clears with no deaths. Scoped two-file diff; CI pending, no local execution. Partial: full connected timing, reviewed original art delivery and device acceptance remain. Return ready after green merge.

KR #7559 merged 15720bfdb2ff2e8efec4f4a23d9d69e7bd1cd437 from exact head 792b1d5ca28a9b163d8c5fdefad864c48a063d79. All 17 check runs completed success or skipped, including maker-contract, TypeScript and Chromium. Three-phase boss delivered; connected pacing, original art and device acceptance remain. Partial; return ready.

KR 018da714 inserts a 1568-column bell gallery of fourteen varied stepped bays before the arena, preserving the original clock chamber, pendulum Gear and approach checkpoints. Adds two-heroine map-to-map replay, boss clear, world interlude, next-world unlock and 195-330s pacing assertions. No local execution; CI timing pending. Partial: original art and device acceptance remain.

KR #7570 merged 7914e9d28513e9af10cd651ebe315664f36f4a3e from exact head e251211e43f0ae86909074adf8e8bf5cee99df3a; all 16 checks completed success or skipped. Maker log confirms heroines 0 and 3 each cleared the connected castle in 226.77 s, zero deaths, with normal exit, interlude, next-world unlock and save. Partial: original art and device evidence remain. Return ready.

KR fd668f45 pins all four visually reviewed Clock Spire originals 84062–84065/290352–290355. Clock chamber and locked boss arena use reviewed plates; minute and hour sprites rotate about the code-owned pivot and preserve the original horizontal landing decks. Adds geometry/provenance contracts and guarded original/installed three-width cabinet witness. CI and live receipts pending; close only after green merge and delivery verification.

KR #7606 merged, all 16 exact-head workflows successful including gameplay. #7570 recorded two connected castle clears 226.77s, zero deaths, boss, normal exit/interlude/next-world unlock/save. Main acceptance run 50186070828 succeeded: four exact installed SHA-256 receipts 84062–84065/290352–290355 and original+installed browser witnesses at 390/768/1440. Prior course gameplay and art acceptance scope complete; no public release or human approval inferred.
<!-- note:end t-080 -->

## t-076 — Gen-2 7-3: Midnight Plumbing Bazaar

<!-- note:begin t-076 -->
Canonical beat sheet: GEN2-WORLDS.md 7-3; extend Gen-1 spine 7-3 without confusing it with node ID 7-3. 7-3 Midnight Plumbing Bazaar (level, Gen-1 7-3, 5 min). Three-way trade: at the pennant, three vendors each sell a route. The high road costs her current power, the middle road costs Gurgle (he waits at the node), and the low road costs a heart. Secret (⇢ sky-5): refuse all three. A fourth route through the drain grate under the stalls leads to the Bypass Valve on the water tower. Sub: each route is its own room chain. Gear: on the middle route. Wildwater, "Market Folds Up": the stalls fold into one tall tower. Test: whichever route she chose, each ends in its own beat. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

Kind Robots 98733f57 adds the separate drain grate and sealed water tower with four ascending decks, relocates the Bypass Valve from the existing Gear room, retains the normal route, and adds two-heroine localized real-input secret witnesses to maker CI. Partial only: vendor choices and costs, middle-route Gear and all room chains, Market Folds Up, connected timing, art and device acceptance remain. No local execution claimed.

Kind Robots #7366 merged as 83734710; all 19 latest-head checks successful or skipped. Drain and water tower secret delivered. Vendor costs and route chains, middle Gear, Market Folds Up, timing and art/device evidence remain.

Audit existing 7-3 and deliver a scoped vendor-cost and route-chain slice; retain drain secret and normal route. No duplicate art requests. Return ready for remaining acceptance.

KR #7448 head 5fcaa2bd adds the three pennant vendors with distinct initial sealed route rooms, power/Gurgle/heart costs, re-entry without double charge, companion waiting, middle-road Gear, and actual controller-input witnesses. Existing drain and ordinary spine retained. Scoped partial only: full room chains, refusal exit routing, Market Folds Up, timing, art/device acceptance remain. Maker and TypeScript CI must pass before merge; return ready afterward.

KR #7448 merged 971f891e; exact head 9edbd7df all 17 checks success or skipped including Maker, TypeScript and Chromium. Vendor costs, initial sealed rooms, middle Gear and companion waiting delivered. Remaining full room chains, refusal/drain integration, Market Folds Up, timing and art/device. Return ready; partial only.

KR 208e7436 adds a second sealed chamber to each paid road, with roof climb, stair hops and stall hurdles, reversible room portals and distinct exit heights. Extends the real-input vendor witness through all three chains and backtracking without a second charge. Partial: refusal route integration, Market Folds Up/Pearl, connected pacing and art/device evidence remain. Maker CI required; return ready after merge.

KR #7468 merged d277e4e6a044b4aed19041a807b10bc0071f84b7; latest head 273e533814f24888d59704bfca7a8264634a02a8 all 16 checks completed green or skipped. Three distinct room chains and input tests landed. Refusal route integration, Market Folds Up/Pearl, full timing and art/device acceptance remain. Partial only.

2026-12-16 PT (scheduled Conductor agent session 20261216T1450Z-t076-folds-):
kind_robots#7488 (branch claude/youthful-faraday-09agkk, head 1e987e47, squash auto-
merge enrolled) adds the Market Folds Up Wildwater and Pearl. A Wild Tap on the street
past the pennant (205,16) folds the stalls into one striped tower
(WildwaterDef.marketFolds, cols 207-218, rows 4-15) whose four zigzag Wildwater-only
awnings (rows 13/10/7/4) climb to the Pearl on the crown (214,4); the ordinary street,
drain secret and three paid roads are unchanged. Real-input witnesses in
verifyCabinetSavePlumberBazaar for heroines 0 and 3: awnings are air before the tap,
then tap, four awning jumps, Pearl taken in 4.23 s, awnings retract, zero deaths.
Locally Bazaar, Wildwater, MovementReplay, Overworld, Art, FrontPage, LaundryLine and
Teahouse pass; Preview needs the missing yaml package and verifySavePlumberLevels fails
identically on unmodified main (1-3 autopilot). Remaining: refusal route integration,
connected full-course timing, original art and device acceptance. Partial; return to
ready after merge.

kind_robots#7488 squash-merged 2026-12-16T15:08:00Z as 05cec9e6 from head 1e987e47; all
latest-head checks completed success or skipped, including maker-contract, TypeScript,
contract shards 1-4 and Changed-file Prettier. Market Folds Up Wildwater and Pearl
delivered. Remaining: refusal route integration, connected full-course timing, original
art and device acceptance. Partial; back to ready.

2026-12-16 PT (scheduled Conductor agent session 20261216T1845Z-t076-refusal-znspd3):
kind_robots#7491 (branch claude/youthful-faraday-znspd3, head dc746e11, squash auto-merge)
merged 2026-12-16T19:05:28Z as 4d897454; all latest-head checks success or skipped, incl.
maker-contract, TypeScript, contract shards 1-4 and Changed-file Prettier. Refusal route
integration: once she pays any vendor this visit, the drain grate (278,16) stays shut
(warn cue, no entry, no cost) and reads GRATE SHUT; unpaid it reads REFUSED ALL. The drain
witness now starts at the last vendor, buys nothing, reaches the grate via the predictive
pilot's button frames and climbs the tower with real input to the Bypass Valve in
16.03 s, 0 deaths, heroines 0 and 3. A new witness pays each road, returns and proves the
grate stays shut; it fails with the guard removed. Locally Bazaar, Gears
--secret-exits-only, MovementReplay and Overworld pass. Remaining: connected full-course
timing, original art and device acceptance. Partial; back to ready.
2026-12-17 PT (scheduled Conductor agent session 20261217T0450Z-t076-connected-wq8):
connected full-course timing. Measured the unmodified connected ordinary-input route at
46.23 s, far below the 5 min profile. kind_robots#7549 (branch
claude/youthful-faraday-wjq8w0, head 0f5b8cde) prepends Lantern Row, a 1344-column
night-market approach: fourteen 96-column bays of varied stall-roof heights, every step
a mandatory jump of 3 rows or less, awning token ledges, sign-mounted tea-kettle knights
and two recovery flags (bays 4, 9). Every later 7-3 coordinate is offset by
BAZAAR_SPINE, so drain, roads, finales and Market Folds Up witnesses are unchanged.
verifyCabinetSavePlumberBazaar adds lane assertions and a connected map-to-map replay
for heroines 3 and 0: 175.35 s, 0 deaths, Lantern Row left at 128.93 s, pennant at
145.22 s, normal clear, map return, 7-h reachable, save records 7-3 (asserts 140-300 s,
the 7-2 window). Locally Bazaar, MovementReplay, Overworld, LaundryLine, Pagoda,
Teahouse and FrontPage pass; verifySavePlumberLevels fails identically on unmodified
main (1-3 autopilot). Remaining: original Lantern Row/Bazaar art and device acceptance.
kind_robots#7549 squash-merged as c22fb412 from head e0b2ca99; all latest-head checks success or skipped (maker-contract after a Gears seed-budget fix giving 7-3 the 7-2 300 s seed). Partial t-076, back to ready.

Conductor branch worker/save-the-plumber-t076-art-review-87c2, commit 3e60d748789b3b8fa35e597ebcfe590f1413effa: visually reviewed actual public replacement images 290383 and 290416; both KEEP. Ledger records exact reviewed IDs. Partial: four accepted Bazaar originals still need runtime integration, delivery and installed device verification. Return ready after green merge.

Conductor PR #9079 merged after all three head workflows succeeded. All four Bazaar source artworks passed review. Remaining runtime wiring, guarded originals installation and actual device receipts.

Wire four exact approved Bazaar originals into existing visual-only slots, preserve code-owned paths and cues, then hand off for checks and guarded delivery.

Kind Robots branch worker/save-the-plumber-t076-runtime-4a9c head e81d70059f09fba52e7448d87f587f79fe1ab189: pins all four approved Bazaar source IDs, renders Lantern Row backdrop, individual stall strips, unpaid drain and folded awnings, with no gameplay geometry or cue changes. Existing guarded fetch and installed verifier accept bazaar batch. All four TS files parsed locally with Node type stripping and MJS syntax check passed; full CI, installation and device receipts pending. Partial, return ready after green merge.

Kind Robots #7661 squash-merged as ef4266522f0897fcfd5e76fecefe03597b0dd37e from e81d70059f09fba52e7448d87f587f79fe1ab189. All four exact-head workflows success; TypeScript, schema, format and contract verifiers green. All four original art slots wired, existing guarded scripts extended. Remaining real installed-original receipt and crop/device visual inspection; partial only.

Reuse the existing main-only installed-art workflow and cabinet fixture for Bazaar, with explicit manual batch selection, without adding a workflow or PR gate. Prepare source, live receipt and three-device evidence; retain existing approval and conflict guards.

Kind Robots branch worker/save-the-plumber-t076-device-8f11 head c9b9212051b6968e1973819843923bd649eeb234 reuses existing clock-spire cabinet workflow for Bazaar, retains clock-spire manual selection, preserves all main-only credential and curated non-overwriting gates. Existing browser fixture witnesses all four rendered Bazaar images and vendor, refusal and Wildwater labels at three widths. Existing receipt harness exercises bazaar batch. YAML and JS/TS syntax parsed locally, same main-only conditions verified. No new workflow or gate step; awaiting real CI and main original/install receipts. Partial until verified.

Kind Robots #7667 merged as cd785577c9539f8522633bb3a12641ae5d47ac0d. Existing cabinet verification reused, all five latest-head workflows green including synthetic browser acceptance. Trusted main original and installed evidence pending; do not close until receipt verified. Partial.

2026-12-19 PT (thread session, Silas-directed close): acceptance verified on Kind Robots
main cd785577 (#7667). Main run 50475735209, World 7 installed-art cabinet acceptance
with the bazaar batch, succeeded: the four approved originals 84098/290383,
84067/290357, 84099/290416 and 84069/290359 were read from the art queue; the live
registry reports all four already-delivered, installed sha256 44374bdf, 33edff18,
e50debae and b138dd49; original and installed art were each drawn at 390x844, 768x1024
and 1440x900 with the MID GURGLE, REFUSED ALL and MARKET FOLDS UP cues asserted, canvas
inside the viewport and zero page errors. Twelve PNG captures are in artifact
17304598892. Silas confirmed the production install and all three device checks the same
day. Earlier evidence stands: connected map-to-map replay 175.35 s, 0 deaths (#7549);
source images visually reviewed KEEP 2026-12-17/18 in art/MIDNIGHT-PLUMBING-BAZAAR.yaml.
This session could not open the artifact PNGs because its network blocks the artifact
storage host, so the capture images themselves were not viewed here. All authored beats,
art and device evidence accounted for; done.
<!-- note:end t-076 -->

## t-078 — Gen-2 7-f: Pagoda Keep

<!-- note:begin t-078 -->
Canonical beat sheet: GEN2-WORLDS.md 7-f; new authored course, not a reused placeholder. 7-f Pagoda Keep (fortress, new, 5 min). Tiered floors with kettle steam vents. Mid: the third tier. Sub: a bell loft. Secret: the Gear is on the eaves outside. Wildwater, "Steeping": the keep fills with rising tea and floating cups become boats. Mid-boss Sir Steepwell: he whistles before he lunges, and she strikes when the steam stops. In phase two he boils over the floor. Test: steam-timed tiers. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

KR df464895 authors a standalone five-tier Pagoda Keep approach with staggered steam vents, third-tier checkpoint, eaves Gear and a real-input route test registered in Maker CI. Temporary custom fixture finish intentionally not wired into campaign; Sir Steepwell, bell loft, Steeping/Pearl, final Test, full pacing, art and devices remain. Partial only, return ready after green merge.

KR #7460 merged 6de3987c75527df6b5925887aa714270c1354e46; latest head 41201865a223d06d63450d63ddec86e8fb7c250e all 16 checks completed green or skipped. Approach tiers and eaves Gear delivered. Sir Steepwell, bell loft, Steeping/Pearl, final Test, connected pacing, art and device remain. Partial only.

KR f2f656bb extends the tested Pagoda approach with a separate Sir Steepwell encounter fixture, named taunts, audible whistle before lunge, phase-two boiling vents, clear strike window and localized input regression. Uses existing dive/recovery/stomp boss machinery; no map registration yet because bell loft, Steeping, post-boss Test, connected victory/timing and original art/device acceptance remain. Maker CI required; partial only.

KR #7475 merged 296f3421; latest head da81cd43 all 18 checks completed green or skipped. Sir Steepwell arena, whistle lunge, boiling floor and phase tests delivered. Remaining bell loft, Steeping/Pearl, post-boss Test, campaign registration, connected victory/timing and art/device acceptance. Partial only.

KR #7489 merged 2af65940 (head 0f848387; all 16 latest-head checks success/skipped incl.
maker-contract). Adds the bell loft Sub: rope ladder (col 181) from the fifth tier into
a roofed loft (row 7, cols 179-188) holding a heart before Sir Steepwell and three
tokens; its open right end drops back onto the tier. Real-input witness grabs the rope,
climbs, takes heart and tokens and drops back with 0 deaths; approach clear 29.2 s.
Remaining: Steeping Wildwater/Pearl, post-boss steam Test, campaign registration,
connected victory/timing, art/device acceptance. Partial; back to ready.

2026-12-16 PT (scheduled Conductor agent session 20261216T1745Z-t078-steeping-int3ju):
kind_robots#7490 (branch claude/youthful-faraday-int3ju, head 5f244877, squash auto-merge)
merged 2026-12-16T18:02:15Z as 673efd4d. All latest-head checks completed success or
skipped, including maker-contract, TypeScript and contract shards 1-4. It adds the Steeping
Wildwater and Pearl: a Wild Tap on the third tier past its kettle (102,17) fills the bay at
cols 104-118 with rising tea (new WildwaterDef.steeping, 240 ticks, tier floor to row 5).
Two floating cups (platform kind 'cup', cols 105/112) ride the surface as boats, and the
Pearl sits over the far cup at (113,4). The tea drains on the Pearl or a death.
Real-input witnesses for heroines 0 and 3: tap, board, ride twelve rows, hop cups, Pearl in
5.82 s, drop back to the tier, 0 deaths. Approach clear is unchanged at 29.2 s. Remaining:
post-boss steam Test, campaign registration, connected victory/timing, original art and
device acceptance. Partial; back to ready.

2026-12-16 PT (scheduled Conductor agent session 20261216T1945Z-t078-steamtest-pm3u):
kind_robots#7492 (branch claude/youthful-faraday-pm3uox, head dc50efcb) squash auto-merged
2026-12-16T20:07:29Z as 56361297; all 17 latest-head checks success or skipped, including
maker-contract, TypeScript and contract shards 1-4. It adds the post-boss Test, "steam-timed tiers". On 7-f, Sir Steepwell's defeat now
opens the arena's east wall (openSteepwellWall, steepwellOpen frees the arena camera) instead
of clearing the stage. PAGODA_STEAM_TEST has four rising tiers (floors 13/12/11/10, cols
244-291), each with a kettle vent on the tread. The top tier pairs vents 278/282, whose
shared 92-tick quiet spell is the only way across. Then the goal is at col 288.
Real-input witnesses for heroines 0 and 3: beat Sir Steepwell from the arena gate in
14.75 s (dodge each whistle lunge, stomp in the recover window), wall opens, cross all four
tiers in their quiet spells and clear in 11.37 s, 0 deaths. A negative witness shows that
walking into the steaming top pair costs a heart. Approach (29.2 s) and Steeping Pearl
(5.82 s) are unchanged. Remaining: campaign registration, connected approach-boss-Test
victory and timing, original art and device acceptance. Partial; back to ready.

KR 7d342fa4 connects Pagoda Keep as the playable fortress at 7-f, registers Gear and Pearl, constrains the encounter camera and boss bounds, and adds a connected controller-input map-to-map test for two heroines. CI not run locally; Maker and TypeScript CI required. Partial scope: pacing expansion, original art and device acceptance remain. Return ready after green merge.

Kind Robots #7520 merged 68d004c78e66d31807199596adbe93994fc7a93f from exact head 7d7a18d8a9a44456f1704b2cff2699280bf7fba8. All 17 checks completed success or skipped, including maker-contract, TypeScript, Chromium and contract shards. Campaign registration, connected replay and next-node unlock delivered. Partial: pacing expansion, original art and device acceptance remain. Return ready.

KR c8a410f1 expands the five Pagoda approach tiers from 200 to 560 columns with 15 additional timed kettle crossings and 10 three-tile rooftop gaps. Remaps existing eaves, bell loft, tea bay and boss/Test coordinates; preserves mechanics. Both connected and isolated input witnesses exercise annex crossings and assert no damage/deaths. Scoped two-file diff; connector-only, CI timing and route verification pending. Partial; return ready after green merge for timing adjustment if needed, original art and device acceptance.

KR #7539 merged 8e3d4754fee7bd0bf2cde39a39c0e3900ea36160 from exact head c29b23f4a89227c29f8bb5203f321519524baa8d after all 15 check runs completed success or skipped. Maker log confirms 99.2 s approach and both connected heroine clears at 127.38 s, zero deaths, including Sir Steepwell and steam Test. Medium-course pacing now measured; original art and device acceptance remain. Partial, return ready.

Conductor da3ad5bd adds a credential-free public-only exact-ID evidence retrieval workflow for all 19 unreviewed World 7 frames, including six Pagoda Keep images. Original image PNGs and contact sheets returned as short-retention Actions artifacts. No creative verdict or production mutation until the pixels are actually inspected.

Acceptance reconciliation: Conductor #9029 merged; actual 19-frame World 7 review retained 15 and requested four replacements, including two Pagoda corrections. KR #7539 already merged with recorded 127.38s connected clear. Pagoda runtime art integration, replacement review, non-overwriting delivery and installed three-width captures remain; partial, return ready. No gameplay or production acceptance inferred.

Conductor branch worker/save-the-plumber-t078-art-review-cc3b, commit b89aa6dd3cd0cc710ccc4ce0a579b904ca9326e3: inspected exact live public replacements, KEEP tiers 290417, REJECT whistle 290418 against 290364 idle (shield swaps sides, style and stance change). Ledger requests one masked source-preserving steam edit from 290364 using Kontext. No job receipt claimed. Partial: runtime integration, render review, guarded delivery and installed device verification remain. Return ready after green merge.

Conductor PR #9080 merged after fixed art preflight and all three exact-head workflows succeeded. Skyline accepted; source-preserving masked whistle edit queued by merged ledger, job/render not yet verified. Five accepted originals remain to wire and deliver; validate whistle replacement before closing and keep procedural whistle cue.

Integrate five reviewed Pagoda originals without changing steam, boss, loft, or cup mechanics. Keep procedural whistle and existing cues; guarded delivery and live device review remain separate.

Kind Robots branch worker/save-the-plumber-t078-runtime-93d1 head efcb6d990ffefaa9da2fcedd4f8dd65599e68e20 pins five exact reviewed Pagoda keepers and uses skyline, loft interior, vent, cup deck and Steepwell idle in visual-only render paths. Code-owned rim, steam phases, cues, boss and gameplay untouched; procedural whistle cue until matching render arrives. Existing fetch and installed audit scripts accept pagoda batch. TS syntax parse and MJS check pass, pure registry verified exact five pairs and rejects unknown whistle/duplicates. CI, production installation and live screenshots pending. Partial, return ready.

Kind Robots #7666 merged as 2d3f179747a4051820d69a3bfecaa6311495a488. All five reviewed originals now wired; exact-head four workflows green. Remaining replacement whistle render, guarded delivery and installed device verification. Partial.

2026-12-19 PT: Conductor #9093 merged 40ea3810 (pins the eight earlier Pagoda subjects to krea2; the kontext lane had made every auto-art-generate run since #9080 fail on pagoda-keep-tiers and kept the whistle edit unsubmitted). Masked whistle edit pagoda-sir-steepwell-whistle-r3 submitted as ArtJob 84340, RUNNING at last ledger refresh. KR #7672 merged 64c94718 (pagoda batch in the existing World 7 cabinet workflow, now its default). Main run 50477547818 all steps success: five exact originals 290417/290361/290362/290363/290364 fetched, delivered non-overwriting and served with matching sha256; all five drawn in the cabinet from installed bytes at 390x844, 768x1024 and 1440x900, no console errors; captures in artifact plumber-pagoda-cabinet. Served images visually checked live. Remaining: review ArtJob 84340 against idle 290364, and if KEEP wire it as the whistle tell and deliver it with the same workflow; procedural whistle cue stays until then. Partial; return ready.

2026-12-19 PT (thread session, Silas-directed close, his words: "Close now"): masked whistle
edit ArtJob 84340 / ArtImage 290561 rendered and was reviewed REJECT (Conductor #9103: hard
mask seam on the steam puff, white matte frame), so it was not installed. Silas chose to close
with the five installed originals and the existing procedural whistle cue instead of a retry.
Install evidence stands from KR #7672 and main run 50477547818 (five originals delivered,
served sha256 matching, drawn at 390x844, 768x1024 and 1440x900). Connected replay 127.38 s,
0 deaths (#7539). Done.
<!-- note:end t-078 -->

## t-081 — Gen-2 Night Market Rooftops: world integration and acceptance

<!-- note:begin t-081 -->
Verify every Night Market Rooftops course task and the full connected map; finish hub nodes 7-s Lantern Stall, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Record actual full-world timing, deterministic replays, phone/tablet/desktop captures and art delivery receipts; no human approval gate.
2026-12-19 PT (thread session, Silas-directed World 7 acceptance): KR #7673 squash- merged f446e65c from head 39addd10 after all latest-head checks succeeded (TypeScript, Contract verifiers, Changed-file Prettier, verify). It finishes the 7-s Lantern Stall (barter the next tool-roll item or pay tokens; Bellows vial, Sailwing vial, Spare Heart; the repaired Umbrella Dragon keeps the stall with its own lines after 7-castle) and fixes two demonstrated World 7 regressions found by the connected pass: Laundry Line Leap (7-laundry) was missing from the Gear and Wildwater course lists, so its Gear and Pearl were dropped on save; and after the Bazaar refusal secret, Up from 7-3 chose the sky-5 warp and no direction reached 7-h, so the 7-3 to sky-5 warp now leaves downward with the sky-5 heading unchanged. Acceptance used the accepted per-course input drivers removed in KR #7616, restored only in an unmerged scratch run (no new permanent test infrastructure): all seven per-course witnesses still pass on main; scratch CI run 50480475105 (draft KR #7674, closed unmerged) recorded the connected saved World 7 adventure from the trailhead with real input and a reload after every course: 7-1 79.22 s, 7-2 169.33 s, 7-3 174.50 s, 7-h 167.67 s, 7-f 142.42 s, 7-4 111.37 s, 7-castle 225.98 s, total 1070.49 s (17m 50s), zero deaths, identical on a second run, WORLD 7 CLEAR! interlude, World 8 trailhead and 8-1 open, cloud save valid. Alternate road: stall purchase and barter persist across reload, Bazaar refusal earns the secret and opens sky-5 without completing 7-3, every World 7 path walkable both ways when fully unlocked, Umbrella Dragon hosts after the castle. All seven World 7 Gears and Pearls round-trip through the save; completion 7/7 courses, 7 Gears, 1/1 secret. Same run captured the real cabinet at 390x844, 768x1024 and 1440x900: World 7 map after the secret and after the castle, Lantern Stall before (Lantern Keeper) and after (DRAGON line) the castle, canvas inside the viewport, zero page errors; artifact 17306364041 (images not viewed in this session; artifact host blocked). Per-course installed-art three-width receipts: 7-1 artifact plumber-neon-tiles-cabinet, 7-2 run 50144955522, 7-3 run 50475735209, 7-h run 50166833179, 7-f run 50477547818, 7-4 run 50182090738, 7-castle run 50186070828. World 7 map plate and motion loop ship in public/save-the-plumber/maps/world-7.*. Production deploy of f446e65c is Silas's manual container update. Integration acceptance complete; t-081 stays waiting only on dependency t-078 (replacement whistle ArtJob 84340 review and install, owned by the t-078 thread). Close t-081 and World 7 as soon as t-078 closes; no further t-081 work.
2026-12-19 PT (thread session, Silas-directed close): t-078 Pagoda Keep closed by Conductor #9104 with the built-in procedural whistle cue (Silas chose to close now after the replacement whistle art failed review, #9103), so every World 7 dependency (t-074 to t-080, t-021) is done. World 7 integration acceptance recorded above stands with no further work: KR #7673 merged f446e65c, connected World 7 replay 1070.49 s with zero deaths, alternate road, saves, World 8 unlock and three-size map and Lantern Stall captures (run 50480475105). Production deploy of f446e65c is Silas's manual container update. World 7 Night Market Rooftops complete; done.
<!-- note:end t-081 -->

## t-082 — Gen-2 8-1: Reservoir Assault

<!-- note:begin t-082 -->
Canonical beat sheet: GEN2-WORLDS.md 8-1; extend Gen-1 spine 8-1 without confusing it with node ID 8-1. 8-1 Reservoir Assault (level, Gen-1 8-1, 5 min). Test currents: Gurgle, the Tidecoat and Cobalt dams, a W2 remix. Mid: the intake grille. Sub: a pump gallery. Secret: the Gear is in the current of a turbine intake. Wildwater, "Reservoir Empties": the basin drains, leaving a canyon of beached machinery. Test: a crossing of three currents. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

KR bfb80efe converts the existing 21-column pit beneath the stepping stones into an optional three-current Tidecoat route with a solid bed and suit pickup. Existing main-route stepping stones and Cobalt chapel block stay in place. Localized two-heroine regression covers current direction and input crossing. Connector-only; CI pending. Partial t-082; pump gallery, Gurgle, turbine Gear, Wildwater/Pearl, connected Test and pacing, art/device evidence remain.

KR #7562 merged e210ff1f6845c7372ce3e8cd1e17ec73b6b74b65 from exact head 7341d79408a88fb63070c662a48f5c6e9d58a62c. All 16 check runs completed success or skipped, including maker-contract, TypeScript and Chromium. Three-current swimming channel delivered; Cobalt dam contract preserved. Gurgle, gallery, turbine Gear, Wildwater, connected pacing and art/device acceptance remain. Partial; return ready.

KR 33b3bab2 reuses the existing Wildwater drain for Reservoir Empties: Tidecoat-gated tap, two dry ledges, Pearl on the basin bed, refill on Pearl or death. Localized controller-input activation and dry-bed walking witnesses for two heroines. CI pending; no local execution. Partial: Gurgle, pump gallery, turbine Gear, full connected Test/pacing and art/device evidence remain.

KR #7572 squash-merged as 56792de1829af3f53a4bd3a7ab95da24573f6681 from exact head 33b3bab25cb59d3b7e1cb53281e6305621b36173. All 15 check runs completed success or skipped including TypeScript, Maker and Chromium. Reservoir Empties delivered; individual Tidecoat test output not located in Maker log, so confirm dedicated test registration/execution. Gurgle, pump gallery, turbine Gear, connected pacing and art/device evidence remain. Partial; return ready.

KR 6245f943 registers the existing Tidecoat test in the Maker workflow paths and execution steps. Prior Maker green did not execute the dedicated Reservoir drain/current witness. Partial scope only: require actual CI result before claiming verification; pump gallery, Gurgle, turbine Gear, connected Test/pacing, art and devices remain.

KR #7585 merged 5d3ed0afe83a35db50abf669d1e8a0777b81ab58 from exact head 6245f9431f4d5d41fc8df2950c745ee12c0a42eb; all 14 latest-head check runs completed success or skipped. The maker-contract log now runs verifyCabinetSavePlumberTidecoat.test.ts and prints "Tidecoat: eight heroines and both pilots passed" and "Reservoir Empties: drain, Pearl and refill", so the dedicated Tidecoat witness is registered and executing. Partial: pump gallery, Gurgle, turbine Gear, connected Test/pacing, art and device evidence remain. Reconciled by scheduled reviewer session 20261217T2143Z-conductor-reviewer-6x25n4 (claim expired). Return ready.

2026-12-17 PT (scheduled Conductor agent session 20261218T0345Z-t082-turbine-m4pw4f):
kind_robots#7624 squash-merged as 2ea4a7cb from head 350b6ea6; every latest-head lean-
gate check passed (TypeScript, Contract verifiers, verify, Changed-file Prettier,
GitGuardian). The turbine intake secret is in: a 12-column tunnel off the basin floor
(cols 120-131, rows 20-22) is flooded and runs an eastward 2.2 current. The single
Golden Gear sits at (130,21); the old sky-room Gear spot is now a water heart. Local-
only checks, nothing committed per the KR lean-CI rules (#7614/#7616): the restored
Tidecoat/Reservoir Empties verifier passes, and a real-input witness ran for heroines
0/3/5 (Tidecoat, dive right+down, Gear in 1.22 s, current carries her east, swims back
out in 5.30 s, 0 deaths). The KR gameplay replay harness and Gears reachability test no
longer run in CI; device/playthrough QA is the human playtest per KR docs/ci-test-
lifecycle.md. Remaining: pump gallery, Gurgle, intake grille midpoint, connected
Test/pacing, art. Partial; back to ready.

2026-12-19 PT (thread session 20261219T192500Z-t082-reservoir-thread): kind_robots#7683
squash-merged as e4501694 from head 78dc66a2 (TypeScript, Contract verifiers, verify,
Changed-file Prettier, GitGuardian green). 8-1 now runs 1,607 columns past the unchanged
inherited spine (old goal removed): a seven-bay dam walk with a recovery flag, the Gurgle
locks (W2 Tideglass remix: rain barrel and flag, three lock pools behind tall weirs against
a westward current, launch plus spout hop each; pilot-only ledges for the attract and
clear-time pilot), the intake grille midpoint flag, the pump gallery Sub (pipe door into a
sealed gallery of five pumping plungers, tokens over each crest, water heart bracket, pipe
back out), a three-bay dam crest, and the Test: a west-bank flag and Tidecoat booth, then a
flooded channel running -1.6, +1.2 and -2.2 with two 4-c Cobalt rests in the last current.
Local real-input evidence (tsx, nothing committed per lean CI): clear-time pilot 160.4 s, 0
deaths; connected map-to-map replay with a Gurgle driver, all eight heroines, 165.42 s, 0
deaths, normal exit, 8-1 saved; lock flag 109.5 s, grille 119.3 s, Test 152.7-162.1 s.
Witnesses: no swimmer drowns in the first lock and restarts at the lock flag with Gurgle
parked, then clears; Tidecoat without Gurgle stalls at the first weir; pump gallery in, rides
the plungers, 12 tokens, heart bracket, back out, clear; Tidecoat-only crossing of all three
currents; resting swimmer carried back by the -2.2 current; no swimmer drowns in the
channel, respawns at the bank flag, takes the booth Tidecoat and crosses; Cobalt rests solid
on a 4-c file; turbine Gear in 2.07 s, connected clear with Gear 170.85 s, Gear saved;
pre-#7616 Tidecoat/Reservoir Empties verifier passes. Art requested in RESERVOIR-ASSAULT.yaml
(Conductor #9108: dam walk, intake grille, pump gallery, beached machinery). Remaining:
render review, runtime wiring, guarded install, device captures. Partial.

2026-12-20 PT (thread session 20261219T192500Z-t082-reservoir-thread): CLOSED. Live KR now
runs an image that includes kind_robots#7690 (sha-2f26c97). KR run 50563392993
(save-plumber-clock-spire-cabinet, batch reservoir, head 256660cb) passed every step:
originals 84451/290631, 84452/290632, 84453/290633, 84454/290634 drawn at 390x844,
768x1024 and 1440x900 (4 assets each); preflight against the deployed registry
(would-write x4); guarded install; installed sha256 dam walk c8517a79..., intake grille
7131693c..., pump gallery 6861ea64..., beached machinery 906fbb78...; installed art drawn
at all three sizes (4 assets each). Captures: artifact 17339664110 (plumber-reservoir-cabinet).
Gameplay from kind_robots#7683 (local real-input evidence, nothing committed): clear-time
pilot 160.4 s, connected replay for all 8 heroines 165.42 s with 0 deaths, Gear route
saved. Art KEEP reviews in Conductor #9121; ledger #9108. Nothing remaining.
<!-- note:end t-082 -->

## t-083 — Gen-2 8-2: The Pump Archives

<!-- note:begin t-083 -->
Canonical beat sheet: GEN2-WORLDS.md 8-2; extend Gen-1 spine 8-2 without confusing it with node ID 8-2. 8-2 The Pump Archives (level, Gen-1 8-2, 5.5 min). Every power: each section needs a different power, from power booths. Mid: the reading room. Sub: three framed exhibits she steps into, remixes of 1-1, 3-2 and 5-2. Secret: the Gear needs a Thermos swap mid-jump. Wildwater, "Archives Open": filing drawers slide out as staircases. Test: a six-booth section with one booth broken. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

KR 362b110f adds Archives Open at the existing 8-2 approach: four retractable drawer ledges and a high Pearl, high-contrast-compatible drawer rendering, and a localized real-input climb with Pearl, death cleanup and persistence witnesses. No local execution; CI required. Partial: power booths, reading room, three exhibits, Thermos Gear, broken booth Test, connected pacing and art/device evidence remain.

KR #7567 merged 1ab8f468a6a0e6a05521ceeb7a9b9cdf233f90cd from exact head 362b110fc3cde033d42adde51cc88b703f7b9a1f. All 17 check runs now completed success or skipped, including Maker drawer staircase, TypeScript and Chromium. Partial; remaining booths, exhibits, reading room, Thermos Gear, broken booth Test, connected pacing and art/device evidence. Return ready.

KR 71c17095 stocks seven on-route power stations across 8-2 with visible cabinet cues and actual walking pickup/reserve sequence coverage in existing Wildwater verifier. Partial: per-power obstacles, six-booth broken-station Test, exhibits, Thermos Gear, connected pacing and art/device evidence remain. Connector-only; CI pending.

Kind Robots #7575 squash-merged b2c1d8d4398b8ec119a14522eed07fdddc290aae from exact head 0707c517ead15560d3e8cdbb214b6466a47942ec after all 16 checks completed success or skipped. Maker job 154287876018 explicitly logged seven power booths OK. Partial: per-power obstacles, broken sixth booth, exhibits, reading room, Thermos Gear, connected pacing, original art and device acceptance remain.

KR 94cded4a adds a furnished procedural reading alcove and midpoint recovery flag at col 250, row 16 above the existing dry floor, before the exhibit entrance. Existing map geometry, powers and Wildwater unchanged. Real-input walk and death/recovery regression added to existing Archives verifier. Partial; CI pending, per-power obstacles, broken booth Test, exhibits, Thermos Gear, connected pacing and art/device acceptance remain.

2026-12-19 PT bookkeeping: KR #7608 (reading room + midpoint flag, five stocked final
booths and the broken sixth Bellows cabinet) merged 426ac834 on 2026-12-17 PT, so the
task leaves review. Partial; back to ready. Remaining: per-power obstacles, broken-booth
Test obstacle, three framed exhibits, Thermos Gear, connected pacing, art and device
evidence.

2026-12-19 PT (session 20261219T1930Z-plumber-t083-duet): kind_robots#7687 squash-merged
f17bf6bb from head b98f7967 after every latest-head check passed (TypeScript, Contract
verifiers, verify, Changed-file Prettier, GitGuardian). Every power: Springstep six-tile
stacks (76-81), Bottled Storm filing panel (stormPanel col 114), Pocket Lift crate step
to the six-tile shelf (176-180), Sailwing sixteen-tile gap (214-229), Ballast crystal
floor (290-297) into the vault tunnel, Tidecoat under the pool curtain (322-343),
Bellows across the 24-tile lightwell (385-408); new checkpoint at 362. Booths refill 60
ticks after use (restockingBooths) and never swap a power for itself. Sub: three framed
pipe-room exhibits off the gallery floor (doors 255/259/263): 1-1 Rainy Courtyard, 3-2
Rootcellar (dark, moss lantern, crumbling roots), 5-2 Windmill Platform (glider, updraft
shelf). Secret: Gear perch 99-102 row 9, reached only by a Springstep leap off the
stacks that catches the Sailwing hung at (87,3) mid-jump. Test: bay 6 broken, sign BAY 4
HAS BELLOWS, 19-tile final gap (463-481) only Bellows crosses; stage now 505 columns.
Local tsx replays with ordinary input, nothing committed per lean CI: normal clear 52.83
s, 0 deaths, same for all eight heroine seeds; full first visit with the Archives Open
Pearl, Thermos Gear and all three exhibits 88.95 s, 0 deaths; per-gate checks that only
the gate's own power passes; respawn at 362 with the booth stocked; clear-time pilot
52.6 s. Art requested in PUMP-ARCHIVES.yaml (conductor#9115): stacks backdrop, power
booth, exhibit frame, reading room. Remaining: render review, art wiring and install,
three-width cabinet captures.

2026-12-19 PT (session 20261219T1930Z-plumber-t083-duet): all four PUMP-ARCHIVES.yaml
renders finished: stacks 84459/290639 (1344x768), power booth 84460/290640 (768x768),
exhibit frame 84461/290641 (768x1024), reading room 84462/290642 (1344x768).
kind_robots#7689 squash-merged d732c35d after all latest-head checks passed:
PUMP_ARCHIVES_DELIVERY_CANDIDATES, pumpArchivesArt('8-2') wiring (stacks backdrop, booth
cabinets, exhibit-door frames, reading-room plate, each with the code-drawn fallback)
and a pump-archives batch in save-plumber-clock-spire-cabinet.yml and its scripts. Main
run 50534295854 read all four originals and drew them in the cabinet at 390x844,
768x1024 and 1440x900 with no page errors (artifact plumber-pump-archives-cabinet); its
keeper preflight failed as expected because production does not have #7689 yet. Not yet
done: a visual KEEP/REJECT review of the four originals (this session cannot reach
kindrobots.org or Actions artifact storage), the KR deploy of sha-d732c35 or newer, then
a workflow_dispatch of the cabinet workflow with batch pump-archives on main to install
and capture the installed art, then close. Partial; back to ready.

2026-12-20 closed: gameplay kind_robots#7687 (power gates for all seven powers, three
framed exhibits, Thermos Gear, broken-booth Test; real-input clear 52.8 s and full visit
89 s, 0 deaths). Art: four renders reviewed KEEP (Conductor #9137), wired in
kind_robots#7689, keying kind_robots#7705, booth visible kind_robots#7707. Installed by
cabinet run 50563791908 (installed media equal to the reviewed originals) and re-
captured at 390x844, 768x1024 and 1440x900 on bc0799f2 in run 50564643843. Live site
needs a KR deploy of sha-bc0799f or newer for the booth and keying fixes.
<!-- note:end t-083 -->

## t-086 — Gen-2 8-3: The Sky Siphon

<!-- note:begin t-086 -->
Canonical beat sheet: GEN2-WORLDS.md 8-3; extend Gen-1 spine 8-3 without confusing it with node ID 8-3. 8-3 The Sky Siphon (level, Gen-1 8-3, vertical gauntlet, 6 min). A climb up the inside of the siphon using updrafts, pistons, boots and Rose rails. Mid: the halfway valve. Sub: three side chambers. Secret: the Gear is outside the siphon on a window ledge. Wildwater, "Siphon Stalls": the water hangs in a column she swims up. Test: a full-stack climb with no power booths. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.

KR 76395b80 adds a halfway recovery flag at the summit of the existing Sky Siphon tower, with a localized three-jump ordinary-input climb and checkpoint respawn witness in the Rose Chapel verifier. Existing rails, geometry, gear and stage routes preserved. Partial; CI pending, window Gear, side chambers, piston and updraft progression, Siphon Stalls, connected pacing, original art and devices remain.

KR #7587 squash merged 1d82e1ddd9a83b034068a1d0c037fd2c4b1d8d49 after all 15 exact-head checks completed successfully or skipped. Midpoint tower and ordinary input recovery witness landed. Partial: remaining Sky Siphon progression, art and devices.
2026-12-19 PT (thread session 20261219T1935Z-plumber-t086-siphon-c7a1, Silas-directed World 8 finish): kind_robots#7685 squash-merged 91e4590e after all latest-head checks succeeded (TypeScript, Contract verifiers, Changed-file Prettier, verify). New utils/arcade/games/savePlumberSkySiphon.ts: the Gen-1 spine is the approach and the siphon rises east of it as twelve stacked 48-column chambers, each 12 rows above the last (stage 162 rows; spine rows offset by SKY_SIPHON_LIFT 138, spine Rose rails moved with it). Chambers: pistons over steaming sumps, belt stairs with Ballast Boots, Sailwing updrafts, Rose-rail sumps (ledges or the sump without the chapel), the valve hall (Mid: halfway valve recovery flag at chamber 6 of 12), and the Test, a full-stack climb with no power booths. Sub: three pipe-room side chambers in chambers 2, 7 and 10. Secret: the only Gear sits outside the siphon on a window ledge above the upper updraft's ceiling window (inherited Gen-1 Gear removed). Wildwater "Siphon Stalls" (new WildwaterDef.siphonStalls): the valve-hall tap hangs a water column from the floor through a ceiling hatch; any heroine swims up it to a Wildwater-only perch outside with the Pearl. Local real-input scratch replays (uncommitted, no new permanent test infrastructure): connected clear from the map 142.7 s, zero deaths, identical for heroines 0-7 (spine 51.0 s); Rose rails lit 146.3 s on the rails, unlit via the sumps; map return with 8-3 saved and 8-castle and 8-s reachable; window Gear 3.57 s into the upper draft, clear 150.0 s; Pearl 3.58 s after the tap; all three side chambers in and out by pipe; a vent death past the valve respawns on the halfway valve and the climb clears. Conductor #9113 merged the SKY-SIPHON.yaml art ledger; ArtJobs 84455 (interior), 84456 (halfway valve), 84457 (piston head), 84458 (ceiling window) are submitted. Partial: frame review of those four renders, keeper wiring (savePlumberArtDelivery.ts and savePlumberArt.ts), the guarded install and three-width cabinet captures (add a siphon batch to save-plumber-clock-spire-cabinet.yml) remain. This session cannot view renders (artifact host blocked), so review needs a session that can. Back to ready.

2026-12-19 PT (thread session 20261219T2016Z-plumber-t086-art-4b2e): kind_robots#7691
squash-merged 1437e0c1 after all latest-head checks succeeded. It wires the four
reviewed renders (SKY_SIPHON_DELIVERY_CANDIDATES in savePlumberArtDelivery.ts; faded
interior plane, halfway valve wheel, piston heads and the window and Stalls porthole
rings in savePlumberArt.ts and savePlumberPreview.ts) and adds a siphon batch to save-
plumber-clock-spire-cabinet.yml. Review: all four KEEP (SKY-SIPHON.yaml). Local real-
input replay after wiring: connected clear 142.7 s, zero deaths. Cabinet run 50537110615
(batch siphon, main 1437e0c1) read the four originals and drew them in 8-3 at 390x844,
768x1024 and 1440x900 (passed); its preflight then failed because the deployed site does
not yet know the new keepers (receipt endpoint 400), so the guarded install was skipped.
Remaining single step: after kind_robots 1437e0c1 or newer is deployed, dispatch save-
plumber-clock-spire-cabinet.yml with batch=siphon on main; when install and installed
captures pass, update approvals/2026-12-19-sky-siphon-keepers.json and close t-086. Back
to ready.

2026-12-20 PT (thread session 20261219T2016Z-plumber-t086-art-4b2e): after the owner's
Kind Robots deploy, kind_robots run 50562770428 (save-plumber-clock-spire-cabinet.yml,
batch siphon, main cc6132cf) passed every step: originals read, preflight against the
deployed keeper registry, guarded install of the four reviewed keepers
(APPROVED_CURATED_ART_DELIVERY, receipt approvals/2026-12-19-sky-siphon-keepers.json),
and installed captures of 8-3 at 390x844, 768x1024 and 1440x900, checked by eye from the
logged previews (interior plane, halfway valve wheel, piston heads, ceiling window
ring). With the connected real-input clear (142.7 s, zero deaths, all heroines),
secrets, respawn, return and side chambers recorded above, every listed beat is
delivered. Done.
<!-- note:end t-086 -->

## t-084 — Gen-2 8-h: The Curator's Gallery

<!-- note:begin t-084 -->
Canonical beat sheet: GEN2-WORLDS.md 8-h; new authored course, not a reused placeholder. 8-h The Curator's Gallery (Hush House, new, 5 min). Exit logic, built on memory: paintings of the seven worlds are doors, and the exit is the painting that matches her current save. A world whose river she has freed is painted with its water running downhill. Mid: the sculpture hall. Sub: the restoration studio. Secret (⇢ 8-castle): the painting of Valveheart's service lift is a back gate past 8-f and 8-3, a deliberate replay shortcut that still leads to the full boss. Wildwater, "Paint Runs": the paintings drip and flood the gallery with paint currents. Test: a sequence of four paintings. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
2026-12-20 PT (thread session 20261220T1110Z-plumber-t084-gallery, Silas-directed World 8 finish; the 2026-12-11 hold no longer applies: t-025 is not in depends_on and the task was ready): kind_robots#7715 squash-merged ed1f004a after all latest-head checks succeeded (TypeScript, Contract verifiers, Changed-file Prettier, verify). New utils/arcade/games/savePlumberCuratorsGallery.ts, registered as the 8-h node course: twelve 224-column Hush House rooms (mazeRooms) plus a sealed restoration studio. Exit logic: new StageDef.galleryWorlds names the world painted over each room's two doors; the leading door is the painting whose river matches the save (downhill once that world's castle is cleared, uphill before), a wrong painting loops back a room; doors draw as gilt frames round that world's shipped map plate with the river streaming down or up. Wings for Worlds 1-7; Mid: the Sculpture Hall pennant (hangs World 8, uphill until Valveheart). Sub: the restoration studio by floor pipe from the Crystal Wing, with the Gear up a ladder. Secret: the service-lift painting on the studio's top ledge reports exit secret and opens the 8-h to 8-castle back gate (8-h added to SECRET_EXITS_READY). Wildwater "Paint Runs" (new WildwaterDef.paintRuns): the Orchard Wing tap floods the room with buoyant banded paint with a westward current; she floats up to the Pearl. Test: the Long Gallery, four rooms whose velvet ropes rehang the pair (flips). Local real-input scratch replays from a resumed World 8 map save (uncommitted, no new permanent test infrastructure): normal clear 160.82 s, 0 deaths, all 8 heroines, map return with 8-h done; Gear + Pearl clear 210.95 s all 8; secret exit for all 8 with 8-h to 8-castle open and 8-h to 8-f still shut; a downspout save (Worlds 6-7 not freed) flips the leading painting in four rooms, clears in 160.78 s, and its downhill World 6 painting loops back; pumpbug death past the pennant respawns at the Sculpture Hall pennant (col 1008) and clears. Art round: CURATORS-GALLERY.yaml (halls backdrop, painting-door frame, sculpture plinth, restoration studio). Partial: render review, keeper wiring, guarded install and three-width cabinet captures remain. Deploy image for the course: sha-ed1f004 or newer. Back to ready.
2026-12-21 close (next-three-courses thread): art installed on live KR after Silas's deploy of sha-d1c8794+. Cabinet run 50725265929 (batch curators-gallery): 4 installed sha256 receipts (84525-84528 / 290666-290669); installed art captured at 390x844, 768x1024 and 1440x900 and checked. Gameplay KR #7715, art wiring KR #7718/#7719, reviews Conductor #9156. Evidence: real-input clear 160.8 s 0 deaths all 8 heroines; Gear+Pearl 211 s; secret service-lift painting opens 8-castle; save-dependent paintings verified for two saves; respawn at Sculpture Hall.
<!-- note:end t-084 -->

## t-090 — Gen-2 sky-2: Orchard Updraft

<!-- note:begin t-090 -->
Canonical beat sheet: GEN2-WORLDS.md sky-2; new authored course, not a reused placeholder. sky-2 Orchard Updraft (spout from 3-3). Springfruit in wind, opening on 3-1's slope. Secret (⇢ w6-start downspout): the Bypass Valve is under the lowest cloud. Wildwater, "Fruit Becomes Moons": fruit orbits her in low gravity. Test: a springfruit chain in a crosswind. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
2026-12-20 PT partial delivery (session 20261220T1110Z-plumber-t090-orchard): kind_robots#7717 merged 9e35266c builds sky-2 Orchard Updraft (utils/arcade/games/savePlumberOrchardUpdraft.ts, 1100 cols, hostWorld 3): 3-1 springfruit-slope opening, cloud islands in gusting winds, secret Bypass Valve under the lowest cloud (exit secret opens the sky-2 -> w6-start downspout), carried-fruit Gear ledge in a steady crosswind, Wildwater Fruit Becomes Moons (new WildwaterDef.fruitMoons: low gravity, three orbiting moons she bounces up to the Pearl on a hanging pillar), Test springfruit chain over eight posts in alternating crosswinds, checkpoints 200/470/790/965. Real-input scratch replays (not committed): all 8 heroines clear in 109.0 s with 0 deaths; secret 8/8 with downspout open; Gear 8/8; Pearl 8/8; pillar unreachable without moons (best row 11.9 vs 4); respawn at 470; map return opens sky-3. Measured expert clear 109.0 s is under the 4-6 min beat-sheet length. Art round conductor#9151 merged (art/ORCHARD-UPDRAFT.yaml, 4 krea2 cells). Remaining: review renders, wire delivery + cabinet batch, guarded install after KR deploy of an image with 9e35266c, 390/768/1440 captures, close.
2026-12-21 close (next-three-courses thread): art installed on live KR after Silas's deploy of sha-d1c8794+. Cabinet run 50725268173 (batch orchard-updraft): 4 installed sha256 receipts (84534-84537 / 290675-290678); installed art captured at 390x844, 768x1024 and 1440x900 and checked. Gameplay KR #7717, art wiring KR #7718/#7719, reviews Conductor #9156. Evidence: real-input clear 109.0 s 0 deaths all 8 heroines; secret exit opens sky-2 to w6-start downspout; Gear and Pearl 8/8; respawn at checkpoint.
<!-- note:end t-090 -->

## t-085 — Gen-2 8-f: Spillway Bastion

<!-- note:begin t-085 -->
Canonical beat sheet: GEN2-WORLDS.md 8-f; new authored course, not a reused placeholder. 8-f Spillway Bastion (fortress, new, 5.5 min). A reversing spillway. Mid: the gatehouse. Sub: the overflow tunnels. Secret: the Gear is behind the spillway curtain. Wildwater, "Backflow": the spillway runs uphill as a moving staircase. Mid-boss Undercurator Ewer: bows before each pour. In phase two Ewer does the seven earlier mid-bosses' tricks in miniature, in order. Test: the medley. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
2026-12-20 PT partial (session 20261220T1110Z-plumber-t085-bastion): kind_robots#7716 builds 8-f Spillway Bastion in new savePlumberSpillwayBastion.ts: reversing spillway (StageDef.spillwayFlow: every belt span on the west climb and east descent turns round every 300 ticks, 75-tick amber warning), gatehouse pennant (Mid) with two steam vents, overflow tunnels pipe room (Sub: baffles, 9 tokens, heart), Gear on a ledge behind the spillway curtain, Wildwater Backflow (WildwaterDef.backflow: eight water steps ride up the east spillway to a spray-held crest Pearl above the gatehouse), Undercurator Ewer (StageDef.ewer: bows before each pour; phase two plays Flange roller, Brine clacks, Pulpjaw drips, Calliope notes, Weathercock gale, Echo Warden rings, Steepwell lunge in order; dizzy bow takes the last stomp; the medley is the Test). Local real-input replays from the World 8 map (not committed): normal clear 61.10 s, 0 deaths, heroines 0-7; full visit with tunnels, curtain Gear and Backflow Pearl 97.90 s, 0 deaths; map return opens 8-3; pit death respawns at the gatehouse pennant; render smoke test clean. Art round art/SPILLWAY-BASTION.yaml (interior, gatehouse, curtain, Ewer idle and bow) submitted in the same PR. Remaining: review renders, wire delivery + cabinet batch, guarded install after deploy, 390/768/1440 captures, close.
2026-12-21 close (next-three-courses thread): all art installed on live KR. Cabinet run 50725698611 (batch spillway-bastion): interior, gatehouse, curtain installed (84529-84531 / 290670-290672). After Silas deployed sha-57078f5+, run 50761530611 (batch spillway-ewer): Ewer bow 84533/290674 and redrawn idle 84617/290714 installed. Installed art captured at 390x844, 768x1024 and 1440x900 and checked. Gameplay KR #7716, art wiring KR #7718/#7719/#7730, reviews Conductor #9156/#9163. Evidence: real-input clear 61.1 s 0 deaths all 8 heroines; full visit with tunnels, Gear and Pearl 97.9 s; Ewer bows before each pour and plays the seven earlier mid-bosses' tricks in order (Test); normal exit opens 8-3; respawn at gatehouse.
<!-- note:end t-085 -->

## t-087 — Gen-2 8-castle: Valveheart

<!-- note:begin t-087 -->
Canonical beat sheet: GEN2-WORLDS.md 8-castle; extend Gen-1 spine 8-4 without confusing it with node ID 8-castle. 8-castle Valveheart (castle, Gen-1 8-4, 6 min plus the escape). Mid: the heart gate (a back-gate entry starts here). Secret: the Gear is in Teo's cell. Boss Lady Spigot: whichever valve hisses is the one she opens. Her three phases echo the worlds. In phase three Teo signals from inside and opens a valve on her cue. Wildwater, "Teo's Tap": Teo turns the Wild Tap from inside, and the citadel goes Downstream for the escape. The Pearl is waiting at the outflow. Test: the escape run, then the reunion. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
HOLD 2026-12-11 PT (Silas, verbatim: "I'm going to table this until we have the animation created."): status set to waiting and t-025 (Gen-2 animation) added to depends_on, so resolve_deps releases this task when t-025 is done. Work in place is preserved; resume from the latest paragraph above. If Silas lifts the hold sooner, remove t-025 from depends_on and set status ready.
2026-12-21: course merged in kind_robots#7743: heart gate, approach with three arteries, wheel, Lady Spigot's three-phase valve fight, Teo's cell, the escape and the outflow reunion. Real-input replays from the map node with all eight heroines, 0 deaths: Pearl clear 193.9 to 196.9 s, Gear and Pearl 221.4 to 224.4 s (expert-route floors, not a human first clear); demo pilot 202.1 s. Back gate from 8-h, respawns, escape loss and replay on a cleared file checked. Art round of six queued by conductor#9192 (VALVEHEART.yaml). Remaining: review the six renders, wire and install them, verify at three sizes on the deployed build, then close. Needs Silas's manual KR deploy of sha-a657c3b or newer. Partial; stays ready.
2026-12-21 (close): six renders reviewed KEEP (VALVEHEART.yaml, conductor#9199), wired in kind_robots#7746 and installed after Silas confirmed the deploy (cabinet run 50909079178: six sha256 receipts). Installed art drew and was viewed at 390x844, 768x1024 and 1440x900. Every authored beat, the back-gate entry, Gear, Pearl, respawns, escape and reunion are covered by the replays above. Done; t-088 world acceptance no longer waits on this course.
<!-- note:end t-087 -->

## t-091 — Gen-2 sky-3: Cloudwell

<!-- note:begin t-091 -->
Canonical beat sheet: GEN2-WORLDS.md sky-3; new authored course, not a reused placeholder. sky-3 Cloudwell (spout from 5-2). Glider endurance through 5-2's corridors turned vertical. Wildwater, "Well Fills": a well of cloud water to swim through. Test: one glide with three gauge refills. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
2026-12-21: course merged in kind_robots#7741. Real-input replays from the map node with all eight heroines, 0 deaths: clear 114.5 s, Gear 117.2 s, Pearl 133.1 s (expert-route floors, not a human first clear); sky-4 opens, respawn at the last flag works, the Test fails without gauge refills. Art queued as ArtJobs 84711-84714 (CLOUDWELL.yaml). Remaining: review the four renders, wire and install them, verify at three sizes on the deployed build, then close. Needs Silas's manual KR deploy of sha-5098865 or newer. Partial; stays ready.
2026-12-21: CLOSED. Four reviewed renders (290867-290870) wired in kind_robots#7748 and installed, run 50917291620. The live site carried the keeper registry from kind_robots#7748, all four renders were installed without overwriting, and captures drawn from the installed bytes at 390x844, 768x1024 and 1440x900 look right. No human first-clear time was recorded; the clear times above are expert-route floors.
<!-- note:end t-091 -->

## t-092 — Gen-2 sky-4: Prism Rain

<!-- note:begin t-092 -->
Canonical beat sheet: GEN2-WORLDS.md sky-4; new authored course, not a reused placeholder. sky-4 Prism Rain (spout from 6-h). 6-2's lit bridges in falling rain, with Rose rails. Secret (⇢ w8-start downspout): a ricochet-revealed valve. Wildwater, "Rain Splits Light": each raindrop becomes a coloured platform. Test: a pulse-bridge run in rain. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
Rose Chapel obligation (recorded 2026-12-14 PT when t-067 closed, kind_robots#7337): sky-4 Prism Rain must add switchBlocks: roseRails(...) spanning its chase gaps at the walking surface, gated by roseRailsPowered (ROSE_CHAPEL_CODE / ROSE_RAIL_NODES in savePlumberLevels.ts), with an ordinary-input witness that the rail carries her only after 6-c is cleared; verifyCabinetSavePlumberRoseChapel fails until this course is wired.
2026-12-21: course merged in kind_robots#7742. Real-input replays with all eight heroines, 0 deaths: clear 92.2 s, Gear 96.7 s, Pearl 96.7 s, secret 47.5 s (three ricochets, down-warp to World 8) (expert-route floors, not a human first clear). Rose Chapel obligation met: the rails span nine squall gaps, a straight run falls without 6-c and is carried with it. verifyCabinetSavePlumberRoseChapel no longer exists in kind_robots. Art queued as ArtJobs 84719-84722 (PRISM-RAIN.yaml). Remaining: review the four renders, wire and install them, verify at three sizes on the deployed build, then close. Needs Silas's manual KR deploy of sha-5098865 or newer. Partial; stays ready.
2026-12-21: CLOSED. Four reviewed renders (290875-290878) wired in kind_robots#7748 and installed, run 50917304611. The live site carried the keeper registry from kind_robots#7748, all four renders were installed without overwriting, and captures drawn from the installed bytes at 390x844, 768x1024 and 1440x900 look right. No human first-clear time was recorded; the clear times above are expert-route floors.
<!-- note:end t-092 -->

## t-093 — Gen-2 sky-5: Lantern Comet

<!-- note:begin t-093 -->
Canonical beat sheet: GEN2-WORLDS.md sky-5; new authored course, not a reused placeholder. sky-5 Lantern Comet (spout from 7-3). A night chase of 7-1's sign run along a comet tail. Wildwater, "Tail Catches": she rides the comet. Test: a forced-speed run. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
2026-12-21: course merged in kind_robots#7744. Real-input replays with all eight heroines, 0 deaths: clear 116.4 s, Gear 120.2 s, Pearl 108.7 s (expert-route floors, not a human first clear); sky-6 opens, respawn after a comet fall and in the Test works. Art queued as ArtJobs 84715-84718 (LANTERN-COMET.yaml). Remaining: review the four renders, wire and install them, verify at three sizes on the deployed build, then close. Needs Silas's manual KR deploy of sha-5098865 or newer. Partial; stays ready.
2026-12-21: CLOSED. Four reviewed renders (290871-290874) wired in kind_robots#7748 and installed, run 50917317841. The live site carried the keeper registry from kind_robots#7748, all four renders were installed without overwriting, and captures drawn from the installed bytes at 390x844, 768x1024 and 1440x900 look right. No human first-clear time was recorded; the clear times above are expert-route floors.
<!-- note:end t-093 -->

## t-088 — Gen-2 Stardrain Citadel: world integration and acceptance

<!-- note:begin t-088 -->
Verify every Stardrain Citadel course task and the full connected map; finish hub nodes 8-s The Last Tap Room, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Record actual full-world timing, deterministic replays, phone/tablet/desktop captures and art delivery receipts; no human approval gate.
2026-12-22 (thread session, Silas-directed World 8 acceptance): KR #7757 squash-merged 7c263f44 from head f38d7f3e after all latest-head checks succeeded. It builds the one unbuilt piece, hub node 8-s The Last Tap Room: a shop (Bottled Storm vial, Plumb Bob, Spare Heart) with Teo's first note plus one per Bypass Valve found (derived from saved secret exits, no save change), kept by the repaired Lady Spigot after 8-castle. No other World 8 fault was found. Connected saved World 8 adventure from the trailhead by ordinary button input, reloading after every course: 8-1 165.33 s, 8-2 55.43 s, 8-h 170.90 s, 8-f 61.17 s, 8-3 140.08 s, 8-castle 202.07 s, total 794.98 s (13m 15s), zero deaths, identical on a second run and for all eight heroines, with no secret or chapel; 788.42 s with all four chapels pressed. Ewer and Lady Spigot beaten, finale and credits play, file marked cleared, 6/6 courses, cloud save valid. Alternate road: the 8-h secret opens 8-castle without opening 8-f, starts her at the heart gate and finishes the game (castle 143.62 s, zero deaths). All six Gears and six Pearls round-trip through the save; every World 8 path walks both ways fully unlocked, including the 7-castle and sky-4 arrivals. Tap Room buying, too few tokens, reload and all three items checked. Scratch run 50931935152 (draft KR #7759, closed unmerged) captured the real cabinet at 390x844, 768x1024 and 1440x900: map before and after the castle, Tap Room before and after the castle, finale; all 15 viewed, no page errors. The fixture stubs undelivered- to-repo art, so the Tap Room host showed its code-drawn fallback there. Per-course art receipts are in art/approvals and each course's history. Not checked on physical devices. Production deploy of KR 7c263f44 is Silas's container update. World 8 Stardrain Citadel complete; done.
<!-- note:end t-088 -->

## t-108 — Per-course unmodified best-time leaderboards and personal records

<!-- note:begin t-108 -->
Silas, 2026-12-12 PT: best-time leaderboards for each level, excluding all mod use including cosmetic mods. Reuse the shared Arcade account/leaderboard infrastructure where suitable, but keep elapsed time ascending and separate from the existing high-score boards. Key by stable authored map node and ruleset/course revision, distinguish normal exits from shortcuts and cache variants, and cover every playable authored level including optional courses. Add personal bests and top times with map/course access and a restartable standardized fresh-start time-trial using the same base movement, fixed loadout/seed and normal in-course pickups; exclude Maker, demo, autopilot, endless, checkpoint resumes and any modifier-enabled attempt. Freeze eligibility for the entire attempt; turning mods off mid-run cannot restore it. Count active simulation time from start to valid finish (not menu/pause/loading), invalidate death/restart attempts, preserve unmodified personal records across save/cloud reload, and never synthesize old times from aggregate play time. Use authenticated server-side validation and bounded replay verification (or equivalent trusted simulation), rate limits, account-safe attribution and deterministic tie ordering; do not imply a client boolean is cheat-proof. No public exposure before game release approval. Verify ordinary clears, invalid/modified submissions, tampering, ordering, course identity, revision compatibility, persistence and responsive UI before handoff.
2026-12-22 PT: built on kind_robots worker/plumber-t108-best-times. Time trials per authored course and exit, server replays the recorded buttons to set the time, personal records in the save file, new additive PlumberCourseTime table. Browser review at three sizes runs before merge.
2026-12-22 PT: done. kind_robots #7787 merged as dc6dce3f after all required checks. Time trials for 64 courses on 80 boards (normal, secret, cache), server-side replay of the recorded buttons, personal records in the save file, additive PlumberCourseTime table. Evidence: 42 recorded clears replay to the same tick in two engines; altered, modified, wrong-course and over-long runs refused; ties, rate limit and account save checked on a local database; page played at 390x844, 768x1024, 1440x900 and 844x390 in kind_robots runs 51162199590 and 51164571012 (scratch #7785, closed). Not verified: 24 courses and most secret exits have no recorded full trial clear, only a clean start; no physical devices. Boards need sign-in and are not linked from the arcade hall before release approval.
<!-- note:end t-108 -->
