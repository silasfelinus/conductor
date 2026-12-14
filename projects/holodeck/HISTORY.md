# holodeck — task history archive

Full `note:` prose for completed holodeck tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Audit Kind Robots integration and Ferngrotto constraints

<!-- note:begin t-001 -->
Inspect actual location/character/chat/auth/Todo/TextJob/ArtJob/relay contracts, asset storage, GPU contention, network and existing project placement; record interfaces and dependencies, no changes to closed roadmaps.

Source audit delivered on Holodeck worker/holodeck-t001-8c29f1 at e4e4d3b15fd1be6233f4a77cb927bd9db4b6340a; documents verified catalog, auth, chat, Todo, TextJob, ArtJob, relay, storage, GPU and presentation contracts with pinned source links. Live host/network/device verification belongs to subsequent implementation and QA tasks. No production writes.

Holodeck PR #2 merged at a004622af678536b41e7499768227ab63bc9c54e after successful bootstrap-tests and GitGuardian checks. Source-level integration audit complete in docs/kind-robots-integration-audit.md; actual host, network, device and delivery checks remain in existing implementation/QA tasks.
<!-- note:end t-001 -->

## t-003 — Prototype XR and flat client; settle engine and transport

<!-- note:begin t-003 -->
Verify/bootstrap the new private standalone Holodeck repository before runtime implementation; add its own AGENTS, README, CI and workspace boundaries. Do not repurpose another repo. One scene in Babylon.js/WebXR with desktop controls; secure-context WSS test, Quest 2 capability/performance targets, WebGL fallback, assess Godot native and Unreal export where useful; record evidence and decision, simulated XR explicitly distinguished from physical.

Partial browser/XR prototype on Holodeck worker/holodeck-t003-5f02ba at c6b67ad1a94c340d5c8a16fdc0bdeba6ac5176b5: Babylon WebGL Threshold room, desktop controls, secure-context immersive VR capability path, FPS/reset and CI build/typecheck. Lockfile, rendered smoke, WSS transport probe and measured Quest performance remain; return ready after green merge. No live deployment or physical headset claims.

Holodeck PR #3 merged at b74a780c02c0d6fbeafb2d6e3fc9793b510231b1 after CSS type declaration repair and green client build/typecheck, bootstrap and security checks. Remaining lockfile, rendered browser/XR smoke, WSS probe and engine/transport evidence. No deployment or physical Quest test claimed.

Browser/WSS verification slice on Holodeck worker/holodeck-t003-f20c71 at 24409d052576d8a6c59c327093912f49f8365ad8; Chromium rendered motion/reset, secure isolated test certificate, WSS echo/reconnect/origin rejection, and lockfile receipt CI. Physical Quest and live Ferngrotto checks remain unverified. Await actual CI evidence before closure.

Holodeck PR #5 merged at 71017edea27b077575c96ab92aec4c3c8ca99583 after pinning Ubuntu 24.04 and committing the actual CI-resolved dependency lockfile. Latest-head e4782ac3ae4252be623cf8b89e39cfd9711a8e29 passed bootstrap-tests, client-build and GitGuardian. Job 151215625256 explicitly passed rendered desktop WebGL motion/reset, XR-unavailable fallback, trusted WSS roundtrip/reconnect and foreign-origin rejection. Remaining: immersive XR emulation and final documented engine/transport decision; actual Quest performance and live host checks are playtest evidence gaps, not a human verdict gate. No deployment claimed.

Quest 2 emulation test and final browser-first engine/transport decision on worker/holodeck-t003-c6f42e at c207699bc2d95f8c0b11a4eea2815fa9e10af014. CI-only pinned Meta IWER bundle, isolated browser with no external requests, immersive rendering and pose tracking, app/system exit and desktop recovery. Built-in controller profiles avoid network dependency. Actual physical Quest and Ferngrotto verification explicitly remains t-023/t-024. Close t-003 only after latest-head CI passes.

