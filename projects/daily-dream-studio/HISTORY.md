# daily-dream-studio — task history archive

Full `note:` prose for completed daily-dream-studio tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Audit existing catalog, archive, permissions, queue and writer contracts

<!-- note:begin t-001 -->
Map actual models, API, resource picker, existing daily archive and randomizer object pools, reactions, image sets, agent/local TextJobs and scheduling. Document reuse and migration boundaries, explicit maturity/ACL and ownership tests. Refs kind_robots#7096; no production writes.

Source audit complete; contract map covers catalog, compact prompts, archive, Family and maturity policy, reactions, ArtJob attachment, legacy writer and pending TextJob integration. Implementation document will be PR-backed; no production writes.

Merged Conductor #8657 (23bc0bc05bf0cb4e218a2fcf7b10e11c8414931d); all 17 latest-head checks and 3 workflows successful. CONTRACT-AUDIT.md maps existing source contracts, constraints and tests; no production writes. Unlock compact prompt and durable request tasks.
<!-- note:end t-001 -->

## t-002 — Add compact reusable visual prompts and safe migration/backfill

<!-- note:begin t-002 -->
Add nullable compact prompt fields to supported models only; preserve full prompts, use bounded safe backfill with dry-run, validation and editor support; schema compatibility and tests.

Partial implementation: additive seven-model compactArtPrompt migration, validated owner/admin update endpoint, pure contract tests and conservative bounded dry-run character backfill. Shared editor UI and full integration still required; return to ready after merge, not done.

Kind Robots #7112 merged at d999d1374c2069ea7246f17f92a87d8902103198; latest head 843aed4e229e1e185a7ca0af6f0f1a9849007cdb passed TypeScript, formatting, contracts, disposable MariaDB migration replay and production image build. Seven nullable compact prompt columns, owner/admin validated endpoint, shared editor/store and bounded dry-run character backfill shipped; other legacy records remain nullable pending curated identity, with safe fallback in t-003. No production backfill or deployment verified.
<!-- note:end t-002 -->

## t-004 — Implement durable member request, output, pitch and batch state

<!-- note:begin t-004 -->
Add data-preserving runtime models/API with Family authorization, private/non-mature defaults, per-output constraints, selected pitches and request revisions, idempotent state transitions, cancellation and owner controls; no parallel coordination ledger.

Partial slice: additive persistent request draft model, versioned input with stable output keys and shared/per-output Facet IDs, explicit provider/pitch count, private/non-mature defaults, owner-only Family/admin create/list/edit/cancel routes and atomic revision checking. Prisma generation and CI pending. Pitch/batch state, reference validation, composer wiring and execution remain. Return to ready after merge.

Kind Robots #7140 merged at 09:37 UTC (19f49c953b49cd65225b8071d2b869cfd4b60cae); 23 checks passed and autofix skipped on head 22db9b1f. Additive request drafts, generated client and composer/store wiring landed. Pitch/batch state and fixed/random reference validation remain; not done. No production schema or device verification.

Partial slice on worker/daily-dream-studio-t004-1100-6a1f92c8 (e973dce4). Persist shared and per-output fixed/random catalog descriptors in compatible request input; validate eligible fixed IDs and nonempty random kinds, including Dream Vibe/Location subtypes, public-only references and Facets for public intent, and maturity. Preserve draft edits and old idempotency; add contract tests. No schema change. Pitch/batch state, actual sampling and execution remain; return to ready after merge.

Kind Robots #7160 merged as f0f0ca6b (fixed/random request reference descriptors; latest head 6905653b had every check green before merge). Remaining t-004 scope implemented in Kind Robots #7165 (branch claude/inspiring-pascal-59j219, head ff2c3abb): single request/output lifecycle state machine (draft, queued, pitching, awaiting selection, queued for creation, materializing, rendering, delivered; direct path skips pitch states; distinct failed/cancelled), additive migration for DailyDreamOutput, DailyDreamPitch and submittedAt, owner submit that revalidates and freezes the draft, in-flight-aware cancellation, and owner-only pitch selection with optional comment, compare-and-set revisions and a request row lock. Local contract tests and full vue-tsc pass; CI pending. No production migration, database or device verification. Close t-004 as done once #7165 merges green; reorder stays in t-009, pitch writing and regenerate/defer in t-006.

Reviewer merged kind_robots#7165 (squash 9995dea) after all 23 latest-head checks completed green (Publish Production Container passed on rerun attempt 2). With #7140 and #7160 this completes t-004 scope: request/output lifecycle state machine, additive DailyDreamOutput/DailyDreamPitch/submittedAt migration (no drops or modifies), owner submit that revalidates and freezes the draft, selected pitches and revisions, idempotent transitions, cancellation and owner controls under Family auth with private/non-mature defaults. Processing (t-005), review UI (t-008/t-009) and pitch writing (t-006) remain in their own tasks.
<!-- note:end t-004 -->

## t-005 — Implement fair daily queue and explicit text-provider routing

<!-- note:begin t-005 -->
Pacific-day schedule and ETA, per-user ordering, bounded capacity, idempotent claims/leases and retries; agent and local TextJob adapters, structured validation, no automatic paid fallback, unavailable provider state and GPU arbitration.

Kind Robots #7172 is open for review with the queue and lease implementation. Latest head 0a5e03a5 has passed TypeScript and migration replay; contract shards and production image checks are pending. No production operations performed.

Kind Robots #7172 merged at 3439996e884d07a8191a730d8cf2cbce6b9b2b63. Verified head 0a5e03a5: 23 successful checks, one skipped, including all contract shards, TypeScript, MariaDB replay and production image build. Queue and worker lease boundary landed; no production operations performed. Canonical TextJob remains a future adapter integration.
<!-- note:end t-005 -->

## t-003 — Share compact resource prompt composition with existing art generator

<!-- note:begin t-003 -->
Use a shared resolver for fixed Add Resource and randomizer object references; safe fallback, deduplication, engine-aware conservative budget, provenance, ACL/maturity, tests; no full long prompt fallback.

Partial slice: shared compact reference clause resolver, random object/Facet pools and fixed Facet composer, conservative aggregate budgets, source/maturity preservation and contract tests. Fixed non-Facet catalog selector and server provenance remain; return to ready after merge unless full scope completed.

Kind Robots #7131 merged (0ed074fd5f5ddc34cba8f6411c4edbd0554733f1); all 17 latest-head checks completed successfully or skipped. Compact random objects and fixed/random Facets shipped. Remaining: fixed non-Facet selector and server-authorized references/provenance, combined budget. No production verification.

Partial implementation on worker/daily-dream-studio-t003-0943-5d3e7b92 (6774468d). Exact fixed public non-mature catalog IDs resolve in existing batch planner alongside random references and share the occurrence budget. Invalid or unavailable fixed IDs fail closed. Added parser and batch contract tests. Remaining graphical picker, enqueue-time authorized durable provenance, private/mature references and combined Facet budget; return to ready after merge.

Kind Robots #7153 merged (644894e0d805feb7ee56cd9fa569be6cfd7ea721); 14 checks passed and autofix skipped on ae952e32. Branch absent after merge. Fixed public safe reference tokens shipped; graphical picker, enqueue provenance, privacy and combined budget still outstanding.

Partial implementation on worker/daily-dream-studio-t003-1104-83d20c5a (4c83d69f). Searchable art-first public-safe fixed resource picker in the generator, guarded primary image URLs, paginated compact reference preview, fixed ID token insertion, common visibility predicate with planner and regression contracts. No production or device verification. Enqueue-time provenance, private/mature reference support and combined fixed-Facet budget remain; return to ready after merge.

Reviewer merged kind_robots#7161 (squash 73603f6) after all latest-head checks completed green: searchable, paginated fixed resource picker in the art generator batch panel, exposing only active public non-mature catalog entries and image IDs, sharing the batch planner's visibility predicate. Partial t-003 scope remains per the PR; no live visual verification was claimed.

Partial t-003 implementation on Kind Robots worker/daily-dream-studio-t003-225242-93a7 (8eaeb994): allocate a single engine-specific compact reference budget across rolled/fixed placeholders and selected Facets, carry the remaining Facet budget through enqueue and selection updates, and extend compact prompt regression contracts. CI pending; no local checkout, database or live verification. Enqueue-time authorized provenance and private/mature fixed reference support remain; return to ready after merge.

silasfelinus/kind_robots#7176 merged as 8a76003021fd35da9059001b7e540b2df9428b08. The shared compact reference and Facet budget merged after green CI. Durable reference provenance and private or mature fixed reference support remain.

Partial t-003 on Kind Robots worker/daily-dream-studio-t003-provenance-d8c4 (dfb0cca4): carry reference IDs and template from batch planning, re-resolve current authorized pools at enqueue, reconstruct canonical prompt, recompute combined budget, verify rolled LoRAs attached, force private output for private picks, persist server-derived ArtJob provenance. Fixed typed tokens now honor current ACL and maturity; graphical picker remains public-safe. CI pending. Remaining scoped graphical picker, actual checkpoint family verification and integration/security coverage. Return to ready after merge.

silasfelinus/kind_robots#7185 merged as 26b496fd53b8154a4875c2f9a471e64726b8c7e2. Enqueue-time validation and persisted randomized art references merged after fourteen green workflows. Scoped gallery and integration verification remain.

