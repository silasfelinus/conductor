# Hidden Worlds: design brief

Silas's direction, 2026-12-30 PT, with two design drafts he supplied the same day, an audit of what Holodeck already
has, and what a Quest 3 browser can and cannot do. Runtime: silasfelinus/holodeck. [Master issue](https://github.com/silasfelinus/conductor/issues/9563). Paragraphs marked
**Agent note** are not his words or his draft.

> Every room has another reality waiting to be discovered.

## 1. What it is

Where Holodeck takes you somewhere else, Hidden Worlds transforms the place you are already in. It is the augmented
reality project of the Kind Robots family, with a roadmap of its own and Holodeck's runtime underneath.

In his words: "Once we have working ar that represents the room, we need: ar themed boundaries and themed effects, ar
objects to interact with", "experiential effects, inspired by the Xbox Kinect lab and the ar demo for quest 3",
"lava effects, underwater animals", "floods of crazy creatures, room full of cats, and at least twenty more ideas",
"media screens into the room", moved and customized from the tablet, and to "summon 3D characters into the ar space".

And the feature the project is named for: a view "that adds algorithmically generated objects to the world that fit
the space". A horror theme "might add strange shadows to walls, move them, or make new objects appear or disappear
when the perspective is changed"; a fantasy theme might add folkloric gnomes and elves "when exploring grass and
wooded areas".

Five parts:

| Part | What it holds |
| --- | --- |
| Hidden Worlds | Procedurally populated alternate realities that understand surfaces and objects |
| Reality Effects | Events for the whole room: lava, floods, snow, invasions, magical weather |
| Reality Playground | Toys, powers and creatures that answer the real room |
| Reality Media | Movable, saved media screens, art walls and music visuals |
| Living Worlds | Characters and creatures that live in the space, keep routines and sometimes surprise |

**Scale (Silas, the same evening):** "I notice a lot of ar developers seem to think smaller than vr developers.
Elements tend to be diorama sized rather than large set pieces". So the default here is the whole room: floor to
ceiling, wall to wall, things larger than a person. Miniatures are a choice, never the fallback.

**The creative principle:** not everything happens on demand. Some discoveries are rare, some happen only while you
look elsewhere, and some take days. A home where you occasionally find something extraordinary beats a home full of
permanent special effects.

## 2. Who owns what

| Concern | Owner | Hidden Worlds |
| --- | --- | --- |
| The AR button on the tablet, entering and leaving passthrough | [Spatial Twin](../spatial-twin/roadmap.yaml) t-022 | Uses it. No second entry. |
| What a headset reports it can do | Spatial Twin t-001 | Reads that one report. No second probe. |
| Measured survey, private geometry, calibrated anchors for one owner's real home | Spatial Twin t-002 to t-008 | Reads the finished private room as one more source for the room model (t-043). |
| Household people and pets, memorial encounters | Spatial Twin t-013 to t-019 | Never duplicated here. Echoes offers original gentle ghosts only. |
| Physical instruments, practice and scoring | Spatial Twin t-009 to t-011, t-020, t-021, and Kind Band | Listens to their events. |
| Concealed library and arcade entrances | Spatial Twin t-024, t-025 | Impossible Architecture reuses them. |
| Save the Plumber's story, heroines, foes and powers; Rainbow Space Princess's cast, ships and combat | [Save the Plumber](../save-the-plumber/roadmap.yaml), [Rainbow Space Princess](../rainbow-bullet-hell-space-princess/roadmap.yaml) t-071, with Holodeck t-181 | Owns the AR editions: level making from a room, scale and controls. |
| Tablet layout and tabs, media player and catalog, hands, character rigs, the shared toy contract | [Holodeck](../holodeck/roadmap.yaml) t-161, t-194 to t-196 and its media tasks | Asks for changes there. No forks. |
| Music engine, the four music worlds and their creatures, the calendar of rare events | [Resonance Worlds](../resonance-worlds/roadmap.yaml) | Reuses shapes, motion and the calendar. |
| Any room's planes and furniture as places for play, effects, themes, placement, themed boundaries, AR screen layouts | **Hidden Worlds** | |

## 3. What already exists

**Agent note.** Read at holodeck `171c00c` on 2026-12-31 UTC.

| Ready to reuse | Where | What it needs for AR |
| --- | --- | --- |
| Thirteen toys: superball launcher, laser gun, cat bazooka, trampoline, rainbow butterfly, sparkler, rainbow brush, fire poi, confetti cannon, bubble fish, bubble machine, bubble gun, pocket disco | `packages/toys`, `apps/client/src/toy*.ts`, `party*.ts` | Every one asks its surroundings only two questions, `trace` and `under` (`packages/toys/world.ts`). Answer those from the real room and cats land on the real couch. |
| Nine cats that land on their feet, stroll and climb home | `packages/toys/cats.ts` | The same two answers, and more cats |
| The horde: comic creatures in waves | `packages/toys/horde.ts` | A way in through a wall |
| Fish in schools, mantas, turtles, jellyfish, coral, plankton, a Leviathan | `packages/abyssal` | Routes written for a sea tens of metres wide have to be refitted to a room |
| Fairies, moths, acorn folk, toadstools, ferns, fireflies, a tree with a face | `packages/faerie` | Placement on surfaces |
| Tide pools, a hermit crab, sea monsters | `packages/sunset` | The same |
| Rare events with cooldowns, kept between visits | `packages/resonance/rare.ts`, `rareCalendar.ts` | Themes as a new kind of place |
| One media player with screens, 3D film, subtitles, private and shared playback | `cinemaScreen.ts`, `theatre.ts`, `portableMedia.ts` | Free placement and saved layouts |
| Waves, shots and pilots of a 3D dogfight | `packages/space-couch/dogfight.ts` | Free flight, and the Space Princess cast |
| Save the Plumber's level maker, with a check that a course can be finished | kind_robots `utils/arcade/games/savePlumberMaker*.ts` | The check is flat, so a room needs a new one |
| Speaking characters and dance | `companion*.ts`, `packages/choreography` | Standing on a real floor |

All those creatures are made in code from numbers, so nothing has to be downloaded or bought to begin.

**The AR button.** Holodeck pull request 538 (Spatial Twin t-022) shows passthrough with the tablet, hands, toys and
placed objects. It is a draft: checks are green, it merges cleanly, and it waits for a try on a physical headset. In
it the toys know one flat floor and nothing else, and only marked objects are drawn, so everything new here has to
join its AR drawing layer.

## 4. What a Quest 3 browser can and cannot do

**Agent note.** Checked against published sources on 2026-12-31 UTC. Nothing here was tried on a headset. Spatial
Twin t-001 replaces this table with measured results.

| The design wants | What the browser gives | Closest thing that works |
| --- | --- | --- |
| Walls, floor, ceiling, doors, windows, tables, couches | Rectangles and boxes with labels, from the headset's saved room setup ([Meta](https://developers.meta.com/horizon/documentation/web/webxr-mixed-reality/), [label list](https://github.com/immersive-web/semantic-labels)) | Works as designed once room setup is done. The page can offer to start it. |
| The shape of everything else in the room | One unlabeled scan mesh on Quest 3 ([report](https://qiita.com/wakufactory/items/0b1d7867128f7634b3cf)). It is a saved scan and does not follow moved furniture. | Creatures land on it and climb it. Offer a rescan when the live depth disagrees. |
| Wood, carpet, plants, mirrors, shelves, instruments, grass | No labels for materials, and no camera picture for the page ([request, unanswered](https://communityforums.atmeta.com/discussions/Questions_Discussions/request-webxr-raw-camera-access-camera-access-feature-in-quest-browser/1367463)) | **Tagging:** point at a thing once and say what it is on the tablet. A surveyed private home arrives tagged. |
| Creatures hidden behind real things and real hands | Live depth, to roughly five metres, on Quest 3 and 3S ([UploadVR](https://www.uploadvr.com/quest-browser-depth-api-webxr-hit-testing-instant-placement/)); Babylon has a depth feature | Soft-edged hiding. It works per material, so each custom shader needs support, and its cost has to be measured. |
| Bending, melting or refracting the real room | The page never sees or changes the camera picture | Draw over it. Bubbles get painted highlights, and a black hole is a dark disc with a bright ring. |
| Shadows that move by themselves, darkness | Dark, see-through drawing over the room | Works for added shadows and dimming. A real shadow cannot be erased. |
| Reflections in real mirrors | Nothing | Tag the mirror and hang a virtual one over it |
| Things that change while you look away | Head direction. Quest 3 has no eye tracking. | Works. "Unseen" means outside the view, with a margin. |
| Saving an effect mix for a space | The headset already keeps a saved room setup. Exact pose still wants an anchor | Keep theme, active effects, and optionally screen poses and tags. Restore on the next visit. Room-filling effects regenerate from current geometry. |
| A village that is still there tomorrow, or worlds that live on while you are away | Anchors are scarce, history-clearing deletes them, and no page runs while you are gone | Deferred, 2026-12-31 PT. Full spatial persistence is not first-release work. |
| Grass and woods outdoors | No label for either. Meta warns that sunlight can damage the lenses ([Meta](https://www.meta.com/help/quest/254305933104071/)). | Shade or evening only, creatures placed by live depth, and an area tagged as grass |
| Knowing a person by their face | A page can ask for the headset cameras as an ordinary camera, with a permission of its own; published reports disagree on whether pictures keep arriving in AR ([one](https://github.com/koshkakochka/gsforanything/pull/28), [another](https://github.com/CravApp/quest-face-masks)) | Know people by headset account or by being introduced. Section 11. |
| Two people in one hidden world | Automatic shared spaces are an experimental browser flag ([UploadVR](https://www.uploadvr.com/quest-web-browser-experimental-colocation-webxr/)) | Both touch the same real corner to line up |
| Photographs of creatures in the room | A page cannot save the passthrough picture | A drawn field-guide portrait, or the headset's own capture button |
| Themed boundaries | The headset's safety boundary cannot be restyled or replaced | Our own hedges and force fields along the scanned walls, inside it |

Quest 2 has grayscale passthrough and room rectangles, without the scan mesh or live depth. It gets the same worlds
in the made-up room (section 5) and simpler ones in passthrough. Safe rules for wall openings follow what Meta
published about First Encounters: nothing opens near the floor
([article](https://developers.meta.com/vr/blog/scene-mesh-destruction-first-encounters-meta-quest-developers-mixed-reality/)).

**A native companion app** would add camera pictures at 20 to 40 milliseconds
([Meta](https://developers.meta.com/vr/documentation/native/android/pca-native-overview/)) and Meta's shared anchors. It
would also be a second program to build and install, so it is a separate decision for Silas, taken only when t-004 or
t-024 shows something the browser cannot do.

## 5. How it is built

1. **Room model.** One plain description of a room: surfaces with size, direction and label, boxes for furniture, an
   optional scan mesh, tags, and the room's seed. It comes from a headset, from the private twin, or from a made-up
   room for tests and for people with no AR. It answers the toys' `trace` and `under`.
2. **Made-up room.** A synthetic living room, reached from the Holodeck hub. Every effect, toy and theme runs there
   first, on a desktop, on Quest 2 and in VR. It is also the way in to Hidden Worlds from the hub.
3. **Habitats.** Each surface or tagged thing becomes a host: under a table, along the foot of a wall, a ceiling
   corner, a plant.
4. **Placement.** From the room, the theme, the time of day and the seed, the same room always gives the same world.
   A theme is data: who lives there, on what, how many, how rare, what it sounds like, what it does.
5. **The director.** Decides what may change now: rare things, things that move only unseen, things that wait for
   somebody to hold still.
6. **Effects rack.** Shared pieces rather than thirty one-off effects: a rising surface, a flowing floor, growth
   over surfaces, a stream of creatures, particles, room-aware collisions, spatial sound.
7. **One register of everything drawn.** Each thing in AR signs in with its cost and can be removed. "Clear all
   virtual effects" empties it at once.

Budget: 72 frames a second on Quest 3 in passthrough, and Holodeck's Quest 2 floor in the made-up room. Shared
creature pools, instances, levels of detail, bounded particles.

## 6. Hidden worlds

| Theme | What it is |
| --- | --- |
| The Fae Beneath | Eccentric goblins, mushroom dwellings, mossy gnomes and curious forest spirits. Leave offerings and meet new inhabitants over time. |
| The Unseen | Shadows act independently of their owners, doors appear where none were, objects change when you look away. Horror through uncertainty. |
| The Borrowed Kingdom | Tiny civilizations make use of household objects: bridges, buildings, hidden neighborhoods. |
| The Drowned World | Furniture becomes coral habitat, fish swim through the home, large creatures pass through walls. |
| Xenobiology | Alien organisms colonize the room. Discover, feed and record them in a living field guide. |
| Echoes | Gentle apparitions, memories and ghost animals. |
| The Circuit Below | Electronics become tiny cyberpunk cities, with digital creatures along the cables. |
| The Infinite Interior | Black holes in cupboards, planets round the lamps, impossible distances behind a door. |

The first four are the flagships. Each has its own creatures, placement rules, effects, rare encounters, ambient
sound and things to do, and themes can be mixed.

Where things live: wooden surfaces hold villages, wood spirits and mushrooms; walls hold shadows, murals, portals and
climbers; ceilings hold hanging gardens, bats and inverted cities; windows show other landscapes; mirrors show other
selves; shelves hold miniature libraries and book dragons; plants hold fairies and small ecosystems; carpets become
islands; instruments have musical spirits; doorways are crossings; grass has burrows and gnomes; dark corners have
rare creatures.

**Agent note.** The folkloric tradition is the reference for the Fae. Every creature is an original design, and no art
request names a living artist.

## 7. Room effects

First four: **The Floor Is Lava**, **Rising Tide**, **Catastrophe** (a room full of cats) and **Creature Deluge**.

Second set: Indoor Blizzard, Butterfly Bloom, Jungle Takeover, Disco Dimension, Slime Infestation, Bubble Universe,
Indoor Aurora, Jellyfish Migration, Firefly Night, Reality Fracture.

Third set: Zero Gravity, Meteor Shower, Ghost Parade, Dragon Nursery, Pocket Tornado, The Upside Down, Paper World,
Rainbow Rain, Mushroom Season, Musical Architecture, Clockwork Invasion, Candy Dimension, Miniature Carnival, Cosmic
Visitors, Living Graffiti, Seasonal Time Machine.

Each starts from the tablet, can be combined with a theme, and can follow music through the Resonance Engine.

## 8. Toys and powers

**Agent note, 2027-01-01 PT.** The whole toy collection now has one plan, [Holodeck's toybox](../holodeck/TOYBOX.md). This project
gives every toy the real room (t-073, t-074) and keeps the gravity gun, seed launcher, car, saucer and large portals.

A toy made for one place works in the other wherever practical. Beyond the thirteen that exist: portal gun, creature
wand, gravity gun, paint gun, growth ray, freeze ray, magic chalk, puppet strings, seed launcher, weather wand, marble
kit, RC vehicles, domino builder, musical wand, creature vacuum, reality magnifier, time remote, dimensional fishing
rod.

The **reality magnifier** is the one to watch: look at an ordinary potted plant and find a civilization that is
invisible at normal size.

## 9. Themed boundaries

Enchanted hedges for fantasy, force fields for science fiction, creeping fog for horror, bubble curtains for the sea,
rainbow barriers for the playground, dimensional rifts for space. They are decoration inside the headset's own safety
system. Real obstacles stay visible.

## 10. Reality Media

Several screens that can be moved, resized, turned, curved and pinned, on walls or floating; the existing library and
player; the same film on more than one screen; layouts saved for each room and restored; walls as art galleries;
music visuals in space. One player ecosystem, shared with Holodeck. Useful every day, even with no game running.
Screen layouts are part of the light save-this-space mix, not a second persistence system.

## 11. Characters

Companion (follows and talks), resident (lives in a room), performer, host (introduces experiences), ambient,
miniature, giant, familiar (gestures, feeding, affection). Serendipity and Sabrina are the natural first hosts and
Monstrique the first performers. Existing identities, rigs and conversations are reused.

### Knowing who is there

Silas: "ar should be able identify people by face."

**Agent note.** What stands in the way is mostly not the browser. Meta's
[data policy](https://developers.meta.com/vr/policy/data-use/) (updated 2026-07-02) lists working out who a person is
from headset sensor data among its prohibited practices and names facial recognition as an example. It covers apps
integrated with Meta's platform, so a native companion could not do it. Whether a private web page counts is not said.
In the browser it would also take the headset camera permission, a recognition model running on the device, enrolled
faces kept as private biometric data, and consent from everybody enrolled.

What gives the same moment without it (t-023): the headset's account says who wears it, a second headset in the room
says who else is there, and anybody can be introduced on the tablet. What the camera may do meanwhile (t-024): find
that a face is there, not whose, so that horns can sit on it, or know a worn crown or wristband and set off its magic.

**Open decision for Silas:** whether to go on toward recognizing enrolled household members. No task does so until he
decides.

## 12. Games at room size

**Save the Plumber.** Silas: "flat surfaces become algorithmically generated platform levels", and "I want to challenge
it to create game levels that leverage the entire room, and then have characters that appear suitably sized for that
challenge (18 inches main character maybe?). That's still a large space to level design, with grippable walls,
trampolines, catapults and cannons, flying?"

**Agent note.** At 18 inches the heroine is 46 cm tall. A 2.4 m ceiling is five of her high and a 5 m wall is eleven
of her long, so a level cannot simply cross the room. It winds: along the floor, up the furniture, round the walls,
over the ceiling and back. One lap of the walls of a 4 by 5 m room is about forty of her heights. Launchers make the
long crossings the big moments, and ceiling runs stay short, because looking up tires people. Smaller heroines fit
more level and are harder to see from across a room, so 12, 15 and 18 inches are all tried in the headset before
levels are built (t-004).

The heroine jumps between the furniture. The player never does.

**First gameplay demo (Silas, 2026-12-31 PT): a movement playground.** One fully animated 3D heroine moves through
a jungle gym shaped by the room: tables, wall bounces, virtual platforms, a trapeze, climbable poles and a virtual
pool. The animations carry the feel: a visible turn and skid, double-jump and flip, dive, swing release and pole
dismount. She can enter and exit through a virtual door on any wall, a floor trapdoor, or a ceiling hatch with
surface-specific animation in each direction. The person can stay on the couch throughout. Prototype the rig
(t-052) and free-play course (t-053) in synthetic rooms, then map the same course onto the real room (t-054).
Enemies, stories and a full campaign follow the playground rather than holding it up. The cats remain a separate
effects demo.

**Rainbow Space Princess.** Silas: a "3d dogfight game (can use the vr assets we're making for space princess vr)",
"played over any space like an empty room or above a table". The battle measures the space it has and fills it. Real
walls and furniture become the terrain.

**Others.** Slime City, Bog Witch and Checkmate Chaos can stand on a real table, or fill the floor, once each has its
own Holodeck table.

## 13. Larger experiences

The Littlest Adventure (miniature quests over the furniture), Domestic Gods (a civilization that takes your household
for natural phenomena), Cryptid Club (find and record elusive creatures), Impossible Architecture (doors to larger
places), The Household Orchestra, The Contraption Laboratory (room-scale chain reactions), Familiar Foundry (eggs,
hatching, companions that travel between Holodeck and the room), Palimpsest (the room's fictional pasts and futures).

## 14. Ideas nobody has chosen yet

**Agent note.** Forty-six pitched to Silas on 2026-12-30 PT, and twenty from his second draft. His picks move into
sections 6 to 13; until then these start nothing.

- **Larger experiences:** 1 Knock Knock, 2 Sit Very Still, 3 The Night Shift, 4 The Landlord, 5 Audience
  Participation, 6 Furniture Gossip.
- **Worlds:** 7 The Wrong Museum, 8 Low Tide, 9 The Skirting-Board Market, 10 Backstage, 11 The Sleeping Giant,
  12 Channel Zero, 13 Dead Letter Office, 14 The Unfinished Drawing.
- **Effects:** 15 Blackout, 16 Crowd Goes Wild, 17 Very Small Stampede, 18 Marching Band Leak, 19 Ceiling Pond,
  20 Lava Lamp, 21 Yarn Takeover, 22 Sock Migration, 23 Snail Grand Prix, 24 Rain of Your Choice, 25 Lantern Night,
  26 Conga Line, 27 Polite Avalanche, 28 Thunder in a Teacup.
- **Toys:** 29 Tiny Door Kit, 30 Googly-Eye Cannon, 31 Pocket Hole, 32 Forgiving Juggling Clubs, 33 Sound Net,
  34 Shadow Torch, 35 Wind-Up Key, 36 Rewind Bell, 37 Leaf Blower, 38 Treat Pouch, 39 Opinion Hat, 40 Weather Jar.
- **Large set pieces:** 41 The Lid Comes Off, 42 The Lift, 43 The Night Train, 44 The Organ Room, 45 Big Top,
  46 Eye to Eye.
- **From his second draft:** Room Raider (escape rooms), Pocket Dungeon, Household Tower Defense, Invisible Orchestra,
  Magic Mirror, Reality Puppeteer, Haunted Hide-and-Seek, Superfamous AR, Pocket Kaiju, Dragon Racing, Portal
  Detective, Living Dollhouse, Reality Remix, Time Travelers' Museum, Monstrique Live, Invisible Graffiti Club, The
  Familiar League, and table editions of Slime City, Bog Witch and Checkmate Chaos (t-031).
- **From the research (section 17):** Furniture Run and Rainbow Trails (already in t-025 to t-030), The Puppeteer's Seat
  (somebody plays a creature live from the tablet, voice and all, for whoever wears the headset), Everybody Gets a
  Button, Your Shadow Goes First, The Drain Is Behind You, Small Then Enormous, Blow Out the Candles.
- **Later platforms:** smart glasses for everyday finds, and a phone or tablet as a window for people without a
  headset. Research only; nothing is bought.

## 15. The tablet

Hidden Worlds is a workspace of its own on the tablet, not an entry under powers: a VR and MR switch, the active
world, then Worlds, Effects, Toybox, Characters, Media and Room, and "Clear all virtual effects" always in the same
place. Holodeck owns the tablet, so its layout is agreed there.

## 16. Privacy, comfort and safety

- Room geometry, tags, layouts and anchors of real homes are private to their owner. Git holds made-up rooms only: no
  captures, measurements, names, photographs or locations.
- Persistence stays light (Silas, 2026-12-31 PT). A space may remember its effect mix. Full room memory, lasting
  discoveries and worlds that change while you are away are deferred.
- The headset cameras stay off. Only the trial page (t-024) asks for them, when somebody switches it on; pictures are
  used on the device and never kept or sent. Nobody is identified from a camera.
- Seated play, reduced motion, creature density, horror intensity (off, eerie, frightening) and at most three flashes
  a second hold for every effect.
- Nothing invites a step backward, a run or a climb. Real people, pets and obstacles stay visible, and lava and water
  thin out close to the feet.
- Tracking lost means effects fade, never drift.

## 17. What others have learned

**Agent note.** From makers' talks, reviews and documents, read on 2026-12-30 PT. Nothing was tried on a headset.

- **Room-sized heroes are open ground.** No released Quest platformer was found with a large hero across a whole room.
  Nearest is Microsoft Research's [projected character](https://core.ac.uk/download/357276336.pdf) that ran over walls,
  floor and furniture, each surface with its own gravity. A crack showed people where to look first.
- **Demeter** made its hero [three inches tall](https://www.gamedeveloper.com/production/navigating-the-unknown-developing-a-mixed-reality-game-from-ground-up-vs-a-console-game)
  and gave up generated levels, partly because the scan missed furniture. Hence movable levels and the test rooms.
- **Laser Dance** lets the player [set two points and builds between them](https://roadtovr.com/designing-mixed-reality-apps-dynamic-spaces-laser-dance-case-study/).
- **Alex and the Jets** flies in the room with [no camera controls](https://mixed-news.com/en/alex-and-the-jets-hands-on/):
  walking is the camera. In Homeworld: Vast Reaches ships became [tiny dots](https://www.6dofreviews.com/reviews/homeworld-vast-reaches-review)
  against the real room.
- **Life-size characters** need [personal space](https://gamedeveloper.com/design/what-asobo-studio-has-learned-from-designing-games-for-hololens):
  they take a real seat and stay out of reach until invited.
- **Hiding behind real things** flickered in the Quest browser [in 2024](https://github.com/mrdoob/three.js/issues/28877),
  and no fix was confirmed. Hence the early test in t-004.
- **A test for every idea:** if it would be better in VR, it belongs in Holodeck.

## 18. Grab-to-start toys and seated depth play

Holodeck owns the reusable VR toys. Build the returning boomerang first (Holodeck t-208),
before the sling/slingshot and bow (t-209). The return curve, one-handed catch, and recovery
should feel good even from a couch. Do not wait for AR mapping to tune the throw.

Hidden Worlds owns what the objects do to a room. Its shared activator path (t-049) gives
effects a recognizable object from Assets. The first set (t-050) is the held or hung Disco
Ball, the drop-to-activate Lava Lamp, and the Aquarium goldfish bowl you wear. The disco
ball starts a party in your hand and snaps overhead on eligible release. Reuse Pocket Disco,
the existing player, and the effects rack. Keep the tablet as the accessible alternative and
Clear all as a reliable escape. Set-and-forget decor and rarely discovered effects need not
automatically activate just by appearing.

Couch Skeet (t-051) is a virtual depth illusion, not a bigger play boundary. Start with a
stereo window that frames distant cartoon discs, with passthrough around the edges. Recenter
and play from the couch; never walk through a wall to retrieve anything. Start in the fake-room
fixture and validate the window in physical Quest passthrough before calling it comfortable.

## 19. Adding to this roadmap

A new finding goes into the section it touches, with its source. A new experience joins section 14 first. When Silas
picks it, it becomes a task at the end of its milestone with the next free number; numbers are never reused.
