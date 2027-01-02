# break-a-leg — task history archive

Full `note:` prose for completed break-a-leg tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-008 — Add original sound cues to the live movement demo

<!-- note:begin t-008 -->
Exact Holodeck head 9137edce293eebd8490f0bd55d7bf01f461e758a adds five original, short non-musical stunt sounds at real accepted jump, ground reversal, wall contact, kick-off, and crash-pad landing edges. Guarded user-gesture Web Audio startup, volume and mute. Built Chromium measured nonzero mixed output for gameplay, exercised all five cues, and verified no initial, preview, muted or volume-zero output plus recovery. 71 Hidden Worlds tests, client typecheck and production build passed. No rollout, physical Quest test, assets or spend.

Holodeck #563 final reviewed head 2706c4a2495427589225596aa1b598769b3a5f74 adds a crash-only landing tolerance fix and a real wall-bounce-to-pad 90 Hz regression, which emits jump, wall contact and crash cues exactly once. All 72 Hidden Worlds tests, client typecheck and production build passed; reran the full new actual Web Audio Chromium integration on this version. No deployment, physical device test, or paid/protected audio.

Holodeck #563 merged at 2ae15d429bc32c16bc0540f8fda4126700934549 after bootstrap-tests, client-build and GitGuardian all passed exact head 2706c4a2495427589225596aa1b598769b3a5f74. Original non-musical procedural jump, reversal, wall contact, kick-off and crash-pad cues with mute and volume; 72 local tests, typecheck/build, measured Web Audio in the built browser, desktop and mobile-touch movement, initial/preview/mute/zero-volume silence and recovery. 90 Hz crash landing tolerance and once-only cue verified. No physical Quest run or deployment.
<!-- note:end t-008 -->

## t-007 — Connect the first bounce-to-pad route

<!-- note:begin t-007 -->
Holodeck head c0f924196a9959a9ffe0bc387a5dbc898403fa76 adds one-wall and two-wall practice presets with proven built-browser pad landings, quick retry and free floor recovery. Crash pad squash is visual only, reduced-motion aware and does not alter controller timing. Both authored routes exercise actual controller collision; 69 focused tests, client typecheck and build, plus actual-bundled-Debbie Chromium route flow and existing editor passed. Simulated fixed room only; no AR/session hardware verification or deployment.

Holodeck #564 merged at 0992f64499e48da1d0a6258ea2f4d713866a449e; exact head eff53899818d617494344963746f815d8e7a14e2 passed bootstrap, client build and GitGuardian. Wall-to-Pad and Two-Wall Rebound are selectable from Movement Studio, using the existing wall-rebound airtime and controller timing, quick retry, open floor, and reduced-motion-aware pad squash. Warm-up release tested 20-144 Hz. 75 focused tests, typecheck/build, and built Chromium with bundled Debbie verified both routes, existing editor, and merged sound cues. Fixed virtual room only; no Quest room mapping, real headset test or rollout.
<!-- note:end t-007 -->

## t-009 — Cartoon performer cannon

<!-- note:begin t-009 -->
Virtual Movement Studio cannon passed built Chromium acceptance, typecheck, build and 77 unit tests.

Holodeck #568 merged b928c9072c3af729287340313a91df05b649fed6 with all three exact-head checks green. Compiled Chromium exercised Debbie enter, bounded aim, launch, crash pad, retry, floor control recovery and saved placement JSON. Pure tests covered wall impact and 24-144 Hz touchdowns. Virtual studio only; no deployment or headset verification.
<!-- note:end t-009 -->

## t-043 — Canonical stunt event and move taxonomy

<!-- note:begin t-043 -->
Holodeck 6046f8728925867f69804cb1425f8d50e0787d75 defines stable move codes and deterministic start/complete/invalid/landing receipts. Gameplay edges only; retry fences stale events. 79 Hidden Worlds tests plus scoped strict TypeScript passed. This is the scoring event contract, not a runtime collector or visible score. No deployment or headset claim.

Holodeck #567 merged at f34133f300311304f2c5598c8e8cb235c13b4866 after all three exact-head checks passed. Stable stunt codes and deterministic accepted event receipts are complete; no live score, deployment or Quest verification is implied.
<!-- note:end t-043 -->

## t-047 — Variety and combo-chain score engine

