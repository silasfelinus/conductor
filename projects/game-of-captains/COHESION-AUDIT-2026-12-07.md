# Space Couch cohesion audit — 2026-12-07 PT

Silas asked for Space Couch to be taken back to human-playtest ready. He also
asked for a check of whether the many plans add up to one cohesive game with a
full game underneath. This audit compares the owner direction in
[MULTIPLAYER-BRIEF.md](MULTIPLAYER-BRIEF.md) and the main-game standard against
what was actually built.

## Verdict

The suspicion was right for the versus mode. **Classic Solo** was a complete game.
**Expedition / versus mode** was not: it was a match shell with cards that had
names but no gameplay identity, and its board read as a web form.

That gap is now closed by Grand Tour (kind_robots #6802). The art-visibility
gate and the rerolls were resolved on 2026-12-08 (kind_robots #6812; see below).
What remains is the post-deploy check in t-057.

## Vision versus what was built

| Owner direction (brief) | Before today | Now (kind_robots #6802) |
| --- | --- | --- |
| Captains have asymmetric starts and one distinctive power each | Names plus a skill bonus; no powers | 8 unique captain powers. Card faces print the engine's own text. |
| Crew: unique skills and combinations | Skill and strength numbers only | 16 traits: medic, mentor, rescuer, gardener, haggler, tinker, showboat and more. |
| Redshirts: expendable, with rescue and real loss | Catalog differences only. The brief itself said "rescue remains content work". | Hazards strand redshirts. Rescue costs 2 credits (free with a rescuer) and gives +1 prestige. Each stranded redshirt costs 2 prestige at game end. |
| Planets with discoveries and ethical choices | One roll for rewards | Claim (profit) or Aid the locals (prestige, aid bonuses). |
| Casinos with risk/reward and clear odds | Every casino was Nerve; one wager | Cash out, Wager 2 to win 4 on 4–6, or Hustle. Skills rotate. Odds are shown before committing. |
| Hidden aliens reward distinct behaviour | Revealed by matching card kind | 14 behaviours (wager win, Aid, solo win, rescue, full couch…). The couch sees a hint; rivals do not. |
| Couch size is a trade-off, not a runaway engine | Seats with escalating cost | Seats plus upkeep beyond three seats. Attachments go behind the backrest. |
| Balance by simulation; no identical effects under different names | 144 strategy simulations | 240 seeded matches in CI. Each captain's win index stays within 0.7–1.5 (actual 0.89–1.29). Aliens are revealed for over 30% of couches and passes stay under 20%. |
| Art-first single-screen board, not a web app | Web-app panel layout with daisyUI forms | A velvet couch over Jupiter: rival medallions, destination cards, an approach tray with odds, risk and reward, the draft and market on the shared card hand, a couch footer with seats, attachments, fatigue and stranded redshirts, and a podium. Verified at 390, 768, 1024 and 1440. |
| Illustrated launcher | A small "EXPEDITION" pill among the extras | A primary GRAND TOUR · VERSUS menu button and painted mode tiles. |
| Asynchronous mixed human/CPU online play with recap | Built | Kept and re-verified in the browser: a 3-couch match with 2 humans and a CPU, 26 isolated human turns, then rematch. |
| Sound | Classic only; versus was silent | Versus plays the couch cues (launch, crew, success, disaster, redshirt lost, ending) and the away mood. |
| Classic Solo kept intact | Intact | Intact. Its rules are unchanged; it gains 99 consequence plates, 20 casino plates, 17 collector option plates, the long-way-round plate and two painted endings. |

Partial against the brief, recorded rather than invented as new tasks:

- **No galactic route.** The brief describes "a galactic route" board. Grand
  Tour uses a destination row each round and has no route map.
- **No puzzles.** Planets have no puzzle encounters. The ethical choice is the
  Claim/Aid stance.
- **Attachments are not painted on.** Couch additions appear as painted slots
  behind the backrest, not drawn onto the couch.

These are design-expansion ideas, not defects. They belong in a non-blocking
backlog only if Silas wants them after playtesting.

## Art

Curated in the browser on contact sheets on 2026-12-07; every verdict is
recorded per subject in its ledger.

| Set | Keep | Reject | Retired |
| --- | --- | --- | --- |
| t-048 (86) | 75 | 11 | – |
| CONSEQUENCES-MISSING | 47 | 4 | – |
| COLLECTOR-CHOICE-OUTCOMES | 17 | 1 | – |
| Expedition cards (20) | 18 | 2 (captain Pip, crew Lumen) | – |
| ETHICAL-ORDER-OUTCOMES | – | – | 90 (each trio repeats one setting) |
| ETHICAL-OUTCOMES | – | – | 10 (superseded) |
| ACT-THREE-CHAPTER-NINE-SCENES | – | – | 12 (no slot; already covered) |

The rejects and the two earlier redo verdicts make 20 rerolls, ArtJobs
81818–81837 in `art/CURATION-REDO-3.yaml`.

**2026-12-08 update.** All 20 rerolls were curated: 18 kept and 2 rejected. The
two rejects (gift-shop override-failure and open-pocket-rooms failure) were kept
on their second render (81839, 81840). Every keeper is wired in kind_robots
#6812. `COUCH_CONSEQUENCE_ART_AWAITING_REDO` is empty, and all 20 expedition card
slots carry curated art.

## Genuine gate: who can see the art

`/api/game-of-captains/onboarding-art` returns only ArtImages that are public or
owned by the viewer.

Production check on 2026-12-07:

| Viewer | Painted images returned |
| --- | --- |
| Anonymous | 0 |
| Admin | 1,314 |

So every non-Silas player sees fallbacks for all wired Space Couch paintings.
Serving curated game art publicly is a publication decision, so it is Silas's
call, not an agent's.

**Resolved 2026-12-08.** Silas: "yes, serve curated Space Couch art to all
players". kind_robots #6812 treats the game's curated runtime maps (painted,
trio and resolved alien art) as published game art, following the Deepheart
precedent. It serves only IDs that are active and explicitly non-mature, and it
never changes `isPublic`, so galleries keep the owner's choice. It takes effect
at the next scheduled deploy; t-057 holds the logged-out check.

## Canon defect

`front/splash.webp` shows a conventional starship bridge, which breaks the
couch canon (the red couch is the ship). It should be re-rendered with the
couch and the force bubble.

**Fixed 2026-12-08.** The first reroll (81838) still read as a bridge and was
rejected. The second (81850, ArtImage 287967) shows the red couch in open space
with its crew and is now `public/game-of-captains/front/splash.webp`
(kind_robots #6812).

## Shared-component finding

`kr-choice-hand.vue` sizes its fan without the 1.12× focus zoom. With 7 or more
cards the hand spills about 6% past each edge of its container. Grand Tour
compensates with padding. The shared formula needs its own PR because 16 games
use it.

**Fixed 2026-12-08 (kind_robots #6817, squash 82f07c88).** The overflow was
larger than estimated: from 4 cards up, by as much as 63px a side, because the
budget also ignored the end cards' negative margins and tilt. The fan now
reserves the end-card turn or the lift, whichever is larger, and a browser test
measures 630 hand states in CI. Grand Tour's padding workaround is removed.

## Playtest readiness

| Area | Status |
| --- | --- |
| Rules, balance, replay, saves | Done; covered in CI |
| Board, launcher, sound | Done; checked in the browser at 4 widths |
| Online asynchronous play: mixed seats, inbox, recap, resign, rematch | Done; checked in the browser |
| Classic compatibility | All 41 Game of Captains and Space Couch suites pass on the merged tree |
| Art | Every reroll curated and wired (2026-12-08); t-048, t-049 and t-056 done |
| Art visible to non-owner players | Approved by Silas 2026-12-08; verified live logged out: 1,471 paintings, 125 alien images, files served without auth |

**Handoff 2026-12-08:** t-057 done. Space Couch is back in `playtest`/`normal` and kind_robots#4182 is flagged and closed.
