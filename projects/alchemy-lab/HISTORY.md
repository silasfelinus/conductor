# alchemy-lab — task history archive

Full `note:` prose for completed alchemy-lab tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-004 — Register Kind Robots project and art-first browser laboratory

<!-- note:begin t-004 -->
Browser laboratory at /admin/alchemy-lab with an art room at /admin/alchemy-lab-art, kind_robots branch worker/alchemy-lab-t004-laboratory-7f3c. Includes the save endpoints and store for t-005.

Partial browser lab and save implementation merged in kind_robots#8067 at 0c68f3ba0c87898971133874dabb091891edb5a7; exact head d98cfab174917782d20c8bb53dd7115c0351360d passed TypeScript, Contract verifiers, verify, changed-file Prettier and GitGuardian. Worker reported 23 focused tests, component interaction and eight-size layout tests; real-browser visual, touch and sound verification remains. Admin lab and art room are implemented; verify the single conductorSlug Project record, launcher and presentation integration, actual browser/device acceptance and remaining original t-004 scope before completion. t-005 remains Ready with save endpoints/store already merged; verify shared account/browser/VR acceptance before closing. Source branches for #8067 and conductor#9570 confirmed absent. No release or deploy.

Public playtest at /play/alchemy-lab since 2026-12-31 (Silas: yes). kind_robots #8067,
#8069, #8070. Played live as a guest in a browser without WebGL 2; the drawn room was
checked offline only.
<!-- note:end t-004 -->

## t-014 — Owner-only content and artwork review workflow

<!-- note:begin t-014 -->
Owner globe review at /admin/alchemy-lab-art: admin-only GET/POST /api/alchemy- lab/admin-review, stable element ids, per-globe notes, submit-and-continue, review receipts and OPEN Todo reuse. Local tests/alchemyLabReview.test.ts 3/3, vue-tsc passed. Implementation on kind_robots branch cursor/alchemy-lab-t014-review-c7e0 at 7d2040d6.
Reviewer 2026-12-31 PT: merged kind_robots#8077 at 8f46682d3afd75fc22caeeac71b513aa7bb5eacb after latest-head TypeScript, Contract verifiers, verify, Prettier and GitGuardian succeeded. Follow-up notes now stay on the same OPEN Todo. Local tests/alchemyLabReview.test.ts 5/5. Live signed-in production review not claimed; merge is not deploy.
<!-- note:end t-014 -->

## t-010 — Holodeck room, navigation and globe shelf layout

<!-- note:begin t-010 -->
2026-12-31: the room is built on holodeck worker/alchemy-lab-t010-room-r9, its set in kind_robots#8082. Root tests, room service and house kit pass; browser and emulated Quest 2 run in progress. Not measured on a physical headset.
On main in holodeck#559 with its baked set in kind_robots#8082. Real browser and emulated Quest 2 (run 53036672086): in by the list and on foot through the gate, brewed by mouse, keyboard and controller, at most 14 draws and 177k triangles with all 300 found. A physical Quest 2 is not measured.
<!-- note:end t-010 -->

## t-009 — Illustrations and original lab UI art delivered

<!-- note:begin t-009 -->
All 300 globe insides, twelve honor medals, ten finished-shelf scenes, the cauldron, the wall and the laboratory picture are painted (free local painter, no paid credits) and merged in kind_robots #8073, #8076, #8078 and #8090. Checked live 2026-12-31: all 324 pictures answer on the public site, and the flat room and the lectern show them. Not seen: the 3D-drawn room in a browser with WebGL 2, and a finished shelf in play. No skins were painted, because the game has no skin setting yet; paint them with t-006. Five more pictures (grimoire, lectern, scrapbook, workbench, cauldron on black) are painted but not used in the game.
<!-- note:end t-009 -->

## t-017 — Portable cauldron and Endless Ingredient Box

<!-- note:begin t-017 -->
Owner requested January 1 PT: try a portable, seated-or-standing cauldron with a condensed scrollable element gallery. This is a virtual station, not the real-table, real-shelf or throw/regen work in t-016; t-005 retains signed-in rollout evidence and is not marked done here.

Portable station implemented in the isolated Holodeck branch, with existing Keeper, fixed reach placement and a bounded wrapping ingredient list. 28 exact Alchemy regression and station tests passed; client typecheck and production build passed. Actual tablet/browser tests are running; no live deployment or household data.

Holodeck #606 merged at bd945ae9a3ff60ca3405b1da54356b8d85b72c69 with successful hosted checks. The original Alchemy Lab save was verified with Fire + Water discovering Steam in the compact desktop station, then reopening the original lab. The browser rehearsal verified simulated AR tablet summon and XR-session exit cleanup. No physical Quest or live signed-in validation was performed, and no deployment occurred. Real furniture, shelves and smash/regen remain in t-016; signed-in rollout remains tracked separately.
<!-- note:end t-017 -->

## t-013 — Moody original soundtrack, effects and environmental secrets

<!-- note:begin t-013 -->
Owner asked for it January 1 PT ("Start the music"). It needs the browser game (t-004) and the VR room (t-010), which are both on main; t-011 stays open only for a signed-in save seen live, which this does not need.
Browser half ready for review on kind_robots worker/alchemy-lab-t013-music; the Holodeck half follows on a branch of the same name.
On main in both: kind_robots#8096 (browser) and holodeck#617 (VR room). Original theme and sounds composed in code, mute, full-shelf lights, ten hidden notes; the list with answers is utils/alchemyLab/secrets.ts in kind_robots. Played in Chromium wide, on a phone size and in an emulated Quest 2. Not tested: a real headset, sound by ear, a signed-in save.
<!-- note:end t-013 -->

## t-016 — The laboratory in your own room (AR)

<!-- note:begin t-016 -->
Silas, 2027-01-01 PT: "Start the AR lab", and that the music and secrets coordinate with the AR expansion "where reasonable". Re-pointed from t-011, whose code is on Holodeck main and which waits only for a signed-in save seen live; nothing here needs that. Extends the portable station (t-017): one cauldron, its sounds and the secrets that suit a real room, not a second station.
Done 2027-01-02: holodeck#620 on main. The portable cauldron in passthrough AR is now the whole laboratory, set out from the room's own surfaces: cauldron on a table, shelves on a clear wall, globes to the hand from anywhere, smashed ones back, sounds, mute and hidden things included, all from a chair. In the Hidden Worlds register and Clear all; no part of a room is saved. Verified in an emulated Quest 3 in an invented room and by unit tests in the Hidden Worlds fixtures. Not seen yet, for Silas's own visit: feel, frame rate, how his headset labels his room, sound by ear, a signed-in save.
<!-- note:end t-016 -->
