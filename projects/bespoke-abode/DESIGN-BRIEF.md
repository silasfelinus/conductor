# Bespoke Abode — design brief

Working title; Silas may rename it (the slug `bespoke-abode` stays as the stable join key).
Conductor slug `bespoke-abode`, app in kind_robots, private preview at `/admin/bespoke-abode`
until a public route is approved. Asset production plan: [ASSET-PIPELINE.md](ASSET-PIPELINE.md).

## 1. What it is

A console-quality home-decorating game in a 2D isometric "fake 3D" view. Players furnish and
style rooms, dye and resize every item, share their homes, and enter themed design contests.
There are no characters to dress or pilot; the home is the protagonist. Touchstones are the
decorating parts of life-sim and cozy-island games and dress-up makers, applied to rooms.

**Pillars**

1. **Image first.** Every screen is mostly painted art. UI chrome is thin, warm and tactile.
2. **Single screen.** Each mode fits one screen with no page scroll on phone, tablet or desktop.
   Panels slide, flip or drawer in. Nothing reads like a web form.
3. **Everything is yours.** Every item can be dyed, resized, rotated, flipped, stacked and placed
   on floor, wall or surface.
4. **Abundance.** The catalog must feel bottomless: a target of 1,200+ placeable variants at
   launch, through themed item sets × facings × dye palettes (see the asset pipeline).
5. **Always something to do.** Daily and weekly quests, contests, unlocks and achievements
   pull players back without fail states or pay-to-win. Currency is earn-only.

## 2. Screens

All are one-screen console scenes with animated transitions and per-screen music.

| Screen | Contents |
| --- | --- |
| **Front page** | Animated isometric diorama of a featured room (rotating theme each day) with parallax, ambient particles and the logo. Choices: Continue (last room), New Home, Contests, Gallery, Quests, Achievements, Settings. Live strip: current contest theme and countdown, today's quests. |
| **Designer** | Isometric room canvas fills the screen. Left drawer: catalog by category and theme with search, filters and favourites. Right inspector on the selected item: dye (palette, custom hue wheel, ombré/gradient presets), size tier, rotation (four facings), flip, layer up/down, lock, duplicate, delete. Bottom bar: undo/redo, room rotate, day/night/lamp lighting, grid toggle, camera zoom, photo mode, save. Room shell editor: dimensions, wallpaper, floor, trim, windows, doors. |
| **Home overview** | A home is several rooms. Isometric cutaway "dollhouse" of all rooms; tap to enter one. |
| **Gallery / share** | Others' homes as photo cards; visit a home in read-only isometric view; react, favourite, follow. Share link and photo-mode image export. |
| **Contests** | Current themed contest (brief, room size limit, required tags, deadline), submit a room, vote in rounds, past winners hall. |
| **Quests** | Three daily and three weekly quests with rewards; streak track. |
| **Achievements** | Badge wall, 24+ at launch, grouped by theme, with locked silhouettes. |
| **Collection** | Catalog completion per theme set, unlocked palettes, trophies placed in homes. |
| **Chat** | Shared Kind Robots group chat (`components/community/kr-group-chat.vue`, `utils/community/rooms.ts`) registered as an Abode room, opened as a slide-over; not forked. |
| **Settings** | Master/music/effects volume, mute, reduced motion, colour-blind-safe UI, grid snap, autosave interval, language of tooltips, reset with double confirmation. |
| **Request Desk** | Admin and superkate only. See section 6. |

## 3. Room styles (theme sets)

Each theme ships a matched set: wallpaper, floor, trim, window, door, lighting preset, music
loop, ambient particles and a furniture set (seating, tables, storage, bed, lighting, wall art,
rugs, plants, decor, novelty "signature" pieces).

Launch six, requested by Silas:

1. **Haunted / goth** — candelabras, drippy candles, coffin bookshelf, cobweb chandelier, raven
   perch, portrait whose eyes follow; ambient: fog, bats, flickering light.
2. **Evil villain lair** — swivel throne, monitor wall, shark-tank aquarium, big red button,
   laser globe, trapdoor rug; ambient: alarm pulse, sparks.
3. **Opulent** — gilded four-poster, velvet chaise, marble columns, crystal chandelier,
   gold-framed oils, fountain; ambient: sparkle glints.
4. **Kawaii** — cloud bed, bunny chair, candy lamp, plush pile, star rug, pastel gaming nook;
   ambient: floating hearts and sparkles.
5. **Conventional** — sofa, coffee table, bookcase, dining set, kitchen run, bathroom set; the
   broad "real home" base set everyone can mix with.
6. **Treehouse** — trunk wall, rope ladder, hammock, lantern string, bark table, mushroom
   stools, bird nest, branch windows; ambient: leaves, fireflies.