Kind Robots worker/daily-dream-studio-t003-gallery-e6a1 (7387c47b): shared object ACL predicate for fixed/random pools and scoped graphical picker, explicit authorized private/mature scope, safe thumbnail withholding, synchronous viewer-change cache and batch invalidation; server-resolved actual named checkpoint family at planning/enqueue, conservative unknown checkpoint budget, replay rejects family mismatch. Tests added. CI pending, no live visual or integration verification; review remaining acceptance and fixed-Facet privacy/consent before done.

Kind Robots #7187 merged as 3d08b6fb704fcb4220d7a330e52d7c0203df5196; latest head bdaace607d19131cd308adf14727220070df96e6 passed TypeScript and all contract shards. Scoped gallery and checkpoint budget landed. Fixed-Facet privacy and integration contract acceptance remain.

Kind Robots worker/daily-dream-studio-t003-facets-94bc (2389d03c): resolve fixed Facets as original ArtJob owner with current roles and maturity opt-in, preserve reference visibility taint and compact budget on edit/re-enqueue, omit restricted thumbnail paths and add pure privacy contracts. CI pending; prior random reference revocation across retry and live integration verification not claimed. Review remaining acceptance before done.

silasfelinus/kind_robots#7189 merged as 34d2ac3da02d83b136c12a4b2cb02211fa0eada4. Fixed Facet privacy and compact budgets passed all fifteen workflows. Random-reference revocation on retry and live integration remain unverified.

Partial slice on Kind Robots branch worker/daily-dream-studio-t003-retry-fb9e62, commit a7966f91e460f2f40b23899ccf70158848cd505b. Revalidate server-stored random picks against original owner access and maturity at relay claim, including retry claims; reject changed or missing sources and preserve visibility restrictions. Added pure matching regression and claim contract assertion. CI pending; live integration remains. Return to ready after green merge, not done.

Kind Robots #7194 merged as 13c45038fc5123534488a812d4cf1b0e6d7a4d8c after all fourteen workflows passed. Randomized reference revalidation at relay claim is in main. Live ACL and retry integration verification remains.

Kind Robots worker/daily-dream-studio-t003-integration-4c7e19 (f14dd84b). Shared executable claim validation contract for stored random picks and fixed Facets, re-resolving original owner ACL and current compact clauses at every relay claim. Missing, revoked and changed sources fail closed; transient catalog errors leave the job claimable. Adversarial DB-free tests exercise the exact shared validator. All software scope delivered subject to CI; live database, actual render and cross-device acceptance remain under t-013. Close t-003 after green merge if contract verification succeeds.

Kind Robots #7210 merged as 2eeab6d93650e1a924d79408550afb1762ff20cc. The original-owner reference validator and claim wiring passed all fourteen workflows. Live DB, render and device acceptance remain tracked under t-013.
<!-- note:end t-003 -->

## t-010 — Implement durable art-set planning and resource image-set attachment

<!-- note:begin t-010 -->
Compatible checkpoint, theme/style, fixed or random eligible resources, seeded variation provenance, 10/50 examples through bounded chunks (existing cap 25), per-image ArtJobs, retries/partial success and authorized image set append without replacing primary art.

Partial t-010 on Kind Robots worker/daily-dream-studio-t010-plan-73c8e1 (f63899c7). Additive owner-scoped ArtSet plan storage, Family-only idempotent plan API, existing catalog pools and compatible checkpoint authority, compact Facets, deterministic 10/50 image plans with globally distinct seeds and bounded chunks of 25. Tests cover deterministic sampling, visibility, bounds and no enqueue side effects. Exact stored-reference read/dispatch revalidation, per-image ArtJob receipts, location-specific selection and image-set attachment remain. No migration run or production generation. Return to ready after green merge.

Kind Robots #7219 merged as 35715ba9f7b7e1e9b98681341120f5609b3aa340; all 17 latest-head workflows passed, including regenerated client. Durable plan storage delivered; dispatch, attachment, and exact replay remain.

Partial t-010 on Kind Robots worker/daily-dream-studio-t010-dispatch-5df721 (f1d2faf0). Canonical art enqueue accepts only owner-scoped set ID, image ordinal and explicit retry receipt. Revalidates checkpoint, frozen random IDs/clauses/visibility, fixed Facets and composed prompt; parent-row transaction lock deduplicates concurrent per-image dispatch and stale retry replay. Reserved request namespace, existing free-generation gate, status-only owner receipt endpoint. Executable receipt contracts added. No live render or production mutation. Resource image-set attachment, location-specific selection, preview and live concurrent DB acceptance remain. Return to ready after green merge.

Kind Robots #7228 merged as e038935062ef77bcbdc96a4a521edf6ebe7ccf81 after all 16 latest-head workflows passed. Durable per-image dispatch, replay checks and receipts delivered. Resource image-set attachment, location-specific selection, authorized preview and live concurrency acceptance remain.

Partial t-010 on Kind Robots #7232, 5ce28eea. Owner-only append of explicit completed ordinals to existing catalog galleries and eligible collections, with exact visibility/maturity matching, latest ArtJob receipt validation, idempotent joins, serializable transaction and no primary-art changes. Fixed and random object:location use actual LOCATION Dream rows under existing ACL and replay guards; bare location remains a Facet alias. Pure attachment and 50-location sampling contracts included. No live production changes. Authorized plan preview and live concurrent DB acceptance remain.

Kind Robots #7232 merged as 5c74b00647d59ab39497d4156294cc000c9bcda2; all 11 latest-head application workflows passed, plus branch janitor. Durable 10/50 plans, bounded preview, exact resource/Facet replay, per-image dispatch and retry, explicit location selection and idempotent owner-scoped gallery append delivered. Live database concurrency and rendering acceptance remain in t-013; no production generation invoked.
<!-- note:end t-010 -->

## t-006 — Generate text-only pitches and persist selection/comments

<!-- note:begin t-006 -->
N concepts per resource, shared and per-output Facets and fixed/random references; pitch review with selected alternatives, optional comments, regenerate/defer and direct bypass; no catalog records or ArtJobs at pitch stage.

Partial implementation on Kind Robots worker/daily-dream-studio-t006-225703-5e8b (408f8b7b): worker-only transactional pitch completion with live-lease CAS, assertDailyDreamLease, exact normalized output cardinality, next-round rows and replay receipt; owner regenerate/defer, persisted history/comments, store actions and documented agent/local pull protocol. Tests extended for CI; no local checkout or live execution. Keep Submit hidden until owner-scoped resolved Facet/reference context and actual worker execution are verified. Return to ready after merge, not done.

silasfelinus/kind_robots#7177 merged as 532a64c1721dddde16b9568738bd2b1b74cb0558. Leased pitch completion, owner review and worker protocol merged after eleven green workflows. Resolved reference context, durable random selection and worker execution remain.

Partial t-006 on Kind Robots worker/daily-dream-studio-t006-context-c5e2 (2956b27a): resolve Facets/references against current owner access at claim, persist stable random IDs with lease CAS in existing JSON, fail closed on revoked selections, hide server metadata from owner API, and prohibit external-model disclosure in worker context. Regression tests added. No live execution, no schema migration. Actual trusted agent/local worker implementation and verification remain; return to ready after merge.

silasfelinus/kind_robots#7182 merged as e703d06320b19e879d34d21c466cf3441afaa20d. Owner-scoped context resolution and pinned random references passed all eleven workflows. Trusted agent and local execution adapters remain.

Partial t-006 on Kind Robots worker/daily-dream-studio-t006-execution-f4c8 (a593f375): bounded per-output prompt, stable request/output/round/content idempotency, canonical local TextJob enqueue/reconciliation under owner ID, strict aggregate completion, bounded terminal retry slots, lease-checked trusted agent callback and mock contracts. No activation, no new scheduler or provider call. Shared GPU scheduler and queued TextJob ACL revalidation/cancellation integration plus actual trusted agent/local execution remain. Return to ready after merge.

silasfelinus/kind_robots#7184 merged as f53165f3179f20b50a874af2fcba99cbc0926db4. The canonical TextJob and trusted agent adapters merged after nine green workflows. Scheduler integration, stale job handling and authorized live verification remain.

Partial t-006 on Kind Robots worker/daily-dream-studio-t006-claimguard-46d8aa (68d66cfa). Gate reserved Dream pitch TextJob claims on current owner, local route, output round, live parent lease, current reference/Facet ACL, exact reconstructed prompt and parent revision. Obsolete jobs cancel with redacted reason; temporary lease loss defers without attempts. Added pure key, payload and parent-state regressions. Shared scheduler execution, active-job revocation and live verification remain. Return to ready after green merge.

silasfelinus/kind_robots#7201 merged as 326c066f64872ae533897dc2ef6b3dd21bb1ec47. The local pitch claim guard passed all nine workflows. Shared scheduler execution, active-job revocation and authorized integration verification remain.

Partial t-006 on Kind Robots worker/daily-dream-studio-t006-relay-9a3c7b (f35c8132). Server-key-only opt-in local pitch reconciliation API; receipt replay, provider-specific completion, active TextJob heartbeat and completion revocation, claim eligibility CAS and deferred-job backoff. Existing shared scheduler must call the route after verified deployment opt-in; no live worker activation, GPU access, or generation. Regression assertions added. Scheduler integration and live execution remain; return to ready after green merge.

Kind Robots #7204 merged as d024e46f6f5bca375368b1d7e71fcc41972978a8. The opt-in local pitch reconciliation and active-job revocation passed all eleven workflows. Verified scheduler integration remains.

