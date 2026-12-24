# finders-keepers — task history archive

Full `note:` prose for completed finders-keepers tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Shared Holodeck game and Superfamous map contracts

<!-- note:begin t-002 -->
Brief sections 7, 10, 14 and 15. The proposed district names are not city locations.
Done in holodeck #348. The rules are packages/finders-keepers in holodeck; a location is one file of data in rooms/. A run counts named answers and does not know what they are made of, so the constellation hunt can use the same rules. Runtime contract, entrance request and the Kind Robots link (?visit=finders-keepers) are in holodeck docs/finders-keepers.md. The one launcher for all hunts waits until there is a second location; for now the way in at Slime City Farm and a page button serve.
<!-- note:end t-002 -->

## t-003 — Room-scale calibration and accessible interaction

<!-- note:begin t-003 -->
Holodeck asks only for local-floor today, so the boundary is new. Reuse packages/cube-world/comfort.ts and apps/client/src/xrFit.ts for stance, reach and hands.
Done in holodeck #348. Squares of 2, 2.5 and 3 m, fitted to the headset's own boundary (bounded-floor) or asked for once in VR. Checked in an emulated Quest 2 with a crooked boundary, without one, and seated. A physical boundary has not been tried.
<!-- note:end t-003 -->

## t-004 — Grabbing, throwing and CHOMP collection mechanics

<!-- note:begin t-004 -->
Reuse controllerHands and trackedHands, telekinesis (packages/superfamous/loose.ts) for remote grab and the swept collision in packages/cube-world/toyCollision.ts. The shared-room move protocol has no physics and is not the base for this.
Done in holodeck #348. Grabbing looks through what can be held with an early reject, not a spatial index: a job holds at most about 200 pieces. Volume is on or off for sound and for music. How a throw feels needs a physical headset.
<!-- note:end t-004 -->

## t-008 — Rubber duck arena and large-scale population on Quest 2

<!-- note:begin t-008 -->
Done in holodeck #379. Five jobs in a 1974 bathtub, among them one actual duck, with up to 326 ducks besides the wanted ones. The way in is a rubber duck as high as the circus tent at the end of the side street behind it, inside the hub, with a sign on the ring, a tile on the deck and ?visit=what-the-duck. Order changed by Silas, 2026-12-23 PT: "Start the ducks", ahead of the curio shop; t-007 stays open and is next. All five jobs were played to an end in Chromium and the first one in an emulated Quest 3. Not tried on a physical headset: frame rate, throw feel, comfort. Largest job about 300,000 triangles in some 55 draws. The duck counts and the Quest 2 column in brief section 5 are estimates until the duck steps of the gallery speed test have run on a Quest 2.
<!-- note:end t-008 -->
