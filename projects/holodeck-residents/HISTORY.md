# holodeck-residents — task history archive

Full `note:` prose for completed holodeck-residents tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Put the existing Debbie in the cat-room launch hub

<!-- note:begin t-001 -->
Use the exact existing Break a Leg! Debbie mesh, rig and animation loader. Integrate with the existing cat-room launch path and retain normal hub fallback if it is unavailable. Resolve the hub's configured movement area, or a small virtual square for stationary or unset mode; the square constrains Debbie only and is not a headset safety boundary. Verify one Debbie, no extra room, and no resident on the fallback hub.

Owner updated direction: she is the player's familiar, not a room record. Ship the first wired Familiar tablet controls with the existing Debbie, taking over or returning to follow within supported spaces. Separate persistent account preferences, object behaviors and game progression.

Pushed 7ff4339c52b5332f8ba7bd75ac98661090baa1a1. One local Debbie follows the player on supported virtual floors. The shared Familiar tablet enables her, pauses follow for four directional steps, resumes follow, or disables. 108 focused tests, client typecheck/build, and actual desktop tablet cross-room test passed. Simulated headset check in progress; no deployment. Prop behavior, AR placement and authenticated persistence remain separate.

Holodeck PR #579 merged as 06c6784ea26fea1c4d57f3ca46b00546cfc862ce after all three checks passed. Verified browser and simulated Quest tablet controls and cross-room follow in supported virtual rooms. AR placement, prop reactions and persistence remain separate; no deployment or physical Quest pass.
<!-- note:end t-001 -->

## t-006 — Adjust familiar height and enforce scaled clearance

<!-- note:begin t-006 -->
Add a height choice to the shared Familiar tablet; show the actual size and keep the current rig scale as the default. Scale the walking body, required ceiling clearance and traversable step height consistently in follow and manual movement. If the current spot cannot fit the new body, reject the growth or wait in the last valid spot; never squeeze through silently. Test the same narrow passage allowing a small Debbie and rejecting a larger one.

Implement shared Familiar height controls and scaled clearance using the existing Debbie rig. Keep AR registration and obstacle traversal for their own tasks.

Holodeck branch worker/holodeck-residents-t006-height-f471, commit 0424984f. Added 10-to-48-inch height controls using the existing rig, scaled walking and protection against growing under a collider. Nineteen focused clearance and tablet tests, client build, typecheck, and desktop Chromium tablet passed. No physical Quest, AR registration, or deployment.

Holodeck PR #581 merged at 1a6cdfd173547abe7e30df911b4eabe844f4f577 after three hosted checks passed. Verified desktop and simulated Quest tablet resizing and tested small versus tall clearance. No AR registration or deployment.
<!-- note:end t-006 -->

## t-009 — Pose and record Debbie from the Familiar tablet

<!-- note:begin t-009 -->
Holodeck worker/holodeck-residents-t009-pose-studio-1a7e at 4accbd18 implements a shared Familiar editor for 12 bounded joints on Debbie's existing rig, keyed poses, scrubbing, interpolation, optional looping, named local saves and draft discard. Production build, client typecheck, 108 Hidden Worlds unit tests, and built desktop end-to-end wave authoring/saving/reopening/discard passed. Simulated Quest test is running separately. No mesh, credits, bank changes or live deployment.

Holodeck #590 merged at cadd8752 after expected-head bootstrap-tests, client-build and GitGuardian checks passed. Pose Studio uses Debbie's existing 12 bounded linked joints on both Familiar tablets with a four-second scrub, captured keys and interpolated playback, optional loop, named browser-local save/load, and discard. Exact built desktop and simulated Quest authored, reopened after reload, and discarded a three-key wave; 123 relevant unit tests, typecheck, build, cannon and Cat Playground apparatus regressions also passed. No physical headset or deployment.
<!-- note:end t-009 -->

## t-020 — A mind for familiars: what do I feel like doing?

<!-- note:begin t-020 -->
Today she only closes the distance when the player walks away, and stands still otherwise (familiar-motion.ts). Uses t-002, t-003 and t-007 as they land and does not wait for them.

Holodeck worker/holodeck-residents-t020-mind-9c3e. One seeded mind (familiar-mind.ts) with needs, temper and a list of moves, feet with a route round furniture (familiar-motion.ts, familiar-route.ts) and a body that plays any clip set (familiarBody.ts). Debbie has thirteen moves beside walking and running. Unit tests hold her to four places and six things in three minutes over forty seeds. Call button and one word on the tablet.

Merged in silasfelinus/holodeck PR 624. Checked by unit tests and in a browser with a simulated Quest; not yet on a real headset.
<!-- note:end t-020 -->

## t-022 — Midnight: choose his look

<!-- note:begin t-022 -->
Silas, 2027-01-01: Midnight needs a full mesh replacement, he is just a fill-in. Drawing costs no credits. Keep the sheet in private storage.
2027-01-02: three looks drawn, each front, side and back, and kept in private project storage (none in Git). All three are solid black with no markings, because no picture of him was found and the only description is break-a-leg t-132, a timid black cat. Waiting on Silas to pick one or send a picture; t-032 cannot start without that. Next after the pick: one clean mesh sheet with four legs and tail apart. No credits used.
2027-01-02 03:39Z: Silas picked look 1, the skinny worrier. His sheet is drawn: front, side, back and angled views of the same cat in a standing pose, legs and tail apart, the tail leaning to the same side in front and back. Sheet and separate views are in private project storage, none in Git. No credits used. The mesh in t-032 needs his yes to the Meshy credits first.
<!-- note:end t-022 -->