Partial t-006 on Kind Robots worker/daily-dream-studio-t006-scheduler-9b46fa (2fa05d24). Server-key-only opt-in local scheduler tick resumes current parent lease or claims fair queued pitch work, verifies installed default Ollama model, renews lease and reconciles durable TextJobs. Redacted status response and retry handling; correct incompatible 4096 token request to 2048. Capability and wiring tests added. Shared scheduler transport call and trusted agent live execution remain. No GPU activation or production inference. Return to ready after green merge.

Kind Robots #7221 merged as b49d08a946ba1891919e94cbde2a1b8b9bd0c8f5 with all 12 workflows green; Conductor #8757 merged as 2970baa77fad7e0c8792edfb82de38e9d62e0b8e with all four workflows green. Local scheduler API and relay integration delivered. Trusted agent worker invocation and live acceptance remain; no host activation.

Kind Robots #7238 (fdc91695) delivers minimal trusted agent lease receipts, owner-scoped plan retrieval and renewal, exact content-addressed plan keys, provider authentication and revision-checked atomic pitch completion with replay. Documented session-driven worker execution; no external model disclosure or implicit paid fallback. CI pending. Live authorized agent/local execution belongs in t-013; no production changes. Close only after latest-head green merge and verification of software scope.

Kind Robots #7238 merged as da51f9ab4440ff5a7f8c4acef156f61d12bc876e; all 11 application workflows and branch janitor passed. Trusted agent plan/lease/completion protocol and existing local scheduler adapter delivered; selection, regenerate and defer state already on main. Actual trusted agent and local GPU inference remain t-013 acceptance. No paid fallback or live activation.
<!-- note:end t-006 -->

## t-008 — Build Projects Studio shell, archive and art-forward request composer

<!-- note:begin t-008 -->
Reuse existing archive and gallery components; one conductorSlug and Projects placement, tabs, own queue and shared view; output and reference cards, effective facet preview, provider/pitch/visibility/maturity controls, original art, responsive shell.

Independent composer slice while t-003 and t-006 are in CI: add selectable fixed and random references, effective Facet preview, and bounded catalog gallery using existing authorized contracts. Keep Submit hidden.

Partial composer slice on Kind Robots worker/daily-dream-studio-t008-231529-b78e (ddd265d3): shared and per-output fixed/random resource gallery across eight kinds, Family-scoped catalog search using draft ACL/maturity policy, public safe thumbnails, scope/count limits, effective Facet preview, no artwork request or Submit from draft composer. Contract coverage added. CI and device visual verification pending; shared request view and original per-output art remain. Return to ready after merge, not done.

silasfelinus/kind_robots#7179 merged as cc255471677dfe82a3607fa1916b968938f254df. The scoped resource gallery and effective Facet preview merged after eleven green workflows. Remaining draft persistence and preview verification stay open.

Partial slice on Kind Robots worker/daily-dream-studio-t008-7e3b19 (2f584d0c): rename visible workshop to Dream Studio, dedicated raster header wordmark, correct tutorial draft persistence, show returned queue schedule and clear draft state on Family access loss. Stable slug, route and API retained. Regression assertions added; live UI, shared request view and original per-output art remain. Return to ready after merge.

Kind Robots #7192 merged as 2712fa47f0b96a88a4e51c02d01435521728be7f. All eleven latest-head workflows and branch janitor passed. Dream Studio branding, upcoming schedule details, corrected tutorial and access revocation landed. Shared request view, output artwork and device verification remain.

Partial t-008 on Kind Robots worker/daily-dream-studio-t008-shared-39c2ab (20ed9d28). Family-scoped Shared tab with paginated submitted public request summaries, server-side maturity filter, explicit safe DTO, and synchronous viewer cache invalidation. No draft, private prompt, pitch, owner comment or lease disclosure. Added regression assertions. CI, device verification and original per-output artwork remain; return to ready after merge.

silasfelinus/kind_robots#7199 merged as ceac54709278aea56aa87d8d757b5bc3f5f8bb4d. The Family workshop shared request summaries passed all twelve workflows. Original output artwork and device preview verification remain.

Partial t-008 on Conductor worker/daily-dream-studio-t008-art-0fae32 (b12d4d6d). Five distinct Krea 2 private, non-mature original output-card art candidates for Dream Vibe, Location, Character, Reward and Scenario; stable seeds, 1024x512 format, auto_submit via existing durable ledger sweep. No ArtJob IDs yet; visual review, authorized delivery, UI wiring and device verification remain. Return to ready after green merge.

Reviewer merged silasfelinus/conductor#8739 as 7de0b7d5c845a1a348ad73d14be27fb9b3129ec0 after all seventeen latest-head checks passed. Five private Krea 2 output-card art candidates are queued through the durable ledger sweep. ArtJob receipts, visual review, authorized delivery, UI wiring and device verification remain; partial, returned to ready.

Kind Robots worker/daily-dream-studio-t008-cards-6f52a9 a59c735f wires the five DONE commissioned output-card ArtJob/ArtImage pairs into Family-only composer card delivery, exact receipt checks, explicit non-mature active private source, no general private image lookup or visibility mutation, no-store WebP and resilient visual fallback. Tests cover wrong receipt, revoked image state and route shape. Source image bytes and device preview not accessible in this connector session; retain visual verification for t-013 rather than claiming it occurred. CI pending.

Kind Robots #7240 merged as 7c47a908739beaca0f05e28cbb9989172ca78a05; all 11 application workflows passed. Five original commissioned output cards wired to Family-only delivery. Source-byte/visual proof still missing (ledger explicitly requires visual review); path-only rows currently fall back. Verify delivery and responsive UI before closure. No public visibility mutation.

Kind Robots worker/daily-dream-studio-t008-media-4e5b9a (3399eab1) handles both inline and offloaded commissioned image bytes with exact existing receipt/role checks, root-confined bounded file reads, and post-read visibility CAS. Art-led add-output choices, bounded viewport and persistent save controls. Filesystem escape and missing-media tests added. Actual production bytes and device rendering not verified; retain t-013 acceptance. No production writes or public visibility changes.

Kind Robots #7246 merged as a005f14669b9dfb6587173d0ec31927760ed6fc3; all eleven application workflows and janitor passed. Original art, private offload-aware delivery, responsive bounded composer and persistent save controls implemented. All five art receipts DONE. Actual private source-byte and cross-device visual acceptance not verified; explicitly retain these in t-013, with existing fallback. Software implementation complete.
<!-- note:end t-008 -->

## t-007 — Materialize selected or direct linked catalog resources and enqueue art

<!-- note:begin t-007 -->
Canonical transactional writer/API supports variable bundles under new or existing vibes, real relations and Facets, request/output idempotency keys, selected text/comments, privacy/maturity and art receipts. Preserve legacy records; do not reactivate legacy cron.

Partial t-007 on Kind Robots worker/daily-dream-studio-t007-writer-62e1c7 (269c6f2b). Validated selected/direct creation plan binds current owner context, exact selected round, comments and Facets, structured text and compact art. Transactional variable-bundle writer creates all five catalog kinds with real Facet and owned-vibe relations, stable slugs, lease/revision CAS and required matching ArtJob receipts before commit. Existing mismatched/cross-owner vibes are inspiration only. Art-workflow enqueue adapter, worker completion endpoints and delivery reconciliation still required; no live generation or production writes. Return to ready after green merge.

Kind Robots #7243 merged as 5784cf78147538538ac5e588cef3243ff5049ae3; all 15 application workflows plus janitor passed. Variable transactional writer and local Krea2 art adapter, receipt identity and current-owner context claim guard delivered. Delivery reconciliation and creation worker completion routes remain. No live generation.

Partial t-007, Kind Robots worker/daily-dream-studio-t007-delivery-7c3b92 aa1e6e3f. Post-completion callback and owner-scoped reconcile endpoint check frozen receipt, current catalog scope and exact destination, attach through existing entity art completion path without overwriting an intervening primary. Parent settles only after all outputs settle; explicit failed render retry resets existing receipt without recreating resources, preserves successful siblings, and rejects generic reenqueue override. Regression tests included; CI and live DB acceptance pending. Agent/local creation completion routes remain disabled until wired. No live generation or production writes.

Kind Robots #7254 merged as 1fc2b162c789aeaf4691211afed54e93f45aa125; all 13 application workflows and branch janitor passed. Owner-scoped delivery reconciliation, exact receipt/target validation, append-safe attachment and render retry are on main. Creation worker routes and provider completion remain; return to ready.

Partial t-007 on Kind Robots worker/daily-dream-studio-t007-worker-2e9c71 (52fcbd66). Trusted admin agent creation claims, lease-bound current-owner plan with exact content key, strict completion input and provider-bound transactional materializer/replay. No external provider or generation invoked. Local creation claims still disabled pending local TextJob adapter and claim guard. CI and actual live acceptance pending; return to ready after green merge.

Trusted agent creation worker #7262 merged, all 11 application workflows and janitor passed. Local TextJob creation adapter and scheduler still needed. Merge 61aed77d32698124ac5ab756b07b516a03037b1f. No live production acceptance.

Kind Robots worker/daily-dream-studio-t007-local-59a7cb (259decec) connects local creation to the existing opt-in shared scheduler poll. One private content-addressed Ollama TextJob per output, bounded retry slots, current original-owner reference/lease/model/prompt validation at claim, heartbeat and completion, full-bundle JSON validation and canonical atomic materializer. Existing agent creation and art delivery paths unchanged. No new queue, paid fallback or live inference. CI pending. After green merge, software t-007 is complete; live provider/DB/media acceptance remains t-013.

