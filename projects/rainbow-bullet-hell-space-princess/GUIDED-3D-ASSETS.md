# Guided 3D / VR asset generation list

**Project:** rainbow-bullet-hell-space-princess  
**Date:** 2026-12-31 PT  
**Owner direction:** [VR-REVIVAL.md](VR-REVIVAL.md)  
**Game outline:** [GUIDED-3D-ADAPTATION.md](GUIDED-3D-ADAPTATION.md), [guided3dRoute.json](guided3dRoute.json)  
**2D art ledger:** [ASSET-COVERAGE.md](ASSET-COVERAGE.md)

This is the production roster for meshes, stage kits, pickups and audio in the
guided 3D / VR mode. It does not enqueue jobs, spend Meshy credits, or claim
that any 3D asset already exists.

The playable Pinkwake slice on Kind Robots `main` still draws 2D billboards
(`/rainbow-princess-art/...`) in a Three.js scene. Those sprites stay valid
stand-ins until a mesh is delivered, reviewed and wired.

## Rules

- Keep CAST-BIBLE, WORLD-BIBLE, PLOT-MOTHERLAND and DOODLE-DIRECTION. No DOGS.
  Defeat hardware and collars; never depict animal death.
- Style tournament **t-069** is still `ready`. Until a winner is scored, generate
  from the shipped Fever Dream / doodle plates as identity references, and keep
  every mesh restylable. Do not lock a new look from this list alone.
- **Meshy** (`MESHY_API_KEY`) is for important hero meshes: the four cat-ships,
  the nine giant bosses, the four detour guardians, and the rebel-road
  Motherland flagship. Rig only when a mesh needs articulation.
- **Home generation** (Kind Robots ArtJob `media: mesh-3d`, profiles `trellis2`
  / `mv-turbo` / `v2.1`, then Holodeck Blender budget) is for enemies, set
  pieces, pickups, collars and other volume work.
- Budget classes follow Holodeck [ASSET-PIPELINE.md](../holodeck/ASSET-PIPELINE.md):
  prop ≤ 10k triangles, hero ≤ 30k, character per the rig plan. A combat vista
  should stay readable on Quest; prefer one strong silhouette over surface noise.
- Existing 2D files under `public/rainbow-princess-art/` are reference art, not
  3D deliverables. Reuse an ArtJob after a transient failure; do not duplicate.
- No paid fallback, publication, or public Play change.

Status values: `stand-in` (2D billboard in the slice), `needed` (no 3D yet),
`reuse-2d` (keep the shipped plate for menus, comms or cinema).

## Wave 0 — Pinkwake slice (replace current billboards)

These are the actors the live S01 + B01 slice already simulates.

| ID | Asset | Lane | Budget | 2D reference | Status |
| --- | --- | --- | --- | --- | --- |
| V3-SHIP-P1 | Petal Wing, rose-pink cat-ship | Meshy | hero | `ships/petal-wing.webp` | stand-in |
| V3-ENEMY-E01 | Seahorse Picket | home | prop | `enemies/picket.webp` | stand-in |
| V3-SET-STATION | Pinkwake stranded station | home | prop | `enemies/guardian-pearl-warden.webp` (slice reuse) | stand-in |
| V3-PROP-COLLAR | Station / captive collar, readable lock and break | home | prop | drawn over station today | needed |
| V3-BOSS-B01 | Pearl Seahorse, giant coil, three phase states | Meshy | hero | `bosses/b01-phase1..3.webp` | stand-in |
| V3-PROP-POD | Trapped pearl rescue pod | home | prop | pearl motif on B01 plates | needed |
| V3-SET-S01 | Pinkwake shoal kit: sky volume, far glass buoys, mid coral, near rail dressing | home | prop | `stages/s01-*.webp` | stand-in |
| V3-FX-SHOT | Friendly shot, enemy shot, intercept flash, charge cue | home / code | prop | code spheres today | needed |

Pilot portraits, comms faces and cinema plates stay 2D (`reuse-2d`).

## Wave 1 — remaining player craft and copilots

On-rails VR reads the ship, not a walking avatar. Copilots are optional cockpit
or chase-cam meshes after the four hulls work.

| ID | Asset | Lane | Budget | 2D reference | Status |
| --- | --- | --- | --- | --- | --- |
| V3-SHIP-P2 | Prism Lance | Meshy | hero | `ships/prism-lance.webp` | needed |
| V3-SHIP-P3 | Halo Fin | Meshy | hero | `ships/halo-fin.webp` | needed |
| V3-SHIP-P4 | Comet Crown | Meshy | hero | `ships/comet-crown.webp` | needed |
| V3-CAT-01 | Biscuit | Meshy if hero close-up, else home | character / prop | CAST-BIBLE / doodle copilots | needed |
| V3-CAT-02 | Comet | same | character / prop | CAST-BIBLE | needed |
| V3-CAT-03 | Butter | same | character / prop | CAST-BIBLE | needed |
| V3-CAT-04 | Glitch | same | character / prop | CAST-BIBLE | needed |

