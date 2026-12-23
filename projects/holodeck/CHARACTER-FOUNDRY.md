# Character Foundry: Retro Space-Age
Owner direction, 2026-12-23 PT. Production task t-149; rig acceptance t-082;
character runtime t-010; player wardrobe and identity t-069/t-070.
This is an original working art direction, not an approved likeness, asset
license, credit authorization or release. The screenshot of the old avatar is a
quality complaint, not a reference to imitate.

## Visual language
Expressive hand-drawn 1960s/1970s animation brought into sculpted 3D:
large graphic eyes, mobile eyebrows, big readable mouths, slightly oversized
hands and heads, appealing asymmetry, graceful exaggerated curves, sculptural
hair, saturated space-age color blocks, warm painted textures, confident poses.
Original faces and costumes, not reproductions of existing films, games,
characters or illustrations. The owner's era/animation references are mood
references only. Both sisters are adult, buxom and curvy; their different body
shapes, faces, hair and personality must read even in silhouette. Avoid generic
mannequins, rigid geometric construction, identical faces, photorealism,
distorted anatomy, tiny unreadable eyes and excessive details. Keep clothing
opaque, functional and appropriate for the shared hub; preserve existing
character identity, voice and maturity boundaries.

## First concept pass (proposed looks, not locked canon)
Make three genuinely different silhouette experiments per sister locally;
select the strongest paired direction by comparing them side by side.
Do not spend on multiple cloud variants before a useful reference is reviewed.
Palette, complexion, hair and wardrobe below are proposals; retain Sabrina's
freckles and the sisters' distinct adult curvaceous silhouettes as requirements.

- Serendipity: warm, inquisitive, bright-eyed space-age inventor and host.
  Sweeping dark plum or midnight-indigo sculpted bob with a distinctive silver
  forelock, large almond eyes, expressive brows and full friendly smile,
  graceful full-figured body with strong hips and legs. Teal and violet
  fitted retro jumpsuit, cream piping, rounded boots, a small luminous collar
  detail; minimal separate jewelry. Personality: curious, playful, approachable.
- Sabrina Casanova: charismatic, worldly, mischievous and confident.
  Warm freckled cheeks and nose with distinct painted freckles that remain
  legible in close-up, voluminous copper/auburn curls or sweeping wavy hair,
  bold lashes and brows, expressive wide smile and full lips, distinctly
  buxom curvy hourglass silhouette. Deep coral/wine and gold space-lounge
  fitted outfit, low boots, graphic contrasting panels. Personality: witty,
  glamorous, theatrical. No nudity or transparent fabric.

## Ready-to-adapt image prompts
Use the common suffix for reference generation. Render each view separately,
without changing anatomy, face, outfit, hair, palette or scale. In multi-image
reconstruction, only consistent images of the exact same approved subject.

Common reference suffix: original stylized 3D animated adult character,
vintage space-age science-fiction animation aesthetic, expressive graphic
face, large beautiful eyes and eyebrows, sculpted hair, deliberate color
blocking, clean readable volumes, stylized hand-painted surfaces, full body
from hair to shoes, neutral symmetrical T-pose with arms horizontally extended
and hands flat fingers gently separated, feet apart, no props or accessories
obscuring joints, fitted opaque costume, single character, plain neutral
background, neutral diffuse lighting, orthographic front view, no text,
no floor shadow, game model reference. For side/back/three-quarter, substitute
the view while preserving identity and pose. Keep frontward fingers and torso
visible; avoid hair bridging into shoulders or garments spanning limbs.

Serendipity: kind, curious adult woman inventor and futuristic concierge,
full-figured and shapely, expressive almond eyes, large animated eyebrows,
full smiling lips, dark indigo sculpted bob swept to one side with silver
forelock, retro teal/violet jumpsuit with cream accent piping, rounded practical
boots, expressive hands, welcoming face, distinct heroic cartoon silhouette.
[Common suffix]

