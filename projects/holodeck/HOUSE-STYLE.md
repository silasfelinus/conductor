# Kind Robots 3D house style v1

Owner direction, 2026-12-15 PT. Applies to Holodeck's original assets and
style evaluation; this is the default friendly biotech manifestation, not a
constraint on other genres. See [HUB-MANIFESTATIONS.md](HUB-MANIFESTATIONS.md). This is a working
design guide, not a license grant or approval to publish.

## North star: friendly biotech futurism

Colorful, accessible, expressive, larger-than-life forms. Technology that feels
both grown and built: engineered shells, living interiors, vivid accents,
soft organic curves, purposeful seams and generous controls. Weird and welcoming,
not sterile. Readable at room scale and from a seated headset. Avoid generic
photorealism, military grime, tiny surface noise and indiscriminate neon.
Cube World intentionally keeps its cubic grammar; character identity wins over
generic styling. Use the existing Kind Robots art references only with verified
rights, and preserve character likeness, body diversity and canon.

## Visual grammar

- Shape: bold primary silhouette, a few secondary details, restrained tertiary
  detail. Rounded capsules, petals, segmented shells, generous arcs, tactile
  controls, deliberate asymmetry. Fit architectural modules to a shared grid;
  keep actual passage widths, reach, collision and seated comfort practical.
- Color: dark ink/teal structure, luminous aqua or mint, warm coral and gold,
  violet accents, warm ivory. Starter swatches (sRGB): ink #20283D,
  teal #146C79, mint #60E9C3, coral #FF796D, gold #FFC45E, violet #A38BFA,
  ivory #FFF3DB. These are proposed defaults, not mandatory for every Dream.
  Choose a dominant hue, supporting hue and accent; use shape/text/icon cues
  rather than color alone. Avoid intense full-field flashing.
- Materials: matte ceramic/polymer, soft satin metal, translucent-looking
  membrane accents where affordable, restrained emissive cores and seams.
  Prefer opaque baked PBR materials and shared atlases to costly transparency,
  shader tricks or gratuitous bloom. Preserve texture/color-space semantics.
- Motifs: leaf-shaped circuitry, seed pods, ribbed mechanical joints, lens eyes,
  oversized buttons, rootlike cables and soft luminous seams. Select one or
  two motifs per asset, not all of them.
- Lighting: broad soft readable illumination, warm/cool contrast, emissive
  accents without depending on dynamic shadows or expensive post-processing.
- Characters: expressive poses and silhouettes, face readability, recognizable
  hair/body/outfit and identity, accessible gestures and animation. Never
  homogenize the named cast or substitute a mesh for a working rig.

## Sample, score, then invest

An acquired/free pack is a candidate, not a mandate. Inventory only what is
authorized; review actual acquired edition, license and dependencies before
rendering, conversion, redistribution or any AI processing. Unknown or denied
rights block the relevant operation, regardless of price. Private browser
delivery is a separate decision; raw downloadable assets are not assumed
permitted. Respect NoAI and other restrictions, attribution and license
inheritance. No AI reference ingestion, training, transformation or
circumvention when forbidden. Record generic independently conceived design
ideas only; do not copy protected designs or use restricted assets as inputs.

Use a few representative pieces (up to five initially, selected across
categories) and local conventional previews where permitted. Score each
dimension 0–2, unknown stays unknown:
 
| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Visual quality | broken/generic | usable | distinctive and polished |
| Intended style fit | clashes with target manifestation | adaptable if allowed | coherent with target manifestation |
| Reuse | one-off | several scenes | modular family |
| Technical efficiency | expensive/broken | needs work | fits measured budget |
| Production cost | disproportionate | manageable | inexpensive |

Proposed triage: 8–10 prioritize, 5–7 cherry-pick or optimize if worthwhile,
0–4 skip. Unknown visual/technical quality means sample rather than assume.
Rights are separate pass/fail gates, never averaged into a score. Do not
process entire packs just because they have many assets; stop a sample batch
if value is poor. Record reason and evidence, not invented visual scores.

## Build an original library

Start with the Nexus Port and Infinite Archive architectural vocabulary:
wall, corner, floor, arch/door, window, light, terminal, seat, pod planter,
fungus/vegetation. Each family uses coherent dimensions, connectors, pivots,
material slots, variants and collision hints. First slice: independent
original procedural wall, portal and terminal; then expand to the remaining
families based on actual scene needs. Use deterministic geometry or our own
rights-cleared image references and existing ArtJobs; no third-party geometry,
textures, screenshots or AI model inputs in original procedural fixtures.
An adapted asset is still third-party-derived: never relabel it original or
discard its source obligations.

Keep a per-revision provenance receipt: creator/source, acquisition and exact
license/evidence, independently permitted operations (inspection, conversion,
rendering, redistribution/browser delivery, generative AI), attribution,
dependency lineage, origin classification (original/licensed/derived),
source/output digests, tool/model versions/settings, style version, visual
review result, validation and budget evidence. Do not fabricate ownership or
clearance; record unknowns explicitly. Keep raw and rejected assets local
and separate from approved catalog assets. Kind Robots remains the single
catalog and job authority; Holodeck consumes authorized stable IDs/revisions.
No asset bytes or private receipts in Git.

## Technical handoff

Meters, consistent ground/contact pivots and orientations, named modules,
sensible normals/UVs, embedded portable textures, predictable collision
and LODs. Follow Holodeck's existing benchmark contract (initial targets:
small prop <=10k triangles and <=5 MiB GLB, hero <=30k triangles, initial room
<=150k visible triangles, typical 1024px/max 2048px textures). Targets are
not physical headset measurements; measure instancing, draw calls, frames,
texture memory, collision and actual Quest 2 comfort. Large source bundles
are not runtime assets. Preserve inputs; use local staging and validated
delivery through existing lease/ArtJob and Alexandria paths, never a second
queue or arbitrary public download. Original procedural fixtures may use
CPU-only tools without monopolizing the GPU, but do not register or deploy
them without the existing authorization and validation path.

Acceptance: show coherent original modules assembled together, evidence of
readability and scale, actual metrics and reproducible provenance. Keep
subjective review optional unless it gates a concrete authorized next step;
do not claim visual or headset testing without evidence. See roadmap
t-012 (benchmark), t-014 (catalog), t-015 (optimization), t-016 (representative
rooms/characters), t-043 (first original kit).

## Multiple style families (owner follow-up, 2026-12-16 PT)

Evaluate a pack against the intended genre, not only the house default. Tag
style, mood, suitable room functions, scale, collision/LOD, visual quality,
modularity, technical cost, independent license-operation evidence and
provenance. A high-quality cyberpunk or fantasy pack need not resemble the
biotech house kit to be useful. Keep acquired packs separate from original
KR outputs and honor all source restrictions. New original model families
should normally support two or three genuinely different style-specific
geometries, not just materials, when the use case warrants; do not require
identical footprints or pivots across unrelated layout manifestations.
The first hub must prove three independently arranged environments with six
original generated model pieces each, eighteen distinct delivered outputs.
See HUB-MANIFESTATIONS.md and roadmap t-064–t-067.
