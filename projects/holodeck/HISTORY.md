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

## t-026 — Define private media library catalog and authenticated read-only source adapter

<!-- note:begin t-026 -->
Default Alexandria roots /mnt/user/pc/music, /mnt/user/pc and /mnt/user/personal plus Admin-configured custom roots; map to explicitly provisioned read-only service access, never expose raw paths to clients. Stable opaque library/item IDs, scoped role and maturity checks, paginated metadata and bounded indexing, overlapping-root dedupe, format/size limits, no symlink escape, path traversal, hidden/config/secret file indexing, arbitrary URLs or public mount. Personal and broad roots disabled for nonauthorized users by default; no live scan or deployment before provisioning approval. Evaluate existing Plex/library metadata only as an optional read-only adapter, not a dependency.

Holodeck worker/holodeck-t026-52bd8e 141b604a5c8fb290741458a95415a091dfd911e5 delivers a bounded read-only media catalog foundation, exact Alexandria default descriptors, explicit per-library user authorization and reviewed-general classification, opaque stable HMAC IDs, paginated item/folder metadata, nested root isolation and link/hidden/active-format exclusion with synthetic tests. No live filesystem scan, HTTP or streaming enabled. Remaining verified maturity policy, safe authenticated range streams, incremental index, host provisioning and actual integration. Return ready after green merge.

Holodeck PR #18 merged at 7aeb5d2051ba162a27119396bd7da5d92259c081; latest head 141b604a5c8fb290741458a95415a091dfd911e5 passed bootstrap-tests, client-build and GitGuardian. Private metadata catalog foundation on main. Remaining secure streaming, HTTP integration, index, maturity and host evidence. No live scans or deployment.

Holodeck worker/holodeck-t026-0c73fe c018b3fc4167aa6254e2a0cd423619cfbe87cecb delivers opt-in authenticated HTTP library/folder/item browsing and bounded 4 MiB single-range delivery, content signatures, opened-file identity and path checks, pre/post read authorization, four concurrent requests, a 15-second single-root lookup cache, and synthetic tests for ranges, revoked access, invalid signatures and replaced paths. Production startup intentionally does not provision roots. Remaining browser-compatible authorization transport, incremental index, maturity-aware policy, Admin configuration and actual read-only host verification. Return ready after green merge; no live scan or playback claimed.

Holodeck PR #19 merged at a04a8251647c76720004f1c8fd55a4df2681e915; latest head c018b3fc4167aa6254e2a0cd423619cfbe87cecb passed all three checks. Authenticated range delivery on main. Browser-compatible authorization, incremental indexing, configuration and host verification remain. No production scan or deployment.

Holodeck worker/holodeck-t026-7f91ce cafa087d0dff6d47a69cc5f98facb1ff7a1a1047 implements opt-in HTTPS browser playback sessions with scoped HttpOnly Secure SameSite cookies, short expiration, same-actor renew/revoke, file version pinning and per-chunk reauthorization, native full/range GET and HEAD, bounded streaming, client helper, synthetic API and real browser WAV metadata/seek tests. No real files or deployment. Remaining incremental indexing, maturity-aware policy, Admin configuration and host verification; return ready after green merge.

Holodeck PR #20 merged at 8285aff6acc2661ad57a092ce51d7ba4abeaa223; final head cafa087d0dff6d47a69cc5f98facb1ff7a1a1047 passed all three checks including Chromium native WAV metadata/seek. Browser-native scoped playback delivered. Incremental index, maturity-aware configuration and actual host verification remain. No production deployment or actual library scan.

Holodeck worker/holodeck-t026-3a9df2 dcb8f1227dc098d76d3760e674945aafff71794e implements bounded revisioned in-process media snapshots, LRU and aggregate entry budget, same-root refresh coalescing, constant-time item lookup, stable pagination conflict detection, folder hierarchy, recursive selection and filename search. Added synthetic tests. Full tree refresh on expiration, not a durable incremental filesystem index; no real library scan. Remaining provisioned startup configuration, maturity and host verification; return ready after green merge.

Holodeck PR #21 merged at ebd1b89dde57a107c9d1484ab6002420378c709c; latest head aa0017a1568f8ec4cb4836d4492561fa63a46855 passed bootstrap-tests, client-build and GitGuardian after Node 24 strip-only constructor fix. Together with merged PRs #18-20, completes the private catalog and read-only adapter: approved root configuration, stable opaque IDs, role and explicit user checks, restricted/unknown/mature roots fail closed, bounded revisioned metadata and native authenticated HTTPS playback. Startup opt-in, no host access or production deployment. Bounded snapshots meet the indexing scope; actual large-library performance, read-only service-account ACLs and physical/host verification remain in t-031. No mature-content access granted. Optional Plex integration not required.
<!-- note:end t-026 -->

## t-034 — Build Cube World arena, game launcher and workout interaction foundation

<!-- note:begin t-034 -->
Add Cube World as an authorized destination with a satirical televised cube-carnage arena, announcer/studio overlays and mode selector for blaster, time attack and rhythm. Everything is cubic: procedural original geometry, targets, audience, arena props, drone cameras and neon voxel fragments, with bounded reusable effects and high readability. Reuse existing runtime and identity; portable deterministic game session rules independent of renderer. Desktop mouse/keyboard and touch practice plus Quest controller input, adjustable standing/seated reach and target height, hand dominance, stationary play, optional dodge/squat targets, safe pause/exit and rest prompts, no compulsory physical stepping or artificial locomotion during play. Reduce flash, splatter, particles and intensity on demand; no unverified calorie estimates. Synthetic input tests and frame/resource budgets.

Holodeck worker/holodeck-t034-b6d4a9 e31f3641e34c36557a8120625c8d30bda31affc0 delivers a separate procedural local Cube World studio arena, deterministic bounded unranked target practice, 60-second timer, hits/accuracy, seated/standing fixed camera, announcer, start/pause/exit, pause on hidden/blur and local scene restoration. Added unit and browser entry/pause/exit tests. No generated assets, production access or deployment. Remaining authenticated room destination, immersive controller integration, calibrated reach and complete launcher/comfort controls. Return ready after green merge.

Holodeck PR #28 merged at a3434086919008e160994022ce94600c39ded97f; head e31f3641e34c36557a8120625c8d30bda31affc0 passed all three checks including browser entry, seated practice, pause and exit. Local procedural arena and deterministic practice on main. Remaining native XR controls, authorized destination, calibration and launcher.

Holodeck worker/holodeck-t034-79f8cd 7e77271187cf4f67115482b5f9b7c0ad4b41998d adds independent stationary WebXR practice, native controller trigger rays, grip start/pause, head-relative arena calibration, compact/standard/wide reach and left/right/both controls, in-world scoreboard, visibility/system-exit pause and Quest emulator smoke. Physical comfort, authorized persistent destination and complete mode launcher/effects controls remain. Return ready after green merge. No deployment or live media.

