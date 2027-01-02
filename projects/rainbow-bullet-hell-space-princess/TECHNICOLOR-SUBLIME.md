# Technicolor Sublime: the look of Space Princess VR

**Decided by Silas, 2027-01-01 PT:** "I've finally viewed the test art and technicolor sublime
is the winner" and "That should be enough to move beyond the demo and actually start developing
final assets."

It is the look of the **VR game** (Holodeck's captain's bridge and the guided 3D campaign). The
2D game keeps Fever Dream. Treatment 25 of [VR-REVIVAL.md](VR-REVIVAL.md); round one scored it 27
of 30, strongest on spectacle and weakest (4 of 5) on identity, so [CAST-BIBLE.md](CAST-BIBLE.md)
outranks this page wherever they meet.

Made from: the public vista study (Kind Robots
`public/space-princess-vr/concepts/technicolor-sublime.webp`), measured for color, and the prompts
and scores of both rounds. The private studies (Maribel 291998, 292003, 292008, 292013, 292018;
Pearl Seahorse 291974, 291979, 291984, 292023, 292028; picket 291994) were not open to the session
that wrote this. Whoever can open them should check the seahorse and Maribel against them.

## One sentence

A tiny pink ship in a colossal, quiet, dark violet sea, under things so large and so luminous that
you hold your breath. Painted like the cover of a 1979 paperback, never like a sticker.

## Five rules

1. **Scale before detail.** Every view holds three sizes at once: something you could touch (kelp,
   the desk), something you fly through (an arch), something that fills the sky (the moon, the
   leviathan). The ship is always the small one.
2. **Dark, so that color can shine.** Half of any picture is darker than a quarter of full light.
   Full saturation belongs to what is alive, lit or dangerous. Nothing is evenly bright.
3. **Light has a direction.** One warm rose key low from the left, cool turquoise from the moon,
   deep violet shade, a thin rim. Shade is painted in, with soft edges. No cel steps and no black
   outline.
4. **Made things are enamelled metal, grown things are smooth and continuous.** Made: coral-pink
   enamel, panel seams, grey trim, small amber and white lamps, wear at the edges. Grown: long
   unbroken curves, translucent fins, color that runs along the body.
5. **Rainbow means free.** Whoever wears a collar is pearl, seafoam or dusk violet. The whole
   spectrum runs along a body only when its collar is off. The far leviathan has it already: that
   is what freedom looks like from here.

## Color

| Use | Color | Where |
| --- | --- | --- |
| Deep space | `#151824` to `#292945` | Sky overhead, unlit glass |
| Nebula | `#4b3e76`, `#804870`, ember `#c8452f` | Clouds, mostly to the right of the lane |
| Horizon haze | `#d5a7cb`, far land `#985174` | The first ten degrees, and what distance fades to |
| Coral enamel | lit `#ef9fbb`, body `#e0708f`, shade `#7a3a56` | Arches, hulls, docks |
| Beacon red | lit `#f49493`, body `#d8483f`, shade `#5c222b` | Stations, towers, landmarks to steer by |
| Moon teal | lit `#b2dadf`, body `#4b9aad`, shade `#305168` | Ring moon, shallows, cool rim |
| Water | `#1c1428` to `#3a2a4d`, glints `#8db1c5` | A dark mirror. Never blue, never busy |
| Kelp | olive `#493d1c`, gold `#d39b35` | Foreground edges only |
| Lamp amber | `#ffb52e` | Collars, locks, things to shoot at |
| Free | the seven of the game's rainbow | Freed creatures, the leviathan, rewards |

**Kept for play:** amber ring = collar, hot pink spiked light = a shot coming at you, white heart =
yours. Each also has its own shape, so none of it depends on color.

## Shape and surface

- Coral arches are roads and roots at once: wide feet, thin crowns, a flat deck, seams every few
  metres, hatches with grey frames.
- Ships are cats second and machines first: ears are air intakes, paws are gun pods, the tail is a
  boom. Flat planes, soft corners, no toy gloss.
- Creatures are one line from nose to tail. Armor lies along them, and never cuts the line.
- No scene has text, logos, arcade outlines, glitter or stars with faces.

## In a headset (Quest 2, 72 a second)

- At most 200,000 triangles and 40 draws for one eye, counted by Holodeck's own check.
- Shade is baked: one painted texture a model (2048 for what fills the view, 1024 for the rest)
  and one short shader for haze, rim and the rainbow. No lamps, shadows or post effects.
- The lane ahead stays the darkest and calmest part of the view. Large things move slowly.
- **Gentle** takes away flashes and pulsing and keeps every color.

## For pictures

Krea 2 Turbo, engine `krea2`, seed 482601. Suffix, as tested:

> Immense luminous rainbow sea creature, layered cosmic vistas, tiny distant starfighter, saturated
> nebula and majestic theatrical lighting.

For a single subject that suffix adds a second creature. Use this instead:

> Painted 1979 science-fiction paperback realism, coral-pink enamel and dark violet space, one warm
> rose key light from the left, cool turquoise rim light, deep soft shade, majestic theatrical mood.

People are made from an approved picture of the same person (img2img, denoise 0.54 or less), never
from words alone.

## Is it right?

1. In grayscale and at thumbnail size, is the thing to steer by the clearest shape?
2. Is most of it dark, and the brightest spot where the player should look?
3. Cover the ship. Does the place still feel enormous?
4. Is every rainbow on somebody who is free?
5. Would a player who knows the 2D game name each character at once?