Proposed follow-up themes (optional backlog, not launch scope): rainbow salon (a nod to
superkate's colour work: dye stations, rainbow chair, hair-colour swatch wall), space station,
underwater, 1970s retro lounge, cottagecore, neon arcade, Midnight Double Feature (camp castle
cinema), circus/street-performer wagon.

## 4. Decorating model

- **Grid:** isometric 2:1 dimetric grid with half-tile placement; floor, wall and surface
  sockets (lamp on table, frame on wall, book on shelf).
- **Facings:** four rotations per item; generated or mirrored per the asset pipeline.
- **Size:** S / M / L tiers (0.75×, 1×, 1.35×) plus free scale for decor; modular pieces stretch
  along one axis (sofas, counters, rugs, shelving) via isometric 3-slice.
- **Colour:** each item has 1–3 dye channels (primary, secondary, accent). Dyes include solids,
  metallics, ombré and rainbow gradients. Palettes unlock through play.
- **Lighting:** day/dusk/night grading with lamp light pools; lamps toggle with a tap.
- **Depth:** footprint-based depth sorting, stacking on surfaces, wall cut-away when the camera
  rotates.
- **Undo/redo** history and autosave; account-backed saves with local fallback.

## 5. Sharing and judging

- Publish a room or home to the gallery (opt-in; private by default). CHILD accounts share only
  inside moderated, safe-listed spaces; no free-text room names shown publicly without the
  existing moderation path.
- **Themed contests:** weekly rotating theme briefs (e.g. "Haunted Honeymoon Suite", "Villain
  Breakfast Nook", "Treehouse Library"), each with a room-size cap and required tags.
- **Judging:** community star voting in three categories (theme fit, colour harmony,
  originality) with blind pairwise rounds to resist vote brigading; an optional AI judge panel
  of Kind Robots bots writes short, kind critiques. Winners get trophies placeable in homes and
  a hall-of-fame card. Reuse the existing `Challenge` / `ChallengeSubmission` models where they
  fit before adding new tables.
- No paid entry, no real-money prizes; any public release of contests is a human gate.

## 6. Request Desk (admin + superkate)

A special screen visible only to admins and to the superkate account, enforced server-side
(admin role via `requireAdminApiUser`, or the superkate account by user id; client-side
username checks only hide the button). It lets them request new features and new items.

- **Form:** type (feature / item / theme / bug), title, description, optional theme, optional
  reference image upload or ArtImage pick, priority.
- **Auto-roadmap:** submit creates a Kind Robots `Todo` (category `AGENT`, linked to the
  `bespoke-abode` Project) tagged `abode-request`. Conductor workers already action open Todos
  first (`scripts/fetch_todos.py`); for an abode request they append a task to
  `projects/bespoke-abode/roadmap.yaml` (features) or a row to the item request ledger (items,
  which then flow into the art queue). The Todo stores the resulting task id and closes.
- **Tracking:** the screen lists past requests with status (received → on roadmap → in progress →
  shipped) read from the Todo and the projected roadmap.
- Item requests skip design debate: an item request becomes an art ledger row with theme,
  archetype, footprint and dye channels, then renders through the normal pipeline.

## 7. Progression and quests

- **Coins** (earn-only) from quests, contests, achievements, first-time item placements.
- **Unlocks:** theme sets, premium dye palettes (metallic, rainbow), room sizes, extra rooms.
- **Daily quests** (three): e.g. "Place 5 kawaii items", "Dye something ombré", "Vote in a
  contest round". **Weekly** (three): e.g. "Finish a treehouse room with 30+ items", "Enter the
  contest", "Visit 10 homes". Server-seeded per Pacific day/week.
- **Achievements:** 24+ (main-game standard is 12+), e.g. First Home, Six Themes Tried,
  Haunted Honeymoon, Monochrome Master, Rainbow Room, Contest Winner, 1,000 Items Placed.
- **Scrapbook equivalent:** Collection book and photo-mode album.

## 8. Presentation and AAA feel

- Painted art for every screen background, card, badge, icon and item. No SVG or code-drawn art
  for game art (main-game standard).
- Motion: spring-eased drawers, item "pop" on place, dust puff on drop, dye "splash" sweep,
  room-rotate camera swing, contest reveal sequence.
- Music: one original loop per theme plus front-page and contest themes (procedural WebAudio
  first, generated music later); UI sound set.
- Verify phone (390×844), tablet (768×1024) and desktop (1440×900) with no overflow.

## 9. Out of scope for now

Characters/avatars, real-money purchases, external publication, multiplayer co-editing in real
time (asynchronous visiting only).
