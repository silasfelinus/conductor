# The toybox and the familiars

Owner direction, Silas, 2027-01-01 PT: "I want a targeted push to improve the collection." "I legitimately want enough fun
experiences that there's always something to play and discover." Familiars "should interact and navigate the space on their own
recognizance with multiple animations to traverse and idle and interact with user." "Midnight needs a full mesh
replacement." "We should always be generating custom meshes, not just using geometry unless it's a very straightforward
design (bubbles, for example)." He also wants one deck to hold that can be set to tarot cards, Kind Robots resources such
as characters, or standard cards. He sent a longer design with targets by group; those targets are kept below.

Lines marked **Agent note** are not his words.

Tasks: [Holodeck](roadmap.yaml) m16 (t-240 to t-274), [Holodeck Residents](../holodeck-residents/roadmap.yaml) m3 and m4
(t-020 to t-032), [Hidden Worlds](../hidden-worlds/roadmap.yaml) t-073 and t-074. Ids start at t-240 to stay clear of
work being added at the same time.

## 1. What there is today

**Agent note.** Read in Holodeck at `4e1de5606ab74fd8b2019cf3242e10cc1cb50ba0` on 2027-01-01 PT. The 244 toy, deck, familiar and Hidden Worlds tests
pass there and the client builds. Each toy's body was drawn and looked at. Nothing was tried on a headset for this audit.

- **Twenty toys are registered** (`packages/toys/items.ts`) and nineteen are different things: the bubble gun and the
  bubble fish do the same job. All twenty are shaped in code. None has a mesh of its own.
- **Ten look good** because they were sculpted with care. **Nine look like placeholders.** The juggling ball may stay a ball.
- **Toys meet the room, not each other.** In VR they bounce off walls and furniture. In AR they know the floor and one wall
  that somebody confirmed by hand. Nobody else in a room sees them.
- **One familiar works: Debbie.** She follows, takes steering, and plays Idle or Walk on request. She does not wander, and in AR she stands
  on one spot. Midnight exists only as a small private model for one scene in the high dive.
- **The deck can be held** (t-205, after this audit). Standard and Kind Robots cards have painted faces and are shuffled,
  drawn, fanned, flipped, dealt and thrown in VR, AR and on the page. Tarot (t-206) and resource cards (t-207) are next.
- **The tablet is full.** Eleven toys in three columns leaves each card 54 pixels high, and its name takes 32 of them.

| Toy | VR and flat | AR | Body | Group | Note |
| --- | --- | --- | --- | --- | --- |
| Superball launcher | works | works | sculpted in code | Build | Passes through other toys; in AR also through tables and the ceiling |
| Laser gun | works | works | sculpted in code | extra | Leaves cartoon cracks on the confirmed wall in AR |
| Cat bazooka | works | works | sculpted in code | extra | Nine cats stroll home; in AR they know only the floor and one wall |
| Trampoline | works | bounces toys | sculpted in code | Build | Never moves the player in AR, on purpose |
| Boomerang | works | works | plain | Build | Grip, flight and catch redone after the first AR playtest |
| Suction-cup gun | AR only | works | plain | Build | Two approved prop models wait in private storage |
| Juggling ball | works | works | plain, may stay | Circus | |
| Juggling club | works | works | plain | Circus | Cannot be caught by the handle |
| Juggling torch | works | works | plain | Circus | The flame does not move |
| Magic top hat | works | works | plain | Magic | Three surprises, each gone after four seconds |
| Stage puffer | works | works | plain | Circus | One small puff |
| Rainbow butterfly | works | works | sculpted in code | extra | |
| Sparkler | works | works | sculpted in code | extra | |
| Rainbow brush | works | works | sculpted in code | Paint | Colors, eraser, one saved drawing; no undo or widths |
| Fire poi | works | works, as a pair | plain | Circus | VR still equips one at a time |
| Confetti cannon | works | works | sculpted in code | extra | |
| Bubble fish | works | works | sculpted in code | Games, as bubble popping | |
| Pocket disco | works | works | sculpted in code | extra | |
| Bubble machine | works | works | plain | extra | Wind and pops added after the first AR playtest |
| Bubble gun | works | hidden | plain | retire | Same as the bubble fish |

