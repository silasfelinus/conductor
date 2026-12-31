# Spatial Twin — reusable engineering brief

Holodeck is the runtime; Conductor coordinates the finite project. The product
is a meter-based, owner-scoped digital twin authoring workflow with three
views of one shared registered scene: VR, Soundscape, and passthrough MR.

## Architecture

- Private capture adapter: browser-first WebXR feature detection; native Meta
  scene-data exporter only if browser support is insufficient. Verify on
  real Quest 3 hardware; no new installation or permission scope implied.
- Survey: local photo coverage analysis, reference mesh reconstruction,
  independently measured scale, stable landmarks, versioned room-to-site
  transforms. Fit clean editable Blender geometry; never infer dimensions
  from a rough diagram or assume headset mesh is survey-grade.
- Runtime: meter-based GLB modules, separate mesh/collision/interaction and
  occlusion layers, optimized per-room streaming. Use existing Holodeck
  semantic manifestation and room authorization. Reuse Resonance Engine
  and Kind Band/trainer interfaces, never a parallel engine or account.
- MR: relocalization quality checks, explicit calibration, visible passthrough,
  safe tracking-loss behavior, nonspatial fallback. Keyboard MIDI first,
  electronic drums next, chord diagrams/pitch guidance for strings.
- QA: synthetic public fixtures, independently checked measurements and
  genuine headset evidence. Track 3 cm pilot span and 5 cm room seam targets,
  then instrument-specific tolerances. Report residuals and failures.
- Privacy: no personal captures, locations, photos, real geometry, private
  file links, instrument transforms, personally identifying names or
  generated assets in Git. Explicit owner consent and scoped asset access.
  No public release, host change, paid credits or deployment authorized.

## Living Inhabitants & Memories

An inhabited twin must integrate existing or planned owner-approved human and
companion-animal character meshes, not merely static architecture. Reuse the
Kind Robots authorized character/asset catalog, Holodeck avatar/interaction
registry and existing Animator Studio rigs and motion pipelines. Bind the
private roster locally through authorized stable IDs; use only synthetic
fixtures in Git. Make inhabitants recognizable, individually animated,
interactive and able to navigate registered rooms, use suitable objects,
respond to music, and participate in Kind Band where appropriate. Optional
human-avatar embodiment uses the existing identity and avatar system.

Rare memorial-animal appearances are a separate configurable encounter mode:
gentle, affectionate, individually authored, unobtrusive, opt-out friendly,
and reference-backed when private images become available. Implement the
generic behavior and seeded rarity tests first; do not fabricate likenesses
or treat missing references as complete. In MR use measured anchors and
appropriate occlusion, suspend on tracking failure, avoid real physical
people/animals and never direct a user toward unsafe contact. Test multiple
animated inhabitants against physical-device frame budgets. No disclosure of
personal names, reference images, private asset identifiers, specific
locations or likeness assets in public repositories; no paid generation,
new permissions or live host changes.

## Physical instruments and shared music input

The first physical targets are a configurable full-size USB MIDI keyboard
and electronic drum kit. An opt-in local adapter should reuse existing
Kind Band/Resonance/Holodeck contracts, feature-detect browser support and
support the authorized instrument-connected PC when a headset cannot
read the device directly. Test driver and device mode on real hardware.
Use normalized timestamped events, measured clock/latency compensation,
velocity, pad mapping and note/pedal state, explicit device selection,
disconnect recovery and permission-scoped sessions. The proposed local
MIDI capture-to-consumer p95 target is 30 ms, not an observed result.
Never require an unapproved install or host configuration change.

For amplified analog electric guitar, electric bass and bass ukulele,
use an authorized suitable instrument-level audio interface or safe line
input if available; no powered speaker output, hardware purchase or raw
audio retention. Start with measurable monophonic pitch/onset scoring and
tuning-specific chord/fret diagrams. Polyphonic chord recognition and
moving-instrument overlay precision are conditional research targets,
not assumed outcomes.

Pilot order: shared input adapter independently of survey, calibrated
keyboard first, drums and strings after keyboard proof, then private
multiplayer jam sessions with independent player/device bindings,
synchronized beat cues, musical game scoring and opt-in Resonance effects.
Use the established game and audio engines without parallel catalogs,
accounts or services. Capture-to-consumer latency, drift, dropouts and
fallbacks must be measured on actual supported hardware; no claim of
sample-accurate remote audio mixing. Actual instrument models, ownership
details, local device identifiers, measurements, photos and provenance
remain in private owner-authorized records, not public Git.
