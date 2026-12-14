# Holodeck — design brief

Owner direction 2026-12-12 PT; master issue [kind_robots#7258](https://github.com/silasfelinus/kind_robots/issues/7258). A finite software project, not a new main game. Goal: a persistent shared immersive space, hosted on Ferngrotto, accessible from multiple VR and non-VR screens, built from Kind Robots locations and characters. Target two Meta Quest 2 headsets plus a desktop browser in the same room. The ultimate experience is verbally directing an LLM to rewrite the shared world in real time.

## Owner requirements
- Ferngrotto hosts the persistent authoritative room service; reuse Kind Robots identity, local text generation and chat, not a parallel account or agent system.
- People can meet, talk and interact together; character-backed chatbot avatars use existing character identity, art and lore.
- Kind Robots Admin can create/edit chat rooms from existing Location resources and place characters, objects and scenes/tableaux. A private authenticated non-VR entrance is required.
- Interim experience: authored persistent scenes and tableaux; AI captures verbal or typed requests for changes and submits durable, attributed agent Todos. Agent updates produce actual versioned room revisions; show receipts, progress and results, not fictitious completion.
- Ultimate experience: LLM-driven live scene changes, with incremental expansion from existing objects and scene composition to asynchronous new asset creation and replacement.
- General-purpose 3D asset generation is a first-class Kind Robots capability: Admin catalog, preview and management; existing ArtJob queue and priorities; generated artifacts stored offline in the existing local Kind Robots asset tree, not Git or a new cloud bucket. Integrate the existing relay/downloader and authorized asset serving; make assets reusable beyond Holodeck.

## Repository boundary (owner-approved, 2026-12-12 PT)
Holodeck is a greenfield standalone repository; proposed private `silasfelinus/holodeck`, not a reuse of any existing repository. It owns the Babylon.js/WebXR flat/XR runtime, Ferngrotto room service, versioned scene protocol and runtime tools, with independent tests and service packaging. Kind Robots retains the native Admin room and 3D asset-management UI, identity, catalog, chat and existing ArtJob/TextJob/Todo APIs; integrate via explicit authenticated contracts. Conductor owns coordination, roadmap and the existing single master issue. No runtime assets in Git. Repository creation must be verified before runtime commits; audit and Kind Robots Admin work may proceed independently. Do not create a duplicate roadmap or account.

## Owner-approved architecture (validate performance before locking)
Browser-first TypeScript Babylon.js/WebXR with WebGL fallback, Blender for authoring/automated conversion, glTF/GLB as portable exchange/runtime format; Godot/OpenXR native client fallback if Quest 2 comfort or browser limitations demand it. Existing Unreal assets are valuable where export and license allow; do not copy nonportable marketplace content. Prototype common scene in both candidate paths if browser acceptance fails, before committing to an engine. References: https://developers.meta.com/vr/documentation/web/port-vr-xr/ ; https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html ; https://github.com/BabylonJS/Documentation/blob/master/content/features/featuresDeepDive/webXR/introToWebXR.md .

Headset and browser render locally; Ferngrotto Node/TypeScript service owns room versions, presence and mutation authority. Use a versioned engine-independent scene manifest (location/character/asset IDs, transforms, lights, environment, collision, interaction capabilities). Durable snapshots plus ordered validated change events and reconnect; no arbitrary model-generated JavaScript, shell commands, filesystem writes or executable assets. Kind Robots owns runtime identities, catalog, asset metadata and UI. Conductor owns work. Authenticated secure-context HTTPS/WSS, scoped short-lived room tokens, LAN-first; no new public exposure, DNS, secrets, paid services or deployment without specific approval. Keep media separate from reliable world state, with push-to-talk, consent, mute and captions. Reuse local STT/TTS/Serendipity where practical; do not double-capture or send room speech to an unintended listener. Explicit directed commands distinct from conversation; no ambient world mutations. No voice retention by default; ACL/maturity policy applies to both rooms and referenced assets.

## 3D pipeline
Audit existing ArtJob output types and relay; extend the existing queue rather than introducing a silo. Evaluate local image-to-3D/text-to-3D candidates (e.g. Hunyuan3D, TRELLIS, TripoSR) against actual GPU memory, model license, throughput, geometry/texture quality and existing ComfyUI workloads; candidates are not approved installs or guaranteed fits. Blender headless validation/conversion, glTF/GLB, scale/pivot, UVs/materials, triangle/texture budgets, LODs and collision proxies, rigging/animation where relevant. Store immutable versioned artifacts and thumbnails/manifests/checksums under configured Kind Robots local root; reject path traversal, malformed files and unapproved references. Admin preview, approval/reject, provenance, linked Resources, job receipts, retry/cancel and queue visibility. No blanket queue caps: existing priority and GPU arbitration govern execution; interactive conversation gets bounded latency, asset jobs may run asynchronously.

## Owner expansion (2026-12-14 PT): one shared Dream universe

Holodeck is the spatial runtime for the existing Kind Robots ecosystem, not a competing catalog or isolated game. Every authorized LOCATION Dream should be eligible for a visitable 3D manifestation; a first representative set is the playtest scope, with catalog-wide generation an incremental production workflow, not a requirement to generate every existing record before testing. Preserve Dream identity, lore, art, characters, permissions, and stable resource IDs. Rooms are saved and loaded as independently versioned instances of a Dream, with named variants, explicit temporary versus saved changes, restore and portal/navigation relationships. Resolve "take me to [Dream/room name]" against authorized destinations, show disambiguation if needed, and transfer only the requesting participant by default; group travel requires explicit consent. Never load a private or mature destination or asset merely because its name matches.

### Director intent and asset resolution

Reuse Serendipity's explicit addressed-command and local speech/text infrastructure, not an always-listening parallel assistant. In-room speech remains conversation unless the participant deliberately invokes director mode. Typed controls and a VR-readable menu use the same validated command protocol. The menu is especially important for ambiguous requests, alternatives, downloads and delayed work; voice is convenient for small deterministic changes such as sky palette, three moons, light, scale, placement, or a pre-stocked object. Room-role checks, bounded parameters, revision checks, undo/restore and visible receipts apply to every change. Keep inexpensive procedural geometry, skies, water/particles, lighting and reusable effects available without inference or an ArtJob.

For "add a waterfall" or similar: (1) search the authorized approved Kind Robots asset/effect catalog, including compatible procedural presets; (2) offer license-cleared free external candidates if nothing suitable exists, with preview, creator/source, license, attribution, expected size and performance; (3) offer queued local generation if reuse/import is unsuitable. Show alternatives, including a procedural preview where appropriate, rather than silently choosing a model or downloading arbitrary URLs. A menu can select a candidate, place it, preview before saving, or request generation. External files go through a bounded allowlisted ingestion path, rights/provenance checks, quarantine, GLB validation/optimization and approval before catalog promotion. No paid provider, new account, acceptance of gated terms, executable asset, or public release implied. Queue missing assets through the existing ArtJob and GPU lease, with attributed Todo only for agent composition work, dedupe, progress, safe placeholder and version-aware apply; do not conflate request with delivery. If a room changes while a job runs, preview/reconcile against the current revision rather than silently overwrite.

### Production pipeline and budgets

Start with room-sized authored scenes composed from reusable meshes, tiled/baked textures, lighting, sky and collisions, informed by the Dream's source art. A single reference image is not a complete walkable 3D world; build unseen surfaces, navigation and scale explicitly. A panoramic skybox is a useful temporary vista but not collision geometry. Bake static lighting and geometry as appropriate, but keep dynamic palette, moons, props and effects separate for live edits. Store reusable GLB and thumbnails privately under the existing Kind Robots asset root. Generate in batches via Dream Studio/ArtJob with a stable Dream-to-room manifest link and per-job receipts; no blanket queue caps. Benchmark actual Ferngrotto GPU time, quality, memory, optimized scene size, draw calls, headset frame time and the effect on existing workloads before fixing production throughput.

Characters: preserve canonical identity and art references, use full-body/multiview references if available, prefer reusable humanoid or species-specific rig templates, animation retargeting, idle/walk/talk/gaze and mouth viseme blendshapes. Use existing character voice presets/local TTS; derive mouth cues from speech audio or phoneme timing, play synchronized audio/visemes on each client, and offer stylized fallback when a bespoke face rig is not ready. Mesh generation alone does not deliver an animation-ready avatar. Evaluate a representative humanoid and nonhumanoid before promising catalog-wide automation. Reuse rigs and animations where license permits; store source/reference provenance, character ID and revision. Avoid assuming a new voice or character identity system.

Initial private playtest adds travel between two authorized Dream-backed rooms, save/load and restore, one immediate sky/moon or preset edit, and one menu-driven missing-asset request with truthful progress and eventual versioned application. Larger world generation and fidelity expansion remain follow-on batches, not a new blocker or duplicate roadmap.

## Development sequence
1. Admin shell and architecture vertical slice with one authored room, two client types, mock or test identities and measured performance; finalize transport/engine decision.
2. Durable room API, room editor and scene loader, multiplayer presence and safe interaction.
3. Shared human voice/text, character avatars, local conversational AI and accessibility/comfort.
4. First-class reusable 3D asset pipeline, catalog, preview and production of representative room, prop and character.
5. Authored tableaux and durable Todo-driven scene evolution; then validated live commands (move/spawn/remove from authorized room only, change lighting, environment and scene transitions), atomic revisions, undo/rollback, reconciliation and asynchronous asset generation.
6. Security, load, persistence/restart, desktop and simulated XR QA; private deployment/runbook and playtest checklist for two Quest 2 headsets and desktop. Physical validation remains an explicit evidence gap until devices are available; do not invent a human verdict task or claim testing not done. No publication or deployment approval implied.

## Exit criteria
A private, usable playtest candidate: users join the same persistent room from VR and non-VR, see each other, talk to humans and existing AI characters, and return to the same world after reconnect/restart. Admin can edit location-backed rooms and generate/manage reusable 3D assets through ArtJobs. A spoken request can create an attributable Todo and later applied scene update; supported live commands modify the shared scene coherently with rollback and queued new assets. Test isolation, permissions, safe fallbacks, comfort, network failure and GPU coexistence. No arbitrary LLM execution, no destructive mutations outside room scope, no automatic paid fallback.


## Headless asset production direction (2026-12-14 PT)

Owner directs automatic end-to-end asset construction without a manual ComfyUI
frontend test. The native local Hunyuan3D MV Turbo and v2.1 checkpoints and mesh
nodes are registered on Ferngrotto; Blender portable on E: exports GLB, and the
Alexandria share passed the interactive atomic storage probe. Implement the
ArtJob queue and Blender validation paths now, in parallel with actual measured
benchmarking. Use existing priority/lease/recovery; do not interrupt normal art,
open a second scheduler, or invoke paid provider nodes. Generate, bake and
validate on D:, transfer completed files with read-back digest verification to
private Alexandria storage. Actual benchmark evidence remains required before
final readiness, not a prerequisite to coding the automation.

Initial hub concept: the Nexus Port, a modular interdimensional transit station
with authorized Dream portals and initially empty character spaces; the Infinite
Archive, a multilevel doors-and-stairs destination, can reuse the same travel
contract. Populate with existing characters as embodied assets become available.
