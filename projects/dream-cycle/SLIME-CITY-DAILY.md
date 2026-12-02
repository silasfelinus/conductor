# Daily Slime City creative resources

Owner direction: 2026-12-01 PT. Coordination: dream-cycle/t-042–t-044. Runtime: Kind Robots. This replaces neither the read-only morning journal nor Slime City's current game roadmap.

## Daily deliverable

Each Pacific date produces exactly four original, privately persisted catalog candidates:

| Kind Robots resource | Count | Creative content |
| --- | ---: | --- |
| Location | 1 | Named place, district or independent corner of the city, visual prompt, evocative details and an unusual reason to visit. |
| Character | 2 | Distinct named inhabitants, visual designs, personalities, motivations, roles, speech patterns and hooks for an original card or redesign. |
| ITEM Reward | 1 | Named physical object, strange purpose, story hook and visual prompt; not a grant, inventory reward or CCG card. |

Use the existing resource models, Facets and durable ArtJob delivery, with Slime City project attribution and stable date/slot identity. Avoid repeating prior designs; use the city's six crews, Meat economy, neighborhoods and gutterglam visual language (punk, glam, grunge, mutant biotech, dark carnival, occult commerce, grime and neon). Characters may be civilians, mercenaries or crew-affiliated. Keep original ideas rather than retreading existing cards. Art is part of the candidate, not evidence of automatic game inclusion. Prefer existing registered Slime City generation presets and original art. Report exact IDs, job states and verified image URLs; never describe queued art as delivered.

## Radio and song pitches

Each batch also includes one short sample scene prompt featuring one or both of the two new characters, with a suggested existing station, format, premise, dialogue/voice direction and a comic or uncanny payoff. Options can range from news and call-ins to commercials, interviews, public service announcements and skits. Include a separate original song pitch (station, fictional performer, title, genre, lyrical premise and musical direction). Real artists may be editorial vibe references only, never generation prompts.

These are proposals, not pre-rendered audio. The admin review shows the four real resources and their art/status, scene and song pitches. Each pitch has its own optional comment field and explicit **Approve radio bit** or **Approve new song** button. Approve with blank comments is valid; comments steer the selected creation. Reuse the existing radio studio at /admin/slime-city-radio, SlimeRadioEntry/SlimeRadioAudio, standing voice-card mechanism, original script/lyrics editors and existing audio jobs. The approval creates an editable private radio entry and initiates the appropriate existing authorized generation path; never imply a rendered file exists until verified. Persist approval, comments, entry and job IDs. Neither button approves the other pitch. No auto-publication or automatic playlist inclusion. No new paid provider or billing authorization is implied; follow existing authorized render/provider limits.

## Execution and safety

- Reuse the single resource writer and its transactional/idempotent design where practical; extend it narrowly to validate a distinct four-resource Slime City batch. Do not resurrect earlier six-, ten- or fourteen-resource schedules, attach these candidates to a random Dream or create a second competing writer for the same batch.
- Stable project/date/slot keys prevent duplicates on replay or retry. Persist IDs before dependent operations; recover missing art and radio work on the same identity. Historical content is retained.
- Kind Robots is the source of truth for actual resource, review and radio state; Conductor owns only direction, coordination and delivery receipts. No new schema by default; any required additive migration must follow Kind Robots database safeguards and existing authority.
- Admin/owner-only review and writes: no unauthenticated GET side effects, no trust in client-supplied owner or approval state, and enforce one approval per pitch/dated identity even under concurrent requests. Reuse existing authenticated review routes or signed review flow with explicit confirmation as appropriate. No secrets in URLs/logs.
- Schedule exactly one independent creative batch per Pacific day, using no-cost agent authoring and existing authorized art infrastructure. A separate private review surface (or private review link) is the delivery, not another section of the Daily Dream Journal. Prefer preparing art ahead of review when possible. Missing credentials or render failures are reported honestly; no silent duplicate/backfill.
- None of these resources automatically becomes a card, a redesign, a public story, a game reward or a canonical game change. Editorial adoption is a separate explicit decision. No changes to account economy, production deployment process or publication.
- Acceptance: exact 1+2+1 live private records for one date and project; source IDs and delivered art verified; real pitches, approval with and without comments and separate scene/song actions covered by tests; retry/concurrent approval does not duplicate records or jobs; correct admin access; first scheduled run evidenced. Keep pending work open if live proof is missing.