Each hull keeps the shared fair collision core. Silhouette is cosmetic.

## Wave 2 — enemy craft (home generation)

One mesh per behavior family. Veteran skins only when the mechanic changes.

| ID | Kind | 2D reference | Debut |
| --- | --- | --- | --- |
| V3-ENEMY-E01 | picket | `enemies/picket.webp` | S01 |
| V3-ENEMY-E02 | spiral | `enemies/spiral.webp` | S01 |
| V3-ENEMY-E03 | anchor | `enemies/anchor.webp` | S01 |
| V3-ENEMY-E04 | urchin | `enemies/urchin.webp` | S01 |
| V3-ENEMY-E05 | lantern | `enemies/lantern.webp` | S02 |
| V3-ENEMY-E06 | relay | `enemies/relay.webp` | S02 |
| V3-ENEMY-E07 | skimmer | `enemies/skimmer.webp` | S02 |
| V3-ENEMY-E08 | coral | `enemies/coral.webp` | S02 |
| V3-ENEMY-E09 | space rainbow mantis shrimp (`clawstrike`) | `enemies/clawstrike.webp`, `doodle/enemies/clawstrike.webp` | S03 |
| V3-ENEMY-E10 | pistol | `enemies/pistol.webp` | S03 |
| V3-ENEMY-E11 | angler | `enemies/angler.webp` | S03 |
| V3-ENEMY-E12 | skate | `enemies/skate.webp` | S03 |
| V3-ENEMY-E13 | dolphin | `enemies/dolphin.webp` | S04 |
| V3-ENEMY-E14 | courier | `enemies/courier.webp` | S04 |
| V3-ENEMY-E15 | eel | `enemies/eel.webp` | S04 |
| V3-ENEMY-E16 | cutter | `enemies/cutter.webp` | S05 |
| V3-ENEMY-E17 | hammerhead | `enemies/hammerhead.webp` | S05 |
| V3-ENEMY-E18 | salvager | `enemies/salvager.webp` | S05 |
| V3-ENEMY-E19 | brood | `enemies/brood.webp` | S06 |
| V3-ENEMY-E20 | turret | `enemies/turret.webp` | S06 |
| V3-ENEMY-E21 | bulwark | `enemies/bulwark.webp` | S06 |
| V3-ENEMY-E22 | mirror | `enemies/mirror.webp` | S07 |
| V3-ENEMY-E23 | squid | `enemies/squid.webp` | S07 |
| V3-ENEMY-E24 | harbinger | `enemies/harbinger.webp` | S08 |
| V3-ENEMY-CAPTIVE | captive whale hull | `enemies/captive.webp` | S08 |
| V3-ENEMY-MOTHER | Motherland interceptor | `enemies/motherdrone.webp` | rebel road |

Lane for every row: home, prop budget. All `needed` except E01, which Wave 0
already covers.

**Required identity (Silas, 2026-12-31 PT):** one enemy is a space rainbow
mantis shrimp. That craft is E09 Clawstrike. The 3D mesh must read as a
mantis shrimp in space: stalked eyes, segmented rainbow carapace, folded
club arms, and a ship silhouette that still flies the existing lane-sniper
behavior. A generic rainbow fish or gun-boat does not satisfy this row.
Keep the living animal inside the hardware; never depict animal death.

## Wave 3 — giant bosses and detour guardians (Meshy)

Each boss needs a readable giant silhouette, telegraphed weakpoints, three
phase looks, and a rescue state. Guardians are smaller hero meshes.

| ID | Name | Node | 2D reference | Status |
| --- | --- | --- | --- | --- |
| V3-BOSS-B01 | Pearl Seahorse | S01 | `bosses/b01-phase*.webp` | Wave 0 |
| V3-BOSS-B02 | Aurelia Array | S02 | `bosses/b02-phase*.webp` | needed |
| V3-BOSS-B03 | Clawburst | S03 | `bosses/b03-phase*.webp` | needed |
| V3-BOSS-B04 | Delphion | S04 | `bosses/b04-phase*.webp` | needed |
| V3-BOSS-B05 | Sawtooth Regent | S05 | `bosses/b05-phase*.webp` | needed |
| V3-BOSS-B06 | Lantern Ray | S06 | `bosses/b06-phase*.webp` | needed |
| V3-BOSS-B07 | Glass Eel | S07 | `bosses/b07-phase*.webp` | needed |
| V3-BOSS-B08 | Prism Leviathan | S08 | `bosses/b08-phase*.webp` | needed |
| V3-BOSS-B09 | Eclipse Crown | S09 loyal | `bosses/b09-phase*.webp` | needed |
| V3-BOSS-FLAGSHIP | Motherland flagship | S09 rebel | `bosses/flagship.webp`, `flagship-phase2.webp` | needed |
| V3-GUARD-X1 | Kelp Warden | X1 | `enemies/guardian-kelp-warden.webp` | needed |
| V3-GUARD-X2 | Comet Herder | X2 | `enemies/guardian-comet-herder.webp` | needed |
| V3-GUARD-X3 | Dark-Lamp Keeper | X3 | lighthouse / lampkeeper plates | needed |
| V3-GUARD-X4 | Shoal Koi | X4 | `enemies/guardian-shoal-koi.webp` | needed |

