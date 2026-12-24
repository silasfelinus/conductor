# resonance-worlds — task history archive

Full `note:` prose for completed resonance-worlds tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-004 — Effect profiles and the world's tablet page

<!-- note:begin t-004 -->
The tablet's tabs and layout belong to the Holodeck project (t-152 to t-154). Owner on the gallery tablet: "15 pages is so unwieldy."

Implementation is up as a Holodeck pull request on branch worker/resonance-profiles, awaiting its checks. 1,332 unit tests, 39 room service tests, typecheck and build pass locally. Not tried in a physical headset.

Merged Holodeck #400 as 9f9fc676b36924ad1b534e684d8dcd227f1ebfb9 after latest-head bootstrap-tests and client-build (including browser smoke) passed. Profiles and account persistence implemented; world-specific controls are enabled when their effects exist. Physical headset testing remains unverified.
<!-- note:end t-004 -->