Holodeck PR #29 merged at c3d8898e1c4c5e1056ab713e946011a0f28a6c17; final head 7e77271187cf4f67115482b5f9b7c0ad4b41998d passed all three checks including Quest emulator practice. Native stationary XR practice on main. Remaining authenticated destination and launcher/comfort polish, actual headset evidence. No deployment.

Owner will physically test the current client when at Ferngrotto; explicit new direction prioritizes Mushroom Throne end-to-end generation. No implementation branch or device test for this claim. Existing native XR practice remains on main.

Holodeck worker/holodeck-t034-launcher-f6c92d at 4fe39aefceb1981f12db89b6e146a57fc83b06d8 adds a truthful mode launcher, bounded target-height and reach placement, reduced glow, keyboard aiming and shooting, pause/reset, deterministic comfort tests and browser smoke assertions. Existing stationary Quest trigger/grip remains. Remaining authorized destination binding and physical evidence; other modes stay dependency-gated. CI not yet run; return ready after green merge. No deployment or production writes.

Holodeck PR #47 merged cc358f8eb518df3c3a5668c46f539c539a76b72d; all three latest-head checks completed green. Partial implementation; remaining acceptance in the roadmap and PR remains open. No deployment or physical headset evidence claimed.

Holodeck worker/holodeck-t034-destination-a7c1e9b4 at d2ade07f7cb71fa014cd606d2e0dc972375543d5 binds the private practice launcher to explicitly configured room UUIDs, existing human identity/ACL/catalog checks and current room revision. Active arena pauses/exits on authorization loss; original guest practice and persistent room state remain separate. Added HTTP authorization and browser entry/return/disconnect assertions. CI pending; no configured live room, deployment or physical Quest test claimed. Review full t-034 acceptance after merge; no dependent task claimed.

Holodeck PRs #28, #29, #47 and #53 deliver the original procedural studio, bounded deterministic practice, flat/keyboard/touch and native Quest-emulated controller input, calibrated comfort, honest mode launcher, reduced glow, pause/rest/reset/exit, and server-authorized configured destination with fail-closed teardown. #53 merged 33fbf2915a6bf19cdf975a61bf241045d574a26f; head d2ade07f7cb71fa014cd606d2e0dc972375543d5 completed bootstrap-tests, client-build/browser and GitGuardian successfully. Engineering foundation complete; actual configured host room, physical Quest comfort/frame-time and all mode/effects acceptance remain explicit integration/playtest evidence under t-035 through t-038 and t-042, not claimed here. No deployment or production configuration changed.
<!-- note:end t-034 -->

## t-035 — Deliver Cube Carnage blaster combat and wave progression

<!-- note:begin t-035 -->
Dual fictional energy blasters, flying cube enemies in varied scales and patterns (swarm, zigzag, orbit, armored, splitting, rush and ranged projectile patterns), readable attack telegraphs, waves, combos, accuracy and escalating difficulty, modular giant cube boss and satirical announcer. Seeded spawn schedules and bounded fixed-step simulation, pooling and responsive hits; capped projectile and particle counts. Distinct relaxed/endurance and competitive rulesets, adjustable target reach, seated/standing alternatives, optional dodges, no forced locomotion or extreme reach. Cartoon cubic fragments and adjustable stylized splatter, no realistic gore. Local feedback, pause/resume, restart, score summary and synthetic controller/desktop tests.

Holodeck worker/holodeck-t035-waves-4f8a2cd1 at 3fad081fe385392285701488003e8ec835be6aef adds pure versioned fixed-tick seeded five-wave simulation, eight enemy patterns, armor, splitting, boss, bounded enemy positions/count/session, hit cooldown, combos, score and escape accounting. Unit tests cover repeatable runs, bounds, pause, invalid hits and expiry. No playable combat client, ranged projectile attacks or verified ranks yet. Return ready after green merge for pooled mesh/controller integration and effects. CI pending; no deployment.

Owner requests early draft PRs and independent work during CI. PR holodeck#58 extended at f0507ad2fd0734abde88c6260dedb16b28b27735 with playable unranked mode, bounded pooled meshes, shared input rays, difficulty, score/wave/streak and safe pause/reset, browser assertions. Draft converted ready after scoped diff inspection. Latest-head CI pending. Remaining projectile attacks, optional dodge targets, effects, handheld visuals and physical evidence; return ready after green merge. No deployment.

Holodeck PR #58 merged cc06b79f50750e80831232b2e918faebd9ef4621; all three latest-head checks passed. Partial implementation; remaining integration and acceptance remain open. No deployment or physical headset evidence claimed.

Existing draft Holodeck #63 updated to 23216cfed79e3c2399b7beb3c1f871df19222a8c by merging current main and integrating the fixed 64-mesh cosmetic particle pool, seeded kill bursts, bounded expiry, reduced effects, pause/reset/exit cleanup and actual enemy XR target telemetry. Scoped five-file diff inspected. Earlier pure effects checks green; integrated head CI pending. Return ready after merge for projectile attacks, dodge options, handheld blaster visuals and remaining acceptance; no deployment or physical headset evidence.

Holodeck PR #63 merged 662ec90e54b69d5d09810da3c5bba922a2dbc838 at exact head 23216cfed79e3c2399b7beb3c1f871df19222a8c after all three checks passed. Bounded cosmetic voxel splatter and target telemetry; projectile integration and physical tests remain. No deployment. Return ready for remaining acceptance.

Holodeck #69 at f5e05c31b49df4d076952700ebaf77a49344711b merges current main and delivers playable deterministic ranged projectiles, bounded 12-mesh pool, shared input ray intercepts and cooldown/score, stationary expiration, summaries, pause/reset/exit and tests. Pure initial head green; integrated head CI pending. Return ready after green merge for visible blasters, optional movement targets, modular boss and remaining acceptance. No deployment or physical headset evidence.

Holodeck PR #69 merged e227951b32b4dd8bb01a3f1b95b25f591bd509fc at exact head f5e05c31b49df4d076952700ebaf77a49344711b after all three checks passed. Playable deterministic ranged intercepts landed; remaining boss, blaster and playtest scope stays open. No deployment. Return ready for remaining acceptance.

Holodeck #78 exact head 47dec95859b454dc5737718f0ceb8eb3be8b77ea passed all three checks and scoped diff inspection; boss armor, dual energy emitters, optional small standing movement with stationary alternative, and competitive practice ruleset complete remaining engineering slice. Promote after verified review. Full physical headset/performance evidence remains t-038; ranked authority t-036. No deployment.

Holodeck #78 merged 4dd1af4c5e52dc0e726da9267ff2fbca572a970f at exact head 47dec95859b454dc5737718f0ceb8eb3be8b77ea, all three checks passed and canonical review confirms remaining engineering acceptance. Boss armor, dual emitters, optional movement, stationary alternatives and competitive practice landed; physical comfort/performance tracked in t-038 and ranked authority t-036. No deployment.
<!-- note:end t-035 -->

## t-036 — Implement Splatter Sprint time attack and verified leaderboards

