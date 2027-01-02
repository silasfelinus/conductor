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
* **Not here:** triangle reduction stays with the t-015 Blender step. The tab
  compares a generated model with the optimized copy that step already made.
* **Second opinion:** `relay_mesh_compare.py` bends and plays both files in
  Blender and reports the furthest difference. Arguments: source, copy, report.

Still open: saving a repaired copy of a private model (needs owner-private
storage and t-221 visibility), filling holes, and reducing skinned models.
