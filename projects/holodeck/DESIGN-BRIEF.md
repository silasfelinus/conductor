# Holodeck — design brief

Owner direction 2026-12-12 PT; master issue [kind_robots#7258](https://github.com/silasfelinus/kind_robots/issues/7258). A finite software project, not a new main game. Goal: a persistent shared immersive space, hosted on Ferngrotto, accessible from multiple VR and non-VR screens, built from Kind Robots locations and characters. Target two Meta Quest 2 headsets, a Meta Quest 3 (owner note 2026-12-18 PT) and a desktop browser in the same room; Quest 2 remains the performance floor. The ultimate experience is verbally directing an LLM to rewrite the shared world in real time.

For project and task ownership, see [Holodeck roadmap ownership](ROADMAP-OWNERSHIP.md).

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
6. Security, load, persistence/restart, desktop and simulated XR QA; private deployment/runbook and playtest checklist for Quest 2, Quest 3 and desktop. Physical validation remains an explicit evidence gap until devices are available; do not invent a human verdict task or claim testing not done. No publication or deployment approval implied.

## Exit criteria
A private, usable playtest candidate: users join the same persistent room from VR and non-VR, see each other, talk to humans and existing AI characters, and return to the same world after reconnect/restart. Admin can edit location-backed rooms and generate/manage reusable 3D assets through ArtJobs. A spoken request can create an attributable Todo and later applied scene update; supported live commands modify the shared scene coherently with rollback and queued new assets. Test isolation, permissions, safe fallbacks, comfort, network failure and GPU coexistence. No arbitrary LLM execution, no destructive mutations outside room scope, no automatic paid fallback.

## Owner-approved Eidoverse boundary and unattended delivery (2026-12-14 PT)

Use [Eidoverse Worlds](https://github.com/anima-research/eidoverse-worlds) and its [video engine](https://github.com/SkyeShark/eidoverse-video) as candidates for the underlying spatial machinery: deterministic simulation, ordered world changes, live presence and secure transport. Holodeck remains our creative runtime/integration surface; Kind Robots owns canon, resources, user identity, access and interaction policy, and explicit director intent. The upstream engine advertises a hash-chained world log and separate presence plane; portable identity is not yet implemented. Keep one authority per mutation and do not give upstream direct access to Kind Robots credentials or database. Pin revisions, validate replay and permission failures, and retain the existing Babylon/WebXR path until Quest 2 compatibility is measured. Upstream engine code is AGPL-3.0; the protocol spec is CC0. Audit source-disclosure obligations and individual asset rights before incorporation, distribution or deployment; no new public release authorized. See roadmap t-025.

The asset pipeline is independent of the renderer. A data-only, agent-authored repository request should be picked up by the existing authenticated Kind Robots ArtJob submission mechanism, leased by the existing relay, resolved to a validated local ComfyUI graph, executed headlessly on Ferngrotto D:, processed with headless Blender, inspected and hashed before transfer to Alexandria's configured private Kind Robots asset tree. Register versioned metadata and provenance through the existing authorized catalog APIs only after verified readback. Repeated requests, retries and restarts must be idempotent; failed validation leaves no approved catalog record. Keep candidate/approved states distinct. No per-job GUI, manual PowerShell or second GPU scheduler; no arbitrary code in job manifests. Use the same leased path for actual benchmark receipts so the benchmark does not gate construction of its own runner. The physical GPU, service-account storage and live end-to-end receipts remain to be verified; do not infer them from the interactive SMB and Blender smoke checks. See t-012 through t-016.

Initial hub concept: the Nexus Port, a modular interdimensional transit station
with authorized Dream portals and initially empty character spaces; the Infinite
Archive, a multilevel doors-and-stairs destination, can reuse the same travel
contract. Populate with existing characters as embodied assets become available.

## Owner-requested in-world media (2026-12-14 PT)

Holodeck includes a music player backed by Alexandria's `/mnt/user/pc/music`,
and private/shared audio, ordinary video, image galleries and 3D/VR video from
`/mnt/user/pc`, `/mnt/user/personal` and Admin-configured custom directories.
Use a single media capability independent of world renderer: room cinema
screens, listening lounges and galleries are presentation surfaces, not new
media servers. Music can be personal or room ambience, with local volume,
mute and voice ducking. Users explicitly join a shared viewing; a host
controls shared play/pause/seek and other authorized controls. Keep independent
viewing available. Each headset chooses its own gaze for immersive video.

Architecture decision: use server-owned read-only root configuration and opaque
catalog IDs, never raw paths or arbitrary URLs from clients. The broad personal
and pc roots are requested defaults, not permission to scan or serve every file.
Filter supported media, deny hidden/config/secret files, enforce canonical
containment and reject symlink escapes; overlapping roots must not escalate
access. Require item-level and recipient authorization, maturity filtering,
explicit share consent and revocation. A room invitation does not grant any
filesystem permissions. Private by default; no public distribution or sharing
without rights. No new services/accounts or changed host mounts implied.

Prefer direct playback with authenticated range requests and client capability
checks; use optional existing metadata services or bounded local transcoding
only when required. Avoid unarbitrated GPU transcoding. Share authoritative
playback state (item, timestamp, offset, revision, controls), not bytes over the
presence channel. Rejoin with current time, correct drift, handle buffering and
host transfer, and close access on revocation. Offer conventional flat screens,
photo galleries, 180/360 mono and stereoscopic VR projection, SBS/top-bottom
selection and flat fallback. Quest 2 actual codecs, resolution and performance
remain to be measured. No automatic autoplay, live exposure or deployment.

Roadmap m7/t-026–t-031 runs independently of the 3D-generation chain; t-031
is required by final security/performance verification. First private playtest
includes local music, a shared video/gallery and immersive media with synthetic
fixtures; actual authorized library access and headset compatibility require
verified host evidence. No media files or metadata from personal directories
belong in Git.

### Household viewing policy (owner clarification, 2026-12-29 PT)

Separate **what an account can browse or start** from **what an authorized host can share in a room**. Do not infer adult content from a movie rating, theme, genre, or the age of a viewer. R-rated movies are permitted as ordinary media unless a source independently places them behind the adult gate. Preserve existing explicit library grants and fail closed on unknown privacy/adult classification rather than silently making old private assets public.

| Viewer | Direct catalog and playback | In-room experience |
| --- | --- | --- |
| Guest | May browse media explicitly both non-private and not adult-gated. May interact with eligible 3D assets and effects. No new direct access to private libraries, playback of ordinary ungranted titles, or administrator tools; existing Public Art and Classic Shuffle exceptions stay scoped. | May see and hear ordinary media an authorized host chooses to share while present; this does not grant catalog access, control, durable URLs, or replay rights. |
| Family or restricted admin | May browse and play ordinary media that account is authorized to access, including R-rated ordinary titles. Adult-gated catalogs and media remain unavailable. | May see and hear ordinary shared media, never an adult video, audio, poster, subtitle, or preview belonging to another user. |
| Explicitly unrestricted owner-admin | May browse and play adult-gated media in their private view. An admin role alone is not an adult entitlement. | Adult playback is personal only, whether the owner is alone or others are present. Never relay its metadata, audio, video frames, or playable grants to other peers. Ordinary room playback stays available under its usual controls. |

For ordinary room presentation, reuse existing shared playback where possible. A guest presentation grant must be limited to the active share and current participant, expire on leave or revocation, and allow neither private catalog discovery nor replay. For adult content, validate the explicit entitlement at every sensitive server boundary, not just in a toggle. Do not change account roles, library grants, or classifications merely to repair the room chooser. Validate with synthetic ordinary R-rated, adult-gated, private and public media on separate guest/Family/restricted-admin/owner sessions; verify media bytes and shared messages as well as UI visibility.

### Endless Gallery (owner follow-up, 2026-12-14 PT)

A dedicated room type, not merely a slideshow: walk through a pseudo-endless
series of art-gallery wings filled from selected authorized image foldersets.
The rooms and arrangements can vary by seed, while a bounded rolling window
preloads upcoming wings and safely recycles unoccupied old wings. No forced
teleportation and no unbounded textures or scene geometry.

Offer saved foldersets with one or more folders and optional recursive scope,
shuffle without repeats until the eligible set is exhausted, and independent
per-frame image rotation. The host can choose static, fixed interval or
randomized interval (minimum/maximum, proposed default 30–120 seconds),
pause, hold an artwork, advance or reshuffle. Preserve image aspect ratio
by default, use gentle crossfades and optional captions. Shared viewers see
the same current artworks and deadlines via authoritative room state;
private sessions can use their own seed. Late join and reconnect recover the
current state. Always revalidate eligibility, maturity and authorization;
never display disallowed images as a consequence of random selection.
Use bounded prefetch and decoded texture budgets, and preserve occupied
wings in multiuser rooms. Include this room in media readiness and synthetic
desktop/mobile/XR tests. Actual library and physical headset verification
remain separate. See t-032.

### Art Sorter / Butterfly Gallery (owner follow-up, 2026-12-14 PT)

Offer an Art Sorter destination that manifests the existing Kind Robots
`/butterfly-gallery` experience rather than inventing a new game. Preserve
its warehouse/runway scene, artwork and animations, image pile and display
frame, preset/rating bins, collections, folder picker, filtering, batch
controls, view settings, and reversible quarantine/restore. Use the actual
existing surface or extracted shared components wherever possible; the flat
experience remains available and touch/XR controllers map to the same
intent (point, select, drag/drop or click). No duplicated archive, sorting
rules, preferences or backend. The authoritative data and actions stay in
Kind Robots: `pages/butterfly-gallery.vue`, `stores/butterflyGalleryStore.ts`,
`components/art/ButterflyGallery*`, and the existing art-archive feed and
action adapters, including Admin archive APIs. Preserve current source
limitations rather than falsely claiming fixture-only actions persist.

The existing page explicitly requires Admin access because the archive
includes private and mature art. Therefore this room is a private personal
activity, never a shared slideshow or a grant of access to other room
occupants. Authorization and each mutation remain on the Kind Robots side;
never relay tokens or archive contents through the world log, Eidoverse,
room presence, or shared media. Reuse a trusted authenticated surface with
verified origin and embedding policy; if that cannot be safely embedded,
retain the full source surface via a trusted transition while building the
private XR presentation. No new raw path access or permanent delete.
Verify parity and denied/revoked access using synthetic fixtures, with no
live archive changes, and include in t-031 playtest readiness. See t-033.


## Cube World: the televised workout splatterfest (owner follow-up, 2026-12-14 PT)

A destination in Holodeck, not a separate repo: an all-cube universe has
turned its fictional combat into absurdly entertaining televised sports.
Cubic contestants, flying enemies, cameras, props, crowds and bosses; big
silly scoreboards, announcers and colorful voxel debris. Procedural original
geometry and materials first, optional existing art pipeline for later
presentation. No borrowed commercial game assets. Three first-playtest modes:

- **Cube Carnage:** dual energy blasters, flying cube swarms and distinct
  attack patterns, size classes, shields, splitters and modular bosses.
  Waves, combos, accuracy and configurable workout intensity.
- **Splatter Sprint:** seeded fixed-duration or course-clear time attacks,
  personal bests and private competitive leaderboards. Rank comparable
  runs only, version rules and difficulty/assists/input categories, use
  server-issued receipts and authoritative deterministic validation.
- **Beat Breaker:** original directional cube slicing with dual energy
  blades, rhythmic obstacles, difficulty and workout choreography
  generated locally from the existing authorized music collection.
  Analyze onsets, beat grid/tempo and sections; preview and correct low
  confidence charts, cache by item fingerprint and analyzer/chart version,
  sync gameplay to the audio clock and calibrate input/AV latency.
  No music or private metadata uploads, no redistribution; use original
  synthetic audio in tests. Ranked comparisons require the same chart,
  ruleset, input class and authorized track access.

Workout-first comfort: stationary play, calibrated reachable targets,
standing and seated options, hand dominance, optional ducking or squats,
progressive difficulty, configurable effects/flash/particles, fast pause
and exit and rest breaks. No compulsory stepping or extreme reach, no
medical/calorie estimates. Report time played, hits, accuracy and streaks.
Desktop/touch practice mode and native Quest 2 controller support;
emulator tests do not count as physical device evidence. Pool enemies,
cubes and particles, cap concurrent effects, use deterministic bounded
simulation with input validation, keep frame budgets and local audio
analysis from disrupting shared voice/music or the GPU art queue.
Reuse Kind Robots identity and authorized save/leaderboard integration,
Holodeck room service and private media adapter. No new identity provider,
public exposure or production deployment. m8/t-034–t-038 are part of final
private playtest readiness, not a new project.

## In-world handheld toolkit (owner follow-up, 2026-12-15 PT)

The VR player should create and control the world without removing the headset.
Use a common equipable-tool registry with Quest 2 controller ray, trigger,
grip, summon/stow and hand switching, and equivalent flat/touch input.
A readable held creator tablet provides settings, authorized art/resource
browsing and audio generation. A separate structured commands clipboard
supports authorized copy/preview/place/apply/history and supported undo.
A teleporter selects allowed named Dream rooms and safe spawn points.

Audio creation reuses existing authorized music, ambience, SFX and
speech capabilities where actually supported. Provide prompt/voice entry,
model settings, real job state and receipt, private audition and explicit
save/reuse or authorized room playback. All ComfyUI audio jobs share the
existing ArtQueue, KR Relay and exclusive GPU lease with images, video
and meshes; use existing text/voice paths for non-Comfy work. No new
queue or engine connection from the headset.

Equip Cube World blasters and rhythm blades through the same toolkit.
Add two playful unranked sandbox toys: a rapid-fire colorful bouncing
superball launcher and glowing fireball hands with targets. Use original
procedural models, bounded projectiles, collision and effects, resettable
targets, stationary seated/standing safe reach, optional haptics and
reduced flashing. No persistent damage, involuntary player targeting or
forced movement. Separate creative-tool actions from toy simulation;
preserve existing room authorization and private panel isolation.

Roadmap t-039–t-042 are mandatory for final security/performance readiness.
Emulator evidence and physical Quest 2 testing remain distinct. No new
hardware, paid service, public deployment or credentials.

## Owner expansion (2026-12-15 PT): the embodied sisters

The first two fully realized named inhabitants are Serendipity and Sabrina
Casanova. The website companion and the VR character are manifestations of
the same authorized Kind Robots Character and voice identity, not independent
personalities. This is a required deliverable of the existing t-010, t-011,
t-016, t-023 and t-024 scope, coordinated with Serendipity m16.

Build canonical full-body multiview references, optimized skinned 3D meshes,
humanoid skeletons with eye/jaw/face control, facial expression and viseme
morphs, reusable locomotion/gesture/idle/listen/think/talk clips, transitions,
collision bounds and navigation. Retarget animations where rights and quality
permit. The sisters should look recognizably themselves, including distinctive
hair and full-figured silhouettes. Use existing ComfyUI generation and
headless Blender validation, the shared ArtJob lease, and authorized versioned
GLB assets in Alexandria; no parallel queue or new asset authority.

A room can host the sisters as interactive NPCs. They turn toward speakers,
walk, follow or stop on request, gesture, converse with participants and
perform supported room interactions via validated actions. They can talk to
each other when explicitly enabled, with a bounded turn budget and stop
control. Never treat ambient dialogue as an authorization to mutate a room.
Use actual speech timing or aligned phonemes for visemes, synchronized spatial
audio/captions and semantic animation cues. The clients render skeletal
animation locally; the shared host handles inference and speech, not a
continuous full-frame diffusion stream for every VR participant. Reuse
Serendipity's voice/receipt and reservation contracts; avoid dual capture,
unbounded generation and recursive NPC turn loops. No paid fallback.

Keep mature Sabrina in rooms whose participants are all authorized; deny
ineligible joins or use a separately authorized instance. Revalidate on role
loss and reconnect, including asset manifests, presence, captions and audio.
Verify both Quest 2 and flat targets, measured comfort/frame and memory
budgets, speech latency/skew, GPU release and mixed workload recovery. A
static 3D mesh or talking portrait alone cannot satisfy the rigged avatar
requirement. No live deployment or personal data disclosure implied.

## Owner expansion (2026-12-16 PT): Kind Robots as a spatial world

Every active front-end experience gets an authorized room or grouped station, including Kind Arcade, Kind Tarot and distinct board/card-game rooms. Start with actual interactive screen/table sessions, then native VR input and embodied source-authoritative gameplay. Space Couch is the priority pilot; preserve all existing game identities, state, privacy and rules. See [SPATIAL-ECOSYSTEM.md](SPATIAL-ECOSYSTEM.md) for route coverage, first-wave designs, adapter boundaries and acceptance; m9/t-044–t-057 track implementation. The original representative playtest remains a useful earlier slice, not expanded-project completion.

## Assessment and phase order (owner-approved, 2026-12-18 PT)

The project grew from about 24 to 82 tasks in four days before any headset
session; the first live mesh (Mushroom Throne, ArtJob 84083) completed on
2026-12-17. Phases, in order:

0. **Playtest 0, Living Room (m10/t-083):** already-built room, presence,
   voice/captions, media and Cube World on two Quest 2 headsets plus desktop.
   Silas's headset session is the next step after the handoff, not a task.
1. **First live mesh (t-085):** one mesh through queue, ComfyUI, headless
   Blender, Alexandria and catalog into a room before any batch; then live
   benchmarks (t-084) and the 18 hub pieces.
2. **The sisters:** one reusable rigged humanoid base customized per character,
   with Serendipity t-053 motion/viseme packs and voices (t-082/t-016/t-010).
   Local image-to-3D gives static meshes; rigs are not generated per character.
3. **Director:** Todo-backed applied revisions (t-018/t-019) before live LLM
   scene commands (t-020/t-021).
4. **Kind Robots World:** every active game gets a room with its actual game on
   an in-room screen/table. Slime City alone gets native VR play (t-049/t-052);
   Space Couch native play (t-051) is cancelled. See SPATIAL-ECOSYSTEM.md.
5. **Later:** catalog-wide generation and fidelity expansion.

Long-running tasks close on their agent software scope; live host evidence
lives in its own task (t-012/t-013 split into t-084/t-085). Each of the six
working lanes (media, Cube World, toolkit, avatar, Kind Robots World, asset
foundry) stays in its zone; close superseded prep drafts rather than reviving
them.