<!-- note:begin t-036 -->
Seeded replayable fixed-duration or course-clear challenges, timer, accuracy, combo and completion scoring, personal bests and ranked leaderboard by challenge seed, duration, ruleset version, difficulty, device/input mode and assists. Server-issued run identity, bounded input/event receipt, authoritative timing and deterministic validation/replay, reject forged, duplicate, impossible or stale submissions, no claim of cheat-proof VR tracking. Use existing Kind Robots authenticated persistence or a reviewed adapter with stable user identity; no second account system, no client-only trusted scores. Practice/modded runs remain unranked, leaderboard opt-in within authorized users, no public data publication. Version rules and test tie-breaking, retries, authorization, score tampering, network loss and replay parity.

Holodeck #85 head a2710bb32e96214e3e4811530f2a424e2a69f825 implements playable unranked deterministic 30/60/90-second Sprint, three difficulties, fixed ticks, cooldown, combo/accuracy/score, desktop and native XR shared input, pause/reset, unit and browser input tests. Scoped six-file diff inspected; CI pending. Return ready after green merge for server-issued runs, ray receipt replay, authenticated leaderboard and personal bests. No deployment or physical evidence.

Holodeck PR #85 merged 1d347c373c793722fff8c147dffdefb06e08ee98 at exact head a2710bb32e96214e3e4811530f2a424e2a69f825 after all three checks passed. Playable unranked timed Sprint landed; authoritative replay and leaderboard remain. No deployment. Return ready for remaining acceptance.

Holodeck #89 head 69be6dd64ebbae0051e75064728d8f5255d63cab implements bounded ephemeral server-issued runs, current human identity and authorized room revision, monotonic timing/expiry, idempotent identical submissions, shared deterministic geometry and score replay, unit and HTTP authorization tests. Scoped six-file diff inspected; CI pending. Return ready after green merge for native/desktop receipt capture, durable personal bests and authorized opt-in rankings. Explicitly unranked; scripted rays possible, no deployment or physical evidence.

PR #89 bootstrap-tests initially failed on Node 24 strip-only TypeScript parameter property in SprintRuns. Replaced with explicit readonly clock field and constructor assignment at 344c48f5310f6a79dc4a1194b48d5bcb4cb85369. Fresh checks required; no green claim for this head. Return ready after merge for client receipts and persistence.

Holodeck #89 squash merged 6220909b1b08d38c86fc4be900d4eb8b4cf32eb4 from exact head 344c48f5310f6a79dc4a1194b48d5bcb4cb85369 after all three latest-head checks passed. Private authenticated ephemeral Sprint issuance and replay foundation delivered, explicitly unranked. Native client receipts, durable personal bests, opt-in leaderboard and physical device evidence remain. Partial, return ready.

Holodeck #92 head d225c92f4f189dd388da1d2fd5ad35c2b955014c implements opt-in private server issuance, scoped room transport, arena-local keyboard/pointer/XR ray capture and shared deterministic hit geometry, bounded receipt parsing, server replay comparison, interruption downgrade and offline practice; unit and browser tests. Scoped eight-file diff inspected; fresh CI pending. Return ready for durable personal bests, authorized opt-in leaderboard and remaining acceptance. No ranked persistence, deployment or physical evidence.

Holodeck PR #92 merged 5fd730b417b152306537c30c2f185dee09693159; final head a11976199854906dbd003243704dd314b2d322a7 passed all three checks and scoped eight-file review. Native private Sprint client replay receipts landed. Durable personal bests, opt-in leaderboard and remaining acceptance stay open. No deployment or physical evidence.

Holodeck #96 exact head 8ebbb346739e1f2ea0fe97aef169c7c3c9ac7882 merges current main and integrates durable private personal bests into authenticated replay submission and account-scoped read route, with client best display and restart/concurrency/corruption/HTTP tests. Initial adapter green; scoped integrated eight-file diff inspected, fresh CI pending. Return ready for explicit opt-in private leaderboard and remaining ranked/session lifecycle acceptance. No live data, deployment or physical evidence.

Holodeck #96 merged 937ee73bd377a401a99f361ff9657a459a1955ce from exact head 8ebbb346739e1f2ea0fe97aef169c7c3c9ac7882 after all three checks passed. Authenticated durable personal bests and private read/display landed. Return ready for opt-in private leaderboards and lifecycle acceptance. No deployment or physical evidence.

Holodeck #102 head 45bdfaaa2d84e293888845c46460ca21484c364f integrates authenticated private room ranking, explicit run-bound consent, durable per-challenge withdrawal epoch, anonymous rows and deterministic ties, unfinished run cancellation and client controls. Initial storage draft all checks passed; integrated eleven-file scope inspected; fresh CI pending. No deployment, public sharing, physical or live data evidence. Return ready for final lifecycle and client acceptance after green merge.

Holodeck #102 squash merged f303821643a24adbf14176abd8f05ec119876544 from exact head a545dd088f316011b0d8ae3d3639f39eed3e69b0 after bootstrap-tests, client-build and GitGuardian all completed successfully. Private opt-in standings, withdrawal and cancellation landed. Return ready for completed client receipt acceptance and timing/retry audit. No physical or deployment evidence.

Holodeck #119 draft head 64b58e541ef7767d6dd6fd96095a425ee8a160f9 adds completed 30-second ranked Sprint through synthetic HTTPS browser fixture, checks replay, personal best, standings and withdrawal. Corrected paused-run reset before issuance. CI pending. No physical or production evidence.

Holodeck #119 squash merged 7031cb2e81c1b2087d8675f71706c37d52a29b86 from exact head 64b58e541ef7767d6dd6fd96095a425ee8a160f9 after all three checks passed; client-build log confirms browser smoke execution. Completed synthetic HTTPS ranked challenge, replay, private best, standings and withdrawal acceptance. Prior unit/HTTP tests cover tampering, expiry, retry and authorization. Physical headset and performance evidence remain t-038; no cheat-proof tracking claim or deployment.
<!-- note:end t-036 -->

## t-027 — Build in-game music player with private and room playback

<!-- note:begin t-027 -->
Search/browse albums, artists, tracks and folders from /mnt/user/pc/music; queue, play/pause, seek, previous/next, shuffle, repeat, playlists, remembered per-user volume and mute, no unsolicited autoplay. Compact desktop/touch and VR controls, personal listening independent of room playback, optional room ambience and spatial audio, voice/chat ducking and local mute. Authorized byte-range streaming and codec fallback; no media redistribution.

Holodeck worker/holodeck-t027-a84e2b 7dcbdc3e64cb9c3b363b4e01364336d7688cc92b delivers first desktop/touch personal music panel with authorized library/folder browsing, filename search, paginated tracks, bounded queue, explicit playback, native seek/volume/mute, next/previous/shuffle/repeat, renewable sessions and disconnect cleanup. Added synthetic Chromium panel smoke. Remaining full folder pagination, album/artist tags, persisted per-user playlists/settings, headset controls, codec fallback and optional room ambience/voice ducking. Return ready after green merge. No real library scan or deployment.

