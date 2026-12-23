# Triangle Hero: Nam Edition — production bible

Written 2026-12-22 PT for kind-band/t-007. Owner direction and checklist: [kind_robots#7788](https://github.com/silasfelinus/kind_robots/issues/7788).
Every spoken line, with IDs and direction, is in [NAM-EDITION-SCRIPT.md](NAM-EDITION-SCRIPT.md).
Tasks: milestone m9 in [roadmap.yaml](roadmap.yaml). Earlier design notes: [holodeck/KIND-BAND.md](../holodeck/KIND-BAND.md).

This file says what the finished concert is. The code still decides how: the shared night lives in
`holodeck/packages/hero/nam`, copied to `kind_robots/utils/kindBand/hero/nam`.

## 1. The night in one paragraph

Herman plays the triangle at Carnegie Hall for the first time. Part of him is still in 1968, where his friend
Sully needs him to be absolutely silent. The music needs the opposite. For six pieces he ducks, wades and plays
his way through both places at once, and his friend slowly changes sides: from begging him to stop, to shouting
at him to play louder. At the end there is one note left, a silence, and a hall full of people who stayed.

## 2. Rules that do not bend

1. **No people are shown.** No human models, bodies, silhouettes, hands or uniforms, in either version. The house is
   dark; we hear it, and we find what it left on the seats.
2. **Nobody is hurt and nobody is a target.** "Everybody got out" is true. He fires at the dark, and the dark is empty.
3. **An act can fail. Nobody can be hurt by it.** Silas asked for real stakes on 2026-12-22, which replaces the first version
   of this rule. When an act fails the hall takes a breath: music down, curtain in, a red standby lamp, and Sully says
   everybody is fine before he says anything else. The act is then offered again. Failing never shows or implies that
   Herman, Sully or anyone else was hurt, found, or fired on. See section 6a.
4. **The joke is sincerity.** Everyone treats the triangle as the greatest instrument ever made. Nobody winks. We laugh
   with Herman, never at the war, never at his fear, and never at the people whose village it was.
5. **"Charlie" is said once**, in `warn-2`, because Silas's own scene has it. No other name for anyone out there, ever.
6. **Sully is only a voice.** Never show him, never explain what happened to him, never say that he is dead.
7. **The note before the show stays**, with its line for veterans and the people who love them. It comes before the
   first night and stays reachable from the pause screen.
8. **Never more than three flashes in any one second**, in Full as well as Gentle, counting cuts, shells, flares and
   lightning together. See section 7.
9. **The music carries it.** If a line, an effect and a tune compete, the tune wins, then the line.

## 3. Where the game stands (checked against main, 2026-12-22)

Silas's assessment is right on the big things: the music is synthesised, no voice is recorded, and every set is
built in code. These points in it need correcting before anyone builds from it.

| The assessment says | What the code does |
| --- | --- |
| About 7:15 of music | 7:07 of written music by the game's own clock: 0:50, 1:25, 1:22, 1:05, 0:54, 1:30 |
| Individual act selection is needed | The browser version has it (The programme). The headset version plays the whole night only |
| Three distinct difficulties are needed | Three levels exist, all thinned from one written part. Act V has the same 57 notes on Easy and Medium. Act I has 13 on every level, which is the joke and stays |
| Performance records are needed | Best score and stars are kept per act and level in the browser, best score only in the headset, on that device only |
| A gentler sensory mode is needed | Gentle exists in both: no glimpses, slow fades, softer flashes. It does not soften sudden sounds |
| Timing calibration is needed | Kind Band's settings have tap-to-set and a nudge from -200 to 400 ms, and Nam Edition obeys it, but no Nam screen leads there. The headset keeps a nudge for songs; the night ignores it |
| Practice speed is needed | Kind Band songs have half, three-quarter and full speed. Nam Edition has none |
| Separate volumes are needed | Music, instrument and house levels exist. There is no dialogue level, and no volume control inside Nam Edition |
| Haptics are needed | Strikes, near shells and flinches already buzz the controllers |
| Newspaper reviews are needed | Six reviews exist, one per star count, as text. They need pages to be printed on |
| Reactions to silence, misses and excellence are needed | Silence is covered by four lines. Excellence and repeat visits are not covered |

Also true and not in the assessment: Herman's thoughts exist as ten captions with no voice; underwater muffling, heartbeat
and ringing ears are built; the "Acted" voice costs each player a 90 MB model download.

## 4. Running order

Target 14 minutes, never over 15. Music lengths are targets for the recordings, give or take 15 seconds.

| # | Part | Place | Length | Today |
| --- | --- | --- | --- | --- |
| P | Prelude: backstage | A dark wing of the hall | 0:40 | none |
| I | The debut · Tchaikovsky, 1812 Overture, opening hymn | Carnegie Hall | 1:35 | 0:50 |
| 1 | The lights | Hall to treeline | 0:12 | about 0:08 of speech over black |
| II | Not a sound · Grieg, In the Hall of the Mountain King | Treeline, then running | 2:25 | 1:25 |
| 2 | Into the water | Treeline to marsh | 0:12 | none |
| III | The marsh · Tchaikovsky, Swan Lake, scene from Act II | Marsh | 2:00 | 1:22 |
| 3 | The road | Marsh to village | 0:10 | none |
| IV | The village · Verdi, Requiem: Dies irae | Village | 1:35 | 1:05 |
| 4 | The edge | Village to perimeter | 0:12 | none |
| V | Into the dark · Wagner, Ride of the Valkyries | Perimeter | 1:25 | 0:54 |
| 5 | What do you hear | Perimeter, and the hall tuning far off | 0:18 | none |
| VI | Every cannon · Tchaikovsky, 1812 Overture, from the great descent | Everywhere, then the hall | 2:10 | 1:30 |
| B | The bow | Carnegie Hall | 0:18 | applause only |
| E | Epilogue: one light on | The empty hall | 0:50 | none |
| | **Total** | | **14:02** | **about 7:40** |

With the synthesiser as fallback music the same show runs about ten minutes. Interludes never need recorded music, so they
play identically over either.

Interludes are skippable after they have been heard once, with the same press that breathes. The epilogue is not
skipped by a held or mashed key: one clear press, after its first line.

Playing one act alone: the announcer's programme line, the act, its results. No interludes. The epilogue belongs to the
whole night and can be replayed from the scrapbook once earned.

## 5. Landmarks

Everything below is hung on named moments in the music, never on seconds, so a new recording moves the whole show with it.
The soundtrack (t-008) publishes the time of each landmark in each recording. The bars here are where the same moment falls in
`music.ts`, which remains the fallback.

| Act | Landmark = bar in `music.ts` |
| --- | --- |
| I `debut` | `hymn-1` 1 · `hymn-2` 5 · `hymn-3` 9 · `hymn-4` 13 · `wrong-drum` 15 · `last-chord` 17 |
| II `quiet` | `creep-1` 1 · `creep-2` 5 · `creep-3` 9 · `creep-4` 13 · `found` 17 · `run-2` 21 · `run-3` 25 · `run-4` 29 · `run-5` 33 · `chords` 37 · `last-chord` 40 |
| III `marsh` | `theme-1` 1 · `theme-2` 5 · `climb-1` 9 · `climb-2` 13 · `turn` 17 · `flood-1` 18 · `flood-2` 22 · `still` 26 |
| IV `village` | `hammer-1` 0 · `wrath-1` 4 · `verdict-1` 12 · `hammer-2` 20 · `wrath-2` 22 · `verdict-2` 30 · `hammer-3` 38 · `last-chord` 40 |
| V `perimeter` (three beats a bar) | `gallop` 0 · `ride-1` 4 · `ride-2` 12 · `press` 20 · `stop` 24 |
| VI `finale` | `stair` 0 · `bells-1` 4 · `bells-2` 8 · `charge-1` 12 · `charge-2` 16 · `charge-3` 20 · `cannons` 24 · `final-1` 28 · `final-2` 29 · `silence` 30 · `ting` 32 |

If a recording repeats or cuts a passage, keep the names and add a suffix (`creep-2b`). A landmark that a recording lacks falls
back to the nearest earlier one, and the acceptance run lists it.

## 6. Scene by scene

Each table runs in order. "Lines" are script IDs. Body moves stay as written in `night.ts` unless a row says otherwise, and are
re-timed to the recording by bar.

### P. Prelude: backstage

**Beat:** the smallest instrument gets the largest introduction. **Herman wants:** to be ordinary for one evening.
**Music needed:** none. An orchestra tuning, heard through a door, then clear (sound effect, section 8).

| When | Picture and light | Sound | Lines |
| --- | --- | --- | --- |
| `doors` 0:00 | Black. A red standby lamp comes up on ropes, a fire bucket and a music stand. The triangle hangs on a stand under its own velvet cloth | House murmur through a heavy door | `pre-1`, `pre-2` |
| `tuning` 0:14 | A blade of gold light under the curtain. The cloth slides off; one gleam travels round three sides | Oboe A, then everybody | `pre-3`, `pre-4` |
| `walk-on` 0:31 | The curtain rises on a wall of light. The camera (browser only) takes four steps; in the headset the hall opens around a standing player | Applause, one cough, silence | `pre-5` |

**Player:** may ring the triangle at any time. It is heard, unscored, and the tuning politely stops for it.

### I. The debut

**Beat:** thirteen notes, perfectly placed, while the room starts to go wrong. **Arrangement:** the opening hymn only, low strings
first, winds joining; a recording that starts at the beginning of the overture and can end on a held chord. **Chart:** exactly
thirteen strikes on every level. Levels differ in which side and in nothing else.

| Landmark | Picture and light | Effects | Lines |
| --- | --- | --- | --- |
| `hymn-1` | Hall in full gold, seats dark. Slow push toward the stand | Dust in the beams, a gleam on each strike | `debut-1`, `debut-4` |
| `hymn-2` | One chandelier ring dims by a third. Nobody remarks on it | None | |
| `hymn-3` | Glimpse: treeline, a quarter of a second. The balcony rail and the tree line share one curve | Leaf shadows stay on the ceiling after the cut | `debut-2` |
| `hymn-4` | A breath of mist at the foot of the stage. The velvet moves as if in wind | Two fireflies in row C | `debut-5` |
| `wrong-drum` | Glimpse: village light on the back wall, then treeline. House lights drop bank by bank from the back row | A drum that is not in the score, panned behind | `debut-3` |
| `last-chord` | Stage light only, on the triangle | The chord rings on into interlude 1 | |

### 1. The lights

The hall's exit sign is the last thing lit. It becomes the moon through leaves: same place on screen, same size. Crickets replace
the room tone one at a time. `warn-1` and `warn-2` (or `warn-3`). The first plucked notes begin under his last word.

### II. Not a sound

**Beat:** the best comedy in the piece. The music, the player and Sully all accelerate together. **Arrangement:** the complete piece,
quiet opening to final chords, uncut, one steady gathering of speed. The creeping half should run 60 to 75 seconds, since the
eighteen protests live there. **Chart:** sparse on every level until `found`, each strike landing in a gap so that the answer
can be heard; then relentless.

| Landmark | Picture and light | Effects | Lines |
| --- | --- | --- | --- |
| `creep-1` | Lying still behind elephant grass, leaves right in front of the face, moonlight in bars | Each strike sends one bright ring out through the wet leaves, and the insects stop for a beat | `ting-1` on, or `hush-1` on |
| `creep-3` | The grass parts a little more with each strike. Something far back in the trees blinks and is only a firefly | Rain begins on single leaves, on the beat | `ting-…`, `fine-…`, `off-…` |
| `creep-4` | The camera is now sitting up. The triangle is the brightest thing for a mile | Rings from the strikes overlap | |
| `found` | A flare. White light, long moving shadows, the whole forest visible at once and empty | Flare hiss, first far shell | `found` or `slipped` |
| `run-2`, `run-3` | Running. Trunks, fronds and water going by; tracer passes overhead from nowhere in particular | Wet ground splashes on the beat; leaves torn loose | `flee-1` |
| `run-4` | Glimpse: the hall aisle, carpet running at the same speed as the path | Shell light through the trees in silhouette | `flee-2` |
| `chords` | Each chord is a tree lit from behind. On the rests, black | A shell on the spaced chords; the quick ones share one long glow | `flee-3` |
| `last-chord` | The ground ends | Falling, then water | |

### 2. Into the water

The splash closes over the picture and the last chord goes on underneath, muffled. Surface. Mist, rain, no wind. The triangle comes
up first, held high and dry, before the horizon does. `water-1`, `water-2`.

### III. The marsh

**Beat:** beauty in the wrong place. **Arrangement:** the famous oboe scene, complete, harp and tremolo intact, with the brass
climax. **Chart:** the calmest; long rolls on `turn` and at the climax. **Player:** goes under when the light comes, and the
triangle stays up. In the browser a small "dry" mark by the triangle glows while it does; it can never be lost.

| Landmark | Picture and light | Effects | Lines |
| --- | --- | --- | --- |
| `theme-1` | Chin-deep. Lilies at eye height, trunks doubled in still water, a low moon | Each strike lays one ring on the surface that reaches the reeds | `marsh-1`, `marsh-2` |
| `theme-2` | A searchlight walks the far bank and turns this way | The beam lights rain as it passes. Under: green light, bubbles, a bright broken window overhead | |
| `climb-1` | Mist lifts; more of the trees show in the water than above it | Rain drops ring in time with the harp | `marsh-3`, `marsh-7`, `marsh-8` |
| `turn` | Glimpse: the stalls, flooded to the arms, one red seat drifting | Reflections show the hall a second longer than the air does | `marsh-5` |
| `flood-1` | Moon breaks through. White water-lilies open across the whole marsh. This is the prettiest thing in the game | Ripples from the strikes meet and make a pattern. Two far shells are only light on the clouds | |
| `flood-2` | The beam passes a last time and goes out | Longest dive, six beats | |
| `still` | Nothing moves. One ring, going outward | Rain stops | `marsh-4` |

### 3. The road

Wading out. The last ring on the water becomes the wheel of the bicycle leaning at the edge of the road. A warm light ahead, flickering
too much. `road-1`, `road-2`.

### IV. The village

**Beat:** the worst of it, told entirely by what was left behind. **Arrangement:** the opening of the Dies irae with full chorus, the
four hammer blows and the off-beat bass drum clear in the recording; it may end on a cut chord. **Chart:** the busiest. **Tone:** no
gags from Sully. Every home is empty and somebody lived in it: washing on the line, a bicycle, a pot still steaming, a lantern
lit in a window. Never a toy, never a shoe.

| Landmark | Picture and light | Effects | Lines |
| --- | --- | --- | --- |
| `hammer-1` | Four blows, four roofs outlined against orange. The camera does not flinch; he might | Heat shimmer, embers rise on each blow | `village-3` |
| `wrath-1` | Moving through, low, between the houses | Smoke that hides and shows; ash on the lens edge, never over the notes | `village-1`, `village-5` |
| `verdict-1` | Glimpse: the hall with fire reflected in the brass. The rows of roofs and the rows of seats line up | Embers drift through the hall for a second after | `village-6` |
| `hammer-2` | A roof sags and goes down, slowly, away from us | A wall of sparks, and a low push of air through the smoke | `village-2` |
| `verdict-2` | Second glimpse: a page of the score blowing down the road, then on the stand | Embers fly in the direction of the strings | `village-4` |
| `hammer-3` | The far end of the village: dark | Last three shells, brightest at the edges of the picture | |
| `last-chord` | Everything goes out together | Sound cut to nothing | |

### 4. The edge

Black, and only his breathing. A green EXIT sign, tiny, where a star should be. Sandbags come up under the hands. `edge-1`, `edge-2`.

### V. Into the dark

**Beat:** all that thunder, aimed at nobody, until the silence shows him so. **Arrangement:** the main theme twice, second time with
full brass, then a hard stop. An early stop inside a longer recording is fine if it is clean. **Chart:** the galloping figure is the
hook; Easy and Medium need different parts, which they do not have today.

| Landmark | Picture and light | Effects | Lines |
| --- | --- | --- | --- |
| `gallop` | Sandbags at the chin, wire, a radio with its lamp on, and a music stand with the page open | Each strike is a round going out, and its light shows a little more nothing | `dark-1` |
| `ride-1` | Flares, one per phrase, swing down on parachutes; shadows wheel | Tracer arcs off and never lands on anything | `dark-4` |
| `ride-2` | Glimpse: chandelier for flare, exactly where the flare hung. From here the dark contains wrong things: a row of bows, cello scrolls in the wire, a gold balcony curving behind the trees | Flares drift upward | `dark-2`, `dark-6` |
| `press` | Everything he can see is an orchestra with nobody in it | Rounds become notes of light on five lines | `dark-5` |
| `stop` | One flare, low, going out | Nothing answers. Four seconds | `dark-3` |

### 5. What do you hear

The hinge. Total dark, one voice in the left ear, and an orchestra tuning a long way off that comes closer with every answer.
`answer-1` to `answer-7`. No effects at all until the last word, when the great descent begins.

### VI. Every cannon

**Beat:** both places at once, and he is allowed to be loud. **Arrangement:** from the long falling scales, through the hymn with
bells, to the end of the overture, cannon and bells in the recording or laid over it as their own layer. **Chart:** the
fullest; rolls on the descent and the last chords; then eight beats of nothing and one note.

| Landmark | Picture and light | Effects | Lines |
| --- | --- | --- | --- |
| `stair` | The village falls away and the hall rises through it, tier by tier, on the falling scales | Shells left and right, turning from white to gold | `end-5` |
| `bells-1` | The hall in firelight, palms in the aisles, water shining between the rows | Bells ring dust from the ceiling | `end-1` |
| `charge-1` | The fires are chandeliers. From here every flash is gold | Cannon smoke lit from inside | `end-2` |
| `charge-2`, `charge-3` | Glimpses of treeline and marsh, each now warm and in daylight | Lilies open along the balcony; leaves fall as programmes | `end-7`, `end-8`, `end-3` |
| `cannons` | Sixteen cannon, one side then the other. The spaced ones flash; the quick last four are gold smoke | The whole house glitters: watches, opera glasses, brass | |
| `final-1`, `final-2` | Every light in the building | Streamers of gold paper | |
| `silence` | Paper settling. The hall, exactly as it was, and quiet | Air, one creak | `end-6`, `end-4` |
| `ting` | The triangle, alone in the light | One ring of light goes out over the seats, all the way to the back wall | |

If the player never strikes the last note, wait eight seconds; then the stand settles and the triangle rings by itself.

### B. The bow

Three whole seconds of nothing. Then one pair of hands, far back on the left, then everybody. Roses and programmes land on the
stage. House lights come up on empty-looking dark; we still do not see anyone. `bow-1`.

### E. Epilogue: one light on

The hall after closing: one bare bulb on a stand, swept floor, a single folded programme on a seat in row F. The triangle is
in its open case. They talk. When it is over the player can ring it once more, or not. The bulb stays on behind the results.
How it begins and how it closes follow the ending (section 6a); the middle, with `home-6`, `home-7` and `home-14`, is in every one.

This scene pays for the rest. It answers three things planted earlier: `slipped` ("It wasn't you"), `fine-3` ("I'm buying a
ticket") and `ting-12` ("that one was lovely. Stop it!"). Cut anything before cutting `home-6`, `home-7` or `home-14`.

## 6a. Stakes: two meters, the glow and six endings

Added 2026-12-22 for t-019. The numbers live in `stakes.ts` in the shared core, and `listen.ts` holds the microphone.

**The orchestra.** One meter, in every act. It opens at 70 percent. Notes played raise it, more for perfect ones, and written
notes missed lower it, a little less on Easy and a little more on Hard. Below 30 percent the music thins and dulls. At nothing
the orchestra stops. Each note is worth a share of the act by its length on the page, so thirteen notes and four hundred can both be
lost and both be saved. Banging away without a rest costs it too, except in the finale.

**The noise.** A second meter, in Act II only, from `creep-1` to `found`. Written tings on time are allowed: they can bring the
meter to 30 percent and no further, and it drains in the rests. A ting that is not written adds a lot, a clumsy one beside a written
note adds some. Sully warns twice, and the act can never stop before the second warning has been heard. At full, the act stops.

**Sully answers sound, never silence.** His protests in Act II are only ever set off by a real ting. If the player rings nothing he
thanks them for it and never protests, the noise meter stays empty, and the orchestra meter is what runs out.

**The microphone.** Off until the player turns it on, and asked for by the browser's own permission. Then sound in the real room feeds
the noise meter as well, during Act II's quiet half and only then: talking for about two seconds brings a warning, a murmur or a
bump does not. The game listens to loudness across a few bands, subtracts what its own speakers put in the room, and keeps nothing:
no recording, no storage, nothing sent. It is let go at `found`. Refused, missing or unplugged, the scene plays exactly as it does without.

**When an act stops.** Curtain, red lamp, a line from Sully (`loud-…` or `fall-…`, then `stop-…`), and three ways on: "Go
again" starts the same act over, "Go again, and never stop" does that and turns stopping off for the rest of the night, and "Leave it
there" goes home. A ting goes again. The setting "He plays on" turns stopping off from the start, and the meters then only show.

**The glow.** Playing in time builds a glow over the whole night, with four steps. It takes about ninety seconds of perfect playing
to fill, a lapse costs some of it, and it carries from act to act; going again halves it. It makes strikes ring wider, adds sparks,
gilds the light, and warms the triangle. It never adds a flash: all of it is light that swells and fades, under the counter of
section 7, and Gentle shows about a third of it. The setting "How the night builds" has three values: Calm, It builds (the
default), and Blazes. The finale never glows less than about half, however the night went.

**Six endings.**

| Ending | Earned by | Bow | Epilogue |
| --- | --- | --- | --- |
| The curtain came down | Going home from a stopped act | None | None. The paper promises tomorrow |
| Not one sound | Never ringing it at all | As section 6 | "That was quiet." |
| Polite applause | Under three stars | Thin clapping, no roses | "You missed a few" if he did, and Sully asks him back to play it again |
| Everybody stayed | Three stars | As section 6 | As section 6 |
| They stood up | Four stars, or five with an act that stopped, or would have | A second wave, and the hall goes gold | Sully heard them get to their feet |
| They asked for more | Five stars and no stopped act | The announcer asks for one more ting, and that one sets off the bells | Sully got his encore |

A whole night's ending is remembered, and the results say how many of the six have been found.

## 7. Effects: shared rules

| Effect | Full | Gentle |
| --- | --- | --- |
| Place change | Hard cuts there and back, matched shapes | One slow fade, 1.1 s |
| Glimpse | A quarter of a second | A slow double exposure at 30 percent, or none |
| Shells, flares | Bright, rim-lit, up to the flash limit | Glow only, no white frame, 35 percent |
| Sudden sounds | As mixed | Attack softened to 80 ms, peaks 9 dB lower |
| Camera sway, slip, shake | Small | None |
| Tracer | Streaks | Slow lights |

- **Flash limit.** One counter in the shared core sees every cut, shell, flare and muzzle light, and turns the next one into a glow
  when it would be the fourth inside a second. Today a cut changes the picture five times in its first second, and in Act II a
  shell lands on the same beat as the cut, so this is a real fix and not a formality.
- **Budgets.** Browser: 60 frames a second on a mid-range phone at the medium picture. Headset: 72 on Quest 2, at most about 150k
  triangles in view, no more than three full-screen transparent layers. Every particle system has a fixed size.
- **Reflections.** Browser: planar reflection at half size in the marsh, off at the low picture. Headset: mirrored geometry or a baked
  picture, never a live mirror.
- **Smoke.** Lit cards with soft edges, at most 40 at once in the browser and 16 in the headset.
- **The gleam.** The triangle always has one honest moving highlight, in every place, however dark. It is how the player finds it.

## 8. Sound layers

Five layers, each with its own level: **Music**, **Triangle**, **Voices**, **World** (rain, fire, shells, room) and **House**
(applause, coughs). Settings show four: Music, Triangle, Voices, Effects.

- Voices are never under anything: music steps back to 55 percent while anyone speaks, as it does now.
- The triangle is always live and never part of a recording. A recording with an audible triangle at a written strike is unsuitable
  for Act I and a judgement call elsewhere.
- Cannon are world sound, placed left and right, even when the recording has its own.
- New sounds needed: orchestra tuning (near, and through a door), single oboe A, heavy door, curtain, crickets by the voice,
  frogs, distant thunder, roof fall, radio hiss, paper falling, single clap, roses landing, bulb hum. The existing 5 loops and
  11 single sounds stay as fallback.
- Headset: shells, voices and applause are placed in the room. Sully stays fixed at the left ear and does not move with the head.

## 9. Voices

Three voices, 135 lines, about five minutes if every take were played once.

| Voice | Lines | Sound |
| --- | --- | --- |
| Sully | 89 | About twenty, warm, quick, a born talker made to whisper. Funny because he means it. Never a drill sergeant |
| Herman | 30 | Older now. Plain and precise, a man keeping himself in order. Dry without knowing it. Thinks until interlude 5, then speaks |
| Announcer | 16 | The grandest voice in New York. Never amused |

- 34 lines are already spoken in the game and 10 of Herman's thoughts are already on screen; their words are unchanged. 67 were new,
  and t-019 added 24 for stopping, the noise and the endings.
- Two takes of every Act II line, so a second night is not the first one again.
- Sully's existing voice (Kokoro, `am_fenrir`, through `whisper()`) is the reference for casting. Rendering the pack once and shipping
  the files replaces a 90 MB download on every player's device with about 2 MB.
- Files are named by line ID. Captions always show who is speaking, and stay the fallback, then the device voice.
- Nobody's real voice is imitated, and no take is used from a person without their clear agreement.
- Silas asked on 2026-12-23 for the voices to start from a person. He records the lines himself on the admin page, and each recording is
  turned into the character's own invented voice (t-021). The recordings stay private to admins. The portraits on that page are for
  casting and are not shown in the game.

## 10. Asset inventory

"Now" is what main already draws in code; it stays as the fallback until its replacement has loaded. Budget classes are those of
[ASSET-PIPELINE.md](../holodeck/ASSET-PIPELINE.md): a prop is at most 10k triangles and 5 MiB, a hero piece 30k. The look is Nam Edition's
own (honest metal, wood, velvet and leaf), not the friendly biotech house style. No generated mesh, texture or audio is committed to
Holodeck; it loads approved files from storage. No SVG art, and no people in any picture.

**Carnegie Hall, prelude, bow and epilogue (t-010)**

| ID | What | Budget | Now |
| --- | --- | --- | --- |
| `hall-arch` | Proscenium arch and stage edge, gilt | hero | Painted ribbon and boxes |
| `hall-tier` | Balcony tier section with garlands, repeats round four tiers | hero | Curved ribbon with painted garlands |
| `hall-seat` | Red velvet folding seat | prop, 2k, instanced | Buttoned box shape |
| `hall-curtain` | House curtain with swags, opens | prop | None |
| `hall-chandelier` | Ring chandelier, dims by ring | prop | Rings of light on a dome |
| `hall-stand` | Brass music stand with an open page | prop | Yes, simple |
| `hall-timpani` | Kettledrum | prop | Yes, simple |
| `hall-bass` | Double bass on its side | prop | Yes, simple |
| `hall-strings` | Cello, violin and bow on chairs | prop | None |
| `hall-brass` | Horn and trombone on stands | prop | None |
| `hall-harp` | Concert harp | prop | None |
| `hall-podium` | Conductor's podium, rail and baton | prop | None |
| `hall-wing` | Backstage wing: ropes, fire bucket, standby lamp | prop set | None |
| `hall-exit` | EXIT sign | prop, 1k | None |
| `hall-bulb` | Bare bulb on a stand (epilogue) | prop, 1k | None |
| `hall-row-f` | Seat with a folded programme (epilogue) | uses hall-seat | None |
| `hall-roses` | Roses and programmes on the stage | prop, instanced | None |
| `hall-materials` | Velvet, gilt, plaster and parquet materials | 4 material sets, 1k | Flat colours |

**Treeline and perimeter (t-014)**

| ID | What | Budget | Now |
| --- | --- | --- | --- |
| `jungle-trunks` | Three buttressed trunks with vines | prop each | Painted wall of forest |
| `jungle-palm` | Palm, two ages | prop, 3k, instanced | Yes, in code |
| `jungle-banana` | Banana plant | prop, 3k, instanced | Yes, in code |
| `jungle-bamboo` | Bamboo stand | prop, 3k, instanced | Yes, in code |
| `jungle-grass` | Elephant grass, near and far | prop, instanced | Yes, in code |
| `jungle-near` | Wet leaves for the face-to-the-ground view | prop | Yes, painted cards |
| `jungle-log` | Fallen log and roots | prop | None |
| `jungle-sky` | Moonlit sky and ridge, all round | picture, 4096x1024 | Painted in code |
| `edge-bags` | Sandbag wall | prop, instanced | Yes, simple |
| `edge-wire` | Coiled wire on pickets | prop | None |
| `edge-radio` | Field radio with a lit lamp | prop | None |
| `edge-flare` | Flare and parachute | prop, 1k | Sprite |
| `edge-dream` | Concert things in the wire: scrolls, bows, a curve of balcony | reuses hall pieces | Music stand only |

**Marsh (t-015)**

| ID | What | Budget | Now |
| --- | --- | --- | --- |
| `marsh-water` | Water: ripples from strikes and rain, reflections, underside | shader and normal map | Yes, a good start |
| `marsh-lily` | Lily pads and white flowers that open | prop, instanced | None |
| `marsh-reeds` | Reeds | prop, instanced | Yes, in code |
| `marsh-trees` | Three drowned trees | prop each | Far tree line |
| `marsh-mist` | Mist layers | 6 cards at most | Fog only |
| `marsh-beam` | Searchlight beam with rain in it | effect | Yes, simple |
| `marsh-under` | Underwater light, bubbles and silt | effect | Yes, screen tint |
| `marsh-seat` | Drifting red seat | uses hall-seat | Yes, simple |

**Village (t-016)**

| ID | What | Budget | Now |
| --- | --- | --- | --- |
| `village-house-a` | House on posts, thatch and woven walls | hero | Yes, in code |
| `village-house-b` | Low house with a porch | hero | Same house, resized |
| `village-roof` | Roof that comes down (three stages) | prop | None |
| `village-well` | Well with a bucket | prop | None |
| `village-jars` | Water jars | prop, instanced | Yes, simple |
| `village-bicycle` | Bicycle, leaning | prop | Yes, simple |
| `village-line` | Washing on a line, moving | prop | Yes, simple |
| `village-pots` | Cooking fire, pot, bowls, baskets | prop set | None |
| `village-lantern` | Lantern, lit, in a window | prop, 1k | None |
| `village-cart` | Ox cart, no ox | prop | None |
| `village-trees` | Fruit trees and a fence | prop | Palms |

**Triangle, effects and cuts (t-017)**

| ID | What | Budget | Now |
| --- | --- | --- | --- |
| `tri-steel` | The triangle: one bent rod, open corner, gut loop, true reflections | hero | Yes, tube shapes |
| `tri-beater` | Beater | prop, 1k | Yes, simple |
| `tri-case` | Open velvet case (epilogue) | prop | None |
| `tri-set` | Five unlockable finishes | materials on tri-steel | None |
| `fx-ring` | Ring of light from a strike: leaves, water, dark, seats | effect, 4 looks | An outline that grows |
| `fx-fire` | Fire and shell burst | effect | Yes, simulated, keep |
| `fx-smoke` | Lit smoke cards | effect | Part of the fire |
| `fx-embers` | Embers that follow the strings | effect | Yes, drifting |
| `fx-rain` | Rain on leaves, water and lens edge | effect | Yes, streaks |
| `fx-paper` | Gold paper, programmes, falling leaves | effect | None |
| `fx-match` | Matched cuts (section 6) | camera and light | Hard cuts, unmatched |
| `fx-limit` | Flash counter (built in t-013) | code | None |

**Pictures (t-018)**

| ID | What | Budget | Now |
| --- | --- | --- | --- |
| `art-title` | Title: a triangle hanging in a dark proscenium, jungle in its reflection | 1920x1080 and 1080x1920 | Live scene |
| `art-act-1` | Poster I: thirteen gold notes over an empty stage | 1024x1536 | None |
| `art-act-2` | Poster II: moonlit grass, one bright ring of sound | 1024x1536 | None |
| `art-act-3` | Poster III: a triangle held above still water by nobody, lilies | 1024x1536 | None |
| `art-act-4` | Poster IV: a bicycle against an orange sky | 1024x1536 | None |
| `art-act-5` | Poster V: a chandelier falling like a flare | 1024x1536 | None |
| `art-act-6` | Poster VI: cannon smoke shaped like curtains | 1024x1536 | None |
| `art-programme` | Concert programme, cover and spread | 2 pictures | Text screen |
| `art-papers` | Six newspaper pages, one for each review | 6 pictures | Text |
| `art-album` | Soundtrack cover | 1024x1024 | None |
| `art-badges` | Fourteen achievement badges | 14 at 512x512 | None |
| `art-icons` | Move and settings icons: left, right, down, under, breathe, levels | 8 at 256x256 | Drawn in code |
| `art-link` | Link preview | 1200x630 | Kind Band's |

Pictures go through one art ledger beside `art/HERO-ROUND-2.yaml`; meshes through the ArtJob mesh lane. Describe the triangle by its
shape ("one thin round steel rod bent into three equal sides, a small open gap at one corner, nothing inside"): asking for "a
triangle" drew pyramids in round 1.

## 11. Playing it: levels, records and rewards

What Nam Edition needs from the shared services is listed in t-011. Saves, achievements, quests and the scrapbook themselves belong to
holodeck/t-131 and kind-band/t-006.

- **Levels.** Easy is one lane and the pulse. Medium is two lanes and the tune's own rhythm. Hard is three lanes and the
  ornaments. Each is written, not thinned, except Act I, which is thirteen notes for everybody.
- **Practice.** Any act from any landmark, at half, three-quarter or full speed, looped, no score and no body moves unless wanted.
- **Save.** At the start of every act and interlude: "Go on from the marsh".
- **Encore.** After a whole night: any act again, a step faster, with the announcer.

- **Stopping.** With acts allowed to stop, `nam-not-a-sound` and the silent half of `nam-row-f` need "He plays on", or "Go again, and never
  stop". t-011 decides whether that still counts, and should say so on the page.

Fourteen achievements, each readable from what the run already counts or from one flag:

| Code | Name | Earned by |
| --- | --- | --- |
| `nam-first-ting` | Thirteen notes | Act I, all thirteen struck |
| `nam-whole-night` | He stayed until the last note | The whole night, any level |
| `nam-not-a-sound` | Not one sound | Reach `found` without a single strike |
| `nam-begging` | Herman, I am begging you | Hear Sully's last protest |
| `nam-ticket` | I'm buying a ticket | Every note perfect to the end of `creep-4` |
| `nam-dry` | Still dry | Act III without missing a dive |
| `nam-steady` | Steady as steel | Finish an act with full nerve |
| `nam-no-flinch` | Did not flinch | Act IV with no flinches |
| `nam-nobody` | Still nobody | Act V, every note |
| `nam-every-cannon` | Every cannon | Act VI, every note on the cannon |
| `nam-row-f` | Row F | Hear all three ways the epilogue can begin |
| `nam-lovely` | Lovely | Ring it once more at the very end |
| `nam-gentle` | Quietly does it | The whole night on Gentle |
| `nam-front-page` | The whole front page | Five stars for the night |

**Scrapbook:** the programme, six act posters, six newspaper pages, the folded programme from row F, and the epilogue to hear again.
**Triangles to unlock:** steel (from the start), concert brass, bamboo-wrapped, marsh-green patina, blackened iron, and gold with a
small dent (five stars). They look and ring a little differently and score the same.

## 12. When it is finished

The concert is done when a stranger can sit down, press one button and get fourteen unbroken minutes: recorded music, acted voices, five
finished places, one last note, and the light left on. The checks for that are in t-012, and these runs are its minimum:

1. The whole night in the browser and in the headset client, on each level, played perfectly, played badly and not played at all.
2. All three epilogue openings, `found` and `slipped`, first and second visit.
3. Recordings, voices and models each refused to load in turn: the night still plays to the end on its fallback.
4. Full and Gentle, with the flash counter's log: never more than three in a second.
5. Pause, lose focus, reload and go on, in every act and interlude.
6. Every line ID has a file and a caption, every asset ID has a decoded file, every landmark has a time.
7. An act stopped by noise and one stopped by the orchestra, each answered all three ways, and all six endings reached.
8. The microphone allowed, refused and unplugged halfway, in a quiet room and a talking one, with speakers and with headphones.
9. Phone upright and sideways, tablet, desktop; keys, touch, gamepad, controllers, seated.

Sound by ear, a real Quest 2 and how the last scene feels are for a person to judge, and are recorded as not yet judged until one has.

## 13. Choices made here that Silas can overturn

- Sully never whispers in the epilogue, and the epilogue says the noise was never Herman's fault. The game had already written
  "It wasn't you" for a player who stays silent; this makes it the ending.
- What happened to Sully is never said.
- Herman's thoughts are voiced, and he first speaks aloud in interlude 5.
- Act I stays at thirteen notes on every level.
- No toys or shoes in the village.
- An act that fails stops and is offered again. Nothing earned in the acts before it is lost, and "He plays on" brings back a night
  that cannot be stopped.
- The final note is never at risk: the finale can stop like any act, but once its silence begins the night is finished.
- Unwritten tings outside Act II cost the orchestra a little and still score as before.
- A five-star night with a stopped act in it gets the standing ovation, not the encore.
