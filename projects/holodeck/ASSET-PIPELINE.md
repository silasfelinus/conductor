# Holodeck asset pipeline: one request, one pass, one click

Owner direction (Silas, 2026-12-18 PT): generated 3D must be optimized,
efficient and straightforward. Never ten times the triangles a piece needs,
no manual host steps for a normal asset, and a single human decision.
Roadmap: t-015 builds it, t-014 owns the approval card, t-084 measures it on
a Quest 2.

## Budget classes (HOUSE-STYLE.md targets)

| Class     | Triangles | GLB      | Use                                   |
| --------- | --------- | -------- | ------------------------------------- |
| prop      | <= 10k    | <= 5 MiB | furniture, objects (default)          |
| hero      | <= 30k    | set in t-015 | centrepieces, hub manifestations      |
| character | rig plan  | rig plan     | Serendipity / Sabrina, per t-082      |

A room should stay within about 150k visible triangles in total.

## The flow

1. **Request.** An ArtJob (`media: mesh-3d`) names the reference art and a
   budget class. Nothing else for the requester to decide.
2. **Generate.** kr-relay runs the job under the existing GPU lease. Profile
   `trellis2` makes shape and colour together; `mv-turbo` and `v2.1` make a
   plain shape. See "Coloured models" below.
3. **Optimize once.** Headless Blender welds coincident points, decimates
   once from the full source straight to the class budget, shades smooth and
   refuses torn output (open edges above max(1.5 x source, 2%), Conductor
   #9055). It keeps a <= 90k master for re-derivation; it never cuts a cut copy.
4. **Validate and preview.** Re-import the exported bytes, check budget,
   bytes and texture size, render one front / three-quarter review image.
5. **Deliver.** The relay writes master, runtime copy, review image and one
   receipt into the private delivery folder. No PowerShell, no share copy.
6. **Approve (the only human step).** Kind Robots Admin shows a review card:
   image, triangles, bytes, class. One Approve catalogues it, makes it public
   unless mature, and records the runtime copy; one Reject retires it.
7. **Use.** Rooms and `/play/holodeck` load the runtime copy through the
   public catalog; the original stays immutable and private-by-default.

## Imported assets (Unreal / Fab)

The acquired vault has its own lane, milestone m11 (t-087 to t-094). It uses
the same budget classes, the same Blender optimize step and the same approval
card; it does not build its own. Split of work so nothing is built twice:

- **Shared optimize step** (weld, budget decimation, tear guard, validate,
  review render): owned by t-015 in `ops/home-server/relay_mesh_blender_probe.py`.
  t-090 calls it for imports and adds only what imports need (material
  baking, reusing a pack's own LODs when they already fit the class).
- **Approval card**: owned by t-014; t-093 lists vault assets in it.

Source bundles are never runtime assets.

## Rules that keep it simple

- One queue (ArtJob), one catalog (Kind Robots), one approval.
- Budgets are set at request time, not discovered after delivery.
- No generated asset bytes in Git; storage is the configured delivery root.
- A host install or model download is a one-line script handed to Silas,
  never a routine step.


## Material-bearing static candidates (t-015 incremental implementation)

The shared Blender optimizer preserves used materials and embedded image
textures through collapse decimation and checks the reimported material/image
inventory and UV presence. It refuses texture edges above 2048 px and will not
voxel-remesh or prune small islands on a material-bearing mesh, because those
operations can destroy authored textures or intentional parts. If collapse
cannot reach the requested triangle limit, reject rather than silently strip
materials. Geometry-only inputs keep the prior geometry cleanup path. This
does not install Hunyuan paint nodes, bake textures, provide a cloud import
entitlement or approve any asset. Visual inspection is still necessary.

## Coloured models (profile `trellis2`, t-015)

TRELLIS.2 (Microsoft, MIT) makes the shape and its materials in one pass from
the reference picture, so nothing is painted onto a finished Hunyuan mesh.

- **Engine.** Every node ships with ComfyUI 0.34 and later. The art ComfyUI on
  port 8188 is left alone: the relay starts the 0.41.0 copy staged for the text
  benchmark on port 8191, only while a coloured job owns the GPU lease, and
  stops it afterwards. Code: `ops/home-server/relay_mesh_colour_engine.py`,
  graph: Holodeck `tools/trellis-workflow.mjs`.
- **Budget.** The dense surface is cut once to 9,500 triangles, then unwrapped
  and baked (1024 px colour, roughness and normal maps). Nothing
  simplifies a textured mesh afterwards, so the delivered file is also the
  headset copy.
- **Colours from the picture.** TRELLIS.2 paints darker than the picture it was
  given (gold came back as copper). Our node `HolodeckPictureColours` lines the
  model up with the picture, compares each family of alike colours at the same
  pixels, and moves the texture by the difference. When the two cannot be lined
  up it keeps the model's own colours and says so in the engine's log
  (`logs/colour-engine.log` in the private root). It cannot restore painted
  detail that TRELLIS.2 smeared. No metal map is attached: the rooms have no
  reflections for metal to show, so it only darkened gold.
- **Our nodes** both live in `ops/home-server/comfy_nodes/holodeck_outer_shell.py`,
  which is copied in at each engine start, so pulling Conductor updates them
  without a relay restart. Pull Conductor before Holodeck when a node is new:
  Holodeck's graph refuses to run without a node it names.
- **When colouring fails** the plain shape (90,000 triangles) from the same run
  is delivered instead and the receipt says `coloured: false`. When the whole
  run fails the job ends as `generation-failed` and the GPU goes back to art.
- **Host setup.** `ops/home-server/mesh_colour_setup.py`, run by Silas: about
  9 GB of model files, digests checked, no program installed. The relay claims
  `trellis2` jobs only once that setup has finished.
- **Licences.** TRELLIS.2 and BiRefNet are MIT. The picture encoder is Meta's
  DINOv3, under the DINOv3 License: no military, weapons, nuclear or espionage
  use, and a copy of the licence goes with the weights if they are passed on.
  UltraTex paints existing meshes but is non-commercial, so it is not used.