Holodeck PR #22 merged at 4770dabab56359874f8e012a0f302031267a6f68; latest head 7dcbdc3e64cb9c3b363b4e01364336d7688cc92b passed all three checks including browser music-panel smoke. Personal player on main. Remaining full folders, album/artist metadata, persistence, headset controls, codec fallback and shared ambience. No production deployment.

Holodeck worker/holodeck-t027-9d7bc1 50b21b2c53624c5c2f0b0f5855b9cff413926db3 adds parent-scoped paginated folder browsing, account-scoped local volume/mute/shuffle/repeat preferences, continued track paging, queue removal and nonrepeating shuffle cycles. Added catalog and preference tests. Remaining persisted playlists/global settings, metadata tags, in-headset controls, codec fallback and shared ambience; return ready after green merge. No real media or deployment.

Holodeck PR #24 merged at 66fe0a8496160f8f1688636361a5c2cf94a6072a; final head 50b21b2c53624c5c2f0b0f5855b9cff413926db3 passed all three checks. Folder navigation, queue improvements and account-scoped device preferences on main. Metadata, global playlists/settings, immersive controls, codec fallback and shared ambience remain.

Holodeck worker/holodeck-t027-music-xr-9fe21b at 32d15259e21d76eb4d52ecb60225ba93155e39f4 adds private music tablet page with existing authorized personal-player play/pause, previous/next, mute, bounded seek and disabled unavailable actions; separate shared media controls and hit-region tests. CI and physical headset evidence pending. Remaining in-headset discovery/queue editing, metadata, global playlist/settings, codec fallback and optional shared ambience; return ready after green merge. No live media, new queue or deployment.

Holodeck PR #49 merged at 28400d692652a7ec2c2abdd1e33c77b7e69132a3; final head 32d15259e21d76eb4d52ecb60225ba93155e39f4 passed bootstrap-tests, client-build (typecheck, build and browser smoke with test-only XR emulator), and GitGuardian. Private tablet music playback controls on main. Remaining discovery/queue editing in XR, metadata, global playlists/settings, codec fallback and optional shared ambience. No live library or physical headset tested or deployment performed.

Holodeck worker/holodeck-t027-xr-discovery-b9e42f71 at 230ded6977a67c5438f247e8867eb21320047a08 adds private headset music library and folder traversal, pagination, track selection, queue and explicit play through the existing authorized personal player, plus stale result invalidation and tablet hit-region tests. CI pending; text search, global named playlists/settings, metadata, codec fallback and room ambience remain. Return ready after merge. No deployment or live library access.

Holodeck PR #59 merged ee5690d19e89842d6e4f198ae754cafbde70f3a2; final head 230ded6977a67c5438f247e8867eb21320047a08 passed bootstrap-tests, client-build and GitGuardian. Private XR library/folder browsing, track pagination, explicit play and queueing on main. Remaining text search, named playlists/global settings, metadata, codec fallback and shared ambience. No physical headset, live library or deployment.

Holodeck worker/holodeck-t027-mp3-metadata-2e7a4c91 at 3cbe189421adfe5d916a97e2b4f08001f7bf5ca1 indexes bounded MP3 ID3v1/v2.3/v2.4 textual title/artist/album fields through the existing authorized catalog, with stable IDs, revalidated file descriptors and independent per-refresh I/O limits. Music search and track display consume actual tags; filename fallback, malformed and unauthorized cases covered by synthetic tests. CI pending. FLAC/Vorbis/M4A tags, grouped browse, global playlists/settings, headset text input, codec fallback and shared ambience remain. No live library or deployment; return ready after green merge.

Holodeck PR #70 merged at fad649d188ad05380c2d33bc409469a2ea313123; latest head 3cbe189421adfe5d916a97e2b4f08001f7bf5ca1 passed all three checks. Bounded actual MP3 metadata and searchable tags on main. Remaining formats, grouped browse, persistent playlists, headset text entry and ambient/spatial audio. Serendipity Media-tab metadata companion PR kind_robots#7517 opened. No live media scan or deployment.

Holodeck worker/holodeck-t027-flac-tags-d6e19b4c at 6831a71315e1ff35bc71d5d9a1670407f76cad71 extends the same authorized catalog metadata/search contract to native FLAC Vorbis comments, bounded header traversal and byte/file budgets, no artwork reads, UTF-8 text allowlist, stable IDs and synthetic malformed/budget/authorization tests. Both Serendipity and Holodeck consume the existing optional metadata fields. CI pending. Ogg/M4A tags, grouped browse, playlists, headset text entry and ambient/spatial audio remain. Return ready after green merge. No live library access or deployment.

Holodeck PR #76 merged 3850dfe15de27b4a2095b1e69a5f2ffa9d872a9a at exact head 6831a71315e1ff35bc71d5d9a1670407f76cad71 after all three checks passed. Bounded FLAC metadata landed; other formats and remaining media acceptance open. No deployment. Return ready for remaining acceptance.

Holodeck worker/holodeck-t027-group-browse-a8f2d713 at 3161669c9b4ed0b954addf037fd3a115893cf93f adds revisioned authorized album/artist grouping endpoint, opaque group IDs, exact track filtering, same-name album separation, counts and paginated flat music-panel mode selection. Untagged tracks remain accessible by folder/search. Synthetic authorization, count, pagination and stale snapshot tests. CI pending; native headset mode switch, Serendipity group UI, playlists, other formats and spatial audio remain. Return ready after green merge. No live media or deployment.

Holodeck PR #84 merged 822ff264073f5ea8ec5e81ffa9330bb872115438 at exact head 3161669c9b4ed0b954addf037fd3a115893cf93f after all three checks passed. Authorized album and artist grouping landed; headset browse and remaining media acceptance open. No deployment. Return ready for remaining acceptance.

Holodeck worker/holodeck-t027-xr-grouping-f19a8b62 at da5239960f3505944e4fdcdecbad8f1f09ef80e2 exposes native headset folder/artist/album mode switching through existing private player, with group labels, disabled folder-only actions in group modes, loading guards and stale revision refresh. Hit-region and browser smoke regression coverage; exact six-file scope inspected, CI pending. Named playlists, native text entry, Serendipity group browsing, further formats and shared ambient/spatial audio remain. Return ready after green merge. No live media, physical headset or deployment.

Holodeck PR #86 merged 83a808aeb24530e1f6584e4705d47b0888cf22fa at exact head da5239960f3505944e4fdcdecbad8f1f09ef80e2 after all three checks passed. Native tablet folder/artist/album browsing landed; playlists and remaining formats/physical verification remain. No deployment. Return ready for remaining acceptance.

Holodeck worker/holodeck-t027-playlist-store-5c7b92e1 at 0b6156e1a01b1d52abe002d1eeb58652d44995a4 adds account-scoped revisioned named playlist GET/POST on the existing HTTPS private media service, atomic persisted snapshots under the existing trusted room root (single owning process), bounded opaque audio references and catalog authorization at every read/write. Synthetic account isolation, restart, CAS, malformed input and revoked-reference tests. Scoped five-file diff inspected; CI pending. No DB migration, second catalog, actual media scan or deployment. UI save/load, authorized track-label resolution, HTTPS end-to-end tests, other formats, headset text entry and shared spatial audio remain. Return ready after green merge.

