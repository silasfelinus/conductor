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

## t-007 — Curio shop and first complete timed challenge

<!-- note:begin t-007 -->
Done in holodeck #474. Started by Silas, 2026-12-27 PT: "Start the curio shop". Way in: The Curio Shop, a haunted shop at the west end of Slime City behind the cemetery; also `?visit=curio-shop` and the clerk's board. Two walls of shelves round the player's own floor, with drawers, trunks and curtains that open and may hide what is wanted. Five jobs: Stock Take (easy), The Disapproval Committee and Suspiciously Normal (normal), Cursed, Itemized and The Last Will of Lady Crumb (hard). Some manifest lines are riddles. No Expert job: the brief's 300 and more things do not fit on shelves round a two metre floor. The design's IKEA furniture is NORMÄL here, an invented flat-pack shop, so no real brand is used. Two players, handing over and the three leaderboards work from the start, on the system of t-020 and t-016. No generated or paid assets.

Checked: 5,700 seeded shops across jobs, floors and eye heights, all fair; every job played to the end with a mouse in Chromium; two pages through a real room service; an emulated Quest 2 walking and sitting. By calculation at most about 205,000 triangles, some 147,000 for each eye in a hard job in the emulated headset. Not tried on a real headset: reach, how a drawer feels, frame rate on a Quest 2. The manual browser regression was not run on the branch. This closes m2.
<!-- note:end t-007 -->

## t-023 — Find the constellations: silly ones, by connecting two stars

<!-- note:begin t-023 -->
Done in holodeck #482. Started by Silas, 2026-12-28 PT: "Start constellations". Way in: Constellation Prize, a giant telescope the wrong way round at the east end of the curio shop's street, one street from the duck; also `?visit=constellation-prize` and the clerk's board. 26 constellations with pictures. Five jobs: Look Up, Somebody Refiled the Sky and Dots, Unjoined under the open sky; The Earth Is in the Way and Advanced Stargazing after it has been removed, the last one over on the third wrong line. The third and the last job hang forgeries among the stars, a constellation with two stars out of place. The marked stars are a red one in a ring and a teal one in a square. The place is a hill at night over the farm, not the farm itself, so that nothing stands in front of a star. Two players and the three leaderboards work from the start. No generated or paid assets. The pull request also stops the right stick from turning the player in any hunt.

Checked: 5,000 seeded skies without a complaint; jobs won and lost with a mouse in Chromium, stars joined by keyboard alone, reduced motion, the skip; two pages through a real room service; an emulated Quest 2 standing and sitting. By calculation at most about 35,000 triangles in some 30 draws. Not tried on a real headset: frame rate on a Quest 2, how stars underfoot feel, the loudness of the bang. The manual browser regression was not run. The longer sweep names some seated monocle rooms of the duck arena; it did so before this change too.
<!-- note:end t-023 -->

## t-008 — Rubber duck arena and large-scale population on Quest 2

<!-- note:begin t-008 -->
Done in holodeck #379. Five jobs in a 1974 bathtub, among them one actual duck, with up to 326 ducks besides the wanted ones. The way in is a rubber duck as high as the circus tent at the end of the side street behind it, inside the hub, with a sign on the ring, a tile on the deck and ?visit=what-the-duck. Order changed by Silas, 2026-12-23 PT: "Start the ducks", ahead of the curio shop; t-007 stays open and is next. All five jobs were played to an end in Chromium and the first one in an emulated Quest 3. Not tried on a physical headset: frame rate, throw feel, comfort. Largest job about 300,000 triangles in some 55 draws. The duck counts and the Quest 2 column in brief section 5 are estimates until the duck steps of the gallery speed test have run on a Quest 2.
<!-- note:end t-008 -->

## t-020 — Cooperative Hunt: two players in one room

<!-- note:begin t-020 -->
Done in holodeck #390. From the clerk's board one player asks for a colleague; everybody else in the Holodeck room gets an invitation, a button on a page and a card in a headset. The room service runs the hunt, on the same live line as WizBattle (`live-games.ts`), so there is one system. Later addition moved first by Silas, 2026-12-23 PT: "Great, I love the execution. We want high priority for two player and leaderboards." Tried with two Chromium pages in both worlds and with a page and an emulated Quest 2: handing over, a dropped line, leaving, a service restart. Not tried with two real headsets: hand-over and throw feel, floors of different sizes, frame rate with a colleague in view.
<!-- note:end t-020 -->

## t-016 — Employee Performance Records: leaderboards for both worlds

<!-- note:begin t-016 -->
Done in holodeck #390, with t-020. Three boards for every job with a clock (headset, page, pairs), kept with the room by the room service and seen only by people who may be in it. 200 a find, 10 a second left, 50 off for each thing sent back. A solo run hands in a receipt that the service plays again in the seeded room and holds against its own clock; a page that hides a mistake is not caught. Anybody can take their name off. Kind Robots' arcade boards are public, so nothing goes there. The store (`game-records.ts`) holds boards for any game: WizBattle's t-013 can use it. Priority set by Silas, 2026-12-23 PT. The Urgent Department Memo and friend challenges, which stood here too, are t-024.
<!-- note:end t-016 -->
