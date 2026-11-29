# Bespoke Abode — asset pipeline (fake 3D without 3D modelling)

Goal: a catalog that feels bottomless (1,200+ placeable variants at launch) without hand-built
3D. The trick is to generate as little as possible and multiply it at runtime.

```
1 generated item  ×  2–4 facings (1–2 generated, rest mirrored)
                  ×  3 size tiers (runtime scale)
                  ×  1–3 dye channels × unlockable palettes (runtime tint)
                  ×  day / dusk / night lamp grading (runtime)
                  =  dozens of looks from one or two renders
```

Throughput reference: the Kind Robots ArtJob queue renders roughly 800–1,000 images a day when
animation jobs are not holding the relay. Launch scope (6 themes × ~40 archetypes ≈ 240 base items,
about 1.6 renders each plus rejects) is roughly 450–600 images, i.e. about one day of queue time.

## 1. Lock the camera, not the model

Every item, wall, floor and background is painted for one fixed view: 2:1 dimetric isometric
(about 26.6° tile slope, about 30° camera tilt), key light from the upper left, soft contact shadow
under the object only, centred on a flat neutral background with generous margins.

- One house prompt block is shared by every item ("isometric game asset, three-quarter view
  from above, front-left facing, single object centred, flat light grey background, soft top-left
  light, crisp painted edges, no floor, no text").
- A pilot round compares lanes (krea2 and Z-Image first) on the same items across all six
  themes, then fixes one lane as house style.
- After the pilot, train a small style LoRA from the best 40–60 renders through LoRA Studio so the
  angle, lighting and finish stay consistent across hundreds of items.

**Pilot verdict (t-003, 2026-11-29 PT).** Rounds `art/PILOT-ROUND-1.yaml` and
`art/PILOT-ROUND-1-TEXTURES.yaml` rendered all 36 cells within an hour.

- **Items: Z-Image is the house lane.** Across the 12 items it gave larger, crisper objects at a
  more consistent iso angle than krea2 (krea2 rendered several items small, and its hammock tiny).
  One exception: the Sleepy Cloud Lamp keeps its krea2 render, because Z-Image painted a glow
  halo into the background that cut-out cannot separate. Lamp prompts should say
  "lamp switched off".
- **Textures: krea2 is the house lane.** Its six textures tile evenly. Z-Image's steel floor came
  back as a featureless dark plate.
- **Cut-out:** rembg `isnet-general-use` separated all 12 kept items cleanly from the flat grey
  background. `scripts/export_bespoke_abode_art.py` reproduces the shipped files exactly from
  each subject's `keep_lane` and `asset` fields.
- Each subject's kept lane is recorded as `keep_lane` in the ledgers. Shipped files live in
  kind_robots under `public/bespoke-abode/items/` and `public/bespoke-abode/surfaces/`.

## 2. Cut-out, anchor, footprint: automatic

A post-render script, run once per delivered ArtImage:

1. **Background removal** to a transparent webp (flat neutral background makes this reliable;
   BiRefNet/rembg-class matting on the render box, or a chroma key fallback).
2. **Trim and anchor:** crop to alpha bounds; the anchor is the bottom-centre of the lowest
   opaque row, which is where the item touches the floor.
3. **Footprint** comes from the item's archetype metadata (chair 1×1, sofa 2×1, bed 2×2, rug 3×2),
   not from the image. A footprint overlay is shown in the designer for QA.
4. **Dye masks** (section 4) are extracted in the same pass.
5. Output: `public/bespoke-abode/items/<theme>/<item>/<facing>.webp`, `<facing>.mask.webp` and
   one JSON manifest row per item. No hand editing in the normal path.

## 3. Facings: generate two, mirror the rest

An isometric item has four facings: front-left, front-right, back-left and back-right.
A horizontal mirror turns front-left into front-right, and back-left into back-right.

| Item kind | Renders | Facings |
| --- | --- | --- |
| Symmetric (round table, rug, plant, lamp, vase) | 1 | 4 from one image (mirror; the back looks the same) |
| Wall-mounted (frame, shelf, window, clock) | 1 | 2 (left wall / right wall by mirror); no backs needed |
| Directional (chair, sofa, bed, desk, throne) | 2 | front + back render, each mirrored |

The back view is made with the Kontext lane from the front render ("same object, same style
and lighting, seen from behind at the same isometric angle"), so it matches the front without a
separate design pass. Mirroring flips the light direction; a runtime shading overlay (darker
right-hand faces) hides this, and most players never notice.

## 4. Colour: dye at runtime, never re-render

Each item gets 1–3 **dye channels** (primary, secondary, accent), stored as one RGB mask image
(R = primary, G = secondary, B = accent).

- Masks are extracted automatically: k-means colour clustering of the item's pixels, with the
  largest saturated cluster as primary. Items whose prompt says "upholstered in plain cream
  fabric with brass trim" cluster cleanly, so prompts are written for dyeability.
- The runtime recolours in a WebGL shader: keep each pixel's luminance (so folds, wood grain and
  shading survive), replace hue and saturation inside the mask. Gradient dyes (ombré, rainbow,
  sunset) map along the item's vertical axis, a feature with an obvious superkate flavour.
- Palettes are data, not art: unlocking "Metallics" or "Rainbow" adds rows, not renders.

## 5. Size and stretch

- **Tiers:** S/M/L (0.75×, 1×, 1.35×) are a runtime scale around the anchor; footprint scales
  with the tier. Small decor scales freely.
- **Modular stretch:** counters, sofas, bookshelves, fences and rugs render as an isometric
  3-slice (left cap, repeatable middle, right cap). The middle repeats along the iso axis, so one
  render gives every length. Rugs and floors use tileable textures instead (section 6).

## 6. The room shell is code plus flat textures

Walls, floors, trim and windows are not painted per room. They are:

- **Seamless square textures** (wallpaper, wood floor, tile, bark, marble, carpet), generated
  flat and front-on, the easiest kind of image to generate well. Each theme needs about 6–10.
- **Projected** onto isometric planes with an affine transform (Three.js orthographic camera with
  textured planes, already a kind_robots dependency; or Canvas 2D `setTransform`).
- **Lit** with runtime gradients: ambient occlusion in the corners, window light shafts, lamp
  light pools as additive sprites, and day/dusk/night colour grading.
- Any room size is free; wall cut-away on camera rotation is just hiding planes.

## 7. Multiply themes from silhouettes

For the shared archetypes (armchair, bed, bookcase, lamp, table…), render the conventional
version first, then use the Kontext lane to restyle it per theme with the same silhouette and
angle: "the same armchair as a gothic coffin-back chair in black velvet", "…as a kawaii bunny
chair in pastel plush". The footprint, anchor and facings carry over, so a new theme costs
renders only, with no layout work. Signature pieces (villain shark tank, treehouse rope ladder)
are prompted fresh.

## 8. Animation without animators

- **Code-driven motion** covers most of it: lamp flicker (alpha noise on a glow sprite), plant
  sway (vertex shear), fish/bat/firefly/sparkle particles, idle bob for plushies, screen glow
  on villain monitors, place/drop squash-and-stretch.
- **Overlay layers:** an item may ship an optional emissive layer (candle flame, screen,
  aquarium water) rendered as one extra image and animated in code.
- **Hero loops:** a handful of signature items (shark tank, haunted portrait, fountain) can
  use the video lane (wan) for short loops, converted to sprite sheets. Optional polish only.

## 9. Escalation path: real 3D only where it pays

If mirrored facings ever look wrong for an item family, take a single front render through an
image-to-3D model (TRELLIS / Hunyuan3D-class) on the render box, then auto-render the four iso
facings and the dye mask in headless Blender with the house camera and lights. The result is
the same sprite and mask format as above, so the game cannot tell the difference. Use it per
family, not as the default. Multi-view diffusion (Zero123++/MV-Adapter-class) is the cheaper
middle step if Kontext back views drift.

## 10. Ledgers and naming

- Art ledgers live in `projects/bespoke-abode/art/` and use `auto_submit: true`.
- One subject per item × facing-source; the key is `<theme>-<archetype>-<variant>`. The ledger row
  carries archetype, footprint, mount (floor/wall/surface), dye channels and facing strategy,
  so the post-process script needs nothing else.
- Item requests from the Request Desk append rows to `art/ITEM-REQUESTS.yaml`.
- Everything ships as painted raster; no SVG or code-drawn game art (main-game standard).

## Budget sketch for launch

| Bucket | Count | Renders |
| --- | --- | --- |
| Themed item sets (6 × ~40) | 240 items | ~380 (front + backs for directional) |
| Room-shell textures (6 × ~8) | 48 | 48 |
| Screen backgrounds, front page, contest, quests, achievements | ~16 | ~32 with alternates |
| Achievement badges (24+) and quest icons | ~40 | ~40 |
| Theme music loops | 8 | procedural WebAudio first |
| Rejects and retries (~25%) | | ~120 |
| **Total** | | **~620 images, about one queue day** |

With S/M/L tiers and the six launch palettes per channel, the 240 items alone exceed 1,200
distinct placeable variants before custom hues.