Holodeck PR #98 merged 218d09d630488120b7682e87aeec865503caae12; exact head 0b6156e1a01b1d52abe002d1eeb58652d44995a4 passed all three checks and scoped five-file review. Account-scoped private playlist persistence and authorization landed. UI save/load, authorized label resolution, HTTPS integration tests, spatial audio and remaining acceptance stay open. No deployment or live media access.

Holodeck worker/holodeck-t027-playlist-ui-4d8b71e3 at 7acb22fc8b642691f692402b5ff99257e3039600 connects private named playlists to the flat/touch player, with authorized labels, explicit save/replace/load, revision conflicts, disconnect cleanup and no autoplay; blocks writes when hidden references would be lost. Synthetic HTTPS browser smoke expanded; CI pending. Return ready after green merge. XR playlist controls, other formats, native search, shared ambience and physical verification remain. No live media access or deployment.

Holodeck PR #105 merged 19e68373e42d764dca0bad3d620a3daf7f5181c3 at exact head 73573113cf40844c0f57f8a6f98ff09b93e1100a after all three checks passed, including synthetic HTTPS playlist save/load and playback. Flat/touch private playlist controls on main. XR controls, native search, remaining formats, ambient audio and physical verification remain. No deployment or live library access.

Holodeck worker/holodeck-t027-xr-playlists-6e2b89f1 at e9ccbe11638f87af9e125fdf13dd575482e07bc7 reuses the private tablet keyboard for music search and playlist naming, adds explicit refresh/cycle/load/replace/save, and retains existing authorization, CAS, no-autoplay and disconnect cleanup. Five-file scope and hit-region/keyboard bounds tests inspected; CI pending. Return ready after merge for additional formats, global preferences, codec fallback, spatial ambience and physical verification. No deployment or live media access.

Holodeck PR #112 merged fd8746d93735303f4275bcffdaef650c671c47fe at exact head e9ccbe11638f87af9e125fdf13dd575482e07bc7 after all three checks passed. Private XR playlist and search controls on main; additional formats, global preferences, codec fallback, spatial ambience and physical verification remain. No deployment or live media access.

Holodeck worker/holodeck-t027-ogg-tags-9c4bfa72 at 4e59395f9c2dd9052aa5b1e151104cf4e5b4bef9 adds bounded Ogg Vorbis and Opus comment metadata under the existing private catalog, aggregate budget and file revalidation. Synthetic packet continuation, malformed headers, budget, no-audio-read and catalog authorization/search tests added. Five-file scope inspected; CI pending. Return ready after green merge for M4A, global settings, codec fallback, spatial ambience and physical verification. No deployment or live library access.

Holodeck PR #115 merged b831134e38ed1bd367bf31ae190de49fdbfdca05 at exact head 4e59395f9c2dd9052aa5b1e151104cf4e5b4bef9 after all three checks passed. Ogg and Opus catalog text metadata and synthetic authorization/budget tests on main. M4A, global preferences, codec fallback, spatial ambience and physical verification remain. No live media access or deployment.

Holodeck worker/holodeck-t027-m4a-6b80c4e2 at 85554574a2d713d2cffa57793b35d200aa03b747 adds bounded M4A iTunes title/artist/album tags, validated nested box bounds, budget and filename fallback; skips media and cover payloads. Synthetic reader and authorized catalog tests added, five-file scope inspected. CI pending. Return ready after merge for global settings, codec fallback, spatial ambience and physical verification. No deployment or live media access.

Holodeck #121 squash merged 05bdc5dff074952de00486974d413320b7d7a38f from exact head 85554574a2d713d2cffa57793b35d200aa03b747 after all three checks passed. Bounded M4A metadata reader and authorized catalog search tests landed. Return ready for remaining preferences, codec fallback, ambience and physical acceptance. No live media or deployment evidence.

Holodeck worker/holodeck-t027-preferences-b384c912 at 02b71e346523ea9e627bcaeb19ce5252b3a9f5f1 adds authenticated private account volume/mute/shuffle/repeat settings with CAS, automatic read on connect, explicit save/load, local fallback, stale response and disconnect guards. Six-file scope and synthetic store isolation/validation tests inspected, CI pending. Return ready after merge for native headset settings actions, codec fallback, spatial ambience and physical verification. No live data or deployment.

Holodeck #125 squash merged 129fd8ee763352a3493329b82ddef14f53ee039f from exact head d630af80184ac7a9249c013768c0e202cad3fa5e after all three checks passed. Account preferences, native tablet settings and synthetic HTTPS browser round-trip landed. Return ready for codec fallback, room ambience and ducking. Physical verification remains outstanding; no deployment.

Holodeck worker/holodeck-t027-codecs-2df79c41 at b02b9f98fd07774b29989346c1e2e11bed5519d4 adds explicit private codec fallback via operator-configured existing FFmpeg, fixed MP3 output, bounded source/output, deadline and concurrency, no network or paths, original authorization and revision checks on grant use. Desktop/XR explicit retry controls and synthetic grant/range/revocation/capacity tests added. CI pending; real FFmpeg, live library, Quest and deployment unverified. Return ready after green merge for spatial ambience/ducking and physical verification.

Holodeck #128 squash merged 25f42e9863d2429ab35958d281a8d79acc86265b at exact head b02b9f98fd07774b29989346c1e2e11bed5519d4 after all three checks completed successfully. Explicit private compatible-audio fallback and bounded local conversion grants landed, with synthetic authorization, range and capacity tests. Return ready for spatial ambience and ducking. Operator-configured FFmpeg, real codecs, hardware and deployment unverified.

Holodeck #128 merged 25f42e9863d2429ab35958d281a8d79acc86265b from exact head b02b9f98fd07774b29989346c1e2e11bed5519d4 after all three checks passed. Explicit bounded compatible audio fallback on main, disabled until operator configuration. Remaining spatial ambience and ducking; physical Quest and actual FFmpeg unverified. No deployment.

Holodeck worker/holodeck-t027-room-mix-4c89ef21 at 8964d4145668b08cd6e1f9de93ede0f3e335b14a adds independent room gain/mute, desktop and headset controls, voice ducking via local push-to-talk and recent audible remote RTP activity with bounded hold, safe mute reset on new sessions and no changes to private music or authoritative room state. Synthetic mixer, tablet and two-client browser regression coverage added; CI pending. Return ready after green merge for spatial speaker placement and physical/mixed-workload verification. No live media access or deployment.

Holodeck #132 verified merged b7bc8c2a84261b252f292d6403c3294912f6e039 from exact head 8964d4145668b08cd6e1f9de93ede0f3e335b14a; bootstrap-tests, client-build and GitGuardian all completed successfully. Independent local room gain/mute, native mix controls and bounded voice ducking landed. Return ready for spatial speaker placement and physical/mixed-workload evidence. No live media or deployment verified.

