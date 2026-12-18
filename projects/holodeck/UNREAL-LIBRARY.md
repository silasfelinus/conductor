# Holodeck m11 — Unreal Library

Owner-approved assessment, 2026-12-18 PT. Turn the acquired Fab/Unreal vault
(264 pack groups recorded) into a searchable, curated, reusable private library
of Holodeck-ready assets. Get as much legitimate value out of it as reasonable,
without recreating Unreal Engine inside Babylon.js.

**Every pack is accounted for. Not every asset is converted.**

This workstream is separate from AI-generated meshes (m4). Both feed the same
Kind Robots asset catalog and share optimization, validation and catalog
registration (t-015, t-014).

## Starting point (already on Holodeck main)

Runbook: [holodeck docs/unreal-import.md](https://github.com/silasfelinus/holodeck/blob/main/docs/unreal-import.md).
Unattended UE 5.7.4 commandlets in isolated staging; vault intake
(`tools/asset-intake.mjs`); registry inventory; static mesh export planner, pilot
and 25-object batch windows; pack-level license policy; private
content-addressed delivery; archive-first reuse; bounded pack windows (#170).
The original task history is in [HISTORY.md](HISTORY.md) and t-012.

| Recorded discovery | Evidence |
| --- | --- |
| CinemAI registry inventory | 4,292 package files, ~3.76 GB, zero errors or warnings |
| Vault intake | 162,903 files, 264 pack/folder groups |
| Alchemist's House | 167 static meshes |
| Clay Forest Village | 42 meshes, dependency audit done, first live pot export |
| Medieval Modular Wall Pack | 48 mesh definitions, 113 MiB GLB |
| Underworld kit / scene | 107 / 92 meshes |
| Mercenary | portable model, no skeleton or animation |

Storage: `E:\Fab` and `E:\UE\CinemAI` sources (never modified), `D:\holodeck-work`
scratch and quarantine, Alexandria for permanent private assets, GitHub for
tools, schemas and tests only (never acquired asset files).

## What is worth recovering

Technical feasibility, not a licensing decision.

| Asset type | Recoverability | Approach |
| --- | --- | --- |
| Static props, furniture, decor | High | GLB with baked materials |
| Modular architecture | High | Individual pieces, snapping metadata |
| Textures and PBR maps | High | Permitted channels |
| Audio | High | Portable formats |
| Rigged characters, animations | Medium–high | Skeletal export, clips, retargeting |
| Whole environments | Medium | Rebuild from meshes and transforms |
| Foliage, landscape | Medium | Instancing; heightmap/mesh plus baked textures |
| Niagara, advanced shaders | Low | Recreate natively or bake |
| Blueprints, Unreal plugins | Very low | Skip with a reason |

## Tasks and lanes

| Lane | Task | m11 step |
| --- | --- | --- |
| A. Vault Librarian | t-087 inventory · t-088 entitlement | 1, 2 |
| B. Unreal Export Engineer | t-089 one-command unattended conversion | 3 |
| C. Material & Mesh Engineer | t-090 materials and Quest optimization | 4 |
| D. Character & Environment | t-091 rigs and animation · t-092 worlds | 5, 6 |
| E. Catalog & Runtime | t-093 Admin catalog · t-094 curation and accounting | 7, 8 |

A and B start in parallel; C and D can build against fixtures at the same time.
t-012's remaining scope moved here: acquisition discovery to t-088, partial-item
resume to t-089. Live benchmark receipts stay with t-084.

## Priority packs

1. Stylized Fantasy Creatures Bundle — skeletal and animation pipeline; NPCs and companions.
2. Alchemist's House — props, furniture, modular rooms.
3. Clay Forest Village — first fully automated pack.
4. Cute Kitten, Cute Unicorn, Little Dragons — animated companions; strong house-style fit.
5. VRS Low Poly Nature — outdoor environments and vegetation.
6. Procedural Sky, Advanced Cel Shader, Psychedelic Subspace — evaluate what to reuse and what to recreate natively.

## Admin view (t-093)

On `/admin/holodeck`, an **Unreal / Fab Library** panel: live counts (source
packs, discovered assets, runtime ready); filters for all, ready, processing,
rights held, failed; a card per pack with its state; the pipeline stages
(inventory, entitlement, export, material baking, optimization, catalog
registration). Every pack shows its processing history, why anything is held,
previews of recovered assets, and a retry for one failed stage without starting over.

## Definition of done

- Every downloaded pack has an inventory and licensing status.
- Every eligible, worthwhile asset is converted or has a recorded reason for being skipped.
- Processing is unattended, resumable and deduplicated.
- Approved assets are visually searchable in Kind Robots.
- Holodeck places them through the room editor, tablet and authorized Director commands.
- Runtime variants meet measured performance budgets (Quest 2 floor).
- Original files stay untouched.