| Beside the toys | State |
| --- | --- |
| Portable cauldron | Works in VR, AR and flat with the real recipes and saves. A ball, a ring and a disc for a body. |
| Popup targets: bullseye, mosquito, balloon | AR only, one at a time, standing still |
| Card decks | Held in VR, AR and on the page since t-205; tablet sets what is in them |
| Debbie | Custom mesh with seven clips; as a familiar she stands, walks and runs |
| Handheld video player | Works for its owner; not a toy |

**Played in a headset, as far as any record shows:** the first AR playtest covered the bubble machine, boomerang,
superballs, trampoline, brush and poi. What he found was then fixed and checked only in an emulator. No record shows the
hat, the juggling kit, the targets, the suction-cup gun, the cauldron or Debbie in a headset.

## 2. What is missing most

1. **Life.** Familiars have no will of their own, and only one can be out.
2. **Chemistry.** Toys ignore each other, so nothing surprising can follow from two of them.
3. **Discovery.** Three hat surprises are the only secrets in the toybox.
4. **Whole groups.** Music has none, tabletop has one deck, curiosities have none.
5. **Bodies.** Eighteen toys and the cauldron need a custom mesh under his rule, the plain ones first. The bubble gun
   retires and the ball may stay a ball.

**Agent note.** The owner's private library already holds 17 animated cats and 26 animated creatures, with 12 to 32 clips each,
converted in December (t-091). None of them is a familiar yet. That is the shortest way to lively ones.

## 3. The hundred

The numbered [100-interactive collection draft](TOYBOX-100.md) gives each proposed slot a name, play mechanic, audit baseline and existing task owner.

His target. "Have" means it works today, whatever its body looks like.

| Group | Target | Have | The rest, with the task that brings it |
| --- | ---: | ---: | --- |
| Circus | 14 | 5: ball, club, torch, poi, puffer | rings t-244; plates, hoop, contact ball t-253; diabolo, devil sticks, staff, levitation wand, light poi t-254 |
| Magic | 14 | 2: top hat, cauldron | wand, spellbook, shrink ray t-256; snow globe, crystal ball, lantern, weather orb t-257; potions, beans, mirror, pocket portals, summoning circle t-258 |
| Build | 14 | 4: superballs, trampoline, suction-cup gun, boomerang | slingshot t-209; dominoes, blocks t-250; marbles, tiles t-259; chain reaction kit, wind machine t-260; gravity gun hidden-worlds t-009; car, flying saucer hidden-worlds t-010 |
| Music | 10 | 0 | drums, handpan, xylophone t-261; theremin, laser harp, baton t-262; loops, sound blocks, music boxes, jukebox t-263 |
| Paint | 10 | 1: rainbow brush | kaleidoscope, light ribbon t-264; spray, stamps t-265; clay, wheel t-266; puppets, stage, camera t-267 |
| Games | 12 | 4: bullseye, mosquito, balloon, bubble popping | ring toss, basketball, darts, bowling t-268; mini golf, pinball, cup-and-ball, creature net t-269 |
| Tabletop | 8 | 1: deck | tarot and resource cards for it t-206, t-207; dice, chips, hourglass, spinner, stand, board, pieces t-251 |
| Curiosities | 6 | 0 | chest, egg t-270; impossible door, pocket universe t-271; telephone, puzzle box t-272 |
| Familiars | 12 | 1: Debbie | residents t-021 to t-032 |
| **Total** | **100** | **18** | **82** |

Seven more that he has are on no list: laser gun, cat bazooka, butterfly, sparkler, confetti cannon, pocket disco and bubble
machine. They stay, as extras over the hundred.

## 4. Build order

Each step ends with something new to play. Lanes run side by side, one agent each.

