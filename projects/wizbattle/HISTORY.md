# wizbattle — task history archive

Full `note:` prose for completed wizbattle tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-006 — Complete magical weapon and power roster

<!-- note:begin t-006 -->
First part in holodeck#351: six weapons, superballs, fireballs, mines, turrets, buddies, guard, dash, 34 mutations, caps and owner attribution. Left: tuning from real play and the extreme stacked builds that turns up.
holodeck#370, after the owner's first match in a headset (2026-12-24): nothing pays only once its owner is out (Volatile removed), sizes that change during a round and move the wearer's own eyes, shots up to 1.7 m wide, ten new powers including the Bowling Gland weapon, 43 mutations, 7 weapons, 18 combos. Each measured against plain bots; everything stacked on eight bots stays in bounds. Not yet seen in a real headset; that belongs to t-015.
<!-- note:end t-006 -->

## t-008 — Multiplayer transport, lobby and reconnect

<!-- note:begin t-008 -->
t-003 and t-005 are done. The match runs from plain JSON state and checked inputs at 60 steps a second, ready for the room service; see docs/wizbattle.md in Holodeck.
Implementation on Holodeck branch worker/wizbattle-t-008-multiplayer: matches between people run by the room service, on the page and in a headset.
Merged in holodeck#371: a match is opened from the console, everybody else in the room is told, one press joins. The room service runs it; how it works is in Holodeck's docs/wizbattle.md, Among people. Tested by simulated lines, two real sockets and a CI browser with an emulated Quest beside a page. Not tested: two real people, or a real headset among people (t-019, t-015).
<!-- note:end t-008 -->

## t-004 — P0: the whole screen for a battle, touch, gamepad and headset comfort

<!-- note:begin t-004 -->
First part in holodeck#351: page and headset controls, 45 degree turns, calmer effects and a vignette with gentle comfort, emulated Quest smoke. holodeck#377: the tablet stays away in a match. Widened on 2026-12-24 to his P0 item; the tutorial moved to the Mutation Laboratory (t-020), verification across devices to t-019, mutations worked by hand to t-026.
holodeck#382 (and #401 for its browser test), 2026-12-24: the whole display on every device, thumbs, controller, settings, wrist display, headset comfort. Already covers of t-019: matches open to everybody, headsets or screens, and a limit on real steps. Never tried on a real phone, tablet, controller or headset.
<!-- note:end t-004 -->

## t-036 — P0: a comfortable third person view, on a screen first and then in a headset

<!-- note:begin t-036 -->
Builds on t-004 (holodeck#382), t-018 (holodeck#383) and t-020 (holodeck#386) and merges after them.
Done 2026-12-24. On a screen in holodeck#392, in a headset (the arena as a model on a table, the wearer never moved) in holodeck#395; how it works is in Holodeck's docs/wizbattle.md, Third person. Tried by tests, a test browser and an emulated headset; how it feels to people and the frame rate on a Quest 2 are for t-015.
<!-- note:end t-036 -->

## t-037 — WizBattle's own front end in Kind Robots, for play without a headset

<!-- note:begin t-037 -->
kind_robots `/play/wizbattle`; `scripts/wizbattle/copy.mjs` there brings Holodeck's newest over. Matches among people run in the site's own server, with guests by link. Holodeck rooms and the site are separate halls. Overlaps with t-002, which keeps the scores, collection and review surface.

Kind Robots #7852 (merge 1c6cc36b2839dcac40b37df9c9d5ec4884b2d3dc) and #7856 (merge 80555e12d8a9c36b01b51871cbbc7db513b85f5d) both merged with all four PR workflows successful. Author tested the game's code through a round, mutation, third person, pause, Laboratory and leaving, including two clients (one guest) in a match through built Nitro; live page checked at 1440, 844, 768 and 500 px, built game exercised in a software rendering rig, and live socket guest-link access and rejection of invalid sessions verified. No actual phone/computer or two live accounts played; retain device/game QA in t-015. Supersedes the bookkeeping-only conflict in Conductor #9375 without overwriting adjacent t-038.
<!-- note:end t-037 -->

## t-024 — P1: movement mutations, first five: Rocket Butt, Frog Legs, Burrow, Grapple Tongue, Blink

<!-- note:begin t-024 -->
Frog Legs exists as one more jump in the air and higher ones (holodeck#351); this makes it the charged, bouncing one.
Merged 2026-12-25 (holodeck#436, copied to Kind Robots in kind_robots#7874). Docs: Holodeck docs/wizbattle.md, Getting about. A test browser and an emulated Quest have used it; no real headset, phone or controller has, and how a leap or a jet feels in first person in a headset is for Silas to say.
<!-- note:end t-024 -->
