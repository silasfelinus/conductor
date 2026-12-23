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
2. **Generate.** kr-relay runs Hunyuan3D under the existing GPU lease and
   adds texture painting where the host's ComfyUI has the paint nodes.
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
