# Finders Keepers: Design Brief

From Silas's design of 2026-12-22 PT. The whole design is here. Where its newer part (the title, the
Department, Dimensional Contraband, the interface names) differed from the older part, the newer part won.
Numbers are his initial targets. Text marked **Agent note** was added while registering the project. Later
additions carry their date.

- **Title:** Finders Keepers. Long form: *Finders Keepers: The Department of Misplaced Things*.
- **What it is:** an absurdist VR scavenger hunt through the misplaced objects of the multiverse.
- **Tagline:** Find it. Grab it. Shred it. Ask no questions.
- **Where it runs:** an independent Conductor project with Holodeck as its runtime. The Superfamous world map
  has the entrances to its themed locations, and each location is a replayable attraction with its own
  look, soundtrack, environmental jokes and increasingly ridiculous challenges.
- **Philosophy:** part Where's Waldo, part hidden-object adventure, part physical comedy. Every room should
  entertain people who are not particularly good at finding things.

Sections: [Department](#1-the-department-of-misplaced-things), [loop](#2-core-gameplay-loop),
[worlds](#3-the-worlds), [constellations](#find-the-constellations), [rooms](#4-physical-room-design), [difficulty](#5-escalating-difficulty),
[challenges](#6-challenge-types), [randomization](#7-randomization-that-works), [CHOMP](#8-chomp-the-magical-shredder),
[progression](#9-progression-and-rewards), [entrances](#10-superfamous-map-and-hub-launcher),
[assets](#11-asset-production), [Hunt Workshop](#12-hunt-workshop), [technical](#13-technical-priorities),
[reuse](#14-what-exists-already), [conflicts](#15-where-the-design-and-what-exists-disagree),
[open questions](#16-open-questions).

## 1. The Department of Misplaced Things

*Restoring order to the multiverse since approximately Thursday.*

The premise: reality has a terrible inventory management system. The Department is the fictional organization
that employs the player, a newly recruited **Dimensional Recovery Specialist**, responsible for locating
missing objects, correcting dimensional anomalies and returning misplaced belongings through CHOMP. Not every
assignment is an anomaly. The Department also handles ordinary lost property, inexplicable infestations and
requests from deeply confused citizens.

The Department is the connective tissue between the attractions; Finders Keepers stays the recognizable game
brand. It is also a virtually unlimited excuse for new environments, objects and challenges.

### Interface names

| UI element | In-world name |
| --- | --- |
| Main menu | Department Headquarters |
| Level selection | Assignment Bureau |
| Target list | Recovery Manifest |
| Timer | Dimensional Stability Window |
| Difficulty | Anomaly Classification |
| Achievements | Employee Commendations |
| Leaderboards | Employee Performance Records |
| Daily challenges | Urgent Department Memo |
| Level results | Incident Report |
| Room editor | Dimensional Engineering Division |

### Briefings

Each mission starts with a short, procedurally selected bureaucratic briefing:

> **INCIDENT #00427**
> Eleven blue rubber ducks have infiltrated a dimension exclusively licensed for yellow rubber ducks. Their
> intentions remain unclear.
> Recover the unauthorized ducks. Do not negotiate.

### Running jokes

The Department has its own logo, official seals, employee identification cards, motivational posters, hold
music and contradictory safety notices.

- Every object has a home. Some have restraining orders.
- Please do not feed CHOMP after the invention of midnight.
- Employee of the Month has been missing since February.
- The Department is not responsible for duplicate versions of yourself.
- Reality is a shared workspace. Please tidy up.

### Headquarters, eventually

Department headquarters eventually becomes a physical Holodeck room, with filing cabinets, trophies from
completed missions, dimensional portals and an employee break room holding objects from wildly incompatible
realities.

## 2. Core gameplay loop

1. Enter a colorful, densely populated room.
2. Receive a list of objects to find, with pictures and occasionally cryptic descriptions.
3. Physically walk around, crouch, inspect shelves and look behind objects.
4. Grab targets and toss them into the magical collection portal.
5. Receive satisfying visual effects, ridiculous sound effects and points.
6. Complete the list, earn medals, unlock challenges and chase personal records.

The portal looks and sounds suspiciously like an industrial shredder. Management insists that all objects are
being safely relocated. Management cannot be reached for comment.

## 3. The worlds

1. **The Haystack Incident.** The tutorial. Find an absurdly oversized needle in a haystack. Learn grabbing,
   inspecting, throwing and using the portal. Later challenges have progressively smaller needles and
   increasingly unreasonable quantities of hay.
2. **Curiosities & Questionable Decisions.** A creepy curio shop packed with cursed dolls, eyeball jars, antique
   clocks, peculiar taxidermy and suspiciously judgmental porcelain cats.
3. **Fairy Difficult.** Find tiny fairies hiding among flowers, mushrooms, hollow logs and waterfalls. Some
   flutter away when approached. The portal is officially a fairy relocation service.
4. **What the Duck?!** Hundreds of rubber ducks. Find specific colors, patterns, accessories and expressions.
   Every duck squeaks. Some squeak inappropriately.
5. **The Inconvenience Store.** Alien groceries with ridiculous packaging. Find existential dread cereal,
   boneless bananas and emotionally unavailable toothpaste.
6. **Atlantis Lost & Found.** Sunken treasures, mismatched socks, pirate belongings and floating objects.
   Underwater currents gently rearrange some of the scenery.
7. **Labsolutely Not.** A malfunctioning laboratory full of robots, potions and specimens. Objects occasionally
   change color, grow legs or make deeply unhelpful noises.
8. **The Museum of Everything Else.** An interdimensional museum with objects from every previous world. The
   ultimate mixed-theme challenge, with gravity-defying displays and bizarre exhibits.

Any pictures that came with the design are visual inspiration, not finished game assets. Adding another
location should mainly mean supplying assets, spawn zones and challenge definitions, not writing another game.

**First, three genuinely polished experiences:** the haystack tutorial, the creepy curio shop and the rubber
duck arena. Together they establish the interaction mechanics, complex object searches and large-scale
procedural population before the more elaborate worlds.

### Find the constellations

Silas, 2026-12-23 PT: "Also another finding minigame; there should be find the constellations! Silly ones"

And how it plays: "All you need to do is connect two stars. If they match the equivalent two stars colored in the
constellation, then it scores. Advanced mode gives fail if too many wrong guesses"

So, by his rule:

1. The player is shown a silly constellation with two of its stars colored.
2. They find that constellation in the sky and connect the same two stars.
3. A match scores. Any other pair is a wrong guess.
4. In **advanced mode**, too many wrong guesses fails the hunt.

And how it grows: "The constellation segment needs to open with the sky being shown on early levels, but later, we show
the earth and then explain it's in the way and looney tunes style blow it up (cartoon violence, purely for humor, non
player affected), then the stars can be anywhere 720"

- **Early levels** open on the sky, with the constellations overhead.
- **Later levels** show the Earth, explain that it is in the way, and blow it up in the manner of an old slapstick
  cartoon. It is only a joke, and nothing happens to the player.
- **After that** the stars can be anywhere: all the way round, above and underfoot.
- **The lawn.** The player is left standing on one small singed patch of lawn, so nobody gets dizzy. That was offered
  to him, and he answered: "Love the lawn segment! Yes!"

**Agent note.** The rest is suggestion, and any of it can change.

- **Where:** the night sky over the farm, so it shares the haystack's part of the city. Working title:
  *Constellation Prize*. The Department has filed the sky wrong.
- **What is different:** the player looks up, and nothing is grabbed or fed to CHOMP.
- **Connecting:** point at one star, then the other, in either order. The line catches the nearest star, and a
  wrong one drops away. On a match the constellation lights up as its picture.
- **Starter names:** the Lesser Spatula, Orion's Other Belt, the Shopping Trolley With One Bad Wheel, Gary.
- **Guesses:** outside advanced mode, wrong guesses lower accuracy and never end the hunt. In advanced mode, start
  with three wrong guesses for the whole hunt and tune it by playing. Points and medals work as in other hunts.
- **Harder skies:** more decoy stars, tilted figures, near-identical pairs, a sky that slowly turns.
- **The Earth's exit:** the feel is his; the gags, sounds and drawing are our own, with nobody seen to be hurt. The
  Department files a complaint about the planet first. It plays in full once and can be skipped after that.
- **After the blast:** the lawn stays perfectly steady, with no camera shake, no strobing and no sense of falling.
  Reduced motion swaps the blast for a puff of smoke.
- **Seated and standing:** on early levels every figure sits in front of the player, in a band that needs no craned
  neck. On later ones the player can turn the whole sky, up and down as well as round, so any star can be brought in
  front of a chair or a stiff neck. It needs no floor space.
- **Desktop:** drag to look, straight down included, click two stars, or step between stars with the keyboard.
- **Fairness:** the right pair is always in the sky and only one pair is right: decoys never make the same figure by
  chance. The two marked stars differ by shape as well as color.
- **Challenge types that fit:** Classic Hunt, Time Attack, Memory Hunt, Daily Hunt and Zen Hunt.

## 4. Physical room design

The defining feature: the player explores the entire playable area on their actual feet. No artificial
locomotion is required. Objects surround the player in a square room and leave the center clear for real
movement.

- Configurable play-space size, initially 2 x 2 m and 3 x 3 m.
- Stationary and seated alternatives, with remote grabbing and optional snap turning.
- Environments extend visually beyond the playable square, so rooms feel much larger.
- Adjustable shelf heights and accessible target placement.
- No requirement to reach beyond the calibrated boundary.
- A desktop mouse-and-keyboard mode on the same levels and challenge engine.

The fairy glen might appear to stretch for miles, but every interactive object stays safely within reach.

## 5. Escalating difficulty

Difficulty changes the nature of the search, not just the timer.

| Difficulty | Targets | Distractors in the design | On Quest 2 (estimate) | Time target |
| --- | --- | --- | --- | --- |
| Tutorial | 1–3 | 10–20 | 10–20 | Unlimited |
| Easy | 3–5 | 30–60 | 30–60 | 3 min |
| Normal | 5–8 | 80–150 | 80–150 | 3 min |
| Hard | 8–12 | 150–300 | 150–240 | 2–3 min |
| Expert | 10–15 | 300–500 | 300–330 | 2 min |
| Unreasonable | 15+ | 500+ | 500 at most, after a measurement | Variable |

These are initial balancing targets. Actual object counts must be tested on Quest 2.

**Agent note, 2026-12-24.** The Quest 2 column is an estimate and not a measurement: no headset has run it yet. It comes
from what the largest duck job draws (t-008, holodeck #379): 335 ducks and the bath round them are about 300,000
triangles in some 55 draws, with copies of one mesh and a plainer mesh for ducks under others. Holodeck's gallery speed
test now ends with 100, 200, 300, 500 and 900 ducks by themselves. One run on a Quest 2 replaces the column.

Modifiers: similar-looking objects, smaller targets, partial concealment, moving objects, subtle differences in
patterns, multiple required attributes and increasingly cryptic clues. A duck challenge could go from finding a
blue duck to finding a blue duck wearing a monocle that is facing the wrong direction.

## 6. Challenge types

| Mode | Objective |
| --- | --- |
| Classic Hunt | Complete a randomized shopping list. |
| Time Attack | Find as many targets as possible before time expires. |
| Odd One Out | Identify the single object that doesn't belong. |
| Collector | Find every object of a particular category. |
| Spot the Difference | Identify what changed in a previously viewed room. |
| Memory Hunt | Memorize the target list before it disappears. |
| Chain Reaction | Each discovered object reveals the next clue. |
| Daily Hunt | Everyone receives the same seeded challenge. |
| Zen Hunt | Unlimited time, ambient music and no penalties. |
| Cooperative Hunt | Two players search the same environment together. |
| **Dimensional Contraband** | Find objects that clearly do not belong in their current reality. |

Cooperative play is for the household's Quest headsets. Each player could have a different list, or both share
one enormous scavenger hunt. It began as a later addition; on 2026-12-23 PT Silas put it first, with the
leaderboards: "We want high priority for two player and leaderboards."

### Dimensional Contraband

| Location | Misplaced objects |
| --- | --- |
| Medieval castle | Microwave, traffic cone, television remote |
| Fairy glen | Parking meter, rubber chicken, office printer |
| Prehistoric jungle | Roller skates, smartphone, disco ball |
| Space station | Garden gnome, medieval helmet, live cow |
| Creepy curio shop | Suspiciously normal IKEA furniture (built as NORMÄL, an invented flat-pack shop) |
| Rubber duck dimension | One extremely confused actual duck |
| Ancient Egypt | Fax machine, lava lamp, inflatable pool |
| Alien supermarket | A perfectly ordinary human accountant |

At higher difficulties the anomalies are subtler: a digital wristwatch on a Victorian mannequin, a flower with
metallic petals, a book documenting events that haven't happened yet.

**Agent note:** the castle, jungle, space station and Ancient Egypt are not among the eight worlds. They are
later locations for the Hunt Workshop, not extra finite tasks.

## 7. Randomization that works

A reusable procedural room-population engine, not objects scattered at random. Every room definition includes:

- **Spawn zones:** shelves, drawers, tables, floors, trees, containers and floating positions.
- **Object catalogue:** models, sizes, colors, variants, tags, sounds and interaction behaviors.
- **Placement rules:** valid orientations, surface compatibility, collision avoidance and visibility.
- **Target selection:** guaranteed reachable objects that satisfy the challenge requirements.
- **Seeded generation:** reproduce any challenge exactly, for debugging, competitions and daily hunts.
- **Difficulty profiles:** object density, target similarity, concealment, movement and time limits.

A randomly generated room must never produce an impossible challenge. Tests validate thousands of seeds
automatically.

## 8. CHOMP, the magical shredder

CHOMP, the **Completely Harmless Object Migration Portal**, is the game's mascot. It has an appetite, a
personality and absolutely no credible qualifications.

- Correct objects trigger colorful particles, satisfying crunches and celebratory noises.
- Incorrect objects are spat back out with sarcastic commentary.
- Consecutive correct submissions trigger increasingly extravagant effects.
- Long periods of inactivity make it complain about being hungry.
- Completing a level triggers a spectacular indigestion animation.
- Different worlds have themed machine costumes and sound effects.

Throwing feels satisfying, with a forgiving capture radius. Placing objects directly inside also works.

Potential dialogue:

- "Your fairy has been successfully converted into administrative paperwork."
- "That is not a needle. That is a horse."
- "Delicious! I mean, successfully transported."
- "Please remove your hand. We are not licensed for that."

## 9. Progression and rewards

Immediately replayable, without a massive campaign or economy. Players earn bronze, silver, gold and platinum
medals from time, accuracy and challenge difficulty. Each world has personal records and seeded competitive
leaderboards. Unlockables could include CHOMP costumes, particle effects, alternate room lighting, secret
challenge modes, collectible trophies and increasingly ridiculous titles.

| Achievement | Requirement |
| --- | --- |
| Hay There! | Complete the tutorial. |
| Duck, Duck, Blue | Find 100 blue ducks. |
| Fairy Accommodating | Relocate 50 fairies. |
| Certified Shredologist | Complete every world. |
| Object Permanence | Complete a memory hunt. |
| OSHA Would Like a Word | Submit 50 incorrect objects. |
| Absolutely No Life | Earn every platinum medal. |

**Agent note:** that is seven. The [main-game standard](../../docs/agents/main-game-standard.md) asks for 12 or
more, so t-017 adds at least five.

## 10. Superfamous map and hub launcher

The attractions are spread through the Superfamous VR world, not hidden behind one arcade cabinet. Each has a
physical entrance, original poster art, a medal display, personal bests and a quick-start challenge option. A
central Finders Keepers launcher in Holodeck means nobody has to cross the map every time they want to play.

The design calls its district names proposed mappings, not verified locations. The last column is an **agent
note**: what the hub city has on Holodeck main `0846229`, 2026-12-23 PT.

| Proposed district | Attraction | Nearest thing in the hub city now |
| --- | --- | --- |
| Rural outskirts | The Haystack Incident | A farm, being added past the last buildings |
| Haunted district | Curiosities & Questionable Decisions | Built: The Curio Shop, west end of Slag Causeway, behind the Famous Last Words cemetery |
| Enchanted woodland | Fairy Difficult | Woods, being added |
| Amusement district | What the Duck?! | The Beautiful Catastrophe, a circus tent to the east, or the arcade on Splice Avenue |
| Commercial district | The Inconvenience Store | Crown Market, south-east |
| Waterfront | Atlantis Lost & Found | The Long Drain, south, in the Undertow |
| Science district | Labsolutely Not | Accident Labs, east |
| Central landmark | The Museum of Everything Else | The crossing where visitors arrive, by Slim Tower |

**The hub changed on 2026-12-23 PT.** The city built for Superfamous is now Slime City, the place where Holodeck
starts, and Superfamous stands above its smog, reached by a lift. So the design's "Superfamous world map" is
this city, and entrances follow its place bible, `docs/slime-city-streets.md` in Holodeck. The same day Silas said yes
to adding a farm and woods; the Holodeck project is building both, each with a spot kept for its entrance.

The city belongs to the Holodeck project (holodeck/t-053 and its hub work). This project asks for entrances and
does not edit the city's plan. See t-002 and t-019.

## 11. Asset production

Use the existing Holodeck asset catalogue, Unreal imports, Eidoverse and local mesh generation before making
everything from scratch.

| Asset category | Initial target |
| --- | --- |
| Environment kits | 8 |
| Unique searchable object models | 300 |
| Object color and material variants | 600+ |
| CHOMP models and costumes | 8 |
| Original attraction posters | 8 |
| Music and ambient soundscapes | 8 |
| Object interaction sounds | 60+ |
| Comedic voice lines | 100 |
| Particle effect presets | 15 |

## 12. Hunt Workshop

An admin tool inside Holodeck, in-world the **Dimensional Engineering Division**. It selects existing assets,
assigns searchable attributes, configures spawn zones, previews generated rooms, adjusts difficulty and saves
reusable challenge presets. It is particularly important: with it, dozens of new worlds can be built without an
agent programming each one.

## 13. Technical priorities

- Instanced meshes for repeated objects, particularly the duck piles.
- Shared materials, texture atlases, LODs and optimized GLB assets.
- Baked environmental lighting where possible.
- Physics only for objects being manipulated or disturbed.
- Spatial indexing for grabbing and target detection.
- Preloaded room assets and asynchronous world transitions.
- Persistent challenge results through existing authentication and storage infrastructure.

Reach a stable 72 FPS on Quest 2 before increasing object density. Hundreds of decorative objects should not
mean hundreds of continuously simulated rigid bodies.

## 14. What exists already

**Agent note.** Read on Holodeck main `d314351` and Kind Robots main, 2026-12-22 PT. Reuse these; do not plan them twice.

| Need | Already there | Still to build |
| --- | --- | --- |
| Hands and grabbing | `controllerHands.ts`, `trackedHands.ts`, near-and-far grab in `comicStand.ts` | One shared grab for many small objects |
| Remote grab and fling | Telekinesis, `packages/superfamous/loose.ts` | Aim at small, crowded targets |
| Throw collisions | Swept spheres in `packages/cube-world/toyCollision.ts` | CHOMP's forgiving capture |
| Seeded, fixed-tick play | `packages/cube-world/sprint.ts`, `carnage.ts` | Room population and its validator |
| Verified scores | Sprint runs, bests and leaderboard in `apps/room-service` | A hunt replay format |
| Seated and reach options | `packages/cube-world/comfort.ts`, `xrFit.ts` | Play-space size and boundary |
| Many copies of one mesh | Thin instances in `slimeRoom.ts`, `galleryScreenSheets.ts` | Per-copy color, grab and removal |
| Speed measurement | The gallery speed test, `packages/gallery-core/speedTest.ts`, with duck counts since t-008 | A run on a Quest 2 |
| Room editor | `packages/room-editor` (draft, undo, validation) | Spawn zones, tags, presets |
| Asset sources | Approved catalogue on the tablet, Unreal library (holodeck m11), `tools/open-assets.mjs`, house kit, ArtJob mesh lane | Searchable attributes |
| Saves, quests, achievements | Kind Robots `utils/gameSaves`, `utils/quests`, achievements catalog | Register this game |
| Pointing at small far things | Telekinesis aim, `packages/superfamous/loose.ts` | Lines that catch on stars |
| Night sky | `skyShader.ts` and the sky programs | Stars that can be pointed at; today's are only painted |
| A way in from the hub | `PLACES` and doors in `packages/superfamous/town.ts` | This game's own entries |

## 15. Where the design and what exists disagree

**Agent notes.** How each was settled, so nobody has to rediscover it.

1. **Three experiences first, but the listed vertical slice had two.** The duck arena moves into m2, and nothing
   in the wider worlds starts before it.
2. **"5 milestones, 22 tasks" but 3 + 4 + 5 + 4 + 5 is 21.** The duck arena is the 22nd. The constellations,
   added a day later, are the 23rd.
3. **Room size limit.** A Holodeck room holds at most 256 objects (`packages/scene-protocol`), below Hard and
   above. Hunt rooms are therefore generated from a seed on the device and never stored as room objects.
4. **Moving objects.** The shared-room move is a lease with quarter-metre steps, no physics. It cannot carry a
   throw, so hunts use their own local interaction, and co-op needs its own sync (t-020).
5. **Room scale.** Holodeck asks for a `local-floor` space and reads no boundary. Play-space calibration is new
   work (t-003).
6. **Density against speed.** The only Quest 2 figures so far are the gallery's: 81 FPS with 16 screens, 74 with
   36 screens and 4 videos. That is close to the 72 floor, so object counts are set by measurement. The
   speed test has steps for it since t-008; section 5 has an estimate until one is run on a headset.
7. **Eidoverse is a small source.** Its inventory has 59 CC0 models, mostly vehicles, rubble and sci-fi props,
   each still needing a rights check. Its 31 animations have unverified rights. It does include a parking meter.
8. **Catalogue window.** The tablet's approved-model list shows 48 entries; 300 objects need paging (t-010).
9. **Committed files.** Holodeck commits no generated meshes, textures or audio. Assets live in Kind Robots
   storage and are named by ID.

## 16. Open questions

None of these blocks work.

- **Endings.** The main-game standard asks for several endings, and the design has none. Suggestion: the Museum
  closes the campaign with a final Incident Report that differs with how the player worked. Only Silas can
  waive the row.
- **Player character.** Suggestion: the employee identification card is the character maker (name, photo, title).
- **Constellations.** How it plays is settled. Title, names, place and the number of wrong guesses in advanced
  mode are suggestions so far (section 3).
- **Other names considered:** Seek & Shred, Lost & Frowned, Object Objection, Where the Heck?!, The Department of
  Misplaced Things, Finders Feeders, Everything Must Go!