PR #7268 merged f0c222bc4c0f2d7f6543198bdd8151e3cceeda2b; 11 application workflows and branch janitor green. Both provider adapters, variable-bundle writer, canonical local art queue, delivery reconciliation and retries on main. Live provider/database/media acceptance remains t-013.
<!-- note:end t-007 -->

## t-011 — Build Art Sets console and live delivery progress

<!-- note:begin t-011 -->
Art-first plan preview, count/variation/checkpoint, resource gallery, progress, cancellation, per-image retry and attachments; private/mature enforcement and standalone sets.

Partial t-011 on Kind Robots worker/daily-dream-studio-t011-console-b3c7af (5e670228). Replaces Art Sets placeholder with owner-scoped saved plan directory, fixed resource gallery and random resource tokens, engine/checkpoint ID, Facets, seed and 1–50 count, immutable paginated preview, receipt progress, bounded sequential per-page dispatch, individual retry, stop remaining submissions and synchronous account invalidation. No production ArtJobs submitted. CI pending; remaining actual image previews, gallery attachment, checkpoint picker, job cancellation and device acceptance. Return to ready after green merge.

PR #7270 merged 20d3ed543860908b1c31ed5d5e00910685f0bc2f; 11 application workflows and branch janitor green. Durable plan directory, preview and rendering console delivered. Gallery attachment controls, render thumbnails, checkpoint picker and job cancellation remain.

Kind Robots worker/daily-dream-studio-t011-deliver-e81a42 (d4b1f2b9). Adds owner-scoped completed render thumbnails with exact receipt and current maturity/visibility checks, confined offloaded media reads, compatible catalog checkpoint picker, pending-only owner cancellation CAS, and selected completed-image append to owned matching-scope resource gallery by type/ID. Primary art preserved. Contract tests added. CI pending; live device and media verification remains t-013. Destination picker currently uses resource IDs; improve with named owner gallery picker if needed before closing.

Kind Robots #7277 merged 367b06bc00ba601517e7e872a8bffe10bbf63fe6; all 11 application workflows and janitor passed. Completed render thumbnails, checkpoint picker, pending cancellation, named owner-only gallery chooser and append controls implemented. Live image and device acceptance remain t-013.
<!-- note:end t-011 -->

## t-012 — Integrate completed creations into dated archive and next creation digest

<!-- note:begin t-012 -->
Single authorized completion feed and exact Pacific-day attribution, report each creation once, link delivered art and real entity IDs; preserve historical archive, journal report-only behavior and independent Slime City lane; no generation in digest.

Partial t-012 on Kind Robots worker/daily-dream-studio-t012-feed-2c8a65 (1e17cb90). Owner-scoped read-only catalog delivery feed using exact Pacific civil-day boundaries, stable output identity, bounded cursor, current owner/visibility/maturity and exact completed-art provenance checks. Successful siblings included independently; no generation, journal modification or cross-owner access. DST and receipt mismatch contracts included. Remaining Art Set completion rows and archive/next-creation digest consumers; return to ready after green merge.

PR #7274 merged; 11 application workflows and branch janitor passed. Owner-only Pacific-day catalog completion feed delivered. Art Set completion and archive/digest consumers remain. Merge 4050c41b236ebed0c90f71af4e7929738507a939. No live acceptance.

Kind Robots worker/daily-dream-studio-t012-archive-47c9b2 (e6bbb135). Dated owner-only creation digest consumes catalog and standalone Art Set completion receipts, preserves historical archive, defaults to prior Pacific day, deduplicates stable keys and supports paginated date navigation. Scoped private thumbnail route checks catalog receipt and confined file bytes. Art Sets use ArtImage creation instant plus exact latest DONE receipt. No journal, email, generation or production mutation. CI pending. External digest consumer if required and live acceptance remain; previous-day in-app digest delivered.

Kind Robots #7283 merged 3197d56f7ecf1ae89b2a48d6d519c78100619d19; all 11 application workflows and branch janitor passed. Dated in-app next creation digest and archive integrate delivered catalog and Art Set receipts with exact owner media guard and stable keys. Historical archive preserved; no morning journal changes. External delivery not activated; live acceptance remains t-013.
<!-- note:end t-012 -->

## t-009 — Build queue management, pitch review and social interactions

<!-- note:begin t-009 -->
Upcoming dates, status, edit/reorder/cancel own queued items, choose/refine pitches, retry/defer, shared comments/reactions/vote with server authorization and privacy; no community auto-selection.

Partial t-009 on Kind Robots worker/daily-dream-studio-t009-queue-9d3c82 (aa18e4b1). Replaces pitch review placeholder with current-round concepts, optional private refinement, owner selection and regenerate/defer. Upcoming cards expose lifecycle-gated cancel, retry and reroute. Member-list no-store and synchronous viewer cache invalidation. Contract tests included. Submit remains gated until local creation adapter; queue reorder, shared comments/reactions and live UI acceptance remain. Return to ready after green merge.

Pitch review and owner queue controls #7264 merged, all 11 application workflows and janitor passed. Queue reordering/editing, submission, social interactions and live verification remain. Merge e68751f88a5dbc6ad8ac8ea05e99873954e94768. No live production acceptance.

Partial t-009 on Kind Robots worker/daily-dream-studio-t009-submit-d9a4c1 (fa512ab6). Explicit saved-draft submission and save-and-submit, owner-only pre-first-claim queued direction/reference/provider/scope edits preserving output shape and pitch count, revision-checked same-owner/stage/provider two-row reorder transaction, account-epoch guards and regression contracts. Both creation providers are implemented on main; no production generation invoked. Social comments/reactions/votes and live device acceptance remain. Return to ready after green merge.

PR #7273 merged; 11 application workflows and branch janitor passed. Submission, pre-first-claim edit and atomic queue reorder delivered. Social interactions remain. Merge f6c239dcf598e58225fa02e53fb5de7e1ca84b51. No live acceptance.

Kind Robots worker/daily-dream-studio-t009-social-8f43d2 (4911cc7d). Additive schema for separate request-level single changeable vote/reaction and idempotent comments; public submitted Family/Admin workshop scope and maturity guard in serializable read/write transactions, active eligible author filter, no queue or pitch mutation. Lazy per-card UI with synchronous viewer invalidation and strict parser/count contracts. CI and live migration/device acceptance pending; no production operations. After green merge t-009 software scope complete; t-013 remains.

PR kind_robots#7286 merged as d883faf6a371e5e628cf6de02e5345839029efbf; final head 112bdadbb4657fc56065c017f2f38d6dbdd964cd verified 23 successful checks, one conditional autofix skipped, including TypeScript, four contract shards, MariaDB migration replay, production image build and branch prune. Shared votes, reactions and comments complete the implementation scope after #7264 and #7273. Schema-affecting additive migration; live deployment, schema and device acceptance remain t-013. No production mutations performed in this session.
<!-- note:end t-009 -->

## t-013 — Verify security, idempotency, migrations, delivery and cross-device UI

<!-- note:begin t-013 -->
Adversarial access/maturity leaks including media, random pools and digest; test pitch/direct, agent/local on available engine, crash/retry, batch 50, relations, art delivery final URLs, archive and desktop/tablet/phone; verify projection and handoff. No human verdict task.
kind_robots#7305 merged as 5e013188e3102a123f04232bc3bb4b2bb468cc72 after all 24 latest- head checks passed (TypeScript, four contract shards, MariaDB migration replay, production image). Playtest-readiness pass: Studio creations, including private and mature ones, reach the dated digest and archive for Family and admins with by/visibility credit and a guarded Family art route; mature still needs the viewer's own adult preference and CHILD never sees it. Per-pitch reactions, family pitch view, the single- screen art-first Studio (kr-panes, no nested scrolls) with a modal kr-gallery Resources picker, the Art Set console's Resources browser, and the agent text handoff (AGENT Todo plus scripts/dream_studio_agent.py). Additive migration 20261214210000_daily_dream_pitch_reactions. Verified locally on a throwaway MariaDB across admin, Family adult, Family child and visitor accounts: access and maturity leaks including media and digest, pitch and direct paths, agent claim/plan/complete, crash/retry backoff, random reference pool, batch-50 Art Set idempotency, relations, delivery reconcile, and 1440/768/390 layouts. Local engine (Ollama) not exercised; production deploy, live schema and live rendering acceptance remain owner-side playtest.
<!-- note:end t-013 -->

## t-014 — Resolve Mad Libs recipe ingredients independently per pitch

<!-- note:begin t-014 -->
Owner playtest feedback 2026-12-14 PT: five Character pitches combining random animal (Facet), literal "vampire hunter", two independently random genre Facets, and fixed anthropomorphic genre Facet. Existing v1 inputs have fixed facetIds and fixed/random catalog references deduplicated by mode/kind/id, and claim freezes one random ID per request slot; this cannot express repeatable random facet slots or per-pitch rolls. Extend the existing versioned request contract with ordered stable ingredient slots: literal bounded phrase, fixed facet/resource, random facet by actual category, random resource by catalog kind (optional existing eligible filters). Allow repeated same-category random slots; support shared and per-output ingredients and preserve old drafts and idempotency. Resolve programmatically under the original owner's ACL, maturity and visibility policy, before either agent or local text generation. Sample independently by output, pitch round, ordinal and slot; avoid duplicate picks within a pitch when the pool allows, report empty pools explicitly, and persist exact IDs/provenance on retry-safe snapshots. Fixed ingredients stay fixed. Keep resolved ingredients on selected pitch through materialization, facet linking and art prompt; direct requests resolve once per output, retry does not reroll, explicit regenerate starts a new round. Revalidate access at every execution stage. Reuse existing TextJob/ArtJob infrastructure, no new queue or external fallback. Test five-pitch example, repeated slots, old inputs, direct mode, stale leases, revoked access, selection and retry/regenerate semantics.

