# Character Foundry and population expansion — 2026-12-29 PT

Direct owner scope; existing CHARACTER-FOUNDRY.md remains the sisters' canon.
t-176–181 extend the existing t-069/t-070/t-081 avatar authoring, t-082 rig,
t-010 conversations, t-014 catalog and t-150 art work, not a parallel authority.

## Initial evidence and gaps

- Meshy live inventory at planning time: Premium, 1,210 credits, unlimited
  downloads, 33 successful task records (includes preview/refine pairs rather
  than 33 unique assets); two successful biped rig records. Recent text
  candidates are Crabigail, Kickline, Tsunamona and Pompadorsal. Their
  generation records alone do not establish rig validity or scene readiness.
  Image-to-3D entries have no identifying prompt in the list; reconcile source
  image, catalog ID, exported file and rig before assuming which characters exist.
- Existing Holodeck roadmap records merged shared 17-joint costume rig, starter
  clothing, seven hair options, face features, account CAS, peer appearance,
  flat preview and immersive mirror; approved imported body meshes, per-style
  wardrobe, complete creator and verified cross-device fit remain open.
- Space Princess has four established pilots; select one after reference
  audit without replacing the other pilots. CAST-BIBLE.md is authoritative.
- Krea 2 workflow is present in Kind Robots
  server/api/comfy/krea2/utils/workflow.ts, configured for
  Krea-2-Turbo-Q5_K_S.gguf, qwen3vl_4b_fp8_scaled.safetensors and
  qwen_image_vae.safetensors; actual Ferngrotto installation unverified.
- Kind Robots stores/seeds/narrators.ts establishes Calamity as a pale teenage
  Weird West gunslinger and sardonic narrator (/images/bots/hanged-calamity.webp);
  preserve age-appropriate clothing and the signature accessory without hanging
  imagery. Barkeep Vox is **a humanoid tardigrade**, not a robot
  (/images/bots/waterbear-vox.webp), a warm yarn-spinner with plump segmented
  charm and small claws. Captain Fluke is already voiced as female, a
  confidently wrong swashbuckling captain aboard the Improbability Starcruiser
  (/images/bots/captain-fluke.webp). Squiddy Coltrane is a tentacled eldritch
  jazz bandleader, mellow and improvisational, with deep teal/neon coral art
  (/images/bots/squiddy-coltrane.webp). Narrator seeds remain narrators;
  playable NPC manifestations use linked identity but do not rewrite source
  framing behavior. Jokebot appears in comment data; art remains unverified.
  Fetch authoritative Character records, reference IDs, binaries and local
  catalog receipts; don't infer Zuzu's sibling count or existing model identity.

## Priority and reusable behavior

| Character | Distinctive assets | First useful placement |
| --- | --- | --- |
| Space Princess (one canon pilot) | Shared humanoid rig, costume and weapons | Rainbow guided shooter, arcade hub |
| Ami | African fairy-tale princess, swarm effect with reversible stable identity | Guide, fundraiser, magical worlds |
| Calamity Jane | Undead Weird West body, optional cat ears/tail, crow, weathered noose accessory | Quest giver and supernatural merchant |
| Zuzu and established siblings | Species-compatible shared rigs, unique silhouettes | Zuzu games, wasteland, social hub |
| Serendipity Space Bar | Canon sister rig, new outfit, bartender animations | Space Bar, general companion |
| Female Captain Fluke | Canon female variant, costume and mission dialogue | Space Bar, ship missions |
| Barkeeper Vox | Distinct tardigrade body, modular bartender gestures | Space Bar and future vendors |
| Squiddy Coltrane | Distinct tentacle rig, instruments and beat-reactive motions | Bar, Soundscape, musical encounters |
| Jokebot | Modular robot chassis with distinct face and comedy props | Comedy stage and social hubs |

Private authored references first. No existing film/game character replicas.
Noose is a stylized accessory only; no hanging depiction or animation. All
transformations preserve stable Character identity and player-owned progress.
Ami swarm uses a bounded instanced particle/mesh effect; catgirl ears/tail
are modular, crow a separate form; no paid duplicate full bodies. Keep
existing sisters' appearances. Kickline's tentacle animation may inform Squiddy,
not replace his identity. Vox is not robotic; share bartender animation where compatible, not his anatomy. Jokebot can establish the reusable robot chassis.

## Costed first batch — proposal, not an authorization

Meshy balance tool prices: smart topology geometry 10, standard geometry 20,
2k texture 10, rig check 1, eligible biped rig 5, remesh 5, resize 1,
animation 3. Smart-topology image-to-3D plus 2k texture 20 if supported
for approved candidate; default textured image-to-3D 30. Prefer local
reference generation, no paid 2D render. Check availability, license and
balance again before submission; auto-rig is not proof of deformation.
Conservative ceiling uses default textured 30 plus rig check and rig 6.
Do not authorize Meshy uploads or paid retries implicitly.

| First wave | Quantity | Ceiling |
| --- | ---: | ---: |
| One princess, Ami, Jane, female Captain Fluke (if no compatible existing model) | 4 | 144 |
| Zuzu pilot reference/one compatible sibling archetype, conditional on inventory | 2 | 72 |
| Vox, Jokebot, Squiddy, crow | 4 | 120 |
| Repair/remesh/resize reserve (only on demonstrated need, separate approval) | | 30 |
| **Maximum** | **10 candidates** | **366** |

At 1,210 credits that leaves at least 844 if every proposed ceiling credit
is used. Existing Serendipity rig and procedural swarm/catgirl pieces cost
zero Meshy credits. Remaining siblings and other hero bodies have separate
conditional quantities after inventory; do not guess the family count.
No paid creation, no private upload, no production writes were performed.

## Technical acceptance

One asset catalog: immutable source receipt, license/maturity, mesh revision,
rig family, named clips, collision, material slots, measured triangles, textures,
LODs, compatibility and approved use. Save a character recipe by stable IDs
and seeded variant, not raw URLs or personal data. Server controls permissions,
NPC state and authored routines; local render pooling and bounded effects.
Validate malformed recipes, revoked assets, account separation, deterministic
rebuild, transformations, cancel/reset, rig fit, export and Quest performance.
No new generation queue or duplicate Character/Player authority.