Holodeck PR #7 squash merged at d66eb27b6a1edaf61a3c58b71b0075be35aa3e9c. Latest head 0ec7f1fec43d5c84db4ca7d8d7bc9cc890c697b4 passed bootstrap-tests, client-build and GitGuardian. Job 151250394401 explicitly passed desktop WebGL motion/reset, trusted HTTPS/WSS roundtrip/reconnect/origin rejection, isolated Quest 2 emulator installation, immersive rendering, tracked pose, exit/re-entry and desktop recovery. Fixed native runtime detection and disabled optional remote hand mesh loading for controller-first offline prototype. Browser-first Babylon/WebXR, WSS and GLB decision documented. Physical headset and live Ferngrotto evidence remain t-023/t-024, not claimed. Unlock t-004.
<!-- note:end t-003 -->

## t-004 — Implement versioned engine-neutral room and scene contracts

<!-- note:begin t-004 -->
Validated location-backed rooms, character and asset references, transforms, interaction metadata, permissions and immutable scene versions; additive data-preserving persistence, snapshots and optimistic concurrency.

Holodeck worker/holodeck-t004-a8e29c at e23db4e6b6e7d15fb4681092c886a3c44e1b1f8a implements strict typed v1 scene and ACL parsing, bounded transforms and stable catalog references, append-only atomic exclusive snapshot publication, optimistic concurrency, read/commit authorization callback, restoration without reverting current ACL, and tests for invalid inputs, restart, concurrent conflict, permission and corruption. Real auth adapter, host filesystem, WSS and device integration belong to downstream tasks. Await latest-head CI before closure.

Holodeck PR #8 merged at a1d47a726db9ec7d2ae7ffc7d12a9d14dd13b20d. Latest head e23db4e6b6e7d15fb4681092c886a3c44e1b1f8a passed all three checks; bootstrap job 151253866612 explicitly passed 14/14 including four new schema/persistence/ACL/conflict test groups; browser build 151253866237 passed. Unlock t-005; live host/auth transport downstream.
<!-- note:end t-004 -->

## t-005 — Build Ferngrotto authoritative room server and integration adapter

<!-- note:begin t-005 -->
Local service packaging/runbook, authenticated membership, scoped tokens, health, heartbeat, snapshot/event sync, reconnect and restart recovery; no new public exposure or live deployment without approval.

Holodeck worker/holodeck-t005-b311cd at 9889550fe17e9a2d3b41c89f924eb1c82ef0457d implements authenticated private room service, authorized revision broadcast, single-use tickets, heartbeat, reconnect and restart, startup runbook and socket integration tests. Refreshed claim after stale cleanup; no live host or production auth verification claimed. Await CI.

Holodeck PR #9 squash merged at 66bf2c43944212c2fe39f2a2c9b6c0feb5f74c83. Latest head 9889550fe17e9a2d3b41c89f924eb1c82ef0457d passed all three checks; job 151355603833 verified 14 foundation tests and two actual HTTP/WS integration tests (auth, two peers, isolation, conflict, revoked ACL/catalog, restart, restore). Client regression and GitGuardian green. Real KR API/host deployment and headset validation remain downstream; asset authorization intentionally denies until catalog. Unlock t-007.
<!-- note:end t-005 -->

## t-007 — Implement shared VR and non-VR room client

<!-- note:begin t-007 -->
Same room on headset and browser, local rendering, keyboard/touch/controller controls, teleport/snap turn and comfort settings, reconnect and missing-asset fallback.

Holodeck worker/holodeck-t007-5b9a1c at 7ff678eeca171999dcce5152ec25207c5582ea57 implements authenticated room connection, validated revision rendering, local placeholders, touch movement, snap turn and desktop comfort speed, bounded reconnect and private scene clearing. Extended actual HTTPS/WSS browser integration suite for concurrent desktop/emulated Quest and restart. Await full CI; no physical device or production verification claimed. Admin launch and authorized mesh delivery downstream.

