# hidden-worlds — task history archive

Full `note:` prose for completed hidden-worlds tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — One room model from planes, furniture boxes and the scan mesh

<!-- note:begin t-002 -->
Brief section 5. Can start now, with no headset and no AR entry. No real room data in Git.

Pure normalized bounded planes, yaw-oriented furniture boxes and optional indexed scan triangles, shared World trace/under contracts, spatial broad-phase, seeded metadata and five invented fixtures. Six new focused tests and all 18 Hidden Worlds tests passed, strict scoped TypeScript passed. No headset or real room data.

Holodeck #543 merged at 764f3ec4c921791e4fa47d92e96415f21e8557e3; exact head 1d2dc704ea631584b31eaf1be3e1dd8129c02bef passed bootstrap-tests and client-build. Shared seeded finite surfaces, yaw-oriented boxes, bounded indexed scan, trace/under, five invented fixtures and six room regressions met the pure package scope. 18/18 local tests and scoped strict typecheck passed. No deployment or physical headset test.
<!-- note:end t-002 -->

## t-061 — Plunger Pop: seated virtual target toy foundation

<!-- note:begin t-061 -->
Silas requested this first-playtest toy on 2026-12-31 PT; use a single wall confirmed by the player, preserve the system boundary and keep the player stationary. Existing AR integration still follows t-004, t-007 and the Holodeck tablet entry in #538.

Exact Holodeck head 94134c258019985ad4c672ea79d17b8ad00dd62f: original seated virtual Plunger Pop controller and opt-in finite collision identities. Six new tests (63 Hidden Worlds tests total) and scoped strict TypeScript passed. A target scores once, consumes target and plunger, and spawns away; confirmed real walls and explicit virtual panel hits stay distinct, cap 20 includes flying and stuck shots, drop/tracking loss clean up. No renderer, asset publication, passthrough, live headset proof, or rollout.

Holodeck #560 merged at 79ac51d691ba99b87fc253a26916d8fc518e5d28; exact reviewed 94134c258019985ad4c672ea79d17b8ad00dd62f passed bootstrap-tests, client-build and GitGuardian. 63 focused tests, scoped strict TS and 31 identical repeat runs with simultaneous shots passed. A real wall requires explicit confirmation; no synthetic wall is presented as physical. Completion is controller only. Live or emulated headset interaction, renderer, private prop integration, audio cues and rollout have not been verified; follow gated Hidden Worlds t-004 and t-007 for AR integration.
<!-- note:end t-061 -->

## t-062 — Plunger Pop: playable virtual rehearsal

<!-- note:begin t-062 -->
Owner-authorized first-playtest prep, ahead of the gated real-walls passthrough lane. No live deployment, shared leaderboard, physical toy, credits, or headset claims.

Holodeck exact head a7ead1fb7daa97b246e5b1d80ca696b4b2b99aab adds an opt-in local build of the synthetic target booth, independent of Debbie's screen and the standard production entry. Focused strict TypeScript and separate Vite build pass; built Chromium tested real desktop aim and keyboard, 390 px touch, scoring and replacement, miss to virtual wall, Clear all and Drop. Procedural placeholder visuals; neither private Meshy prop is included. No XR integration, physical headset proof/audio, or deployment.

Holodeck #565 merged at eef3bf140d69d16770493255c255e258762f1182 after all exact-head hosted checks succeeded. The independent local browser rehearsal passed desktop pointer/keyboard and phone touch tests for target scoring and replacement, virtual-panel misses, Clear all, and Drop. The shipped source uses procedural placeholders and no private art. No Quest integration or deployment was performed.
<!-- note:end t-062 -->

## t-070 — Fix AR boomerang grip, flight and catch feedback

<!-- note:begin t-070 -->
Owner-reported physical headset handling regression; Holodeck t-208 remains closed.

Holodeck #601 exact head 0bce4e483ae2f347a15027f9b1af7c0677a79c23 implements mirrored end grip, longer/faster bounded flight, and catch-only sound and optional haptics. Seven flight tests, client typecheck/build and Chromium simulated Quest 3 AR through real Assets > Toys passed, including exactly two impacts and two matching-hand pulses and AR exit without a live throw. Await exact-head CI and merge. No physical Quest test or live deployment.