<!-- note:begin t-047 -->
Holodeck 43972ccca71fa1a105962bdca4b5e32f755ca3ef implements a tested deterministic score reducer: variety, diminishing repetitions, landing-banked airborne chains, cooldown, rebuffed duplicate events, and wipeout/reset. All 87 local Hidden Worlds tests, strict reducer TypeScript and client typecheck passed. This work is the engine only, not runtime/HUD integration.

Holodeck #573 merged at 03b3a7e1fbd3e0928a8edb2a6969dfe1c8e87c36 after bootstrap-tests, client-build and GitGuardian completed successfully on exact head 43972ccca71fa1a105962bdca4b5e32f755ca3ef. Review verified deterministic score reducer, variety, cooldown, repetition, landed credit and interruption regressions. Worker reports 87 Hidden Worlds tests and scoped strict typecheck. Engine acceptance complete; runtime and HUD wiring separate. No deployment.
<!-- note:end t-047 -->

## t-024 — Launch and return from the first free-play act

<!-- note:begin t-024 -->
Silas explicitly requested the playable Movement Studio from Slime City and Holodeck tablet. Verify exact built forward and return paths.

Holodeck branch worker/break-a-leg-t024-slime-launch-9ab4, head ea6c2c22. Production build and typecheck passed, focused route/catalog tests passed; built Chromium confirmed real Places tablet card opens skinned Debbie, allows preset retry and returns to the city. Slime City room/storefront and emulated Quest checks are in progress; no physical Quest or deployment claims.

Holodeck #580 exact-head squash merged to main as b37bebd9947f63bbacea75485fe0042baafd0e74 after GitGuardian, bootstrap-tests and client-build passed. Built Chromium verified round trips from the first-row Places tablet card, Slime City card-den button and Slag Causeway walk-in storefront: Debbie loaded, Wall-to-Pad was selected and retried, and Back to Holodeck restored the originating area. XR launch hands off to browser play (not native studio gameplay); emulation stalled before the app opened and physical Quest was not tested. No deployment.
<!-- note:end t-024 -->

## t-129 — Follow Debbie on a live in-world wall screen

<!-- note:begin t-129 -->
Holodeck worker/break-a-leg-t129-wall-stage-cam-7cdc at bdaad432 adds a separate virtual camera and rear wall screen to Movement Studio. Browser Cat Room Playground entry proved visible pixels, real-rig movement, airborne cannon vault and reset, bounded refresh, screen exclusion, an off control and reduced-motion default; cannon and curtain/trapdoor rehearsals passed. Production build, client typecheck and 125 Hidden Worlds tests passed. No capture, headset-view changes, hardware test or live deployment. Cat closeups and a visible camera operator remain separate work.

Holodeck #592 merged as 92152fb8 after exact-head bootstrap-tests, client-build, and GitGuardian succeeded. Cat Room Playground wall monitor re-renders Debbie locally through movement, a cannon vault and reset; bounded catch-up only changes the feed. Built Chromium verified actual scene pixels, render-rate cap, no WebGL feedback, off/restart, Reduce Motion, and no page errors. Combined build/typecheck, 128 unit tests and high dive passed. No device camera, passthrough, recording, native headset validation or deployment.
<!-- note:end t-129 -->

## t-124 — Build the high diving board stunt from ladder to water

<!-- note:begin t-124 -->
First playable high diving board slice passed compiled Chromium with Debbie and both real swim handoffs. Pending additional flight shapes and rotation after this PR.

First playable board, ladder, flex and two water outcomes merged in Holodeck #591 at 0556f0be49f5850ea35a7858a64fae8034527bae. All three exact-head checks and compiled skinned Debbie routes passed. Remaining tuck/pike, controllable forward/back rotation and a board-returning flip; underside geometry is shared but holding and shimmies remain t-134. No deployment.

Holodeck candidate f07d831e8bfbc89740f00a9e6c24dca377287c62: tuck and pike with forward/backward flips, a returning flip, and opt-in board-ready rehearsal. All 135 Hidden Worlds tests, client typecheck and production build passed; built Chromium retest underway. No deployment or physical Quest test.