Optional conversation bosses (Meowpocalypse and the rest) stay off this list
until they fit canon.

## Wave 4 — stage kits (home generation)

Each node needs a sky volume plus far / mid / near dressing the rail can fly
through. 2D parallax plates remain the reference, not the runtime mesh.

| ID | Node | Kit | Status |
| --- | --- | --- | --- |
| V3-SET-S01 | Pinkwake Estuary | shoal, glass buoys, coral | Wave 0 |
| V3-SET-S02 | Moonjelly Fields | bell towers, charged tendrils | needed |
| V3-SET-X1 | Kelp Nebula Bypass | kelp tunnel, Choir pods | needed |
| V3-SET-S03 | Chromatic Trench | trench ribs, vault, vents | needed |
| V3-SET-S04 | Rosefin Express | transit rings, convoy rails | needed |
| V3-SET-X2 | Coral Comet Trail | coral asteroids | needed |
| V3-SET-S05 | Blossom Wreckyard | wreck slabs, depot, armory | needed |
| V3-SET-S06 | Crown Reef | coral arches, relay pylons | needed |
| V3-SET-X3 | Sunken Lighthouse Ring | six lamps, lighthouse spine | needed |
| V3-SET-S07 | Glass Current | mirrored canyon, prism pylons | needed |
| V3-SET-X4 | Mirror Shoal | still-water reflection lane | needed |
| V3-SET-S08 | Eclipse Palace | captive armada, heart spires | needed |
| V3-SET-S09 | Eclipse Crown / flagship | crown machine reef, escape corridor | needed |

Shared rescue props, generated once and reused: collar, rescue pod, Choir pod,
cadet trainer, lamp, captive chain.

## Wave 5 — pickups

Home generation, prop budget. Keep the WORLD-BIBLE shapes readable in grayscale.

| ID | Pickup | Shape |
| --- | --- | --- |
| V3-U01 | Rose Petal Matrix | pink fan diamond |
| V3-U02 | Prism Needle | cyan thin diamond |
| V3-U03 | Tide Tracker | teal arrow charm |
| V3-U04 | Orbit Garden | lilac ring charm |
| V3-U05 | Echo Charge | gold crescent |
| V3-U06 | Bubble Shield | white hexagon |
| V3-U07 | Repair Pearl | pink heart, dark rim |
| V3-U08 | Super Shard | prism star |
| V3-U09 | Rescue Beacon | green beacon |
| V3-U10 | Mirror Lens | blue outlined eye |
| V3-U11 | Score Coral | gold coral bud |
| V3-U12 | Recovery Cache | white chevron |

Shipped 2D pickup plates can seed image-to-3D.

## Audio

2D already ships per-Act flight and boss cues. Guided 3D / VR needs spatial
versions, not a second soundtrack identity.

| ID | Cue | Notes | Status |
| --- | --- | --- | --- |
| V3-AUD-S01 | Pinkwake flight bed + B01 phases | first spatial pass | needed |
| V3-AUD-ACT | remaining Act flight beds | reuse 2D themes, spatialize | needed |
| V3-AUD-BOSS | B02–B09 and X1–X4 phase stingers | t-072 | needed |
| V3-AUD-RESCUE | collar break, pod free, rescue sting | readable with reduced flashes | needed |
| V3-AUD-UI | charge, intercept, checkpoint, downed | short, non-chiptune target | needed |

Home ACE-Step / existing audio ArtJobs are enough to draft. A dedicated sound
design pass still belongs after the campaign plays.

## Suggested generation order

1. Finish or explicitly waive t-069 style scoring, or accept Fever Dream refs
   as the interim identity lock.
2. Wave 0 Meshy: Petal Wing and giant Pearl Seahorse.
3. Wave 0 home: Picket, station, collar, pearl pod, S01 kit.
4. Wire Wave 0 into the existing Three.js slice, then Holodeck t-181.
5. Waves 1–5 follow t-072 campaign order: S02, X1, S03, and onward.

Do not start a full Meshy batch from this file alone. Wave 0 is the first
credit spend that changes the playable slice.

## Counts

| Group | Meshes / cues | Lane |
| --- | --- | --- |
| Ships | 4 | Meshy |
| Copilots | 4 | Meshy or home |
| Enemies | 26 | home |
| Bosses + flagship | 10 | Meshy |
| Detour guardians | 4 | Meshy |
| Stage kits | 13 | home |
| Shared rescue props | 6 | home |
| Pickups | 12 | home |
| Slice FX | 1 set | home / code |
| Audio groups | 5 | home |

Approximate hero Meshy count if copilots stay home-generated: **18** (4 ships +
10 bosses/flagship + 4 guardians). Home mesh count: **about 62** plus stage
dressing instances.
