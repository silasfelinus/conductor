# timeline-of-everything — task history archive

Full `note:` prose for completed timeline-of-everything tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-003 — Event schema, content validation and versioned fixtures

<!-- note:begin t-003 -->
Dependency audit: t-001 is done (Conductor #9411/#9413 merged). Promote t-003 from waiting to ready; no implementation claim is being made by this transition.

Implemented versioned private pilot fixture (33 events), runtime JSON/geometry validation, deterministic import/export, duplicate checks and Gregorian date tests on kind_robots branch worker/timeline-of-everything-t-003-92cf, head db214e8dadcd11240a0761ac8d3455f1d5589d4f. Five local behavioral tests passed. Thirteen source-checked image-ready candidates remain eligible for internal editorial preview; no release approval. The illustrated prototype stays in place pending t-004 integration. Reviewed work will be PR-backed.

Kind Robots #7893 merged at 87f71f1deae6ea1fc34a76f2bd7ff7fdce27dee4 with latest head 9b2101c875d9865a14c7231b607de59e474ea422. All required CI checks completed successfully, and five behavioral tests reran green after the formatter; fixture semantic equality verified. Versioned 33-record baseline, validation and import/export delivered. No release or deployment verification implied; t-004 owns the canonical atlas integration.
<!-- note:end t-003 -->