Holodeck #601 merged at 079042081d360f6e95a531798a36907f5ada46f5 after all exact-head checks passed. Seven flight tests and simulated Quest 3 AR verified near-end grips, bounded longer faster flight, grip and trigger throws, one impact and same-hand pulse per true catch, and no active throw after exiting AR. No live deployment or physical Quest verification.
<!-- note:end t-070 -->

## t-064 — Restore toy floor contact and tested wall rebounds in AR

<!-- note:begin t-064 -->
Scoped AR toy collision fix. Floor and finite explicitly confirmed wall reuse the existing toy solvers; no camera movement or mesh ingestion. 26 focused tests and strict client typecheck pass. Built browser smoke is being attempted separately; no device or rollout claim.

Holodeck #602 merged at 58eff77c393f2ed13737016e7874b30e6c18cc31; exact head d1e4200203899cece60b7179846610303bce49f5 passed bootstrap-tests, client-build and GitGuardian. Existing virtual toy gravity/trace now uses a granted tracked local floor and only a current explicitly confirmed finite wall (and excludes detected openings); never infers collision from scan meshes, furniture or play bounds. A drop rests and unfolds without moving the headset. 26 targeted solver/geometry tests, strict typecheck and production build passed. Built Chromium/IWER entered AR and passed floor-only contact; the actual Babylon tablet wall handler and outline passed confirmed rebound and reference-reset revocation with a synthetic XR frame. Optional combined Chromium/IWER repeat stopped at the existing Familiar startup wait; no complete combined, live deployment or physical headset QA is claimed. Worker ref removed. Broader t-007 remains separate.
<!-- note:end t-064 -->

## t-063 — Deduplicate AR handheld bubbles and equip Fire poi as a pair

<!-- note:begin t-063 -->
Scroll shelf keeps the musical Bubble Fish and stationary machine in AR. Fire poi equips both hands and stows the tablet via its existing control. Typecheck, production build and ten focused regression tests passed; waiting for the full simulated AR tablet playthrough before any release.

Holodeck #604 merged d870358440dd28fcce96b8094f48400d194f54b8 after all hosted checks green. Exact integrated build passed strict typecheck, 13 focused tests and Chromium/IWER real AR Assets Party path: Bubble Fish selectable, duplicate absent, both Fire Poi activate and stow the tablet. Extra browser pass reopened via thumbstick with both poi equipped and put both away normally. Legacy non-AR picker preserved. No physical Quest or live deployment.
<!-- note:end t-063 -->

## t-072 — Add scoreless popup targets to the AR tablet

<!-- note:begin t-072 -->
Owner request adds a standalone optional Holodeck toy layer, not Plunger Pop scoring.

Holodeck #607 adds opt-in scoreless popup targets and three selectable styles in immersive AR. Thirteen focused tests pass for bounded seated placement, finite confirmed-wall rejection, fresh target IDs, camera-tracking lifecycle, swept boomerang and shared virtual-ball events. Local exact client typecheck/build passed. Await simulated Quest browser and full exact-head checks before merge. No physical headset test or deployment.

Holodeck #607 merged at f8d089520a4da7a6b8874d534a6c8d9b8008b5e1 after all exact checks and local verification on latest main base #605. Thirteen focused tests and client typecheck/build passed; exact integrated Chromium / simulated Quest 3 AR exercised the target switch and all three changing styles/positions plus off, clear and exit. Finite confirmed-wall placement veto, shared ball hit events and boomerang sweeps were verified by deterministic tests. No live deployment or physical Quest testing.
<!-- note:end t-072 -->

## t-069 — Give Rainbow Brush independent 3D marker tools

<!-- note:begin t-069 -->
Independent Rainbow Brush palette, eraser and clear passed desktop and simulated Quest AR. Portable drawing save and reload are being validated for the same isolated branch. No deployment or physical Quest verification; no scans, camera, microphone or poses saved.