Kind Robots worker/daily-dream-studio-t014-89a4d6c2 at 3695211f01282b720da4e9de5dab619bd69009ce implements strict ordered ingredient slots, independently resolved per-output/round/ordinal selection snapshots, retry revalidation, fixed-ID preservation, resource/Facet owner-scoped catalog resolver, no-duplicate preference and direct-mode ordinal zero. Tests cover five vampire hunter pitches, repeated slots, fixed ingredients, pinned retry, regenerate, selected ordinal, revoked IDs, malformed snapshots and direct requests. Partial t-014: admission, durable request storage/claim CAS, agent/local planner and creation linkage remain; return ready after green merge. No public recipe inputs enabled yet, no production writes or schema changes.

Kind Robots PR #7420 merged at 61ce562b974b4365e51e7e5ae071956904c6e320; eight latest-head workflows succeeded. Return ready for integration with admission, durable roll storage and provider/creation planning. Kernel tests green; no live recipe inputs enabled yet.

Kind Robots worker/daily-dream-studio-t014-6c4e90bf at ba8e434073476b058ab2f484ce06c45ec5081dbb adds v2 recipe admission, private ordered roll snapshots in existing JSON, CAS-persisted claims, owner-scoped provider ordinal contexts, selected-roll creation and art context. Added compatibility and planner assertions; review/CI and live end-to-end checks outstanding. No schema changes. Current round pins retained; historical rounds are not yet exposed in UI. Do not close until tests pass and remaining acceptance evidence is assessed.

PRs #7420 and #7428 merged to Kind Robots main; latest #7428 head 84376c676fd1f38d0f4ed5fc4b09735b0b9da5fa, seven workflows successful including contract tests, TypeScript, formatting and architecture. Engine acceptance covered by regression contracts: ordered slots, independent ordinal resolution, pinned JSON with claim CAS, owner access, retry/regeneration, selection and creation/art propagation. Live provider/art execution and rendered user journey belong to existing t-016; composer/pitch display to t-015. No schema change.
<!-- note:end t-014 -->

## t-015 — Expose phrase and repeatable random ingredients in Studio composer

<!-- note:begin t-015 -->
Add compact Add Phrase, Add Random Facet (actual category picker, including animal and genre), Add Random Resource (catalog kind), fixed facet and fixed resource controls in the current shared/per-output ingredient composer. Each random slot is independently editable/removable and remains visibly random until execution. Permit multiple random genre slots without deduplicating them. Keep art-forward fixed resource picker, single screen layout and existing draft reopen/submit workflow. Show resolved ingredients on each pitch card and preserve selection/comment behavior; show clear empty-pool/invalid recipe errors. Test the exact five-character example through save, reopen and pitch review. Do not hardcode animal/genre values or invent new catalog categories.

Kind Robots worker/daily-dream-studio-t015-b85f7a21 at 24c7963ac33c50af7d7e6052238bff1b2ac6b67a implements shared/per-output focused recipe editor with repeatable random category/resource slots, literal phrases, fixed Facets/resources via existing pickers, independent slot keys/reorder/remove, v1-compatible draft reopen and v2 serialization, and owner-only current-round pitch ingredient labels revalidated against access policy. Contract cases added. CI, live rendered verification and end-to-end provider/art flow pending; no schema or production writes.

Kind Robots #7438 merged at 4f8d230e; all nine premerge workflows and branch janitor passed at d3a9a44a. Versioned repeatable ingredient composer and resolved pitch cards are on main; live five-pitch and responsive acceptance remains explicitly in t-016.
<!-- note:end t-015 -->

## t-017 — Persist programmable recipe presets and multi-preset batch requests

<!-- note:begin t-017 -->
Owner clarification 2026-12-14 PT: the animal vampire hunter is one preset, not a special case; provide a menu of programmable reusable presets and allow any number of different preset requests, with typical daily use of 5–10 different presets. Persist named, editable, duplicable, removable recipes with output type/bundle, ordered fixed/random facet/resource slots and literal phrases, default pitch count, optional existing provider/visibility/maturity settings and authorized cover-art references. Seed a useful diverse starter library including the exact anthropomorphic vampire hunter recipe (default five pitches); resolve real facet category/ID references, do not fabricate catalog values. User can author presets using the same general recipe editor; snapshot preset revision and recipe on submission so editing it cannot change queued work. Select many presets and set per-preset number of requests/pitches, with independent rolls and safe direct generation where requested. Reuse existing request queue and idempotency keys; batch orchestration must allow large selections through bounded chunks rather than imposing a user-facing daily selection cap. Existing per-request pitch/output limits and execution capacity are processing constraints, not submission quotas; show fair scheduling and ETA, never silently drop work. Validate preset owner/access, maturity and visibility, duplicate or retry submission, mixed counts, queue ordering and old drafts.

Kind Robots worker/daily-dream-studio-t017-6af41cde at 70a558ab79f63c61c4de59e70e5dd05f6cbbab36 implements owner-scoped named revisioned presets, soft archive/duplicate via create, six starter recipes (Fang & Fur resolves real eligible anthropomorphic genre), exact nine rendered cover receipts through existing authorized artwork route, immutable per-preset batch-line snapshots and stable request receipts, ten-request resumable chunks without daily quota, existing queue ETA and Pinia client methods. Additive schema/migration and registered contract test. CI and live DB/API verification pending. Preset gallery/editor wiring t-018; custom arbitrary cover image selection and derivative operations not exposed yet.

Kind Robots #7442 merged at f41d32f9; all 14 latest-head premerge workflows and branch janitor passed at 9c61f3d0. Owner-scoped preset persistence, six starter recipes, nine cover receipts, and bounded resumable batch admission are on main. Additive schema; live migration, mixed batch and actual artwork verification remain t-016; gallery and editor wiring t-018.
<!-- note:end t-017 -->

## t-024 — Define typed reusable recipe source, operation and dependency contracts

<!-- note:begin t-024 -->
Existing t-020 scope split for parallel implementation, owner direction 2026-12-15 PT: start PRs for independent non-blocked work. Define a versioned declarative typed recipe registry and strict validation for fixed/random/selected catalog sources, selected or multiple approved pitches and prior outputs; ordered ingredients, source count, pitches per source, variants, artifacts, typed generation and transform operations, compatible provider/profile references, optional review checkpoints and dependency/provenance descriptors. Reject cycles, forward or incompatible references, unknown operations, arbitrary code, invalid counts and malformed inputs. Test deterministic validation, dependency ordering and representative character-sheet, 3D and walkable-world plans. Contract only: no new runtime queue, model implementation, production work or claims of rendered artifacts. The existing t-020 retains actual execution, retry/idempotency, ACL/maturity and character-sheet delivery; t-019 remains a prerequisite for those.

Kind Robots commit cc014aa663634b8939c68d4b7cb6d6c49efcfb72 adds strict versioned recipe-chain source and operation contracts, ordered ingredients, provider/profile references, explicit review selection bounds, typed prior-step dependencies, source lineage and bounded maximum artifact counts. Character sheet, pitch-to-mesh and scene-plan plus mesh examples and rejection cases are registered in existing contract CI. No runtime execution or availability assertion, no new queue or schema. Full tests pending; t-020 remains execution and delivery.

PR kind_robots#7474 merged at 52da8927a6f771e89906333bc4743a9d725a3c04. Head c8896c54493d96a2f17f0980f5c889a7c898938d: six premerge workflows completed successfully, including the registered recipe chain contract (49753286658), TypeScript (49753286477), and formatting; Branch janitor 49758213480 succeeded. All structural contract acceptance delivered; runtime execution and live rendering remain t-020/t-021/t-022.
<!-- note:end t-024 -->

## t-026 — Build idempotent derivative-art gallery delivery adapter

<!-- note:begin t-026 -->
Independent implementation slice of t-020. Define and validate completed derivative ArtJob receipts, scope and source/target lineage. Reuse EntityArtImage and existing authorized gallery attachment, with transaction and idempotent links; do not overwrite primary character art, widen visibility or attach across owners. Accept only digest-bound, genuinely completed image outputs. Test receipt mismatch, revoked access, maturity, retry and duplicate attachment. Integrate through t-020's existing queue lifecycle when adapters merge; actual rendered delivery remains t-020.

Kind Robots commit c20ea906057ca51810750769b847e166994379b7. Derivative delivery adapter: strict immutable receipt, DONE job and verified output proof, owner/scope/current source portrait/bytes validation, transaction recheck and idempotent EntityArtImage append. Does not replace primary image or mutate unrelated collections. Regression cases added to Art Set contract. Actual integrated execution and live delivery remain t-020. CI pending.

KR #7507 merged f523839b889190136b4dab5dd9973a44a991899f; head 1035b726744d07e7b8609cc3d0850fd776886478 passed all seven premerge checks including Art Set regression contract. Internal receipt and idempotent gallery attachment adapter complete as scoped; real integrated rendering/delivery remains t-020. Branch janitor queued.
<!-- note:end t-026 -->

## t-025 — Build reference-conditioned character sheet ArtJob payload adapter

