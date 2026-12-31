# Bog Witch style bible: pen and wash

Silas chose this on 2026-12-29. First "I want rotten herbal, but to see if we can get a little more of a classic recipe
book watercolor feel? The images should look like they were creating naturally", then, from two versions, "Pen and wash".
Every picture in the game follows this page.

**In one line:** the drawings a very old, very funny witch made in her own recipe book, in brown ink and dirty water.

The reference pictures are in Kind Robots under `public/bog-witch/styles/recipe-pen/` and on `/admin/bog-witch`. When a new
picture and this page disagree, put the new picture beside the splash scene and Granny Rot. If it looks like another hand
drew it, redraw it.

## The hand

| | Do | Don't |
| --- | --- | --- |
| Line | Dark brown dip pen, thick and thin, wobbly, some strokes left open | Even outlines, vector smoothness, comic inking |
| Shadow | Loose hatching, solid peat black only in the deepest corners | Airbrushed or 3D shading |
| Color | Thin puddles that slip past the line and dry with dark rims | Opaque paint, glossy highlights, gradients |
| Paper | Bare aged cream paper inside the subject and all around it | A filled-in background, a photo of a book or its page edges |
| Edges | The painting dissolves into paper on all four sides | Boxes, hard crops, vignettes |
| Detail | One joke per picture, big and clear | Clutter that disappears at phone size |

## Palette

Paint sits on paper, so every color is seen through cream.

| Name | Hex | Where |
| --- | --- | --- |
| Old paper | `#F4ECD8` | The ground of every picture |
| Iron-gall ink | `#2B1D16` | Every line |
| Peat black | `#1A1714` | Cauldrons, water, the darkest corners |
| Moss | `#7C8A2E` | Toads, plants, familiars |
| Bruised purple | `#5B3A6E` | Witches' clothes, potions, curses |
| Amber | `#D98A2B` | Fire, windows, eyes, hexes |
| Turquoise | `#6CC5B8` | Magic only: smoke, wisps, ghosts, bubbles |
| Raw umber | `#7A5A3C` | Wood, leather, mud |

Each picture leads with one strong accent. Turquoise means magic, so keep it off ordinary things.

## The people and creatures

- Grimy, delighted and grotesque in a loving way. Mud, warts, moss and missing teeth, never cruelty.
- The witches come from different folklore traditions, ages, shapes and skin tones. Give every one her own face. **Vary the
  noses**: a hooked nose on every witch is an old caricature, so use button, broad, squashed and crooked ones.
- Ghosts are people. Say "human head, bald, wrinkled, in a nightshirt", or they come out as seals.
- Animals act like people but keep their animal bodies.

## Composition

- Card pictures are 768 by 704, one large centered subject with paper around it. The game shows them anywhere from square to
  very wide, so keep faces and hands out of the outer tenth and the joke near the middle.
- Splash and scenes are 1248 by 704 with open paper at the top left for the title and menu.
- Portraits are 640 by 832, head and shoulders.
- Ingredients are painted six to a sheet with wide gaps. Each needs its own silhouette at 24 pixels.

## Frames and lettering

- A frame is a border drawn in the same ink, on the same paper, with an empty middle. It never holds words.
- Familiar: roots, ferns, moss, a nest, snails, small eyes between the leaves. Moss green leads.
- Potion: corks, bottles, drips, ladles, toadstools. Purple and amber lead.
- Hex: brambles, little bones, bent nails, moths, staring eyes. Peat black and bruised purple lead.
- Card backs: one symmetrical botanical plate with an eye at its heart.
- The title is hand-lettered: tall uneven inked capitals with roots and toadstools growing out of them. It is the only
  painted lettering in the game.

## The table

The match is played on a witch's plank table with the bog behind it. Everything on it is a thing she could own.

- Behind: the bog at dusk, `layer/bog`. In front: the planks, `layer/planks`, dark and wet so that paper shines on them.
- Anything with words to read is a note on her paper, `panel/`, in brown ink. Words never sit on the bare scenery.
- Anything to press is a painted board, `button/`: purple takes a risk, moss is the safe choice, driftwood is everything
  else and everything that can't be pressed yet.
- Lettering in the game is live text: Almendra for names, titles and boards, Alegreya for everything small. Both are open
  fonts, kept in `public/bog-witch/fonts/`.
- Pictures stretch from their corners (CSS `border-image`), so keep the joke in the corners and the sides plain.

## No words in pictures

No names, costs, numbers, labels, signatures or scribbles that look like writing. Labels, scrolls and signs stay blank or
hold crossed-out squiggles. The game sets all text itself, so balance can change without repainting.

## The recipe

Painter: Z-Image-Turbo (Apache 2.0), Q8 GGUF, 9 steps, guidance 0, fixed seed for each picture. About three minutes each on
four CPU cores. No paid credits.

Every prompt is this paragraph, then `The subject: ...`, then `The page carries no lettering.`

> An old pen and wash illustration from a country witch's receipt book. The background is bare aged cream laid paper with
> faint foxing, running off all four sides. Scratchy, lively dip-pen drawing in dark brown iron-gall ink, thick and thin and
> wobbly, with loose hatching in the shadows, tinted with loose transparent watercolor puddles that spill past the lines and
> dry with dark rims and blooms. Grimy, funny, affectionately grotesque. Pigments: moss green, raw sienna, burnt umber and
> peat black, with strong accents of bruised purple, amber and turquoise. Simple bold shapes, a few strokes left unfinished,
> white gaps of bare paper, a few stray paint spots, and the painting dissolves at its edges into empty paper. The subject is
> large, centered and easy to read when small.

What we learned the hard way:

- Say what is there, never what isn't. "Beardless" adds a beard.
- Put the joke first. "A boot, alive" gives a clean boot. "A boot whose toe has split into a grinning mouth of bent nails"
  gives the boot.
- "Page" or "book" paints the edge of a page. Say "paper running off all four sides".
- A table or a wall of boards always comes out as an object on paper. Let it, then straighten its face in code.
- For a frame or a panel, ask for a border around "one empty rectangle of completely flat solid bright magenta", then cut
  the magenta out.
- "Playing card" adds suits, "white ghost" gives a cartoon, "lantern light" hangs a lantern in every picture.

## Before a picture goes in

1. Look at it at full size, then at 120 pixels wide. Is the joke still there?
2. Count hands, legs, eyes and animals.
3. Look along the bottom edge for a fake signature and paint it out.
4. Put it beside the splash. Same ink, same paper, same dirt?
5. Check it against its line in the card list. The picture has to show the thing the card is named for.