Holodeck #603 merged as 3543729896e63fbbf8fc355965e88a2e55cdc706 after green bootstrap, build and GitGuardian on exact PR head 836c84a18afe374d17984423691b0170515ffd74. Desktop kept the unrelated dance floor when clearing drawing; built simulated Quest AR verified palette, controller drawing, erasing, clear, save, immersive exit and browser reload/reopen. One device-local portable ink slot, no stored room pose or scan, no shared accounts or spatial anchors. No physical Quest test or deployment for this task receipt.
<!-- note:end t-069 -->

## t-066 — Add cosmetic surface damage to eligible AR toy hits

<!-- note:begin t-066 -->
Isolated Holodeck worker/hidden-worlds-t066-wall-marks implements bounded, strictly cosmetic marks on direct virtual laser impacts against a confirmed finite AR wall. No collision changes, scanned-room changes, persistence, or deployment. Focused geometry and comfort-policy tests passed; synthetic browser and hosted checks pending.

Holodeck #610 merged at cec2ed6beffe0030b1828190c61359485a9bd7d8. Exact 18786e8c9089c82f9f2bc4a7fc5fe09d54f2fa78 passed bootstrap-tests, client-build and GitGuardian. Local production build and 155 focused Hidden Worlds/AR effects cases passed. Babylon NullEngine verified the cap, non-pickability, opacity, reduced-motion fade bypass, expiry and cleanup. Built Chromium/IWER exercised actual AR tablet laser equip, controller trigger, no unconfirmed mark, finite confirmed wall hit mark, Clear all FX, renewed confirmation and removal on plane loss. The bounded visual mark does not change collision, tracking, capture, persistence, or physical geometry. No deployment or physical Quest confirmation.
<!-- note:end t-066 -->

## t-067 — Add a circus juggling kit to AR

<!-- note:begin t-067 -->
Holodeck source head ee6a236e6a61ef062afcb6e5c7cffa1d81bdf5ff adds procedural virtual circus props, existing capped hand physics, and a scripted Quest 3 tablet smoke. Integrated production typecheck/build and 22 focused tests passed. Exact simulated XR and hosted checks are being verified; no deployment or physical-headset testing.

Holodeck PR #611 https://github.com/silasfelinus/holodeck/pull/611 merged source-only as 201d47f6dc72aef738a27e0e7dd53d1bc4187938 with latest-head client-build, bootstrap-tests and GitGuardian passing. Tracked-floor Quest 3 browser simulation verified all three prop releases, floor regrabs, stow, both hands after tablet stow, Put away and XR exit; 37 focused tests passed. Static virtual torch only. No deployment or physical headset test.
<!-- note:end t-067 -->

## t-068 — Add the magic top hat and theatrical fire-effect prop

<!-- note:begin t-068 -->
Exact Holodeck source 7436df02478a48772b4766f2a28d6b16068efa23 adds the virtual Magic top hat and Stage puffer to the existing toy picker, with a 3-surprise cap, controller-only effects and no persistence. 32 focused tests, typecheck and production build pass. Built simulated Quest 3 now in tracked AR; end-to-end controls test pending before ready/merge. No deployment or hardware claim.

Holodeck PR #615 https://github.com/silasfelinus/holodeck/pull/615 merged source-only as 62847aa8d2aea4137e0a2a080cfa2630b6367d34 with all three exact-head checks green and 32 focused tests. Built Chromium with simulated Quest 3 passed actual tablet AR toy selection, a reach into the hat and no grab outside, single-press fallback and stage puff, stow and XR exit. Temporary randomized original rabbit, roses and little moon; three-surprise cap; virtual cloud only, no microphone or ignition. No physical test or deployment.
<!-- note:end t-068 -->

## t-073 — Every wall, table and the ceiling count for toys

<!-- note:begin t-073 -->
Today toys in AR meet the floor and one wall confirmed by hand (ar-toy-world.ts). The room model already reads planes and furniture (quest-room-planes.ts). This is the collision half of t-004 and t-007 and does not wait for the effects register.
Done 2027-01-02 in holodeck#625. Tablet: Settings, Room comfort, Room for toys; docs/ar- room.md. Doors and windows are cut out of their walls. A yes holds until AR ends, through a lost and found room. Seen in an emulated Quest 3 with a made-up room, not in a real headset or room.
<!-- note:end t-073 -->
