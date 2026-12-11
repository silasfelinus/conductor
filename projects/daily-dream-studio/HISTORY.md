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