| | Toys | Physics | Familiars | Bodies |
| --- | --- | --- | --- | --- |
| **First** | The deck in the hand (t-205), the hat's two dozen surprises (t-245) | Toys knock into each other (t-243), the whole room counts in AR (hidden-worlds t-073) | The first cat with a life (residents t-021), a mind for familiars (t-020) | Midnight's look (residents t-022) |
| **Second** | Toybox tablet (t-242), toy cupboard (t-241), juggling that keeps going (t-244) | Set it down and it stays (hidden-worlds t-074) | Touch, call, fetch (t-024), the Familiar page (t-025), walking in the real room (t-023) | Toys wear a mesh (t-247), Midnight's new body (residents t-032) |
| **Third** | Tarot and resource cards (t-206, t-207), instruments (t-261), brush two (t-264), targets everywhere (t-246) | Dominoes and blocks (t-250) | Familiars play with toys (t-026), together (t-027) | The ten plainest toys (t-248) |
| **Then** | One batch at a time from circus, magic, arcade, paint, music and curiosities | Marbles, chain reactions | Dragon, fairy, slime, robot, possums | The sculpted ten (t-249) |

The register (t-240) is small and goes alongside the first step. The Wonder Journal (t-273) starts once the hat has secrets to keep.

## 5. When a toy is finished

1. An original textured mesh, or a plain thing that may be code: ball, bubble, block, domino, tile, chip, die, ring, hoop,
   card, rope, paint, light, smoke. A gray stand-in is never finished.
2. Its own picture on the tablet, and a place in the cupboard.
3. True size and a grip that looks right in either hand, with a one-hand and a seated way to play.
4. It falls, rolls, bounces and rests against the room and against other toys.
5. It does what it promises, with sound and a pulse in the controller where a real one would have them.
6. At least one thing to find out that no label mentions.
7. It works in VR and AR, and on the page where that makes sense. Where it cannot, the tablet says so.
8. It puts away cleanly, keeps its limit on how much it leaves about, and obeys motion, flash and effect settings.
9. Quest 2 stays at 72 frames a second. A headset try is recorded with its date, or the register says there was none.

A familiar also needs three ways to move, three idles and three answers to the player, moves without being told to, and has
a mesh of its own. Private animals and people never appear in Git by name, picture or asset ID.

## 6. Bodies, and what they cost

**Agent note.** About 80 props need a mesh: some 20 that exist and some 60 to come. This is a count by eye, not a quote. The studio PC makes a colored prop in
6.5 to 11.4 minutes for no credits (t-015), so all 80 are roughly 12 hours of its graphics card, shared with the art queue.
The same 80 on Meshy would be about 2,400 credits at 30 each, and the last recorded balance was 1,126 on 2026-12-29.

So props come from the PC, and Meshy is kept for animals, faces and markings. Its color correction (t-015) has to be run on
the PC first. The familiars that may need Meshy: Midnight, 60 credits at most; the five household animals, 105 quoted in
t-185; a dragon, fairy and robot only if the private library has nothing that fits. **No credits are approved by this
document.** Every batch is asked for separately.

## 7. Choices that are Silas's

1. Midnight's look, from drawings, and then up to 60 Meshy credits (residents t-022, t-032).
2. Whether a character card set on the floor may call that character (t-252). On 2026-12-30 he asked for cards that spawn
   nothing. His newer design proposes this. Drawing a card never summons either way.

Everything else has a sensible default and waits for nobody.

## 8. Who owns what

| Part | Owner |
| --- | --- |
| Toys, decks, cupboard, tablet, toy meshes | Holodeck m16, with t-194 to t-201 for sharing, saving and the Imaginarium |
| Familiars | Holodeck Residents. Debbie's clips and the possums' rig stay with Break a Leg |
| Anything that reads the real room; gravity gun, seeds, car and saucer | Hidden Worlds |
| Recipes, globes and alchemy saves | Alchemy Lab (t-011, t-012, t-016) |
| Sound engine, songs, full instruments | Kind Band and Resonance Worlds |
| Household animals' meshes and rooms at home | Holodeck t-185, Spatial Twin t-015 |

Every toy is built once and used everywhere: circus gear in Break a Leg, magic in Alchemy Lab, instruments in the music worlds.

This replaces the draft in pull request 9644, whose sixteen tasks are all covered here under new numbers.
