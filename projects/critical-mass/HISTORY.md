# critical-mass — task history archive

Full `note:` prose for completed critical-mass tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Pair current price and average cost, prioritize garden and collapse detail menus

<!-- note:begin t-001 -->
Use existing authoritative status values; retain all safety alerts and operational confirmations. Make funds accessible through compact navigation, including stopped funds. Verify on phone, tablet and desktop with mocked status; do not change trading logic.


Verified merged critical-mass PR #29 (160afe66), latest-head CI success; PR records Chrome fixtures at 390/768/1245/1440 px, adjacent authoritative prices, fund view menu and collapsed diagnostics/orders, visible safety alerts. No trade or deployment changes. Remaining sorting/tier/visual work belongs to t-002/t-003.
<!-- note:end t-001 -->

## t-002 — Render a read-only 3D botanical garden with all open plots

<!-- note:begin t-002 -->
Use existing React Three Fiber. Map acquisition date, target progress, capital, health and consolidation tier independently; show constituent purchases without implying independent sell orders. Provide accessible plot inspection and sorting. Preserve paper/live harvest isolation and unavailable data handling. Use original procedural meshes without paid credits.


Implementation branch worker/critical-mass-t-002-garden-depth in critical-mass, commit 217c49878adbe41fac00e8abbaa53ca3b930d28a. Position plots use current server basis, constituent purchases remain historical, sort and inspect independently. Pure model executed under Node with 10 passing assertions; full CI pending.

Critical Mass PR #30 merged as 99192b0dcb90c26544470131aa80266957adf75e; latest head CI build (26.x) passed engine tests, admin render tests and production build. Scope is admin-only. Positions use recorded basis, sort by age/growth/size/health, show purchase records, tier, target and mode. Original purchase records are not independent sell orders.
<!-- note:end t-002 -->

## t-003 — Polish currency-specific gardens and verify release artifacts

<!-- note:begin t-003 -->
Add ornate species, paths, lighting, camera behavior and harvest history polish. Run admin and trading regressions, check immutable image and documented deployment verification without enabling trading, placing orders, or modifying live state.


Implementation branch worker/critical-mass-t-003-garden-art, 820446f1381d04faaf287c7ce34aa4764cb54760. Currency-specific procedural palettes, species, paving, fountains, trellises and orbit/zoom controls; harvest sale date and realized P/L sorting. Theme and camera pure tests passed (six assertions). Full CI and actual visual verification pending. Existing release v2.29.2-fork.7 points to ee5d50ba4, before garden changes; no live deployment or new publication has been authorized.

Follow-up implementation worker/critical-mass-t-003-browser-garden-20261229 at 7229dc14053ecbe9f99af7fb6649cae23aebc67a: real Chromium 158 WebGL fixture locally passed desktop/tablet/phone framing, raycast selection, camera, polling, sorting/pagination, paper-only harvest, list and context-loss fallback, cleanup and no API requests. 11 Garden Vitest tests passed using checked-in admin lockfile. Corrected actual mesh fit and compact viewport from inspected screenshots. PR #32 remains draft and release publication not authorized.

FOR SILAS: The Garden UI and real-browser regression are merged (critical-mass#33, ce96cccf). All 6,279 engine tests, 692 admin tests, real WebGL smoke and production UI build passed. Draft release candidate #32 now includes this exact main revision, version/lockfile and release notes; new-head CI is running. TO APPROVE: Explicitly authorize publishing v2.29.2-fork.8 to GHCR, including moving latest. This permits release publication and digest verification only, not Unraid deployment, restart, live activation, order placement or live settings changes. Without approval keep #32 draft and existing image unchanged. After approval require green current-head CI, verify tag, both architecture manifests and image digest per docs/RELEASING.md; then reconcile t-003. Merged #33 branch remains recoverable but deletion unavailable via connector and browser is signed out.

Draft #32 latest head 71c0fe7a52562e5ba7651ef0b32d9c4064493ddb now has fully green CI (Critical Mass Actions run 52487696848); includes merged #33 and changelog. Only explicit release publication approval plus actual image/digest verification remain. Existing published version is still fork.7.

Silas explicitly approved publishing a new immutable Critical Mass container release in the current session by submitting the release continuation request on Dec 29 PT. This clears the publication gate for fork.8 via the documented normal release workflow (which also updates latest); no deployment, restart, trading activation, live settings changes, orders or paid assets are authorized. Reverified exact draft head 71c0fe7a and green CI run 52487696848, including 6279 engine tests, 692 admin tests and actual safe Chromium fixture. Proceed with release PR #32 and verify registry index digest and architectures before closing.

Completed with explicit Silas publication approval in this session. Garden PRs #33 and #32 merged in silasfelinus/critical-mass; final release commit 8dd5d70261beabf9efbdc4e30529fab6e862325b. Exact PR head CI 52487696848 passed 6279 engine tests, 692 admin tests, production build and real browser smoke. Local repeat of the credential-free Chromium garden fixture passed actual WebGL, desktop/tablet/phone, camera, raycast, polling, sorting/pagination, paper harvest isolation, context-loss fallback and no API requests. Post-merge CI 52490192917 passed. Release workflow 52490192978 successfully created v2.29.2-fork.8 and published its multi-architecture image. Independently verified the registry index SHA256 and matching latest digest sha256:15ffdd19e16f4e3a8536fdfb8fe3a1ff031f3b796a2a515bb485fe5f5bc43edc, both linux/amd64 and linux/arm64 manifest/config digests, and both exact OCI revision/version labels. Preserved engine mechanics and safety gates. No deployment, trading restart, activation, live settings change, orders or paid asset generation. Merged branches remain recoverable; connector has no delete-ref action and authenticated shell/browser branch deletion is unavailable in this session.
<!-- note:end t-003 -->

## t-004 — Audit pilot capital edits and provide guarded Expand Garden review

<!-- note:begin t-004 -->
Audit principal and effective ceiling, sizing, consolidation, pending commitments, actual product quote balance and dedicated-portfolio binding. Reject unsafe pilot edits before persistence and provide a discoverable read-only expansion review with explicit blockers and validation; preserve the existing strategy. No live allocation, transfer, order or live trading activation.

Implemented guard and local-only expansion preview on target branch worker/critical-mass-t-004-8e7619e2; 13 Node tests and 1 admin test passed in isolated fixtures. No live access or orders.

Critical Mass PR #34 merged at 8d11085768b64e34bd30e1ef720b4e00b6bec2cd; latest-head CI 53073439616 passed backend, admin render, headless garden and build. Local synthetic mobile smoke passed. Shared config guard rejects unauthorized pilot binding edits before disk/IPC; read-only review shows quote currency and unverified wallet cash. No allocation, order, transfer, release or deployment performed. Transactional authorization remains t-005.
<!-- note:end t-004 -->