Holodeck worker/holodeck-t027-codec-proof-8ca2e51b at cd5596c5a67fb1813773f2e5dfb1338c745edd0a adds actual production converter verification in existing FFmpeg-equipped client CI, synthetic WAV/FLAC/Vorbis/Opus/AAC/fragmented M4A inputs, decoded MP3 duration/signal checks, malformed/unsupported/cancelled/oversize cases. Three-file scope; CI pending. No live media, installation beyond existing CI, or deployment. Return ready for final software readiness reconciliation alongside t-028 spatial PR #134; physical/operator evidence remains t-031.

Software scope complete. #136 merged 06b1d982c7e7057fca0c007eda70f31dabedff32 from cd5596c5a67fb1813773f2e5dfb1338c745edd0a, all three checks successful; actual converter test decoded six generated formats and rejected invalid/cancelled/oversize inputs. #134 spatial speaker also merged f8c614cb26370699fd2b9959e7029f47d29ef85f, #132 local mixer/ducking, #125 account settings, #112 playlists, #121/#115 metadata, #128 fallback, desktop/XR controls and scoped byte-range playback. Physical Quest 2, operator FFmpeg provisioning and live mixed workload evidence remain explicitly in t-031; no deployment or personal media accessed. Complete agent software scope, unlock t-029.
<!-- note:end t-027 -->

## t-028 — Implement synchronized shared media room sessions

<!-- note:begin t-028 -->
One server-authoritative room-scoped playback state (item ID, play/pause, media time, server timestamp, revision, host/control policy), authenticated recipient checks at every browse/stream/share operation, explicit invitation/opt-in, late join, drift correction, buffering, host transfer and disconnect/revocation handling. Share a specific authorized item or album, never grant a whole parent directory or bypass recipient rights. Private personal sessions by default; no media bytes in world log or over presence messages.

Holodeck worker/holodeck-t028-5e61fa 8fa1570b04eb155708b329bea2317926e4a421f1 adds ephemeral room-scoped server-authoritative media timeline, exact command parsing, explicit authorized invitations and opt-in, revisioned host-only controls and transfer, file version checks, late join, departure and periodic revocation, plus unit and WebSocket integration tests. Remaining browser playback synchronization, clock offset, drift/buffering, visible controls and room-scoped playback lifecycle. Return ready after green merge. No live media or deployment.

Holodeck PR #23 merged at f0a68368499a19d050be395e8bd4c453294437a9; head 8fa1570b04eb155708b329bea2317926e4a421f1 passed all three checks. Server-authoritative shared timeline and consent on main. Remaining browser synchronization, clock/drift/buffering and visible controls. No live media or deployment.

Holodeck worker/holodeck-t028-82e5a1 cad7c6b957118c15818510a1a2dc32524cb8156a connects shared media timeline to browser UI, validated media events, explicit invitation acceptance, host controls, individual playback grants, local mute, monotonic clock probes, seek/rate drift correction and cleanup. Adds synthetic two-client Chromium opt-in/seek/end smoke and clock tests. Remaining room-bound grant lifecycle, friendly transfer picker, sustained playback evidence and immersive controls; return ready after green merge. No real media or deployment.

Holodeck PR #25 merged at 6f0cd525aa3ec9a3fec14ea6dbc06be4dbaba044; final head dfed7f579ae7b5334e90f3097fa137ffc5781eab passed all three checks, including two-client Chromium opt-in/seek/end and shared grant membership lifetime tests. Browser shared playback, clock correction, exact live room grant binding and leave/rejoin invalidation on main. Remaining friendly transfer picker, sustained playback evidence and immersive controls; no production deployment or real media access.

Holodeck worker/holodeck-t028-hostpicker-c4a2e9 at 2c2425a30b585c87bf95d1bbc5d3065eee921255 replaces raw peer ID entry with explicit host-only refresh and revision-bound eligible member selection, reusing authorized opted-in editor validation at transfer. Labels use account ID and short connection suffix since identity adapter supplies no names. Added parser, socket transfer and guest isolation tests and browser viewer-exclusion test. Remaining sustained playback and immersive controls. No deployment or physical media access. Return ready after green merge.

Holodeck PR #34 merged at 3b79468ef8115bdb945f8b92cd59bcab8d3054b1; latest head 2c2425a30b585c87bf95d1bbc5d3065eee921255 passed all three checks. Owner 2026-12-15 PT explicitly adds watching video together to the next shared-world prototype, alongside presence, voice, music and object interaction. Prioritize actual sustained synchronized video evidence and immersive controls in existing t-028, then cinema surfaces in t-029. No new task, deployment or exposure. Remaining sustained playback and immersive controls.

Holodeck worker/holodeck-t028-video-e6b41c at ccfdc41f487129927ba836add1cf5afa324757aa adds media tab with join/leave/play/pause/enable/mute using existing gated DOM handlers and server authority. CI generates a test-only 20-second moving VP8 WebM and exercises two-client actual video frame decoding, sustained time alignment, pause/seek, opt-in and grant revocation. Added hit-region tests. No new media source or production install. CI pending; physical tablet hit/readability and actual headset video remain unverified. t-029 cinema surface remains separate, no premature done.

Holodeck PR #35 merged at 637dd7e92a8511b64a7ba74a2f05b8bf3b1658f8; latest head d2dac41bb4fd184563364d72abfe9160e05e738a passed all three checks including two-client synthetic moving-video decode/play/pause/seek and revocation. Media tablet controls on main; actual XR targeting, physical playback, in-headset discovery/host/seek and broader integration remain. No deployment or live personal media access.

Holodeck worker/holodeck-t028-host-xr-d47be2 at 0f425894f0e0119e60a5c94c479c9aceb7e013eb adds a private XR Browse / host page for authorized library/type/item cycling, result paging, explicit paused host creation, and bounded revisioned host seek using existing shared media authority and monotonic clock. Hit-region tests and documentation added; CI pending. In-headset text search/host transfer and physical playback remain unverified, no new service or live media. Return ready after green merge.

Holodeck PR #51 merged a419fef14b1a1c516daedd05b6628f665da4ef99; all three latest-head checks completed green. Partial implementation; remaining acceptance in the roadmap and PR remains open. No deployment or physical headset evidence claimed.

Holodeck worker/holodeck-t028-xr-transfer-c8a5d173 at 5352cc373c310aafcd3f2fcb7fe8f77b1fe30a73 adds active-host tablet controls to refresh eligible members, cycle targets, and explicitly transfer authority using existing revisioned server commands. Targets clear on request/revision changes; hit routing follows the drawn mode and actions recheck current authority. Added regression tests; CI pending. Headset text search and physical controller/playback verification remain. Return ready after green merge. No production changes.

Holodeck PR #62 merged at 9b7cdd532da4a56fceba0135057f8a697bb58290; conflict-resolved final head 528a919b394ce85d264e25737f0f002feb4d08d2 passed client-build, bootstrap-tests and GitGuardian. Headset host handoff and current eligible-target controls on main. Native text search and physical playback/controller verification remain. No deployment or live media accessed.