Holodeck #595 merged as 4675b95120c91aa3ffb86a9afa29b3c1d631dce6. Straight, tuck and pike use the same skinned rig; player-selected forward/back rotation and a board-returning flip preserve flex and water entry. The optional rehearsal query finishes the mount and waits for explicit action; ordinary Playground starts on the floor. All 135 Hidden Worlds tests, client typecheck/build and exact-head bootstrap/client/GitGuardian passed. Chromium exercised ordinary approach, board flip, straight and forward tuck clean/exit/retry, and opt-in mount, rebound and pike clean entry. Previous #591 and current unit matrix cover the flop and swim handoff. No deployment or physical Quest validation. Future t-135 note: Midnight tests the bottom rung with one forepaw, meows and backs off as Debbie finishes climbing; use Stage Cam only, with no forced headset camera or input gate. The bowl dream and cat beat are not integrated here.
<!-- note:end t-124 -->

## t-147 — Raise the first high-dive board to the virtual ceiling

<!-- note:begin t-147 -->
Holodeck df4c8e64105ee43e82abd707f4009ab1d8b8bba0 raises the synthetic Playground board to 2.05m with 21 rungs, same pool splash and compatibility with saved short boards. 137 Hidden Worlds tests, client typecheck and Vite production build passed. Built Chromium course validation underway.

Holodeck #596 was merged at 315688328ed8343d70d03416989784c3a98453bf. Cat Room Playground now has the 2.05m deck, 21-rung ladder and steady framing under the fictional 2.85m scenic ceiling. Legacy short-board saves still load unchanged. Local exact-build Chromium passed the long ladder, returning flip, clean/flop, swim exit/retry and the opt-in wait using the skinned Idle clip; 390px touch pike and v1 short-board save restoration also passed. All 137 Hidden Worlds tests, local typecheck/build, and latest-head bootstrap, client and GitGuardian checks passed. No rollout, actual room modification or physical Quest test.
<!-- note:end t-147 -->

## t-148 — Play Midnight's ladder reaction in the actual high-dive scene

<!-- note:begin t-148 -->
Holodeck 245683a66f04d98afabeca58678b90503f208277 adds explicit local Midnight GLB and optional meow import, plumb-ladder blocking and a side-on Stage Cam-only cue that yields to the player. All 139 Hidden Worlds unit tests and client typecheck passed. Built real-asset Chromium check underway. No upload, generated binary commit, deployment, or headset change.

Holodeck #597 merged as ae10e2f1c6c35097b2935f765f69140818df45e1. At the tall-board handoff, an explicitly selected original browser-local Midnight-Cat.glb plays the plumb-ladder test and retreat, with optional local cat-meow.wav and a side-on Stage Cam-only shot. Real-asset built Chromium verified one meow, restore to Debbie, immediate player-selected dive and clean entry, no asset fallback, retry, sound mute and reduce motion. All 139 Hidden Worlds tests, local typecheck/build and all exact-head CI/security checks passed. No binary publication, rollout, account asset registration or physical Quest verification. The separate t-135 cat closeups remain open.
<!-- note:end t-148 -->

## t-149 — Show Debbie Danger on the Break a Leg navigation card

<!-- note:begin t-149 -->
Direct feedback reproduced: the live Holodeck shortcut image contains unrelated neon Rainbow Princess imagery. A 12.8 kB portrait is rendered from only the digest-pinned public Debbie game rig, not private references. KR 96a6b08ee50a95745dba952ca81beade4f8fcbaa provides the canonical WebP and channel frontmatter binding; Holodeck 0d01b399dd29c1ea24fab840919aeb0c40464224 shares the same path for its studio card and Cat Room shortcut. Verified real KR channel resolvers and 390px mobile crop fixture; Holodeck navigation regressions and hosted checks follow. Both are source-only; no live changes.

Kind Robots kind_robots#8129 merged b0c9d135994cd3b1197c198654844c1d3a8028aa; Holodeck #632 merged d074acc271818db1d65faac34b1f3d7be8397bf5. Correct public Debbie game-rig portrait now has one scoped canonical path used by KR dashboard/nav and Holodeck Places/City/Cat Room. Exact hosted checks and security passed for both. KR actual resolver and inspected small browser crops passed. In a real loopback Holodeck build, Tablet Places fetched the proposed WebP and pressing the existing card requested plumber.html with 200. Full studio browser completion and physical headset are not asserted; no production deployment was performed.
<!-- note:end t-149 -->
