# Animation Foundry

Owner-directed expansion, 2027-01-01 PT. Extend the existing Kind Robots
Animator Studio; do not create a second character editor or administrative
route. Holodeck m4 remains the coordination authority.

## Evidence at intake

* Kind Robots `pages/admin/figure-forge.vue` redirects to
  `/admin/animator-studio`; the existing Figure Forge panel and store already
  support reference art, four-view sheets and private mesh handoff.
* `stores/animatorStudioStore.ts` provides the owned shelf, private registered
  imports, individual model preview, wardrobe/hair, face presets, clip
  selection and rig job workflow. Existing ownership and entitlement checks
  are not replaced.
* `components/animator/animator-stage.vue` owns one Three scene, one model,
  one mixer, one action, and rest-joint handling for the bundled practice rig.
  Export loads a single model and builds its native clips. This is not yet
  independent multi-object editing or authored multi-character clip export.
* Repository asset listing confirms `public/holodeck/sets/adult-studio` has
  clothed `male-base.glb` (657404 bytes) and `female-base.glb` (605488 bytes),
  gear and credits; the credits explicitly disavow anatomical models.
  `sister-studio` has Serendipity and Sabrina GLBs, 27 hair GLBs, makeup,
  freckles and tattoo textures. File listing proves presence, not physical
  quality or bone/weight compatibility.
* t-210 is done (single-rig pose/keyframe practice). t-211 is actively claimed
  by another worker; its previous #8101 receipt documents rig inspection,
  family rest-axis differences, and separate cat rig families. Do not touch
  that claim. t-212 owns coordinated posing and contact anchors.
* t-177 owns modular Character Maker/NPC authoring and Figure Forge unification;
  t-150 and t-202 own reference/expression workflows. t-176 owns the broader
  live asset/rights audit. t-213–t-215 and t-217 own authorized intake/catalog
  and runtime placement. Existing t-015, t-090 and t-091 own mesh optimization
  and skinned conversion. Reuse these.
* This is a repository inspection and prior-receipt reconciliation, not a
  fresh binary GPU, private catalog, live deployment or headset test.

## Remaining slices

| Task | Boundary |
| --- | --- |
| t-219 | Versioned scene document, instance IDs and independent transforms |
| t-220 | Multi-object viewport and selection using the existing stage |
| t-221 | Account-private scene persistence and dependency-safe visibility |
| t-222 | Non-destructive mesh workshop using existing Blender repair tools |
| t-223 | Production timeline and authored clip export after coordinated posing |
| t-224 | Finished asset-led workspace, camera, lighting, output and accessibility |

The first demonstration is two independently selectable and posable
general-audience characters, one ordinary prop, an authored loop, and a saved
scene that reopens faithfully. The existing character builder works upstream
of the scene, not as a duplicate identity or asset store. Workspaces should
make the stage primary, with asset cards, outliner, inspector and timeline
around it; adapt to the existing console and bounded mobile panes.

General-purpose character rigs, skeletal posing, modular wardrobes, props,
interaction anchors, and tool privacy are in scope. No explicit sexual
asset design, retrieval or generation is commissioned by this workstream.
Keep all preexisting access restrictions intact; no paid generation, private
asset publication, live configuration, account changes or deployment.

## Mesh workshop (t-222)

Animator Studio's Repair tab opens a bundled studio model or one of the owner's
private models, measures it, and makes a repaired copy in the browser. Nothing
is uploaded or saved, and the original bytes are checked again afterwards.

* **Repairs:** merge points that are identical in every stored value, drop
  unused points, repeated triangles and flat triangles, rebuild zero-length
  normals. On a rig or a face-shape mesh a flat triangle stays unless it is flat
  in every pose, because bending can open it.
* **Proof:** the copy is only offered when every remaining triangle corner,
  the node tree, skin binds, clips, materials and image bytes equal the source,
  apart from the rebuilt normals. Anything else is refused.
* **Holes:** small holes can be closed with new triangles between points the
  model already has, so weights and textures need no guessing. Outer edges, such
  as hems and sleeves, openings with something inside, such as eye sockets, and
  holes that cross a texture seam are left alone and counted.
* **Slimming:** a copy can drop to three quarters, half or a quarter of its
  triangles, rigged or not. Every point left is one of the original's own, so its
  weights, face shapes and texture place come with it. The surface may move at
  most 0.3% of the model's size. Open edges, face-shape points and layers that
  nearly touch are kept whole. A model that cannot lose 5% of its triangles
  within that limit, or would leave a joint moving nothing, is refused.
* **Shared with t-091:** this is rigged reduction for models already in the
  Studio. The t-015 Blender step still makes the optimized copy of a generated
  model, and the tab compares the two.
* **Second opinion:** `relay_mesh_compare.py` bends and plays both files in
  Blender and reports the furthest difference. Arguments: source, copy, report,
  and `--slimmed` for a slimmed copy, which also measures the surface gap.

Still open: saving a repaired copy of a private model (needs owner-private
storage and t-221 visibility).

## Character builder (t-177)

Animator Studio's Build tab puts a character together from 77 parts: bodies,
heads, hair, hats, clothes, tails and wings, for people, animals and robots.

* **Recipe:** a character is catalog ids, 28 sliders, colors and a seed
  (`utils/characterRecipe.ts`). Anything unknown is refused. The same number
  and family always give the same character.
* **Model:** `utils/characterAssembler.ts` builds one rig with the studio's
  shared joints, 14 face shapes and at most six meshes, so the existing clips,
  posing and GLB export work unchanged.
* **Art:** bodies and cloth are shaped from MakeHuman's CC0 data by
  `scripts/animator/character-parts`. No credits were spent. Bare torso skin is
  never written to a file.
* **Saves:** account saves under `animator-character:`, owner only, with a
  revision check and no migration. They are authored characters, separate from
  account avatars.
* **Scenes:** `built:<id>`, owner only. A scene that holds one can't be shared.
* **Headset copy:** `utils/characterLight.ts` makes a copy of 9,000 to 12,000
  triangles in two to four pieces. **Send to Holodeck** stores it as an account
  save under `holodeck-character:`, with no migration. Household accounts can
  read it, and taking it out or deleting the character ends that.
* **Holodeck:** the tablet's Assets > 3D models > Characters page places, moves
  and removes them in a room, at most six (holodeck `docs/built-characters.md`).
  Seen in an emulated Quest 3 only.
* **Still open:** four-legged creatures, NPC records, a check on a real headset.