Holodeck worker/holodeck-t028-search-8c73d119 at 2b3be4571ce67365f6050ae074660f8006db0d38 adds a bounded private on-tablet media search keyboard with explicit submit, authorized existing catalog search and disabled active-session search, retaining host seek and transfer. Hit region and editor tests added; five-file scope verified, CI pending. Return ready after green merge for remaining physical playback/controller verification and broader readiness; no deployment or live media access.

Holodeck PR #107 merged 37b58ef3be52aa5dee67c20f0fa28dd1c5343933 at exact head 2b3be4571ce67365f6050ae074660f8006db0d38 after all three checks passed. Native private catalog search on main; remaining physical controller/playback verification and broader readiness. No deployment or live media access.

Holodeck worker/holodeck-t028-spatial-36ac7f19 at 66a5b3ca9ef1e10bae526eaf3d071beee9fc8c55 implements optional fixed room-relative spatial speaker, distance attenuation and directional stereo from existing listener pose, single user-activated Web Audio graph and independent room mix/mute/ducking. Native tablet and desktop controls, synthetic math and two-client browser opt-in/isolation tests added. CI pending. Return ready for physical playback/controller verification; inform t-027 of spatial progress after merge. No live media access or deployment.

Software scope complete. #134 merged f8c614cb26370699fd2b9959e7029f47d29ef85f from corrected head 3b27ea5bc1d4c8944c58a6c5375ea6a00bd09008, three checks successful; previous native TypeScript strip failure fixed. Spatial room-relative stereo and attenuation, explicit opt-in, mute isolation and XR controls verified synthetically. Earlier #23/#107 and related PRs implement authorized timeline, host transfer, consent, clock correction and two-client browser moving-video playback/seek/revocation. Physical headset/controller and mixed workload verification explicitly tracked in t-031. No deployment or live media access. Unlock t-029 and t-032.
<!-- note:end t-028 -->

## t-072 — Implement isolated source-session bridge core and fixtures

<!-- note:begin t-072 -->
Engineering slice of t-045, separated to enable the first parallel wave specified in SPATIAL-ECOSYSTEM.md while authenticated inventory acceptance remains pending. Build the transport-independent allowlist/descriptor validation, focus ownership and release, session/revision/idempotency contract, failure/reconnect state machine and synthetic source adapter tests in Holodeck. Reuse existing room authorization and client abstractions; synthetic test IDs only until t-044 resolves real inventory. No production registry, source-session launch, credential forwarding, source API write, shared private projection or live activation. Test denial, expired/revoked access, stale/repeated action, focus loss and reconnect with deterministic fixtures. t-045 retains original live inventory dependency, actual source integration and end-to-end acceptance; do not treat this engineering slice as a playable room.

Holodeck worker/holodeck-t072-bridge-core-8b5f19de at 3a5107c1e45722c86b02a07d399a889aa78b66fa implements isolated private source-session controller, fixed descriptor validation, room/source authorization, focus ownership and invalidation, revision/operation checks, ambiguous response recovery and synthetic tests. No live routes, source writes or registry. CI pending; verify full task scope before completion.

Holodeck #140 merged 22360ccd1cbbbeb9014a0e599332e6380b235885; head 3a5107c1e45722c86b02a07d399a889aa78b66fa passed Holodeck CI 50141289769 (both jobs successful). Isolated fixture-only bridge scope complete. Actual source authorization integration, live inventory, supported game actions, desktop/XR launch and physical acceptance remain t-045. No deployment.
<!-- note:end t-072 -->

## t-073 — Implement isolated room editor core and revision fixtures

<!-- note:begin t-073 -->
Engineering slice of t-006, separated so private Admin acceptance does not block fixture-tested editor work. Reuse existing scene schema, room-service contracts and authorized command validation. Build local draft/selection, object/character placement commands, scoped undo, validation and conflict handling with deterministic synthetic rooms and in-memory fixtures. No new authoritative store, live writes, credential copying or route activation. t-006 retains original t-002 dependency and actual authorized location-backed CRUD, persistence, variants, role verification and launch acceptance; integrate this core there.

Holodeck worker/holodeck-t073-editor-core-3f7b8c2e at b6a3ab8a7a8a53322d056037dc0b3d4ae1fb9c14 implements private local room editor, existing scene validation and placement, catalog authorization, owner-only ACL changes, bounded undo/redo, revision receipts and explicit conflict reload, with six fixture tests. No live persistence or routes; CI pending.

Holodeck #144 merged 0910d99a1f7ce7bb377dbaf3aab900a4f6a0fb5b; head b6a3ab8a7a8a53322d056037dc0b3d4ae1fb9c14 passed CI 50145498201, both jobs successful. Isolated room editor scope complete; actual UI, authorized location-backed persistence, variants and launch remain t-006. No deployment.
<!-- note:end t-073 -->

## t-075 — Build isolated Beat Breaker rhythm scoring and gameplay

<!-- note:begin t-075 -->
Owner-approved parallel engineering slice of t-037. Build deterministic dual-blade directional hit rules, audio-clock timeline, calibrated offsets, pause/restart, difficulty and reach limits, score/accuracy/combo and synthetic chart fixtures. Exercise isolated practice without live song access or competitive publication. Coordinate chart shape with t-037; do not create a second analyzer or player. t-037 retains runtime integration, authorized challenges, personal bests and end-to-end tests.

Holodeck worker/holodeck-t075-scoring-ef46b920 at 4ecd359f334736b60483ffe608ca460bed85657e implements isolated existing-chart scoring, absolute audio position, calibration, difficulty and compact reach, direction/hand/position, combos and accuracy, pause/restart/finish and synthetic practice tests. No live media, controller adapter, rank publication or deployment. CI pending; close t-075 only after verified green merge.

Holodeck PR #157 merged 4e472e8e14e245c3f889c4336347fe7e00894f5a at exact head 4ecd359f334736b60483ffe608ca460bed85657e after bootstrap-tests, client-build and GitGuardian passed. Isolated directional scoring, calibration, reach, audio-clock practice and synthetic fixtures delivered. t-037 retains runtime integration and real music acceptance. Learning: share chart and calibrated placement between rendering and scoring; do not create another clock. No deployment or physical test.
<!-- note:end t-075 -->

## t-080 — Author private Kind Tarot room and reading table fixtures

<!-- note:begin t-080 -->
Independent presentation slice of t-048. Author a quiet private reading room with seated accessible card table, inspection positions, orientation and spread display, privacy-aware concealment and reduced-motion interaction fixtures. Synthetic card descriptors only; no real draw, RNG, astrology, user birth data, reading generation or shared private projection. Test reach, focus, card orientation and concealed-state reset. t-048 retains actual authorized decks, daily draw, reversal, source readings and live acceptance.

Holodeck worker/holodeck-t080-tarot-b7a29f1c at 56c4adc20fe866c927aedfa66c1a539a2dc451d2 authors procedural private Tarot room, seated card table, synthetic face/orientation/spread fixtures, explicit inspection, keyboard/touch/gamepad selection and concealment on release or source loss. Three fixture tests added; CI and rendered verification pending. No real draw, astrology, reading data or source launch.

