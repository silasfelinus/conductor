# Guided 3D / VR asset generation list

**Project:** rainbow-bullet-hell-space-princess  
**Date:** 2026-12-31 PT  
**Owner direction:** [VR-REVIVAL.md](VR-REVIVAL.md)  
**Game outline:** [GUIDED-3D-ADAPTATION.md](GUIDED-3D-ADAPTATION.md), [guided3dRoute.json](guided3dRoute.json)  
**2D art ledger:** [ASSET-COVERAGE.md](ASSET-COVERAGE.md)

**Look:** [TECHNICOLOR-SUBLIME.md](TECHNICOLOR-SUBLIME.md), chosen by Silas on 2027-01-01 PT

This is the production roster for the guided 3D / VR mode: every mesh, stage kit, pickup and sound
the campaign needs, which way each is made, and what it would cost. It spends nothing by itself.

## How a piece is made

| Lane | What it is | Cost | For |
| --- | --- | --- | --- |
| **sculpt** | Modelled and baked in Blender by Holodeck's `tools/space-princess-set`, delivered to Kind Robots `public/holodeck/sets/space-princess` | none | Ships, creatures, bosses, scenery, the bridge. First choice. |
| **home** | ArtJob `media: mesh-3d` on Silas's PC (`trellis2`) | none | Small props with no face and no painted marking, once its color fix has run there (holodeck t-015) |
| **Meshy** | Paid | 30 credits a textured model, 5 a rig, 3 an animation | People and cats. Anything else only after the sculpt was tried and failed |

- **No Meshy credit is approved by this page.** Each batch is asked for with its number.
- Keep CAST-BIBLE, WORLD-BIBLE, PLOT-MOTHERLAND and DOODLE-DIRECTION. No DOGS. Defeat hardware and
  collars; never depict animal death.
- Custom meshes always (Silas, 2027-01-01 PT), except for bubbles and the like.
- Budgets, drawn: hero 12k triangles, character 9k, craft 2k, scenery 4k, prop 800. The whole view
  for one eye stays under 200,000 triangles and 40 draws. A hero also keeps its dense master.
- Every model stands on its own (its own origin, one named mesh, one painted texture) so that the
  2D hangar, Hidden Worlds' dogfight (t-029, t-030) and later rooms can use it.
- Existing 2D files under `public/rainbow-princess-art/` hold identity, not the look. Reuse an
  ArtJob after a transient failure; do not duplicate.
- No publication or public Play change.

## What Meshy would cost

| Batch | Pieces | Credits |
| --- | --- | ---: |
| **A. Crew** | Maribel, Azure, Solenne, Vivi, full figure, textured and rigged | **done, 84 of the 140 approved** |
| **B. Cats** | Biscuit, Comet, Butter, Glitch | none: sculpted in code |
| **C. Lilt-7** | One figure, textured and rigged | 21 |
| Redos | Only if a piece fails review | 21 each |

Prices are Meshy's own list, read 2027-01-02: smart topology (`meshy-t2.5`) with a 4K texture 15, rig check 1,
rigging 5. Smart topology makes the mesh at the size asked for (9,000 triangles), so nothing has to be thinned
afterwards. Bosses, ships and enemies are sculpted; if one fails, it is asked for by name.

**How the crew were made, for the next figure.** One front view each was drawn from the pilot's own portrait in
Kind Robots `public/rainbow-princess-portraits` with FLUX.2 klein 4B (Apache 2.0) on a cloud computer's processor, at
no cost: 832 by 1088, four steps, about three minutes each. The prompt asks for one figure, straight front view, arms
out at 45 degrees with empty hands, legs apart, plain gray ground, clean ink and flat color. Colors that drifted from
the portrait (skin, Azure's gold sleeve, Vivi's comet) were put right before the picture went to Meshy. Smart topology
takes that one picture and makes up the back. All four were right on the first try. Holodeck
`tools/space-princess-set/pilots.py` then fits the rigged file to the bridge. Meshy lightens skin, so that tool takes
it back to the portrait's.

Status values: `stand-in` (2D billboard, or plain code shapes on the bridge), `making`, `final` (in
the game, in this look), `needed` (no 3D yet), `reuse-2d` (keep the shipped plate for menus, comms or
cinema). Lanes named in the waves below were written before the look was chosen: where a row says
Meshy for a ship, boss or guardian, it is now **sculpt**.

**2027-01-02:** everything marked `final` below was sculpted and painted in code by Holodeck
`tools/space-princess-set` and lives in Kind Robots `public/holodeck/sets/space-princess`. That includes the
four ships, the Pearl Seahorse and the four cats, which this list had down for Meshy: they came out well enough
without it. Only the four pilots were made with Meshy.

## Wave 0 — Pinkwake slice (replace current billboards)

These are the actors the live S01 + B01 slice already simulates.