Holodeck PR #10 squash merged at 0330f2c64b843ab5baf478164532a804b0c083d0. Latest head bcb20985412269f87a09155cd61b4b511c448a84 passed all three completed checks. Browser job 151582211299 explicitly passed shared touch movement/authored spawn reset, simultaneous desktop and immersive emulated Quest authoritative revisions, XR pose and exit/re-entry, private-scene clearing and restart reconnect. Bootstrap and security green. Unlock t-008. Physical headset, authenticated production KR and actual mesh loading remain downstream; no deployment claimed.
<!-- note:end t-007 -->

## t-008 — Synchronize player avatars, presence and shared interactions

<!-- note:begin t-008 -->
Head/hand pose interpolation, desktop embodiment, join/leave and object interaction ownership, collision and authoritative state; test concurrent clients, packet loss and stale revisions.

Holodeck worker/holodeck-t008-76ce1b at eeba5146758b263c4cb79a1d1c0ec82040984259 delivers bounded ephemeral head/controller presence, interpolated avatars, stale/spoofed/cross-room rejection, disconnect cleanup, exclusive revision-scoped object leases and collision-checked durable moves, with socket and browser test extensions. Await full CI. Partial until desktop/XR interaction controls and remaining collision/pose verification; no physical device or live deployment claims.

Holodeck PR #11 merged at 35f0a51396605172d6b4be778a54c612b7696c51. Repaired Node 24 unsupported TypeScript parameter property in the interaction lease constructor. Latest head b77eb0465fd8b7bde8cd158c5281c3a8916ee784 passed bootstrap-tests, client-build (including browser integration), and GitGuardian; workflow 49361264075 succeeded. Remaining desktop/XR interaction controls and collision/pose verification; partial only, no physical headset or deployment claims.

Holodeck worker/holodeck-t008-b83e71 at 4918a57747c6c8d9f83971f86a0b6a281e412b0c adds lease-backed client placement, desktop/touch directional controls, shared pointer-picking path, authoritative confirmation and scoped viewer denial. Browser integration test extended for owner move and viewer denial. Await CI; immersive controller picking and richer collision/pose evidence remain. No physical or deployment claim.

Holodeck PR #12 merged at 6654dda00b25a6ffd7eaf5032db15adfe14c9891; latest head 4918a57747c6c8d9f83971f86a0b6a281e412b0c passed bootstrap-tests, client-build and GitGuardian, workflow 49383598843 succeeded. Browser smoke confirmed viewer move denial without disconnect, owner placement updates both clients, shared immersive revision, reconnect and restart recovery. Direct immersive controller placement and remaining collision/pose verification are not yet independently tested; partial t-008 only, no physical device/deployment claim.

Holodeck worker/holodeck-t008-7da913 at 481999bbfb2cc409df92d8548073386a428c2340 adds native XR trigger ray placement, deduplicated desktop picking, pinned IWER controller-trigger browser test, silent pose expiry/recovery and stale lease socket assertions. Await full CI. Existing collision checks are bounded proxy placement, not arbitrary mesh physics; physical headset testing remains a later readiness check.

Holodeck PR #13 merged at c3bf18a611708b5ff7ee6eb7a018c4c5488805dc; latest head 481999bbfb2cc409df92d8548073386a428c2340 passed all three checks in workflow 49390363667. The pinned IWER Quest 2 scenario drove native controller trigger selection and placement, verified exact durable coordinates and desktop revision propagation; socket tests passed lost tracking expiry/recovery, stale lease rejection, viewer denial, exclusive ownership and conservative proxy collision. Existing desktop/touch placement, avatar interpolation and join/leave coverage remain green. Scope complete for t-008; arbitrary mesh physics and physical two-headset readiness are not claimed. No live deployment.
<!-- note:end t-008 -->