Holodeck #162 merged 271c274997929959af0daca1503b56ec814f9e28; head 1cbe14bc54bf8aa972f1d3de5c6fe2bea6bfdd78, workflow 50172669587 all jobs passed and GitGuardian green. Local production-build Chromium validated phone/tablet/desktop, upright/reversed faces, inspection, reduced motion and concealment on focus/source loss. Synthetic private presentation complete; source deck, real daily draw and physical headset acceptance remain t-048.
<!-- note:end t-080 -->

## t-078 — Author Space Couch room and private voyage presentation fixtures

<!-- note:begin t-078 -->
Priority independent engineering slice of t-050. Implement a distinct authored red couch spacecraft scene with fixed seated camera, force bubble, starfield, crew seats, captain console and encounter/upgrade display stations using existing scene/manifestation contracts and procedural placeholders pending authorized asset resolution. Test spatial reach, collision, reduced-motion presentation and deterministic display of synthetic confirmed public receipts, without game rules, invented source contracts, secret clues, save handling or live launch. Keep Classic and Expedition presentation distinct. t-050 retains actual source sessions, saved modes, legal actions and playtest acceptance.

Holodeck worker/holodeck-t078-space-couch-c2a91d7f at b5762d92a3b44699c67034418361ae70116fde92 authors procedural red couch spacecraft, crew cushions, force bubble, fixed deck and seated view, encounter/outfit stations, strict synthetic receipt presentation and reduced motion. Existing manifestation/clearance validator reused; two fixture tests added. Preview query only, no source sessions or catalog assets. CI and visual verification pending; t-050 retains actual source gameplay.

Holodeck #155 merged c5668835a99952d6d7d346a057f7569bdb59099a; head b5762d92a3b44699c67034418361ae70116fde92 passed both jobs of CI 50166985305. Procedural authored spacecraft and synthetic presentation fixtures landed. Return ready for actual preview rendering verification and final fixture interaction review. No deployed or physical acceptance claimed.

Holodeck worker/holodeck-t078-a3d14be4 at e9f9d5a939bf413248c6f588450cb0f1c838338e. Responsive Space Couch flight deck and captain console. Typecheck, production build, eight targeted fixture tests and existing-smoke Chromium module passed at 390×844, 768×1024, 1440×900 and 1280×720. Visually inspected desktop/mobile captain console and verified rendered view changes, Classic/Expedition, encounter/outfit and reduced motion. Current main advanced with unrelated avatar preview; verified no overlap. No deployment or actual source game integration.

Holodeck #165 merged 4087566df30bdd82f96d3c6bc925643b7c1ece96; head e9f9d5a939bf413248c6f588450cb0f1c838338e, workflow 50222446218 both jobs and GitGuardian green. Responsive spacecraft overview and fixed seat, actual console display, Classic/Expedition and encounter/outfit fixtures, reduced motion and browser verification at four viewport sizes complete. Source gameplay, save parity and physical headset acceptance remain t-050.
<!-- note:end t-078 -->

## t-079 — Author Kind Arcade cabinet hall and presentation fixtures

<!-- note:begin t-079 -->
Independent presentation slice of t-047. Author a walkable retro hall with bounded reusable cabinet stations, readable signs, seated/standing access, focus and selection fixtures, clear inactive/unsupported state and comfortable navigation. Use synthetic cabinet descriptors only, no production route registry, launch or scores. Test collision and reach, keyboard/controller selection and source-unavailable presentation. t-047 retains actual current authorized games, source input, save and leaderboard parity and live acceptance. Holodeck #161 at 331fac6b73ec2d4052b86e9fa898cd938613fb64: authored cabinet hall and private fixture interaction; both CI jobs passed 50169082033. Partial scope; preview locomotion and visual verification remain.

Holodeck worker/holodeck-t079-arcade-6ce8b2f4 at 331fac6b73ec2d4052b86e9fa898cd938613fb64 authors four synthetic retro cabinet stations, clearance and reach fixtures, bounded navigation core, fixed seated/standing views, keyboard/touch/gamepad selection, focus release and unsupported/source-unavailable presentation. Two fixture tests added; CI and rendered verification pending. No game launch or scores. Return ready if preview locomotion or visual checks remain.

Holodeck #161 merged 2241db4d2d8500634171c2c4cadda317e6af2a6c; CI 50169082033 both jobs passed. Arcade authored hall and selection fixtures landed. Return ready for free walking preview and rendered acceptance; no real source games or deployment.

Holodeck worker/holodeck-t079-aeb457b4 at 7a7eb0bd62f32f588277754c226e9fc877c01c17. Walkable Kind Arcade hall, readable signs and cabinet inspection. Local client typecheck, production build, eight room unit tests and real Chromium module passed. Verified desktop, tablet, phone fit, touch/keyboard bounded steps and collision rejection, inspection and unavailable/unsupported samples. Standard gamepad edge handling implemented; physical controller and headset testing remain outstanding. No deployment or actual source game integration.

Holodeck #166 merged abd797f5f5178063f95e7ec26e11c86f34751492; head 7a7eb0bd62f32f588277754c226e9fc877c01c17, CI 50222810509 both jobs and GitGuardian passed. Responsive sample hall with signs, seated/standing inspection, collision-checked steps and snap turns, keyboard/touch/gamepad inputs and unsupported/unavailable status. Chromium verified phone/tablet/desktop, touch and keyboard movement/blocked path and sample inspection. Real source game launch, source input/saves/leaderboards and physical controller/headset acceptance remain t-047.
<!-- note:end t-079 -->

## t-076 — Build isolated superball launcher physics and target practice

<!-- note:begin t-076 -->
Owner-approved parallel engineering slice of t-042. Build deterministic bounded colorful bouncing projectiles, resettable local targets, lifetime and bounce limits, collision caps and synthetic tests. No persistent destruction, player targeting, realistic weapon simulation or shared registry edits. t-042 retains equipped input, visual pools, haptics, room cleanup and integrated acceptance.

Holodeck worker/holodeck-t076-superballs-6b7c4e91 at 6ab7244f0973b954aaa8f84e24fdbd6704ff49e1 implements isolated deterministic colorful superballs, seeded resettable targets, swept collision helper shared with t-077, fixed ticks, bounded bounces, lifetime and collision budget, synthetic fixtures, editable FIFO cap (8/16/24/32/48) and same-tick ricochet scoring. No live activation, registry changes, players, persistent room mutation or deployment. CI pending; close t-076 after verified green merge.

Holodeck #159 merged 7d7203b3f6118be661f664aef7efc9e89b743d91; head 26dd09951b4718a13658470b621b392ad4207819, workflow 50222962577 bootstrap-tests and client-build success, GitGuardian green. Verified canonical review and scoped ball simulation with bounded swept collision, oldest-first eviction, editable validated cap, deterministic ricochet scoring, targets, reset and expiry. No live activation. t-042 retains tablet UI integration, shared visual pools, equipment and physical acceptance.
<!-- note:end t-076 -->
