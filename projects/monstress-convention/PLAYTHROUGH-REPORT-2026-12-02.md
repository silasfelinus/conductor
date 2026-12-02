# MONSTRIQUE adversarial playthrough report, 2026-12-02

Task t-012 (adversarial end-to-end playthroughs and visual/performance acceptance preparation). Session
20261202T0100Z-playthrough-x10. Kind Robots base: origin/main 6f070715 (t-029's #6339 included). Fixes are in
kind_robots#6356 (squash a6fc2816). Screenshots are described below, not committed; the run kept them in the
worker's scratchpad.

## Verdict

No blocking issue. Every chapter can be finished at full score in both editions, nothing tried by a fuzzer, a
completionist or a wrong accusation stalls or fails a run, reloads resume exactly, and the general edition never
showed mature text or art. Six bugs were found and fixed (narrator copy, account sync on long cases, the city map
still drawn as vectors, Pip's missing portrait, glyph cast cards in the title scrapbook, sub-44px title-sheet buttons)
plus one small copy fix. What is left is design suggestions and
one art re-render (the convention center), none of which blocks the t-013 production playtest handoff.

## What ran

| Area | How | Result |
| --- | --- | --- |
| Seeded complete runs | New `verifyMonstriquePlaythrough.test.ts`: one continuous case Chapter 1 to 6 per edition, a completionist trying every verb, topic, item, item pair, clue pair, room and investigator swap | Full score in every chapter: mature 205, 64, 74, 94, 104, 114; general 194, 60, 70, 90, 100, 114. All five finale endings open. Mature with romance off still reaches 205 |
| Browser playthrough, Chapter 1 | Playwright on a dev server, mocked adult ADMIN, general edition, 1440x900; 136 taps from an engine-verified plan through the real touch UI (hotspot pins, popover options, bag, notebook compare, map, swap) | Reached The Fifth Hexblade; every step changed the case as planned. Reload on the ending card, Continue resumed the filed case, "Chapter Two: Beach Hex" opened Chapter 2 on the city map |
| Later chapters' key beats | Seeded late-chapter saves for every chapter, loaded through Continue, every room visited via map shortcuts, every ending card opened (all five finale endings) | All 36 rooms reached; every ending card rendered |
| Softlock fuzzing | Existing `verifyMonstriqueNoFail` (every action from every visited state on 216 seeded walks) plus new reload fuzz: a seeded walk per chapter with random save/reload, "ask everything twice" and wrong accusations to everyone | No stall, no failure ending, full ending reachable after every walk |
| Dialogue exhaustion | Completionist asks every topic everywhere; fuzz asks everyone everything twice | Spent topics show disabled with a "spent" tag; asking again is refused with a line and changes nothing |
| Wrong accusation | Marta/scapegoat/killer topics to every hotspot in every chapter (fuzz) plus NoFail's accusation matrix | Always refused with a hint, never an ending |
| Reload / save | Reload after every step of both campaigns (restoreCase round trip); browser reload at the ending card; edition and account switching in the browser | Exact resume. Per-edition, per-account keys (`kr-monstrique-<edition>-v1-<account>`) never collide; mature off/on leaves the other slot untouched. Saves stay version 3 |
| Content off / opt-in | About 2,300 distinct general-edition lines scanned for mature vocabulary; every general-edition state checked against the general save slot's filter; route checks as CHILD+ADMIN and guest | Clean. CHILD+ADMIN and guests get no game screen and no Monstrique link; a mature-off admin gets the general edition with its own slot |
| Visual review | Every room of every chapter, title, settings, scrapbook, bag, notebook, map and every ending at 390x844, 768x1024 and 1440x900 (general), and at 1440 and 390 (mature): 81 room views and 31 screens per run, five runs | See below |
| Accessibility | Keyboard-only path, tab order, popover focus, HUD labels, alt text, caption contrast, reduced motion | Pass. Tab order runs stage, hotspots, HUD, caption; arrow keys step between hotspots; Enter opens the options with focus inside, Escape closes and returns focus; every HUD button is named; painted backdrops carry descriptive alt; caption contrast 15.1:1 (white on #20253a, 19.2px desktop, 15.2px phone); with reduced motion no stage animation runs |
| Performance | Asset sizes on disk, production fetch timing | 581 WebP files, 15 MB in all; largest 212 KB (ending plate), room backdrops 133 KB average (max 179 KB), portraits 10 KB, icons 6 to 19 KB. Nothing heavy or uncompressed. Production serves a 120 to 217 KB painting in 0.8 to 0.95 s cold |
| Production art | HEAD on every one of the 583 art URLs the game references (stageArt, stage objects, cutscene panels, rigs, trailer, endings, front page) | All 583 return 200 image/webp on kindrobots.org with byte sizes identical to origin/main. Production is on 4033296d, which includes #6296, #6309, #6322 and #6339, so the t-029 map, scrapbook and clue art is live (it was still pending deploy earlier in the day). The city map painting and Pip's portrait wired here are pending the next deploy |

## Bugs found and fixed (kind_robots#6356, squash a6fc2816)

1. **The narrator mangled names.** The fallback line for an unscripted verb was built as `"the " + label.toLowerCase()`:
   "You can't take the the forty-foot screen", "Iris reaches for the dee dee, carhop on roller skates", "Iris tries the
   odette's purse on it", "the a scoop of motel ice", and every proper name came out lower case, in every
   room. Now `inlineName()` names people, keeps possessives, keeps a label's own "The" and keeps capitals.
2. **Account sync stopped on long cases.** Every move appended a transcript line forever; the completionist mature
   case reached 250 KB by the finale and a real player's passes the 512 KB account-save limit, after which the server
   refuses the save and cross-device sync silently goes offline. The stores now keep the last 200 lines (counting the
   rest), old oversized saves trim on load, and move counts and the narrator's rotation are unchanged.
3. **The Midnight City map was still the vector set.** CH1-CITY-AND-CONVENTION-R1 delivered its painting (280964) on
   2026-11-28 and nobody wired it; the map opens every chapter after the first. Wired with retouched lettering (STARLITE,
   HEX, CONVENTION, LATE SHOW, a blank drive-in screen), hotspots moved onto the painted drive-in, joke shop, mansion
   and sewer grate, and a walk area on the lookout platform.
4. **Pip's scrapbook cast page had no painting** (the only one). Queued in `art/UI-PORTRAITS-R2.yaml` (krea2, ArtJob
   80368), delivered as ArtImage 284076 (isMature false, seed and prompt match, on model: walrus moustache, flat cap,
   flannel, overalls with a legible PIP patch) and wired as his portrait.
5. **The title scrapbook's People cards** showed a glyph on a gradient for Iris, Norb, Odette and Violet although their
   painted busts exist; they show the busts now in both editions (the faceless Hidden Hand keeps its tile).
6. **Title-sheet touch targets under 44px.** The back button was 42px and the settings arrows 36px at phone width;
   both are 44px now.
7. Copy: the city map and the convention center read "GROUND FLOOR" over their titles; they now say MIDNIGHT CITY and
   DOWNTOWN like every other city room.

Regression tests for all of them are in `verifyMonstriquePlaythrough.test.ts` (contract shard 4, about 35 s), with the
updated art-pipeline, art-fix and navigation contracts.

## Visual review notes

- Painted art everywhere except the convention center (below). The only vector glyph on the stage is the caption's
  fold chevron, for which no painted icon exists.
- No horizontal page scroll at any width; every stage control is at least 44px; every visible button has an accessible
  name; every image has alt (decorative icons carry empty alt beside their text labels).
- Iris's lips are berry on her rig and portraits, never black; Norb's lens is on his right eye (viewer's left) on the
  stage, the ending plates and the portraits.
- At 390 and 768 the stage is a portrait window that follows Iris, so pins beyond the window are reached by walking
  (the t-028 design Silas passed on 2026-12-01); none is cut off at the edge of the painting.
- At 1440 the docked caption covers the bottom fifth of the stage. One pin is fully under it in every
  chapter: the ice alcove's sewer hatch (68,87). Folding the caption reveals it, and asking Dolores about the 1963 roadshow
  is a second route to the same Chapter 5 sewer lead, so it is not a lockout.
- Representative screenshots: the painted city map at 1440 (Chapter 1, Norb's STARLITE line), Room 205 at 390 with the
  caption and both ghosts, the Little Miss Somebody ending card at 768, the vector convention center at 1440, and the
  full Chapter 1 run's Fifth Hexblade ending card at 1440.

## Open issues, ranked

Nothing blocks t-013. Suggestions, most useful first:

1. **Re-render the convention center** (art). The delivered painting (280966) puts a crowd of screaming male monsters on
   the back wall and three men's headshots on Cleo's signing table, on a franchise of monster women, and has no tour
   poster where the Six Decades of Screams hotspot sits, so it was left unwired and the room stays vector. A krea2 re-render
   cell was written (female line-up on a framed tour sign, Cleo's own headshots, carpet floor) but not submitted: the
   session's permission check allowed only the Pip cell this task asked for. Submit it as
   `art/CH1-CITY-AND-CONVENTION-R2.yaml` when approved, then wire it the way the city map was.
2. **Caption dock and low pins at desktop** (UX). Auto-fold the docked caption after a few seconds, or lift pins that sit
   under it, so the ice alcove's sewer hatch is visible without folding.
3. **Static art caching** (performance, site-wide). `/monstress-convention/**` is served without Cache-Control; an
   immutable or long max-age rule would save every revisit a revalidation per image (a room view loads about 20).
4. **Header subtitle** (copy). The site header keeps "The Last Call · Two ghost witnesses. One suspicious motel." in every
   chapter; it could follow the chapter being played.
5. **Settings "Dashboard icon" pin** (site-wide component) is 32px tall at phone width.

## Fun and clarity notes

- Chapter One reads well: Norb's opener sets the goal, every refusal names what is missing in his voice, the notebook's
  "tap two to compare" is clear, and the filing card says where the case goes next.
- The narrator's fallback jokes are good once the names read right; they were the most-seen broken copy in the game.
- Chapter openings land on the city map; with the painting in place it now reads as a place to choose rather than a
  placeholder room.
- No dead-end feeling found: with everything asked, something is always left to try (travel, a compare or the filing),
  which the fuzz asserts at every step.

## Appendix: proposed convention center re-render (not submitted)

Same header as CH1-CITY-AND-CONVENTION-R1 (krea2, 1344x768, is_mature false, private, priority 60), one cell
`mc-ch1-bg-convention-center-r2`, seed 1142003, asset `monstress-convention/rooms/convention-center`. The prompt passes
`enqueue_art_requests.py`'s dry-run contract:

```text
Hand-painted 2D point-and-click adventure game background painting, 1990s comedy adventure meets modern HD cartoon,
bold ink outlines, painted detail, warm stage lights against magenta neon. The empty lobby of a fan convention
celebrating sixty years of MONSTRIQUE, a glamorous franchise of monster WOMEN pop stars and starlets. In the middle
of the back wall hangs one big glossy framed tour sign reading SIX DECADES OF SCREAMS above a row of six glamorous
female monster silhouettes in sequinned gowns, a mummy, a gill-finned lagoon girl, a stitched science girl, a wolf
girl, a slime girl and a bat-winged girl, all women, posed like a girl group. Velvet banners in magenta hang down
both side walls. Glass display cases of vintage monster-girl fashion dolls and framed record sleeves line the back
wall either side of the sign, with merchandise racks, a velvet rope queue line and a popcorn cart at the left. At
the right an autograph signing table draped in loose linen bandages, stacked glossy headshots of an elegant bandaged
mummy woman with dark eyes and gold jewellery, a gold pen and a little folded reserved placard, with an empty gilded
chair behind it. A polished patterned carpet fills the lower third, open and deserted, an unpeopled stage for
characters to walk across. Festive, slightly seedy and comic.
```