<!-- note:begin t-025 -->
Independent implementation slice of t-020, explicitly requested parallel PRs on 2026-12-16 PT. Given a server-resolved character portrait, compact visual prompt, exact checkpoint/profile and frozen variant identity, construct reference-conditioned ArtJob payloads for turnaround views and optional poses/expressions. Reuse existing graph builders, image bytes and ArtJob media contract; bind source image digest, seed, graph and idempotency key. Bound image size and validate image bytes. Reject unverified model or reference capabilities at eventual admission; this slice constructs and tests payloads only, not a second queue or live dispatch. t-020 retains orchestration, persistent execution and actual rendering acceptance.

Kind Robots commit b9fa52e5302c95c06dddd044a727941522a2f737. Reference-conditioned sheet payload adapter: bounded decoded and digest-checked source image bytes, deterministic view prompts, seed, exact checkpoint graph, run/step/ordinal identity, source and profile fingerprint, strict completion proof. Uses existing ArtJob payload contract; no queue or production calls. Regression cases added to queue contract. Actual source authorization, durable execution/admission and rendering remain t-020. CI pending.

KR #7506 merged 6194d9a443f49deeedfc8fa902bd9ce134c53023 at head 22448ffe255486a852e69c471697005802626fb2; all seven premerge workflows passed. Bounded reference-image decoding, deterministic view/seed/graph, exact checkpoint and source digest, and strict completion proof payload complete as scoped. Actual run admission, rendering and delivery remain t-020. Branch janitor queued.
<!-- note:end t-025 -->

## t-018 — Build art-first preset menu and single-screen daily batch console

<!-- note:begin t-018 -->
Owner direction: pleasing art-first, attractive single-page layout without ugly scrolling, designed for selecting 5–10 different presets daily but no posted or enforced daily request limit. Use existing Studio viewport shell and shared header; make the preset gallery primary, with beautiful illustrated cards, compact names, ingredient summary, selection state, and quick per-preset count controls. Submit the selection from a persistent compact tray showing total requests and pitches, estimated queue timing and one clear submit action. Keep editor in a focused pane/modal with create/save as preset/edit/duplicate; provide a custom recipe entry. Use adaptive paged grid or horizontal gallery with all items reachable, compact collapsible selection tray on phones and no page-level scrolling; no giant text forms or nested scrolling maze. Treat 5–10 as a layout target, not a limit. Preserve archive, queue, review and art sets through existing tabs. Commission original recipe cover art through canonical ArtJob pipeline where missing; no SVG or generic placeholder art as final acceptance. Verify rendered layout at 390/768/1440px and landscape tablet, 5–10 chosen presets, overflow selection and all navigation/editing controls.

Kind Robots commit 9ab45a167fb069f600616dfbdabe61739fa9b58f implements illustrated default Presets view, bounded gallery with pagination, selection counts and collapsible tray, custom/edit/duplicate/archive through existing composer, and revision-pinned batch preparation and fair chunk submission with durable line resumption. Existing authorized cover route and queue only. Source contract assertions added; CI, authenticated rendered device tests, pre-submit ETA and custom cover selection still outstanding. Partial t-018; return ready after green merge for remaining acceptance.

PR #7451 merged at 20ce3756; latest head 4d1bfd9e all six premerge workflows green and branch janitor passed. Remaining pre-submit ETA, custom cover selection and authenticated rendered acceptance.

Kind Robots commit 073378748d318dd4a2b1d1039a51ab9cecbce5ac adds Family-authorized read-only queue capacity overview, mixed direct/pitch batch start estimates computed without expanding quantities, explicit unavailable provider and GPU/worker state, refresh and paged preset cover selection using the existing commissioned allowlist. Regression cases cover capacity boundaries, unavailable provider and huge batch arithmetic. Estimates are based on current backlog, not guaranteed delivery. CI, live authenticated art and rendered phone/tablet/desktop verification still pending; return ready after green merge if rendered acceptance remains outstanding.

Kind Robots #7467, merge 2d2820f4960be613dd3b10404080f6bba5be5aa8. Queue start estimates and illustrated custom preset cover picker are merged. All nine premerge workflows passed on head 983042e. Remaining scope: authenticated rendered 390/768/1440px and landscape tablet, actual cover delivery and selection tray verification. Do not mark done before acceptance.

KR commit 4de9e05d07074ead1e0557e9c94c442b900db28a adds authenticated read-only Playwright preset-console audit across phone, tablet, landscape tablet and desktop; selects six starter recipes, adjusts quantity, checks expanded/collapsed tray and viewport geometry, decodes nine commissioned covers and exercises paginated cover picker without saving. Blocks Studio write requests. Integrates existing manual responsive audit and restricts authenticated CI to canonical host. No live acceptance claim: sandbox DNS failed for kindrobots.org and audit credentials absent. CI pending; return ready after merge until real browser evidence exists.

KR #7551 merged 80e29d87cdbb62ba1c31c04deb25f4b67824039f at exact head 6694d6c5db63cdf81fda79718920bc683f9c1f3e after all six workflows and actual checks passed (formatter autofix skipped). Read-only preset audit harness integrated; live Family account and real rendered evidence still needed. Return ready, not done.

KR #7594 head 828ce8d766cbda262566ecdeadbaebaee2f7a2f6 adds targeted main-only real Family preset/gallery audit with health gate, missing credentials failure, sanitized viewport-only public logs and no private artifacts. Local canonical DNS and audit credentials unavailable; connector cannot dispatch workflows. No live pass or task completion claimed. CI pending; return ready until actual acceptance.

KR #7594 merged 3e4b05e7469fb820b60ca44c3a5f159c59bc49ca at c6bcab1f777bcaf650eaafa0b93868bc71a85acb after six successful workflows and actual checks. Main-only sanitized real Family preset/gallery acceptance workflow landed. Actual live results still needed; return ready.

Live rendered acceptance completed 2026-12-18 against kindrobots.org in a real browser with the owner's admin token (same-origin requests only). Preset console audit passed at 390x844, 768x1024, 1024x768 and 1440x900: six starters selected, request count edited, tray open and collapsed inside one viewport, nine commissioned covers decoded, cover picker paged, no writes. Overflow check passed on all four viewports with 15 cards (nine injected into the list response in the browser only): 10 selected, every card and tray control reachable, no page scroll. Real duplicate, save and remove verified on desktop: starter duplicated, saved preset listed with cover and Edit/Remove, starter unchanged, removal persisted after reload, account left with no saved presets. Prerequisite found and fixed on the way: Fang & Fur was unavailable on production because no Anthropomorphic GENRE Facet existed (kind_robots #7628, merged and deployed; preset now selectable). The CI audit harnesses from #7551/#7594 were deleted by #7614/#7616 and were run from git history as local tools.
<!-- note:end t-018 -->

## t-023 — Fix Studio gallery inspection, complete Facet browsing and endless pagination

<!-- note:begin t-023 -->
Owner playtest feedback 2026-12-15 PT: clicking any Dream, location or other resource gallery card should show information about the item; display Dream Vibe as Dream and Dream Location as Location without changing persisted types or worker contracts. Screenshot showed the resource gallery with large image cards and a bounded scroll region. Root causes verified in Kind Robots: daily-dream-reference-picker.vue handles kr-gallery @open with pick(), which immediately toggles the reference; it exposes a manual More button for 24-row cursor pages. art-facet-selector.vue groupedResults caps browsing at 6 items per taxonomy, search at 24, and slices the category list to 14; valid catalog items and categories therefore disappear from browsing/search. Independent of recipe-engine tasks, repair these existing surfaces first. Open a bounded art-first detail view on card click (title, full meaningful authorized description, facets/tags where present, art, explicit Add/Remove and Back controls); preserve scroll position, selected state and multi-select. Use existing authorized detail components or owner-scoped reference endpoint; do not expose raw private prompts or elevated records. Keep Dream and Location distinct by PITCH/LOCATION types; if an all-Dreams option remains label it clearly to avoid duplicate Dream tabs. Centralize display labels, preserve legacy input and references. Expose all eligible canonical Facet taxonomies and entries via searchable category browsing with bounded progressive rendering, no hidden per-group/category caps; retain existing public/private and maturity rules. Prefer existing facet gallery/detail patterns rather than duplicate catalog storage. Add guarded automatic next-page fetch on the actual gallery scroll owner as the user nears bottom, with visible loading and retry/manual fallback, request/epoch and cursor deduplication, stop at end, no extra requests on search/type/access changes, no duplicate entries or artwork fetch churn; apply to Studio resource and Facet galleries and shared components where appropriate without changing unrelated pickers' selection behavior. Test >14 taxonomies, >24 matches in one taxonomy, later resource pages, rapid scroll/search, failure retry, revoked access, keyboard navigation and selection restoration; rendered phone/tablet/desktop verification required. Preserve one viewport and avoid page-level scrolling.

Kind Robots worker/daily-dream-studio-t023-f91c27a8 at 475b537ce3f1863839705819cc97837568d76bc9 implements resource inspection with authorized descriptions/Facet tags, presentation labels, cursor-safe automatic gallery paging, and complete progressively rendered Facet categories. Source contracts extended; CI and rendered device verification remain pending. No database change or deployment.

Intent audit 2026-12-16 PT requeue. t-023 has been in review since 2026-12-15T11:47Z with no open PR. Its branch worker/daily-dream-studio-t023-f91c27a8 merged as Kind Robots #7407 on 2026-12-15T12:37:33Z (resource inspection, Facet tags and labels, cursor-safe automatic paging, uncapped progressive Facet categories). The handoff says rendered device verification was still pending, so this is partial, not done. Still to do: rendered phone/tablet/desktop verification at one viewport with no page-level scroll, and the acceptance cases (>14 taxonomies, >24 matches, later pages, rapid scroll/search, retry, revoked access, keyboard navigation, selection restoration) confirmed against the live build.

