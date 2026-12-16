# Serendipity companion experience — 2026-12-14 PT

Owner accepted the illustrated companion-first concept after the successful
browser voice theme-switch playtest. This brief describes a private software
target, not a rendered implementation or authorization to deploy.

## Stage and interaction

Use real DOM/Nuxt components, DaisyUI theme tokens, and separate character and
location artwork, never one flattened screenshot with painted buttons. On
desktop, the dominant center stage displays the selected character with a
stable portrait reference, optional backdrop, a compact left-side companion
gallery and a right-side conversation pane with avatar messages. Keep typed
composer, large listen/pause control, live transcript, signal indicator and
wake-armed status visible. The top system bar contains the character/name,
standard/mature mode when eligible, connected status and compact drawers for
voice/model, commands, agent queue, diagnostics and media. No new permanent
page header or page scrolling; only bounded internal panels. On tablet use
a responsive split stage/chat; on phone collapse secondary panels into
drawers or full-height focused views. Test 390/768/1440 px with long messages,
large galleries and missing art. Theme changes use actual site tokens, not a
hardcoded cyberpunk color scheme. Keep all buttons functional.

Standard mode uses the Serendipity Character; mature mode defaults to
**Sabrina Casanova**, a glamorous older, full-figured gothic cabaret sex
educator. She is irreverent, socially observant, sharp, candid about sexual
health and relationships, uses non-graphic innuendo and natural profanity,
and finds the fourth wall hilarious. Original identity, no performer
impersonation. Create the actual catalog Character and portrait via existing
private resource/ArtJob pipelines, not an invented production ID. Respect
existing eligibility and private account attribution on both reads and
writes. Never show Sabrina or mature assets to ineligible accounts.
Persist character, voice, stage, mode and refresh preferences per account,
but default microphone listening off.

## Voice repair

Owner evidence: Chrome had selected Stereo Mix instead of Logitech C270,
and correcting it enabled real theme switching. "Switching the theme to to
cyberpunk" resulted in rejected "to-cyberpunk", while a shorter phrase worked.
A natural pause after "Serendipity" splits the speech recognition finals.
Normalize command grammar, not arbitrary chat. Show armed/listening/expiry
states and maintain a bounded follow-up window (proposed 5–8 seconds,
configurable), consume once, clear on lifecycle changes; preserve exclusive
microphone lease. Add explicit input selector and actual track label.

## Living images

Existing local Krea 2 Turbo source-image pipeline is proven by Shifting Desks
ArtJobs 69448–69450 / ArtImages 273605–273607; the 8-step Euler/simple CFG 1
pilot preserved composition but failed required structural edits. See
projects/shifting-desks/art/KREA-IMG2IMG-CORRECTION-PILOT-1.yaml and the
2026-11-16 visual review. This is evidence of capability, not real-time
latency. For a companion use subtle facial/expression/lighting changes and
canonical source references, not cascading edits or complex anatomy.
Benchmark ~512–768px, 4–8 steps and low denoise 0.15–0.30 as hypotheses;
record measured render, end-to-end latency, identity and VRAM/handback.
Cache expressions/scene variants; crossfade instantly from cache; optional
reactive updates only on meaningful changes and timed mode with proposed
30/60/120 second presets. Static default or opt-in. Skip when hidden,
speaking/listening, queue pressure or reserved text/audio work. One pending
generation per active session; merge newer intent, never accumulate timer
jobs. Existing ArtJob/relay/scheduler lease only. Speech latency wins.
Do not send raw conversation or intimate/private details to image prompts.

## Animated video companions (m16)

The final goal is an opt-in video call with the selected character, not just
a slideshow of expressions. The character visibly listens, thinks, blinks,
breathes, reacts and speaks with mouth motion synchronized to the actual
generated speech. Maintain separate canonical character motion and voice
assets for Serendipity and Sabrina; respect private maturity gating.

Use ComfyUI and the existing ArtJob pipeline for reusable idle, gesture,
expression and transition animations. Prepare cached motion templates,
face regions/latents or rigged mouth shapes; only the mouth and necessary
facial motion should require continuous inference. Benchmark audio-driven
MuseTalk-class lip sync, LivePortrait-class motion retargeting and a
lightweight viseme fallback before choosing an engine. Text becomes audio
via the existing speech contract; actual audio or aligned phoneme timing
drives the mouth. Stream bounded chunks against one audio clock; do not
wait for a full video clip before starting if streaming is supported.

Dedicated Video Chat is a renewable request through the existing shared GPU
scheduler. Keep text and speech responsive, defer decorative art at safe
job boundaries, benchmark residency and safe switching, and return GPU
capacity on stop/disconnect/expiry. Never introduce an independent Comfy
queue or bypass the shared lease. RTX 3060 12GB is the test target, not
proof of simultaneous model residency. Aim for 24–30 fps and the existing
under-three-second first spoken response target; measure audio/video skew,
frame drops, cold/warm behavior and recovery. When necessary degrade to
cached mouth poses or voice-only, never silently regenerate every frame.
Static and timed/reactive portraits remain selectable. Share portable
motion/viseme timing and assets with future Holodeck character avatars.

## Embodied sisters in Holodeck

Serendipity and Sabrina Casanova are the first named fully rigged, animated
3D inhabitants, not interchangeable NPC shells. Share the real Kind Robots
Character IDs, versioned voice profile, personality/lore, original visual
references and authorized conversation session contracts with Holodeck. See
Holodeck t-010/t-011/t-016/t-023/t-024 and its design brief. Use full-body
skeletal rigs, facial expressions and viseme morphs, locomotion, gaze and
gesture animations. The XR/flat client renders the mesh locally and receives
synchronized speech plus bounded semantic animation cues. Keep mouth timing
anchored to the actual audio, not generated text alone; do not require
continuous diffusion or a server video feed for 3D animation. Reuse the
existing shared scheduler, ArtJobs and private authorized asset catalog.
Sabrina is only instantiated for eligible authorized participants; deny
ineligible room entry or use a separate authorized room instance, with no
private identity, art, audio or asset manifest leakage. Both sisters must
be able to converse with participants and respond to each other through
bounded, explicitly enabled turn-taking, not an endless autonomous loop.

## Shared media tools

Holodeck already has PrivateMediaCatalog (packages/media-catalog) and a
shared library roadmap t-026–t-032. Its current general-only access policy
and synthetic fixtures are not proof of actual host mounts or playback.
Make Serendipity a separate authorized client, sharing one service/index and
typed tool protocol; extend formats centrally. Use server-side allowlisted
roots, explicit per-user grants and maturity classification, opaque item
IDs, bounded search and result display, authenticated ranged media and
safe readers. Examples: "play some Bowie", "show the vacation photos",
"find the next issue of this comic", "open the PDF about the aquarium".
Do not resolve arbitrary paths or run local executables. Music, image,
video, comic and document viewing are private unless explicitly shared
with authorized recipients. Keep playback controls accessible; duck audio
during conversation and avoid capturing playback as input. No new queues,
secret changes, scanning personal files or production publication implied.

## Acceptance order

t-026 stage and Character identity, t-031 wake/device/parser reliability
and t-033 shared catalog contract may advance independently. t-032 image
refresh uses existing approved sources and existing ArtJob queue.
t-034 playback follows shared catalog. t-030 covers actual physical
voice, visual, mixed-load and recovery acceptance for all of these.
No subjective verdict gate on reversible engineering; report measured
evidence gaps without inventing completion.
