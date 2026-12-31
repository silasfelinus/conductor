# Alchemy Lab style bible: handmade miniature

Silas chose this on 2026-12-31 from three painted styles: candlelit oil painting, midnight cartoon and handmade
miniature. His pick: "Handmade miniature". Every picture in the game follows this page, and so do the 3D models later.

**In one line:** a tiny stop-motion film set that a patient, slightly strange person built by hand and keeps in glass.

When a new picture and this page disagree, put the picture beside Mushroom and Kind Robot. If it looks as if somebody else
built it, make it again.

## The hand

| | Do | Don't |
| --- | --- | --- |
| Materials | Carved wood, hammered brass, painted clay, felted wool, cut paper, silk, wire, resin, real moss | Real skin, real fur, real landscapes |
| Traces | Fingerprints, brush marks, stitches, crooked joins | Smooth plastic, computer-perfect surfaces |
| Fire, water, smoke, light | Cellophane, resin, cotton, dyed wool, glowing wire, tiny bulbs | Photographic flames and splashes |
| Light | Small, warm and practical, with soft shadows | Flat daylight, neon, lens flare |
| Focus | The model sharp, its backdrop soft | Busy backgrounds |
| Mood | Cozy first, then a little gothic, then funny | Gore, cruelty, cute without an edge |

## One globe, 300 insides

The glass, brass collar, walnut base and blank plaque are **one shared picture**. Each element has only its own inside.

- **Inside:** a square picture with one compact scene in the middle and a plain dark backdrop. No glass and no base in it.
  The game cuts it to a circle and lays its own glass over it. In the game it is `/alchemy-lab/art/globe/{id}.webp`.
- **Shell:** the empty globe, with a blank plaque.
- **Name:** always set by the game, never painted. A name can then change or be translated without a new picture.
- **Record:** `globes.json` beside this page holds one record per element: id, scene, backdrop and seed. The id is the
  permanent element id. Changing a picture never touches a recipe, a riddle or a save.

## Palette

The room is walnut `#3A2416`, brass `#B08A3E`, candle `#FFC46B`, moss `#5E7A32` and near-black `#120D0B`. Potion green
`#5BE07A` belongs to the cauldron.

Each inside has one dark backdrop color of its own and one bright subject in front of it, so a full shelf looks like a row
of colored lamps. Neighbors on a shelf should not share a backdrop.

## Composition

- One idea, one joke, one silhouette that still reads at 48 pixels.
- Keep faces, hands and the joke inside the middle two thirds, because the circle cuts the corners away.
- Things that float hang on fine wire. Things that stand get a small round patch of ground.
- People are dolls of felt, clay or wood, with many ages, body shapes and skin tones.
- The witch has a round button nose. A hooked nose is an old caricature.

## No words in pictures

No names, signs, labels or scribbles that look like writing. Signs, screens and pages stay blank. There are two exceptions:
the element 42 is its numerals, and Language is made of carved letters.

## The recipe

Painter: Z-Image-Turbo (Apache 2.0), 9 steps, guidance 0, 512 by 512, seed 7 unless `globes.json` says otherwise. It runs
on four CPU cores in one to two minutes a picture. No paid credits.

Every inside is this paragraph with the element's own scene and backdrop:

> A close photograph of one handmade stop-motion miniature, crafted at tiny scale from painted clay, felted wool, carved
> wood and cut paper, with visible brushwork and tool marks. Warm tiny practical light, soft shadows, shallow depth of
> field. Cozy, tactile, gothic and slightly spooky. {scene} It is one compact arrangement, centered, large enough to fill
> most of the picture. Behind it is only a smooth plain {backdrop} backdrop, empty and softly lit.

What we learned:

- "Film set" fills the edges with clutter. "One miniature" gives one subject.
- "Globe" and "miniature world" paint continents on the glass. Say "glass orb" and "tiny scene".
- "Built by hand" and "fingerprints" paint a real hand and wooden fingers. Say "crafted" and "tool marks".
- Comparisons come true. "A splash like a crown" paints a crown, "wears a coat of moss" paints a coat. Say the thing.
- A thin scene gets a stray clay ball, doll or house in it. Give every scene one solid subject.
- Hammered brass in the materials puts brass on everything. Name brass only in the scene that needs it.
- "Velvet black" hangs a velvet curtain. Say "deep black".
- "Rounded corners" paints a frame with rounded corners. "Round composition" leaves a stray clay ball beside the subject.
- Clover and Comet were finished by hand, because the painter kept making three leaves and adding a ball. Do not repaint
  them from their scenes.
- An idea needs a thing. Time, fate and infinity came out weak until each scene had one solid object: a spinning wheel and
  scissors for Fate, a carved figure eight for Infinity.
- Name the material of anything that could look real: "flame cut from cellophane", "wave of clear resin".

## Pictures for the room

The same recipe paints everything else in the laboratory. In the game they are in `/alchemy-lab/art/ui/`:

- **Honors:** `badge-{achievement id}`, square, shown as a round medal.
- **Finished shelves:** `plate-{collection id}`, 7 by 4, a whole little scene, shown at the lectern when all thirty are found.
- **Furniture:** `cauldron` with a clear background, and `wall`, a dark plank wall. Both are used when a browser cannot draw
  the room in 3D.
- **Tile and link preview:** `/alchemy-lab/laboratory.webp`.

## Before a picture goes in

1. Look at it at full size, then as a 48 pixel circle. Can you still tell what it is?
2. Count legs, arms, eyes and wings.
3. Does it show the thing the plaque will say?
4. Is there anything that looks like writing?
5. Does it still look handmade beside its neighbors?

## From picture to model

The picture is the reference for the model, and the material list is its texture guide. Fire, water, smoke, weather, light
and most of Cosmic Secrets suit moving effects better than meshes, and still use these materials and colors. The picture
stays as the fallback and the distant view. Which existing meshes can be reused is settled in t-012.