Kind Robots commit 17a2f40342e4ba4923eb791865ca8425997f3ed5 adds cursor-safe duplicate elimination, first-page underfill automatic pagination, stale-search paging guards and explicit search submission during requests, keyboard focus restoration and detail view navigation, Facet category search recovery, visible retry on catalog load failure and inspect/remove without losing gallery position. Four-file source contract tests cover cursor stalls, duplicate pages, viewport underfill and category mismatch. CI and authenticated rendered acceptance still required; live host DNS resolution failed and KR_API_TOKEN is absent in this session. No production mutations. Return ready after green merge if rendered acceptance remains outstanding.

Kind Robots #7469, merge c9c5e1e906c870b270a28a50f27c7a8e67937245. Cursor-safe gallery pagination, search race guards, first-page underfill auto-fill and focus/scroll restoration merged. All six premerge workflows passed on head 5501938. Fourteen local pure assertions previously passed. Remaining scope: authenticated rendered device, large catalogs, revocation and interaction verification. Do not mark done before acceptance.

Kind Robots commit 7108ddaefa8a77f23d1e0b4279d6c684334d4838 fixes concrete inspection-at-capacity defects: resource gallery remains browseable and removable when selection is full; disabled add states are explicit; missing focus targets fall back to search; Facet categories recover from catalog changes and revoked detail, progressive underfill checks, and explicit 50-selection guard. Contract regressions added. Live rendered acceptance still required; do not close on code alone.

KR #7501 merged 84a4259f1b18798a060c65219fc0dbaeb8a7c646; latest head 477ee65e six premerge checks successful, janitor in progress. Gallery browsing/removal at capacity and revoked detail/focus recovery shipped. Remaining authenticated live device acceptance; return ready.

KR 7571 head 83287aef4fc3f9b27bd76f90c21e9ab31587b85c adds read-only authenticated gallery audit across four viewports, actual cursor paging, large Facet catalog browsing, keyboard inspection and selection restoration. CI and live execution pending. No production generation. Return ready until real acceptance, rapid search, retry and revocation verified.

KR #7571 merged 547a98f1f6a5a75467ed4dfea482ab512c7f4892 at a16c3aeaf0a773c78ba5caacf70db60170635e0f after all five workflows and actual checks passed. Read-only live-catalog browser harness on main. Actual authenticated execution, rapid search, retry and revocation acceptance remain; return ready.

Live kindrobots.org/daily-dream-studio guest shell loaded successfully in a real browser, but the Family gallery is correctly gated behind sign-in. This session has no KR_API_TOKEN or authenticated browser session, so the remaining Family-only rapid-search, retry, revocation and device acceptance could not be honestly completed. No code defect was demonstrated; return ready and proceed with independent implementation work.

Live rendered acceptance completed 2026-12-18 against kindrobots.org. API paging read-only across all 8 resource kinds: 2,560 public all-ages items over 111 pages, no duplicates, no cursor stalls, ascending ids; signed-out 401, over-long search 400, mature scope refused. Facet catalog 1,896 entries in 27 taxonomies, 17 with more than 24 entries. Gallery audit passed at 390x844, 768x1024, 1024x768 and 1440x900: real cursor paging to 48 resources, keyboard inspection, Add/Remove, focus and scroll restored, 27 Facet categories, 45 facets browsed in one category, detail inside the viewport. Extra checks passed on all four viewports with browser-injected responses: failed next page shows alert and Retry next page then recovers to 48; refused (403) page stops paging without a request loop; four rapid searches with slow early answers show only the last search; Escape closes. Two real defects found and fixed: the site header covered the picker's type tabs, search and close on desktop and landscape tablet (kind_robots #7630, merged, deployed, re-verified live); type tabs collapsed into a 252px column on phone (kind_robots #7632, merged; phone functional before it, not yet re-screenshotted after deploy).
<!-- note:end t-023 -->

## t-019 — Select and freeze compatible checkpoints per recipe and output

<!-- note:begin t-019 -->
Owner direction 2026-12-14 PT: choose the desired checkpoint for each piece. Reuse the authorized existing checkpoint catalog and ArtJob engine/workflow compatibility inventory, not a hardcoded list. Art Sets already offers a checkpoint endpoint but currently filters to SDXL-derived and SD1.5 families; extend discovery as actual supported local workflows permit, including Krea 2 and other compatible image engines, with separate typed model/profile selection for non-image outputs. Provide preset defaults, request overrides and per-output overrides, optionally per selected pitch/image/variation. Freeze resolved model choice, workflow, seed and authorized parameters in each output/job snapshot; preserve owner ACL and maturity, revalidate availability and reject incompatible or missing models visibly, never silently substitute. Show compact selectors in the recipe editor and per-piece controls in review, with current defaults. Preserve existing Art Sets and older request compatibility; verify mixed checkpoints, retries, delivery metadata and actual model availability.

Kind Robots commit df08bb68ff351e4b2a50469e132df3aa1cfe323c adds Family-authorized paginated image-model discovery, strict engine/catalog ID choices and server-owned checkpoint/profile resolution, named SD workflow builder with family-appropriate dimensions and seed, and reuses the existing Krea workflow in legacy creation. Contract cases added for compatible choices, traversal/unsupported models, exact named model and seed, profile parameters and SD15 size. Partial t-019: no member selection admitted yet; request/preset persistence, pinned snapshot revalidation, dispatch/provenance and UI remain. Return ready after green merge. No schema or production changes.

PR #7455 merged at 0b9dca4e; latest head 7145c755 all nine premerge workflows green and branch janitor passed. Continue request/preset model persistence, frozen server resolution, actual dispatch and selector UI.

Kind Robots commit 3bf51c988c25021993eb4c70bf5ec885414b60f8 connects explicit recipe default and per-output checkpoint choices to the existing draft/preset/queue paths, immutable batch line model fingerprints, submit-time and queued-edit snapshots, worker revalidation, creation-plan identity and actual named ArtJob graph/provenance. Legacy implicit Krea remains unchanged. Adds scoped paginated composer selectors and contracts for input validation, stored fingerprints, no fallback, and exact graph identity. CI and authenticated live rendering pending. Review-stage per-piece adjustment, non-image profile selection and actual worker availability verification remain; do not close entire task on this slice alone.

PR kind_robots#7463 merged at f67d2d209e577b4f91db79a47de21df898a40c9c. Latest head 66887f605dcfda4e0a21ac30ddf296d51f03786e all eleven premerge workflows green and branch janitor succeeded. Recipe and output checkpoints persist through dispatch; generic queue edit/requeue forbidden for Studio-owned creation jobs; explicit graph fingerprint checked through claim, retry and delivery. Remaining: review-stage per-piece override, typed non-image profiles integrated with recipe chain and actual model availability verification. Return ready; do not close prematurely.

Kind Robots commit bcca2359d612caf9fccaac4efa1eea41f8b75463 adds per-output checkpoint selection during owner pitch review, explicit inherit/reset, atomic revision-guarded selection plus input fingerprint update, current owner model resolution, preservation of sibling fingerprints and pinned random/recipe rolls, rejection of changed same-model fingerprint, and account-scoped staged controls. Regression cases cover strict payload, sibling isolation, reset to explicit shared/implicit defaults and pinned recipe preservation. CI pending. Non-image model/profile capability integration and actual worker availability verification remain; do not close full t-019 prematurely.

Kind Robots #7476 merged at 5be84312f153ae7b260217d75a97514f8354541e; head 3584cc33bf9e25c7bb098e2b6253b0174fc4819b all seven premerge checks and branch janitor passed. Review-stage per-piece image checkpoint changes now atomically persist frozen fingerprints while preserving sibling outputs and pinned ingredients. Remaining actual worker capability and non-image profile integration; do not close before acceptance.

Kind Robots commit 8991a0a12254e9395c6518ec225b463c6889bbfb integrates typed chain profile resolution with existing owner-scoped checkpoint catalog, shared SD image-to-image graph builder with exact seed and family clip skip, local TextJob defaults and canonical Holodeck mesh profiles. Read-only Family preflight returns identity digests and explicitly unverified or dependency-pending states; no new queue, external fallback or fake availability. Added deterministic graph and digest/revalidation tests. Actual character sheet execution/attachment and Holodeck delivery remain downstream; deployed worker availability remains final acceptance. Full CI pending.

Kind Robots #7481 merged e76b94242cc80646bb570cdca7ea342f4e45a270 at reviewed head 34cabd4ce6a936ded274c91357aa3ebb585b995d. All nine premerge workflows and branch janitor 49784811815 succeeded. Model/profile resolution and reference-conditioned workflow implemented; physical renderer inventory and authenticated live mixed-checkpoint generation/retry/delivery are not verified. Remaining t-019 is acceptance, not a prerequisite for implementing downstream private execution; do not mark done until verified.

Independent cross-repo verification slice: Kind Robots commit a91368b3b5effb0d4d5e6b1384e629859874409d consumes bounded fresh exact-filename inventory digests in existing relay registry and recipe preflight, distinguishing advertised, not listed, unknown and no compatible input-image relay. Conductor commit 229c3f6fd5a056b5ebc7f895e91fe4e13d65d732 derives evidence from existing Comfy object_info cache with original sample timestamp and nonblocking refresh, never sends raw model names. Contract and pytest regressions included. No production jobs, admission changes or physical weight/render verification claims. Both PRs and live acceptance remain required.