Sabrina Casanova: charismatic adult woman space-lounge host, buxom curvy
hourglass figure, clearly freckled nose and cheeks, voluminous sculptural
auburn waves, large expressive eyes, bold lashes, arched brows, confident
half-smile and full lips, fitted opaque wine/coral retro outfit with gold
graphic panels, low boots, expressive hands, strong original silhouette.
[Common suffix]

Player bodies (first four proposed, independently customizable, not gender-locked):
- Compact and soft: short, stocky adult build with round expressive features,
  broad torso, sturdy legs, warm amber/blue neutral outfit.
- Tall and lean: adult long-limbed, angular but friendly face, animated
  brows, slim athletic proportions, teal/cream neutral outfit.
- Broad and athletic: adult broad shoulders, strong legs, open friendly
  expression, asymmetrical cropped hair, orange/navy neutral outfit.
- Curvy and full-figured: adult soft full body, distinctive oval face,
  playful large eyes and smile, lilac/green neutral outfit.
Vary skin tones, hair texture and facial features intentionally. Each body
needs genuinely distinct geometry, not just scaling or recoloring. Neutral
fitted starter clothing, interchangeable head/hair/costume strategy where
practical, no body or gender restrictions on player choices. Preserve existing
wardrobe persistence using authorized stable asset revisions.

## Candidate mesh and rig workflow
1. Use existing ArtJobs to generate/review references and retain actual image IDs;
   no private screenshot or restricted asset uploaded to a paid provider.
2. When specifically authorized for Meshy spend/upload, check balance and
   current per-operation price, set bounded budget, generate one textured
   smart-topology candidate per approved reference (T-pose, rig-compatible).
   Use multi-image reconstruction if appropriate; do not submit duplicate
   requests or reruns without approval. Otherwise use existing leased local
   mesh path or stop with the concrete blocker. Record provider task IDs,
   cost, model/version and reference/output hashes. Keep source GLB/FBX and
   textures off Git in private authorized staging.
3. Inspect topology and shape in Blender: separated fingers/limbs, no merged
   clothing-to-body bridges or detached geometry, UVs and coherent baked/PBR
   material. Preserve detailed master and use material-preserving runtime LODs;
   target 30k triangles hero, typical 1024/max 2048 texture edge, measured
   Quest performance determines final LOD. Never solve shape loss by accepting
   a crude proxy. Verify original inputs and provider license.
4. For each candidate, use humanoid rig suitability check before spending on
   auto-rigging; if unsuitable, fix topology locally or request a bounded retry.
   Retarget to the existing shared skeleton contract. Distinct body sculpts
   may share bone names/hierarchy/animation semantics without identical mesh
   topology. Preserve skinning during simplification; static prop decimation
   cannot be assumed safe on skinned characters.
5. t-082 owns deformation checks (shoulder, hips, elbows, wrists, fingers,
   knees, head, turns), skin weights, facial jaw/eyes/brows/blinks, visemes,
   expression shapes, idle/listen/think/speak/walk/gesture clips and existing
   Serendipity t-053 motion/viseme pack reuse. Auto-rig output is not evidence
   of working face morphs or lipsync. Test in Blender, then in Holodeck through
   authorized GLB with consistent meters, feet pivot and orientation.
6. t-010 proves authorized character interactions, actual facial animation and
   speech; t-069/t-070 consume approved player bases in existing profile,
   wardrobe, mirror, peers and cross-device saves. No duplicate rig system,
   profile DB, catalog or job queue. Test flat and physical Quest separately.

## Review / stop rules
Inspect actual front/side/back/head close-ups and motion previews, compare
silhouette and face readability at room distance, ensure Sabrina's freckles
survive texture/LOD, check sisters are recognizable and distinct, include body
diversity, score style coherence, shape appeal, texture accuracy, anatomy,
deformation and performance. Reject distorted joints, disembodied limbs,
clipping clothing and generically mass-produced faces. Review candidate
art before premium rerolls and approval through existing catalog. No automatic
public publication or production deployment. Record exactly what was generated,
inspected, approved, rigged, imported and measured; never claim completion
from placeholder or synthetic test alone.
