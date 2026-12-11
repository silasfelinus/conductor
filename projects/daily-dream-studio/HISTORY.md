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