KR #7500 merged 9da987c6f43ad5613ec041ec8df6c50dfc0e4bb3 (13 successful workflows); Conductor #8985 merged 5244c0c47f84036e6077ad253f36bba1e101efbf (5 successful workflows). Actual full-name checkpoint inventory telemetry producer and consumer shipped, with legacy claim compatibility. Remaining deployed relay inventory observation and authenticated mixed-model generation/retry/delivery acceptance; return ready.

KR commit c33db495db52f27b29e3e2f53f75e8ecabb75f3c adds exact claiming-relay inventory/input-image/completion-proof predicate, frozen derivative graph/input bytes/seed/request-key verifier, owner/scope/primary-portrait resolver and reserved derivative request namespace protections across generic enqueue/edit/retry routes. Fixes generic bulk retry bypass for existing frozen Studio creation jobs. Generic claim deliberately skips derivative jobs until t-020 binds the persisted authorized run and revalidates source/profile at claim; no new admission or production generation. Regression cases in relay registry contract; actual worker/render verification remains t-019. CI pending.

KR #7518 merged 838c56cc214933859bd9429567ba6bab81e4cfde at head 0cb08d21434bce993fe72519ae9d271986dbf771; all fourteen observed workflows passed including janitor. Strict source and relay identity contract and generic queue protections shipped. Remaining actual deployed model inventory, mixed-checkpoint render/retry and artifact delivery verification; t-020 integrates authorized persisted-run dispatch. Return ready, not done.

Live mixed-checkpoint acceptance 2026-12-18 on kindrobots.org, owner-approved: the first two Dream Studio requests on production. Request 1 (Fang & Fur, agent provider, five pitches, per-output model dreamshaper XL) and request 2 (Impossible Places, three pitches, implicit Krea 2) went draft, queued, agent pitch stage, owner selection, agent creation, render and DELIVERED on first attempt. Each pitch carried its own frozen roll (random animal, two random genres, fixed vampire hunter phrase and Anthropomorphic Facet 4047); no art or catalog rows during the pitch stage; the selected pitch's facets and the owner's comment reached the creation plan. Review-stage per-output override verified on request 2 (set to SDXL Unstable Diffusers, then reset to inherit). ArtJobs 84146 and 84147 claimed by relay Silas-PC, which advertises a checkpoint inventory; provenance shows expected model SDXL/dreamshaperXL_v21TurboDPMSDE.safetensors for job 84146 and Krea-2-Turbo-Q5_K_S.gguf for 84147, request and completion workflow hashes equal, completion proof verified. Character 4305 and Location (dream) 5898 created private with art attached; both listed in the Studio completions digest. Live model list: 15 checkpoints across illustrious, sdxl, sdxl-distilled, sd15 and pony plus built-in Krea 2. Remaining before done: retry of a failed request with frozen model and rolls preserved (retry is only reachable from FAILED; needs one deliberately failed request, not yet authorized), and a small gap to decide: ArtImage.checkpoint is null on both delivered images although provenance holds the model.

Live acceptance completed on kindrobots.org, owner-approved. Three requests delivered on three different models, each on its first render attempt with a verified completion proof and equal request/completion workflow hashes: request 1 Character 4305 on SDXL/dreamshaperXL_v21TurboDPMSDE (ArtJob 84146), request 2 Location 5898 on Krea-2-Turbo (84147), request 3 Reward 3104 on Illustrious/arthemyWesternArt_v30 (84148), all claimed by relay Silas-PC, which advertises its checkpoint inventory. Review-stage per-output override set and reset on request 2. Retry: request 3 was deliberately released as failed at the pitch stage (FAILED, error visible), owner retry re-queued it, and the three frozen ingredient rolls and the idempotency key were identical after retry; it then ran to DELIVERED on its chosen model. Unavailable checkpoint id, unknown engine and path-style model were each refused at draft with a clear 400 and created nothing. Also verified: same request key and same draft returns the same request, same key with a changed draft is 409, request 4 cancelled from QUEUED and could not be resubmitted. Not exercised: a render-level ArtJob failure and retry (no render failed). Observations for follow-up, not blocking: ArtImage.checkpoint is null on the delivered images (the relay upload sets it; provenance holds the model); a stale-revision submit or retry answers 200 rather than 409; the Illustrious render ignored most of the natural-language art prompt (orchid instead of the brooch), so tag-style checkpoints may need a prompt adapter. Defect found and fixed: Dream Collision starter rolled the retired MOOD taxonomy and was refused at draft (kind_robots #7638, merged, now THEME).
<!-- note:end t-019 -->

## t-027 — Build typed recipe chain composer and derivative preset controls

<!-- note:begin t-027 -->
Independent front-end slice of t-020. Reuse existing art-first preset console, source gallery and typed recipe registry. Let Family users configure selected or random characters, explicit counts and variants, reference-compatible checkpoint, operation sequence and dependent output types. Use existing recipe profile preflight, display unavailable dependencies honestly and never represent a plan as a submitted run. Include character sheets, 3D models and walkable-world recipes as editable plans, not fake live assets. Preserve current batch composer and one-screen layout; no new queues, unsupported generation buttons or production calls. t-020 retains persistence, dispatch and end-to-end acceptance.

Kind Robots commit 8c9b3b71818b6c329c55710bd61e6edcc7ea27ca adds the separate illustrated derivative recipe composer for character sheets, characters in 3D and walkable worlds. Reuses fixed/random source selection, explicit counts and variants, model/profile controls, typed chain planner and read-only profile preflight with stale account/plan response guards. No job submission, persistence or fabricated assets. Contract tests cover counts, dependencies and invalid selections. CI and rendered verification pending; t-020 retains actual execution and delivery.

KR #7508 merged c662005c850c3605eb8c595ae1acc1b706311efa; latest head aa09aa5ed21a5606f2db11e7019b55c991f1433e all six premerge checks passed, janitor pending. Illustrated plan composer and profile preflight implemented; authenticated rendered layout verification remains before closure. No job submission yet; t-020 owns real execution.

KR commit dbd0918923a801f7c9379d9608d79fe16907ad53 adds saved run list and preparation/cancellation controls, owner/maturity scoped keyset pagination, minimal validated summary receipts, same-key retry and account epoch guards. Stacked on #7516 reviewed ledger head ea035510; draft until ledger independently merges, reconcile current main preserving only five new files, verify CI before ready. No actual generation, production mutations or live layout evidence. t-020 still owns dispatch and recovery.

KR #7535 merged 0533db6358b64f9f8021a0a8db933c778e31b58a at exact head 4198c815374cfd756da4970f05cfae2bec32cc13 after all nine workflows and actual checks passed. Owner-scoped saved-run list, preparation/cancellation controls, Pinia request lifecycle and behavioral account isolation/idempotency tests landed. Remaining member execution integration and rendered acceptance; return ready, not done.

KR a7676a050ca6948b07907aa5fbe198e9e8ff5616 exposes explicit owner-authorized single-view advance and remaining-view cancellation using existing ledger endpoints and Pinia state. Bounded display receipt shows attached views and last observed status, no dispatch on refresh, no unsupported mesh/scene execution. Added account-switch/duplicate-click and eligibility regression cases. CI and actual rendered acceptance pending. Return ready unless live acceptance achieved.

KR #7566 merged c4a9399af5dcad46205b9b7e0d7e446795bd3f12 after all six workflows passed. Explicit single-view execution and progress landed; actual rendered acceptance and full recovery integration remain.

KR #7584 head 72a32c1b55a27c4146a92b642d97460d6c589933 projects current owner-scoped view status without generation, exposes retry count and eligible recovery after refresh, distinguishes awaiting delivery, and adds regressions. CI and authenticated rendered acceptance pending. Return ready after merge.

Kind Robots PR #7584 merged as 4308c71f199682c79526a5a8e096f156dba59122. Saved-run status, retry budget and recovery controls are on main. Authenticated rendered acceptance remains, so the partial task returns to ready.

Authenticated rendered verification completed on kindrobots.org at 390x844, 768x1024, 1024x768 and 1440x900, owner-approved. The derivative composer, its footer and buttons fit with no page scroll for Character sheets, Characters in 3D and Walkable worlds; the image model picker lists Krea 2 plus 15 checkpoints and fits; the read-only profile check returned the expected warnings for 3D (mesh admission, delivery not validated) and walkable worlds (agent scene plan, Holodeck execution pending); Character sheets refuse Krea 2 with "require a named reference-compatible checkpoint". Saved runs: run 1 (Characters in 3D, 1 random source) prepared and cancelled through the UI, shows cancelled and "execution not available yet" with no start control; run 3 (2-view sheet, Character 4305, dreamshaper XL) prepared through the UI, panel and Start/Cancel fit on all four viewports, then advanced to DELIVERED: ArtJobs 84228 and 84229, images 290527 and 290528 attached, primary art 290446 unchanged. Defect found and fixed for t-020: finished stills were offloaded as WebP in the completion request, so a sheet view could never match its completion proof and every advance returned 409 (kind_robots #7651, merged and deployed; derivative outputs now offloaded verbatim as PNG). Left for t-020: run 2 was started before the fix and is stuck ACTIVE at 0/2 with its view AWAITING_DELIVERY and no cancel path; retry of a failed view and cancel-remaining were not exercised (no view failed); the admin batch offloader still transcodes proof-bound stills.
<!-- note:end t-027 -->
