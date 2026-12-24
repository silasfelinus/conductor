# Resonance Worlds: design brief

Silas's design, 2026-12-23 PT, with an audit of what Holodeck already has and how conflicts were settled.
Runtime: silasfelinus/holodeck. Master issue: [kind_robots#7830](https://github.com/silasfelinus/kind_robots/issues/7830).
Paragraphs marked **Agent note** are not his words.

His channel instructions for the rooms: "Help design immerse audio focused scene scales that can be interacted
with, played with, chilled in, and generally vibes. I want unique flavors and styles for each room."

## 1. What it is

Considerably beyond music visualizers: immersive, living environments in which music becomes part of the
physics, lighting, wildlife, architecture and magic of the world. Enjoyable while sitting still and listening
to an album, with another layer of discovery when walking, dancing or interacting in VR.

**The ultimate design goal:** "Holodeck should become my favorite place to listen to music, even when I have
absolutely no intention of playing a game."

## 2. The worlds

### The Abyssal Symphony

An underwater sanctuary filled with bioluminescent coral, giant jellyfish, manta rays, luminous plankton and
submerged ruins.

- Bass sends ripples through the ocean.
- Jellyfish pulse with the beat.
- Schools of fish form patterns based on melodic activity.
- Hand movements leave glowing underwater trails.

### The Faerie Frequency

An enchanted woodland where music awakens the landscape.

- Flowers bloom in response to melodic notes.
- Mushrooms illuminate in chromatic sequences.
- Fairies dance between trees.
- Percussion launches bursts of magical spores.
- Musical crescendos awaken enormous ancient trees.

### Neon Neko Underground

An unapologetically colorful cyberpunk catgirl nightclub, with holographic dancers, neon architecture,
projection mapping and a spectacular city skyline.

- Entire buildings become frequency visualizers.
- The dance floor pulses under your feet.
- Holographic cats and dancers respond to musical phrases.
- Lasers and geometric particle formations respond to drops.
- Sabrina and Serendipity have elaborate cyberpunk DJ outfits.

### The Dream Theatre (optional)

A fourth environment for music videos, visual albums and concerts, with floating configurable screens and
surrounding reactive scenery. It also introduces an optional theatre-screen system that can be enabled in any
of the other worlds.

## 3. The Resonance Engine

One reusable engine that translates music into environmental behavior, instead of beat effects programmed into
each room.

| Musical property | Environmental response |
| --- | --- |
| Sub-bass | Large-scale pulses, waves and geometry |
| Bass | Ground effects, creature movements |
| Midrange | Vegetation, architecture and animations |
| Treble | Sparkles, fine particles and small creatures |
| Pitch and chroma | Chromatic color selection |
| Percussion | Discrete bursts and impacts |
| Tempo | Animation and dance timing |
| Musical intensity | Environmental activity and scale |
| Musical transitions | Changes in scenery and atmosphere |
| Silence | Natural ambient movement |

Smoothing, beat detection, spectral analysis and confidence-based interpretation. The goal is something that
feels choreographed rather than randomized.

### Chromatic color system

Each world applies its own palette while keeping the same chromatic relationships. All twelve pitch classes,
octave-sensitive visual intensity, dominant-note detection and combinations of colors for harmonic content. A
song should have a visually recognizable personality, without relying on precise note transcription from a
complex mix.

**Agent note:** the design refers to a "proposed pitch-to-color mapping", but the chart itself did not come
through in the message. The working mapping is the rainbow in semitone steps from C = red (C red, E green,
G sharp blue, B rose). It lives in one table, so another chart replaces it without touching any effect.

## 4. Motion-responsive magic

An integral part of the experience, not an afterthought.

| Gesture | Possible effect |
| --- | --- |
| Sweeping your arms | Ribbons of chromatic light |
| Moving your hands together | Gathering glowing particles |
| Separating your hands | Expanding fields of energy |
| Drawing circles | Persistent particle vortexes |
| Dancing | Reactive ground patterns |
| Pointing | Directing fairies, fish or holograms |
| Walking | Temporary luminous footprints |
| Remaining still | Gradual return to natural environmental behavior |

Movement controls chromatic colors, intensity and spatial patterns independently of the music, or synchronized
with its detected beat. **Sandbox Mode:** configurable motion-reactive effects to enjoy without playing music.

## 5. Resident DJs

- **Serendipity:** playful, enthusiastic, expressive. Loves colorful effects, whimsical choreography, magical
  creatures and audience interaction.
- **Sabrina Casanova:** sophisticated, theatrical, mischievous. Favors dramatic lighting, atmospheric effects,
  elaborate entrances and confident dancing.

Both have: themed costumes from the Holodeck modular wardrobe; beat-synchronized dance animation blending; DJ
console interaction animations; idle animations and occasional audience reactions; solo and dual-DJ
performances; configurable dance styles and intensity; and the ability to leave the booth and join the dance
floor. Their animation responds to the musical phrasing: "Nobody wants to watch the same four-second dance loop
for an entire album."

## 6. A proper immersive music player

Every world has a physical music player that belongs there, backed by one shared Holodeck music system.

| World | Player |
| --- | --- |
| Abyssal | A crystalline seashell console |
| Faerie | An enchanted wooden altar with runes and crystals |
| Neon Neko | Interactive futuristic DJ decks |
| Dream Theatre | A luxurious retro-futuristic hi-fi system |

Shared functions: browse authorized local libraries, albums and artists; search, shuffle, repeat and queues;
saved playlists and favorites; album artwork and track progress; crossfade and volume normalization; playback
remembered when moving between rooms; synchronized playback for multiplayer visitors with appropriate source
access; full tablet controls in VR and desktop; integration with the Kind Band Music Manager where appropriate.

## 7. Effect profiles (Resonance Studio controls)

Per world: an experience preset (**Ambient relaxation**, **Immersive listening**, **Full psychedelic rave**,
**Motion sandbox**), visual intensity (75%), motion sensitivity (60%), bass response (80%), resident DJ
(Serendipity & Sabrina), show theatre screen, reset profile. Additional controls: particle density, color
palettes, creature populations, environmental animation, locomotion, dance effects and reduced-flashing
accessibility. All profiles are saveable, just like the Infinite Image Gallery configurations.

## 8. Environmental events

Genuinely special, not constant visual noise. Events have cooldowns, musical prerequisites and configurable
rarity, and do not happen predictably during every song.

- **The Leviathan:** a gigantic luminous whale emerges during a sustained musical crescendo, swims overhead and
  scatters glowing plankton.
- **The Fairy Gathering:** hundreds of tiny lights assemble into a spectacular dance around the glen.
- **The Neon Cat God:** a towering holographic feline materializes above the nightclub during a dramatic drop.

## 9. Technical architecture

Music player → audio analysis → Resonance Engine, joined by VR and desktop motion and by saved effect profiles →
environment shaders, particles and creatures, DJ choreography, environmental events and theatre effects.

- Web Audio analysis of authorized playback sources: frequency bands, onsets, tempo and chroma.
- GPU-driven particles, instanced meshes and reactive shader uniforms.
- A declarative effect registry, so new rooms reuse existing effects.
- Spatial interaction emitters attached to hands, avatars and environmental objects.
- Shared playback timing and event synchronization in multiplayer.
- Configurable level of detail, particle budgets and shader complexity for Quest 2.
- Graceful fallback to ambient animation when audio analysis is unavailable.
- The existing effects migrate into this system, "rather than maintaining two competing visualizer frameworks".

## 10. What counts as a finished world

Each of the three flagship environments launches with at least:

- 12 distinct music-reactive environmental effects.
- 6 motion-responsive interactions.
- 3 major dynamic environmental events.
- A custom-designed music player and DJ booth.
- Themed Serendipity and Sabrina costumes.
- Ambient, immersive and high-energy presets.
- Optional video or theatre screens.
- Verified desktop and Quest 2 functionality.

## 11. Audit: what Holodeck had on 2026-12-24 (main d7b5b22)

**Agent note.** Read in the code, not only in its documentation.

| The design asks for | Holodeck had | Gap |
| --- | --- | --- |
| Sub-bass, bass, mids, treble | Bass (30 to 160 Hz), mid, treble | Sub-bass was part of bass |
| Beats and tempo | Low-end beats, steady tempo with predicted beats, a manual offset | No position within the beat, no confidence for effects to use |
| Percussion | Only the low-end beat | No separate kick, snare and hi-hat hits |
| Pitch and chroma, 12 notes, dominant note | Nothing | All of it |
| Intensity and crescendos | Slow loudness, and sudden drops | No crescendo |
| Musical transitions | A "section" every 24 seconds of playback, whatever the music did | Real changes were not heard |
| Silence | Eases back to a calm sky | Kept, and given to every effect |
| Effect registry | None: the sky, room light, glowing trim and floor ripple were wired by hand | All of it |
| Reduced flashing | At most three flashes a second and a 20% brightness cap | Kept, for every world |
| Fallback without analysis | Calm sky where the browser cannot listen | Kept |
| Profiles | Strength, follow and offset on the Sky and music page | Named presets, saved per world |
| Player | Folders, albums, artists, search, queue, shuffle, repeat, account playlists; shared sessions | Artwork, crossfade, even loudness, play-on between rooms, a physical player |

What each world can reuse:

- **Abyssal:** the gallery's Oceanic Dream has a panorama, jellyfish, coral, fish and an approved whale model.
- **Faerie:** the gallery's Bioluminescence has giant mushrooms, ferns, spores and fireflies.
- **Theatre screens and profiles:** the gallery's screen engine and saved setups (`packages/gallery-core`).
- **DJs:** the sisters' settled looks in [CHARACTER-FOUNDRY.md](../holodeck/CHARACTER-FOUNDRY.md), and the rig work in holodeck/t-082 and t-150.

Listening that stays out of the engine: the Band Stage's microphone, the city's shout meter and the hero games'
pitch listener. They measure a person's voice or instrument to score it, and the engine never listens to a
microphone. The band's own sound is a source for the engine like any other music.

## 12. How conflicts were settled

**Agent notes.**

- **Phase order against the finished-world list.** The Abyssal Symphony is phase 4, but its costumes, booth and
  screens come in phases 5 and 8, and events in phase 9. So the world opens in phase 4 with its own three events, and
  t-019 checks it against the whole list once phases 5 and 8 are in. Phase 9 adds rarity settings and shared visits.
- **Not a game.** The [main-game standard](../../docs/agents/main-game-standard.md) is for games, so it does not
  apply. The bar is section 10.
- **Way in.** Every world has an entrance in Slime City from its first version, and a card on the tablet's Places
  tab. Proposed: The Long Drain in the Undertow for Abyssal, Overflow Wood for Faerie, Chimera Heights (the Gene Riot
  Catgirls' turf) for Neon Neko. The Holodeck project owns the city plan; ask it for the spots.
- **Few pages.** All controls fit two tablet pages at most: one to play music, one for the world. The tablet's tabs
  and layout belong to the Holodeck project.
- **Hands.** Phase 3 builds on Holodeck's hand tracking work (holodeck/t-154 and the hands branch) and starts no
  second hand system.
- **Sabrina** appears only for accounts that allow mature content, as everywhere in Holodeck. For others the
  resident DJ is Serendipity alone, with no gap where Sabrina would be.
- **Sources.** Spotify's sound cannot be analysed and its rules restrict synced visuals, so the worlds use the
  visitor's own library. A browser that cannot listen gets the ambient world.
- **Performance first.** 72 frames a second on Quest 2 is the floor. Every effect declares its cost, and a world has a
  budget.
- **Kind Band** may send its song information and its stage's sound. Nothing here depends on its training or scoring.

## 13. Safety and comfort

Never more than three full-field flashes a second, in any world, at any setting, tested. No camera shake, tilt or
forced movement. Reduced effects follows the system setting. One press turns everything off. Sound is analysed on the
visitor's own device; no sound or analysis is sent or kept.

## 14. Open for Silas

None of these holds anything up.

- The pitch-to-color chart from the original design, if he prefers it to the working rainbow.
- The proposed Slime City entrances.