| ID | Asset | Lane | Budget | 2D reference | Status |
| --- | --- | --- | --- | --- | --- |
| V3-SHIP-P1 | Petal Wing, rose-pink cat-ship | Meshy | hero | `ships/petal-wing.webp` | final |
| V3-ENEMY-E01 | Seahorse Picket | home | prop | `enemies/picket.webp` | final |
| V3-SET-STATION | Pinkwake stranded station | home | prop | `enemies/guardian-pearl-warden.webp` (slice reuse) | final |
| V3-PROP-COLLAR | Station / captive collar, readable lock and break | home | prop | drawn over station today | final |
| V3-BOSS-B01 | Pearl Seahorse, giant coil, three phase states | Meshy | hero | `bosses/b01-phase1..3.webp` | final |
| V3-PROP-POD | Trapped pearl rescue pod | home | prop | pearl motif on B01 plates | final |
| V3-SET-S01 | Pinkwake shoal kit: sky volume, far glass buoys, mid coral, near rail dressing | home | prop | `stages/s01-*.webp` | final |
| V3-FX-SHOT | Friendly shot, enemy shot, intercept flash, charge cue | home / code | prop | code spheres today | needed |

Comms faces and cinema plates stay 2D (`reuse-2d`).

## Wave 0B — the captain's bridge and the big sky

Holodeck's seated bridge (t-181) is where this campaign is flown from, so its own pieces are final
assets too. All **sculpt**, all needed for the first flight.

| ID | Asset | Budget | Status |
| --- | --- | --- | --- |
| V3-BRIDGE-SHELL | Shell with the cat-eared viewport, open back, deck | 20k | final |
| V3-BRIDGE-CHAIR | Captain's chair | 3k | final |
| V3-BRIDGE-DESK | Curved desk, knobs, Lilt's lamp | 4k | final |
| V3-BRIDGE-POSTS | Four crew consoles, each with its pilot's mark | 6k | final |
| V3-HULL | The ship round the bridge: gun paws ahead, long back, fins, tail | 12k | final |
| V3-SKY | Painted nebula sky, one for each Act | texture | final for Pinkwake, needed for the other Acts |
| V3-SKY-MOON | Turquoise ring moon | 1k | final |
| V3-SKY-LEVIATHAN | The far Prism Leviathan, free and luminous, crossing the sky (B08 later meets it up close) | 6k | final |
| V3-SET-ARCH | Coral road arches to fly through, two kinds | 4k each | final |
| V3-SET-KELP | Foreground kelp, olive and gold | 400 | final |
| V3-SET-CORAL | Fan, tube and crown coral, and a rock to stand them on | 600 each | final |
| V3-CREW | Maribel, Azure, Solenne, Vivi in 3D | 9k each | final |
| V3-LILT | Lilt-7 | 6k | stand-in (flat portrait), batch C |

## Wave 1 — remaining player craft and copilots

On-rails VR reads the ship, not a walking avatar. Copilots are optional cockpit
or chase-cam meshes after the four hulls work.

| ID | Asset | Lane | Budget | 2D reference | Status |
| --- | --- | --- | --- | --- | --- |
| V3-SHIP-P2 | Prism Lance | Meshy | hero | `ships/prism-lance.webp` | final |
| V3-SHIP-P3 | Halo Fin | Meshy | hero | `ships/halo-fin.webp` | final |
| V3-SHIP-P4 | Comet Crown | Meshy | hero | `ships/comet-crown.webp` | final |
| V3-CAT-01 | Biscuit | sculpt | character / prop | CAST-BIBLE / doodle copilots | final, on the bridge |
| V3-CAT-02 | Comet | same | character / prop | CAST-BIBLE | final, on the bridge |
| V3-CAT-03 | Butter | same | character / prop | CAST-BIBLE | final, on the bridge |
| V3-CAT-04 | Glitch | same | character / prop | CAST-BIBLE | final, on the bridge |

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

## Order

1. Wave 0 and 0B, sculpted and in the headset. Claimed under holodeck t-181.
2. Crew and cats, on the bridge in the round. Done 2027-01-02.
3. Waves 1 and 5 (ships, pickups): shared by every Act, and by Hidden Worlds.
4. Waves 2 to 4 by Act, as t-072 reaches them: S02, X1, S03 and onward. An Act is ready when its
   enemies, stage kit, sky and boss are all final together.

## Counts

| Group | Pieces | Lane |
| --- | ---: | --- |
| Bridge, hull and sky | 13 | sculpt, crew and Lilt by Meshy |
| Ships | 4 | sculpt |
| Cats | 4 | sculpt |
| Enemies | 26 | sculpt or home |
| Bosses and flagship | 10 | sculpt |
| Detour guardians | 4 | sculpt |
| Stage kits | 13 | sculpt |
| Shared rescue props | 6 | sculpt or home |
| Pickups | 12 | sculpt or home |
| Slice effects | 1 set | code |
| Audio groups | 5 | home |
