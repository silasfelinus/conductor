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

## t-013 — Extend existing ArtJob queue and relay for 3D output

<!-- note:begin t-013 -->
New compatible 3D job type, priority/lease/retry/cancel, worker adapter, progress and completion receipts, local downloader and immutable output validation; preserve current image/audio jobs and arbitration. Owner 2026-12-14: build the unattended benchmark-capable path now, using merged Holodeck #16 geometry graph preparation; final benchmark/quality/provider approval in t-012 remains required for production assets, not for implementing the leased runner. Repository manifests are data-only, validated by trusted code; route through existing ArtJob submission, authenticated relay, local staging, digest-verified Alexandria transfer and authorized catalog registration with durable receipts, no manual GUI or per-job shell.

Partial implementation at Kind Robots worker/holodeck-t013-3d71ac b50bb4e41009349899fa11e5165e59e4e9cd8c7a: reserve versioned mesh-3d request (positive existing ArtImage ID, fixed model profile, seed), fail closed for legacy claimers and image-only enqueue/success completion, tests of payload/capability and legacy media. No production mesh enqueue enabled yet. Remaining dedicated authorized submission, relay and lease wiring, digest-verified transfer and catalog completion. Return ready after green merge.

Kind Robots PR #7368 merged at 6fb381fd40cf9977ade8621dfca9981c5ba044ff; latest head b90cad7b9740f94bb253b2dd398877971443f284 passed all executed checks, including TypeScript, formatting and four contract shards. Versioned mesh request and legacy protections delivered. Remaining headless execution, dedicated claim and completion, transfer and registration. No live generation or deployment claimed.

Holodeck worker/holodeck-t013-9f72b1 d5a9a1f202d1a612992ece5bdc64b3f8a5a0bf88 implements loopback ComfyUI headless submit/poll, exclusive durable intent and prompt receipts, safe scoped SaveGLB history extraction and candidate inspection, synthetic tests for successful resume, lost responses, unrelated outputs and remote endpoints. No live submission, relay wiring or catalog promotion yet. Return ready after green merge.

Holodeck PR #17 merged at 8ce7330f2153f1deac8d2ac504d0a399720cfe01. Latest head d5a9a1f202d1a612992ece5bdc64b3f8a5a0bf88 passed bootstrap-tests, client-build and GitGuardian. Headless submission and polling adapter delivered. Remaining Python relay invocation and lease reconciliation, source staging, API claim/completion, Blender validation, transfer and catalog registration. No live GPU inference claimed.

Conductor worker/holodeck-t013-e6c14b d1a1ba7232cab54728526979165dbc029ae64b27 implements a Python-to-Node mesh execution bridge for existing leased workers, validates claimed requests and stages authorized reference bytes under immutable per-attempt content hashes, sanitizes child environment, requires explicit lease ownership, validates receipts, and fails closed on uncertain execution. Both legacy media dispatch paths reject mesh jobs until the dedicated path is enabled. Adds synthetic tests; no live claim capability or generation enabled. Return ready after green merge for dedicated authenticated source retrieval, claim/lease reconciliation, validation/transfer/catalog completion.

Conductor PR #8895 merged at 9205bc28c296c6fc28afe536dc452f001273b5b0; final head d1a1ba7232cab54728526979165dbc029ae64b27 passed all 22 checks including Python suite and CodeQL. Python bridge and immutable reference staging delivered. Live dispatch, authorization, lease recovery and asset delivery remain. No actual GPU inference claimed.

Kind Robots worker/holodeck-t013-7e4b19cf at 33a078f9b7b837e185bf29c1315755a9f95aff53 adds dedicated authenticated mesh-reference retrieval bound to a live Holodeck ArtJob relay attempt, checks the active admin requester and public-or-owned active source with maturity consent before and after reading, rejects unsupported image signatures and oversized responses, and adds pure contract tests. Legacy enqueue and claim remain disabled for mesh jobs; no actual GPU inference or production writes. Return ready after green merge for dedicated enqueue, lease reconciliation, relay dispatch and validated asset delivery.

Kind Robots #7382 merged at e9c48d6db51f81c78873fc44629c3358275fabd1; final head 787bc3c37631c882e42cfd6879e2dfc7825ccc2a passed all 19 executed checks. Authenticated bounded reference retrieval is on main. Remaining dedicated enqueue, lease reconciliation, relay dispatch, validation and delivery. No production GPU inference or deployment claimed.

Kind Robots worker/holodeck-t013-4d6ac8f2 at 89f6b2b062d5d571240107db6b7c1748a8f48028 implements dedicated admin-only versioned mesh submission, immutable request-key replay across statuses using indexed fingerprint and transaction lock, private visibility derived from source permissions, strict request contract and pure tests. Legacy image edit/requeue/reenqueue paths reject meshes. Admission defaults disabled until dedicated claim/recovery and relay integration are verified; no environment mutation or live job submitted. Return ready after merge for claim/lease recovery, relay dispatch and validated delivery.

Kind Robots #7383 merged at 65139e6dc78ccef406f3fdaa81ae1d34b85e03ea; final head 89f6b2b062d5d571240107db6b7c1748a8f48028 passed all 19 executed checks. Dedicated idempotent mesh submission and legacy retry isolation on main, admission off by default. Remaining capability-scoped claim, recovery, dispatch and validated delivery. No GPU inference or deployment claimed.

Kind Robots worker/holodeck-t013-f8c3a6d1 at 424bcf738b358fc4a50f33db75ecb028b55f95fe adds capability-gated mesh claims inside the same ArtQueue priority/affinity selection, profile-aware affinity, same-attempt recovery before further claims and heartbeat CAS. Generic stale reaping, image completion/failure, deletion and running cancellation cannot reset an admitted mesh attempt. Admission remains off by default; recovery remains available after disabling it. Owner clarification recorded in master issue #7258: exactly one ComfyUI execution lane via existing GPU lease, existing Conductor relay/downloader extension for 3D model/asset delivery, actual private Admin 3D Asset Gallery under t-014. No new queue/service or live inference. Return ready after green merge for relay dispatch, persistent prompt recovery, typed delivery and reconciled completion; host lease and mixed workload verification still required.

Kind Robots PR #7390 merged at 23c2138ebaebfa822135e79d6e775de79599ad2d; latest head 041b297ebf9d97a61b62904312cdf05c1432a26f passed TypeScript, formatting, all four contract shards, Contract verifiers, security and remaining premerge checks (19 successful, autofix skipped; post-merge prune in progress). Shared priority/affinity and same-attempt recovery are on main, with mixed-media regression tests. Admission off by default. Remaining existing relay dispatch, persistent GPU recovery, validated delivery and completion. No live inference or deployment.

Conductor worker/holodeck-t013-19d8c4a7 at 01d467131b0588128aed70798d20e36fd27081fa extends existing GpuLease with atomic durable mesh reservation, exact same-owner/attempt recovery and fail-closed corrupt guard; ordinary consumers cannot acquire after process death until reconciled. Art-only relay also uses existing GPU lock, and generic failure/shutdown no longer releases mesh identity. Candidate runner renews claim, stages immutable authorized bytes, uses existing Node prompt journal, verifies prompt identity, polls under actual held lease and retains reservation on uncertainty or candidate success pending validated delivery. Tests cover child-process death, contention, corruption, changed reference, lease loss and bounded polling. No mesh capability advertised, no live dispatch or GPU inference; next slice wires authenticated transport, recovery loop and validated terminal delivery. Return ready after green merge. No new service, queue or deployment.

Conductor #8910 merged at a279cc82e9e8b175aa06eb906378dbd238c4f2cc. Final head 01d467131b0588128aed70798d20e36fd27081fa passed all 22 checks, including Python test suite, static checks and CodeQL. Durable GPU reservation and leased candidate orchestration on main. Remaining actual authenticated relay integration, recovery loop, validated delivery and terminal receipts. No live inference or deployment.

Mushroom Throne pilot ledger confirms Krea2 ArtJob 83859 DONE, ArtImage 290125; separate mesh request key holodeck:pilot:mushroom-throne:v1, mv-turbo seed 93723, no verified mesh job or delivery. Relay process currently rejects mesh and advertises no capability, server admission defaults off. Conductor worker/holodeck-t013-mesh-transport-b2f09c at 35c488b6 adds exact-owner/attempt authenticated lease renewal and bounded private reference transport for existing candidate runner. Three mock transport tests passed locally with minimal executor dependency stub; exact committed blobs matched. Full CI pending. Still need main dispatch/recovery, delivery and terminal completion integration; no token in session, no live API mutation, enablement or inference. Return ready after merge.

Conductor #8949 merged 98c94487 with 21 completed successful checks at 35c488b6 including full Python suite and CodeQL. Transport available on main. Main dispatch/recovery and validated delivery/terminal completion remain; no live pilot receipt.

Conductor worker/holodeck-t013-mesh-staging-8b4e2c at 55d58001 adds immutable local candidate handoff to existing leased runner. Source reference and GLB hashes/bytes bound to exact ArtJob attempt and prompt, exclusive publish/readback, interrupted staging resume, conflicts refused. Four local pytest staging tests passed with reconstructed executor helper subset and exact source/test blob hashes verified. Runner integration regression added for CI. No live GPU, token, NAS, catalog or job completion; admission unchanged. Return ready after green merge for main dispatch/recovery, Blender validation, Alexandria transfer and terminal API integration. Original Mushroom Throne ArtImage 290125 remains pilot.

Conductor #8951 merged 95de3691; all 21 checks passed including full Python suite. Candidate staging integrated with leased runner. Remaining live relay dispatch/recovery, full validation, network delivery and terminal API. No live pilot receipt.

Conductor #8951 merged 95de3691, staging now on main. Branch worker/holodeck-t013-relay-integration-51ea90 at 437bf302 wires opt-in reserved-attempt recovery into main relay scheduling before text or art claims, using exact read-only ArtJob GET, existing OS lease, authenticated reference/renew and staged candidate runner. Three local pytest recovery tests passed with reconstructed GPU lease and mocked runner/transport; new source and test match Git blobs. Transport and main loop regressions added for full CI. No new mesh admission, no terminal completion or reservation release; local candidate remains pending validated delivery. No live API token, inference, NAS or deployment. Return ready after green merge. Original Mushroom Throne 290125 remains pilot.

Conductor #8953 merged 38a189da with 22 completed successful checks. Reserved attempt recovery now wired to existing relay loop. Fresh admission, validation, network transfer and terminal completion remain. No actual Mushroom Throne mesh receipt.

Conductor worker/holodeck-t013-delivery-39c7b1 at b99f0c74 integrates optional private storage transfer into reserved mesh recovery, waiting for separately trusted Blender validation receipt, binding staged and validated bytes, exclusive destination publishing/readback and resume, retaining GPU reservation and renewing same job. Four local pytest synthetic transfer tests passed using reconstructed dependency subsets; exact new source/test blob hashes verified. Recovery integration regression added for CI. No live inference, Blender run, NAS access or catalog/terminal success, admission unchanged. Return ready after green merge for actual validator, terminal API and fresh admission.

Conductor PR #8961 merged febf30a4da45e5aae5e6492d39629e0c68041cf8 at latest head b99f0c7453308b7ad2eb5f0b00137ef1a2e127f9; verified Worker PR CI, handoff, CodeQL and Security Audit workflows completed successfully. Reserved mesh delivery now waits for trusted validation, checks bytes and supports exclusive storage transfer/readback and resume. Remaining actual validator, terminal API, fresh admission and real Mushroom Throne delivery; no host inference or production success claimed.

Conductor worker/holodeck-t013-foundry-c8f4b2 at 36c5caed4b23d3f5b5a52fadb02b44df3c935a17 adds opt-in headless Blender static geometry validation, self-contained GLB preflight, immutable source-bound receipts and leased recovery integration, with three synthetic tests. No local Blender/GPU, NAS, token or actual pilot receipt; no production enablement. CI pending. Return ready after green merge for terminal completion and fresh admission.

Conductor PR #8968 merged at 000b3fbc49ad7555aee9f46e014da73cc433faff; head 851faeed00daa394e87fdbfebb3570628476b7ec passed all 21 checks including Python suite and CodeQL. Opt-in trusted Blender static GLB validation (bounded preflight, factory-startup/autoexec-disabled subprocess, source-bound receipt) is on main inside the reserved recovery path. Remaining live Blender and Ferngrotto proof, fuller validation for extended/animated/skinned GLBs, transfer and catalog registration. No live Blender, GPU, NAS or production job claimed.

Kind Robots worker/holodeck-t013-terminal-5c2e9a at 3da99217 adds disabled-by-default dedicated mesh completion route, server-side bounded private mount readback, exact attempt/reference and artifact digest binding, compare-and-swap terminal DONE receipt, same-owner idempotent replay, and existing audio/media contract test extension. No schema change, no ArtImage or catalog admission, no enablement, no actual host/DB call. CI pending. Return ready after merge for relay completion transport and safe release, fresh admission and live Mushroom Throne proof.

Kind Robots #7523 merged fc49930b at e1497d35; verified all 16 successful checks and one intentionally skipped autofix job. Dedicated opt-in private-mesh completion endpoint now on main; no schema change, deployment or production enablement verified. Remaining relay acknowledgement transport and crash-safe lease release, fresh admission, host pilot and catalog. Original Mushroom Throne ArtImage 290125 remains the pilot.

Conductor worker/holodeck-t013-relay-ack-9f3a21 at cfa15380 adds opt-in exact mesh completion digest transport, same-attempt terminal receipt replay after lost response, verified local delivery readback and GPU reservation release only after acknowledged DONE. Two synthetic regression tests including real local GPU lease marker. No fresh admission, deployment, production enablement or real host/API execution; CI pending. Return ready after green merge for bounded fresh admission and Mushroom Throne pilot.

Conductor #9005 merged 0ae44f52 at cfa15380; all 21 check runs completed successfully including Python, CodeQL and handoff. Reviewer reported 374 focused tests passing. Opt-in terminal acknowledgement and crash-safe GPU reservation release are on main. Remaining bounded fresh admission and live Mushroom Throne pilot, no real GPU/API or production enablement verified.

Conductor worker/holodeck-t013-admission-4cb8e1 at fcd42bf9 adds explicit KR_MESH_ADMISSION_ENABLED opt-in requiring configured Blender validator, private delivery, completion and recovery; existing claim API advertises mesh v1 only then, persists exact claimed attempt under the ordinary GPU lease, routes subsequent turn through existing recovery rather than image dispatch. Lost claim response before reservation cannot start a prompt; existing server held-mesh recovery returns same claim on next capable poll. Three regression tests; CI pending, no host/API, production enablement or actual generation. Return ready after green merge for host preflight and live Mushroom Throne proof.

Conductor #9009 merged 53e4817f4e55bbff76837e50b148413c1dea6c5b at reviewed head fcd42bf9011e9ceee6228ae4e732a6c0306d113a after all latest-attempt checks passed (handoff validator rerun green; 378 relay/mesh/lease tests also passed locally). Relay now supports explicit opt-in fresh mesh admission (KR_MESH_ADMISSION_ENABLED, requires validation, private delivery and completion) and reserves claimed meshes under the existing GPU lease for the recovery path. Not enabled in production. Remaining: host preflight, live Mushroom Throne proof and catalog. Partial; return ready, not done.

Conductor worker/holodeck-t013-preflight-7f6d92 at 58fe1975 adds read-only host readiness probe using proposed configuration in memory, actual Blender version and loopback Comfy graph schema with synthetic input, durable reservation check, redacted report and two regression tests. No credentials, claims, prompt, configuration write, API mutation or host execution. Server deployment, mount equivalence, service ACL and VRAM remain explicit unverified gates. CI pending. Return ready after merge for actual Ferngrotto preflight and Mushroom Throne proof.

Conductor #9013 merged 518b95f1 at exact reviewed head 58fe1975 after all latest check runs passed; initial handoff formatting failure fixed. Read-only readiness probe now on main. Actual Ferngrotto run, private storage ACL and server deployment/mount equivalence remain unverified, no admission enablement or real generation.

Conductor worker/holodeck-t013-pilot-cli-5f2c8a at 1d0fb7fd adds fixed stable-key Mushroom Throne plan (no network by default), explicit authenticated submission and exact job status/terminal receipt verification, no redirects or raw response output, two regression tests and runbook. No KR_API_TOKEN or actual Ferngrotto checkout in current sandbox; no host/API calls, deployment or flag changes. CI pending. Return ready after merge for real host preflight, service permissions and pilot proof.

Conductor #9016 merged 738baeff (stranded worker/holodeck-t013-pilot-cli-5f2c8a 1d0fb7fd picked up by reviewer, plus fix d6601d05). All 20 executed checks passed. Reviewer fix: pilot --status now reads identity from the nested meshDelivery.receipt stored by Kind Robots mesh-complete (the original flat check would have rejected every real DONE pilot); tests use the server shape. Bounded plan/submit/status CLI and runbook on main. Remaining real Ferngrotto host preflight, service permissions and live Mushroom Throne pilot proof. No token, API call, flag change or GPU inference.

Ferngrotto operator ran preflight: configuration, Blender 5.2.5, no durable reservation passed; full /object_info timed out at 15 seconds. Targeted live node probes for all eleven mv-turbo nodes validated exact registered checkpoint and graph. Holodeck branch worker/holodeck-t013-targeted-schema-c7a29d at b47a4b3e changes actual submission to targeted profile schema GETs, bounded 55-second total schema deadline, existing 30-second prompt timeout and 90-second child deadline, explicit missing-node failures before durable submission. Regression tests updated and new profile coverage. CI pending. No actual inference, ACL/server proof or admission change. Return ready after merge to align Conductor preflight and pilot execution.

Holodeck #130 squash-merged 0aeece734bc74a98636b9014941dde7fb3b1eb3a from exact head b47a4b3e6006c174d76d992ba3a595ed6467d8b8; all three latest-head check runs completed successfully (client-build, bootstrap-tests, GitGuardian). Partial; matching Conductor preflight, actual inference, server mount and service permissions remain unverified.

Conductor branch worker/holodeck-t013-preflight-align-f83c21 at 2340e3ce uses Holodeck #130 targeted bounded schema loader in preflight, raises child timeout to 65s, extends regression assertions and records actual storage evidence. Operator confirmed Alexandria read-only /app/3d-assets mount and delivery root env; twelve procedural candidates visible as node user. t-043 evidence recorded separately. No live pilot admission, relay restart or inference. CI pending; return ready after merge for service identity, server readback and actual pilot.

Conductor #9024 merged caed50db83489794d2d8cf63c09269310145c12b from exact head 2340e3ce1bd172e1ebdf643007adeeb1cb79e6d2; all 21 latest-head checks completed successfully. Operator verified actual Nexus Lounge SHA-256 readback as container node user, matching 8d8680a68b654808e97759888aecac23e6d58f8340de1f70303735c29efec14d. Desktop LAN and Z drive work; SSH session discrepancy isolated; desktop authenticated Tailscale SMB and passed all storage checks. Host preflight true (Blender 5.2.5, mv-turbo 11 nodes, no reservation). Existing kr-relay restarted and reported mesh recovery enabled; fresh admission enabled at 11:26:25 PST, shared GPU scheduler active; PM2 save succeeded. Server flags both true. Operator submitted stable pilot request holodeck:pilot:mushroom-throne:v1; ArtJob 84083 PENDING, deduplicated false. Actual claim, prompt, validation and DONE receipt not yet observed. Inspect exact pilot status, do not duplicate or clear reservation; historical system_stats timeouts and intermittent HTTP 502 remain possible blockers. Return ready for live outcome reconciliation.

Owner screenshot confirms ArtJob 84083 RUNNING attempt 1. Kind Robots branch worker/holodeck-t013-mesh-card-8ac7f3 at 7291e827 adds typed mesh request details, claim versus verified receipt state, reference ID, Hunyuan profile, seed, GLB size/hash after matching DONE receipt, and removes inappropriate text prompt and image output/editor affordances for mesh jobs. No new route or database mutation; no invented per-stage progress. Regression assertions cover running, verified delivery, wrong attempt, non-DONE and ordinary image. CI and visual verification pending. Return ready after merge for live pilot and more granular stage reporting.

Owner-authorized incident takeover. Holodeck worker/holodeck-t013-nested-reference-9d7f2b at 98c54765 checks exact attempt-scoped content-addressed nested image through ComfyUI before bypassing only the LoadImage dropdown, with regression for mismatched bytes and at-most-once replay. Conductor worker/holodeck-t013-relay-backoff-9d7f2b at d29bf3fd catches Node errors, reports allowlisted categories and native exit status, and backs off failed same-attempt recovery without clearing its reservation. CI pending. No host restart, production writes or live generation; return ready after both merges for actual pilot confirmation.

Owner-authorized incident fixes merged: Holodeck #149 at e6da5191 (3 completed successful checks) and Conductor #9030 at bd9f28f6 (21 completed successful checks). Exact nested staged input SHA verified through ComfyUI before dropdown exception; native exit circuit breaker and classified diagnostics, bounded ordinary retry cooldown. Original live attempt 84083 reservation preserved. Remaining Windows pull/restart and actual generation/delivery verification, representative preflight and any live issues; no host deployment or job reset performed.

Follow-up after Windows native crash fix: handled executor errors persist. Holodeck branch worker/holodeck-t013-reference-timeout-18f6c9 at 9adae4e8 raises reference read deadline to 25s while sharing the 57s pre-POST budget, categorizes read failures, and tests pre-intent behavior. Conductor branch worker/holodeck-t013-retry-budget-18f6c9 at c8440c24 caps consecutive recovery failures at three and exposes safe timeout and transport categories without releasing GPU reservation. CI and live pilot still outstanding. No host or job state changed.

Verified Holodeck #153 merged d55fbcdb (3/3 latest-head checks), Conductor #9032 merged 1f54977a (21/21 latest-head checks). Both fixes present on main. Finite retry budget and reference transport timeout diagnostics implemented; Windows update and live attempt 84083 recovery/delivery acceptance remain. No live state changed.

Live attempt 84083 generated GLB in 99.63s; operator confirmed Blender imports successfully but rejects pilot geometry budget. Branch worker/holodeck-t013-decimate-6f92a1 at 0a53876e preserves original immutable GLB, uses bounded Blender collapse decimation targeting 90k triangles only when over 100k, exports and reimports derived geometry before acceptance, binds source/output hashes, and tests receipt resume and over-budget rejection. CI and real Blender pilot recovery remain outstanding. No production writes or regeneration performed.

Conductor #9033 merged at 7f2a4d4e after all 21 checks succeeded. Original geometry preserved, budgeted derivative reimported and validated. Live Blender optimization and delivery remain unverified. Owner requests headless Windows subprocess follow-up.

User reports lingering node.exe console window. Branch worker/holodeck-t013-headless-60b8f2 at 0b9662e4 applies Windows CREATE_NO_WINDOW to mesh Node submit/poll, both preflight subprocesses, Blender validation and relay git build probes, preserving pipe ownership, timeout and exit semantics; POSIX flags zero. Existing LoRA trainer already hides Windows children. Portable regression covers Windows flag and subprocess pipe wiring. CI and physical desktop verification outstanding; no process killed or host changed.

Conductor #9034 merged as f50c3f1c3d164c8d8be247e241f99ed99bdc6e1c from the exact head 0b9662e49b4c40520faa4fc1e62170fe392a6023, after all 22 checks passed. Silas approved the merge in the current session. Unattended Windows relay children now launch with CREATE_NO_WINDOW: mesh Node submit/poll, Node and Blender preflight, Blender validation and the relay's git probes. This is a partial slice. The relay has to pull Conductor and restart before it takes effect. Still to do: stage telemetry in #9036 (draft, paired with draft KR #7604), live Blender decimation and desktop verification, and a final mesh delivery receipt. No live job was changed and nothing was deployed.

Split 2026-12-18 PT (owner-approved assessment): the live Mushroom Throne pilot, live Blender decimation and final mesh delivery receipt move to t-085. This task closes when its remaining agent software scope merges: stage telemetry (Conductor #9036 with Kind Robots #7604) and the recovery retry budget. Live host evidence is not part of this task anymore.

Recovered existing Kind Robots #7604, two-parent merge 0bc91ee1f308ff93adcacc5b4a2b824350680249 preserves current row/strip design, adapts mesh receipt and telemetry, preserves the repository's deleted legacy contract test by extracting only mesh behavior into a focused standalone test. Node 24 scratch assertion test passed; latest CI and visual proof pending. Partial t-013 only.

Final software scope completed per the 2026-12-18 task split. Conductor #9032 finite recovery retry budget and #9036 stage telemetry (8c9fcd31eaccf8fc5ebd7db403926c020f1c0b73; all four workflows green) are on main. Kind Robots #7604 merged c219979a39b185411eee38f0918db4443c157a10 from d75e7cf07970c984aa8269175325f8de53e2284a after formatting, TypeScript, contract verifier and schema parity workflows all completed successfully; focused mesh summary assertions also passed locally. Preserved current row/strip layout and attempt-bound stage/receipt display. Live host candidate and deployment checks are separate t-085/t-084 work; no deployment or physical visual check claimed.
<!-- note:end t-013 -->

## t-077 — Build isolated fireball gesture and magic target practice foundation

<!-- note:begin t-077 -->
Owner-approved parallel engineering slice of t-042. Build bounded gesture/button recognition, stylized magic projectile rules, resettable targets, cooldowns, reduced-effects contract and deterministic synthetic tests. Coordinate shared projectile primitives with t-076 without duplicating infrastructure. No player targets, persistent room changes or live activation. t-042 retains shared equipment, XR effects and integrated acceptance.

Holodeck worker/holodeck-t077-fireball-81c5b4e7 at 3ffa834ca970eb448351e05876672eb735e1bb24 adds bounded grip-armed forward gesture and edge-trigger fallback, shared cooldown, tracking-loss and reconnect cancellation, reduced-effects contract, six locally passing synthetic tests. Independent partial slice; return ready after green merge for projectile and targets using t-076 shared collision. No physical XR evidence, live activation or deployment.

Holodeck #167 merged d35a602f2d3c475368f4ab07c8394917eed3bace at exact head 3ffa834ca970eb448351e05876672eb735e1bb24; bootstrap-tests and client-build completed successfully. Deliberate gesture/button input and reduced effects landed. Projectile and target rules remain, using shared collision primitives; no physical verification.

Holodeck worker/holodeck-t077-finish-9e82c1 at ff3b934ad388aa8a256412a3e1b698860de4e6b5 completes the isolated deterministic magic projectile and resettable target practice foundation using t-076 shared swept collision and bounds plus t-077 gesture intents. Fixed steps, shared cooldown, FIFO cap, wall dissolution, lifetime, score and reset. Four targeted Node 24 tests pass, including input, bounds, replay, hit ordering and pause/reset. Full CI pending; t-042 retains renderer, equipment, private live runtime and physical acceptance. Close t-077 after verified green merge.

Holodeck #167 merged d35a602f2d3c475368f4ab07c8394917eed3bace and final #171 merged 0dcded470f8c42135fbb4fd96ce16ee17bbbec92 from ff3b934ad388aa8a256412a3e1b698860de4e6b5. CI run 50266946665 bootstrap-tests and client-build both completed successfully; ten targeted Node 24 gesture and simulation tests also passed. Bounded gesture and trigger fallback, shared cooldown, deterministic magic projectiles and resettable local targets using t-076 swept collision, fixed tick, wall/lifetime/session bounds and reduced-effects contract complete. t-042 retains equipped input and visualization, tablet/desktop integration and physical acceptance. No live activation or deployment.
<!-- note:end t-077 -->

## t-012 — Benchmark local 3D generation candidates and asset contract

<!-- note:begin t-012 -->
Compare image-to-3D and text-to-3D providers for actual GPU fit, license, speed and mesh quality; define versioned GLB metadata, provenance, target budgets and storage root; measure mesh, bake, rig/viseme setup and representative Dream assembly separately; no unapproved installs.

Partial t-012 on Holodeck worker/holodeck-t012-c17e8b at 1f8860f1c42d37dac86d2ebe19eac324e6aaf494: upstream model/license screening, matched benchmark and draft asset contract, executable read-only GLB metrics and synthetic fixture tests. Actual GPU inference, final license/engine decision and host storage verification remain. Return ready after green merge.

Holodeck PR #4 merged at 1d105080ec5a53ab6680059e95e32158110d47d5; bootstrap/GLB tests, client build/typecheck and security green. Actual GPU and texture/rig quality measurements, final engine/license and host storage evidence remain. No production writes or benchmark inference claimed.

Scoped benchmark receipt helper and tests on worker/holodeck-t012-7e89c2 at 6f015abe0cf5060b4053d37a73130a9854e86e2f. Hashes reference bytes, inspects successful GLB, validates measured host metadata and preserves missing measurements and failed attempts. No real GPU results claimed. Return ready after green merge for physical host evidence.

Holodeck PR #6 merged at 9ef1c77c3d7c6aa47c23adaafa044a5adf679fc7. Latest head 10edc7051bd2249e14c37a7b8d961d1a193603f5 passed bootstrap-tests, client-build and GitGuardian. Benchmark receipt CLI and four tests are on main. Actual Ferngrotto GPU runs, quality comparison, storage and provider decision remain; no host inference or production changes claimed.

Owner terminal inventory 2026-12-14 13:50 PT on Ferngrotto (Silas-PC): Node 24.14.1, npm 11.21.3, Git 2.51.1, gh and FFmpeg present; Python path requires version verification; Blender not on PATH (installation unknown). RTX 3060 12288 MiB with 9295 MiB used and GPU utilization 100%; driver 610.88; host RAM usage 91.4%; D: 173288271872 bytes free. ComfyUI, kr-ollama, kr-relay, kr-download, kr-lora-train and serendipity-voice online. Current resource snapshot is not an inference benchmark; do not interrupt active workloads. Owner given read-only Blender and Comfy 3D model/node inventory and isolated Holodeck checkout/server setup instructions. No provider install, private storage verification, GPU inference, source change or deployment performed. Remain ready for actual leased benchmark.

Holodeck worker/holodeck-t012-af52c9 at 0ba51c867887286ebd894b33e06d51002bce1197 documents owner-directed D: code/models, E: portable Blender, Alexandria durable files under /mnt/user/pc/kindrobots, private roots and owner local demo screenshot with 60 FPS overlay. Adds isolated storage compatibility probe and test for exclusive writes, sync, competing hard links and readback/cleanup. Actual SMB mapping and permission checks, inference benchmarks and provider selection remain. Await CI; no deployment or model installation.

Holodeck PR #15 merged at a7002529daa5984f45c9499764e153e1be29e8a7; latest head bd31a5c6cae33bf62c738a01d9422ed9797b46b2 passed all three checks in workflow 49407142843, including shared spawn reset after clearing Babylon movement inertia. Documents owner-approved local generation/staging on D:, Blender on E:, verified completed artifacts and persistent rooms on private Alexandria storage. Owner confirmed Blender 5.2.5 LTS portable config, glTF operator, and successful 2026-12-14 14:39 PT local cube export at D:/holodeck-work/preflight/blender-smoke.glb, 0.536021s, 1936 bytes, 12 estimated definition triangles, SHA-256 f5511374b6db5fc3fc9152c8152ea66c6b0ef0ce1c234838a758c5df3e7057f3 via repository inspector. This is an export smoke test, not mesh inference or complete visual/geometry validation. Live ComfyUI native Hunyuan3Dv2 and mesh/texture/export node registration, local checkpoints and reachable Alexandria UNC confirmed. Storage probe passes CI; actual SMB publication semantics, ACL, delivery, GPU benchmark, license and quality evidence remain. No host install or production mutation performed by agent.

Owner ran merged tools/storage-preflight.mjs against Alexandria //192.168.7.172/pc/kindrobots from Ferngrotto on 2026-12-14 PT. Report compatible true: existingDirectory, isolatedDirectory, exclusiveWriteAndSync, exclusiveLinkPublication, readbackAfterUnlink and revisionListing all true; cleanup complete. This establishes tested filesystem operations for the current interactive Windows account, not dedicated directory ACLs, service-account access, outage durability or production deployment. All generated assets must be produced and validated on local D: and only completed artifacts transferred to Alexandria with verified digest; room revision publication separately uses the tested exclusive mechanism. Actual GPU inference, matched quality/speed/VRAM comparison and model license decision remain. No code change or live production mutation by agent.

Holodeck worker/holodeck-t012-b8d13c at a2b4b4b87d720a3485115579b577b5f206b931ce implements deterministic API prompt preparation for owner-confirmed MV Turbo and v2.1 local checkpoints, live schema validation, geometry-only candidate receipt and scoped output inspection, with synthetic tests and official graph references. Owner directs no manual UI dependency; all generation on D: and verified delivery to Alexandria. Await CI. No actual GPU inference, queue integration or production asset delivery claimed. Return ready after partial merge.

Holodeck PR #16 merged at 0bfc056dbd0f70ff173dc989fb39a7d80f71a2b4; final head a2b4b4b87d720a3485115579b577b5f206b931ce passed bootstrap-tests, client-build and GitGuardian. Headless geometry graph preparation is on main. Real leased GPU runs, license and quality comparison remain outstanding. No inference evidence claimed.

Holodeck worker/holodeck-t012-9a3c47f1 at 19587a09acadb74c234c4832a7bb41ae67158a4f adds a deterministic data-only 18-run benchmark plan for three matched rights-cleared ArtImages, two installed geometry profiles and cold/two warm target conditions. Stable mesh-enqueue keys, input digest and seed matching, serial receipt reconciliation, duplicate rejection, and recovery-required stop are covered by seven synthetic tests. No GPU job, performance observation, license clearance or model selection claimed. Return ready after green merge for real leased runs and quality comparison.

Holodeck PR #27 merged at bb3457e53538ffeb727075299384854bab97f6bb; after two browser reconnect timeouts on old base, merged current main into branch non-force with three-file benchmark-only diff preserved. Final head 5badee715733405e27f869f5504cb5f6c1df22e6 passed all three checks. Reproducible 18-run benchmark planner on main. Actual leased GPU runs, quality/speed/VRAM comparison and license evidence remain; no inference or deployment.

Owner explicitly approves Mushroom Throne as first vertical slice. Conductor worker/holodeck-t012-mushroom-3af85b at bdab6cfc922cd0467c8c2fb7ee34768a08aedc75 adds one private Krea2 auto-submit ledger projects/holodeck/art/MUSHROOM-THRONE-PILOT.yaml, seed 93723, priority 20, 1024 square, isolated coherent prop. Mesh pilot stable key holodeck:pilot:mushroom-throne:v1, MV Turbo, seed 93723, target 10000 triangles. After green merge verify actual reference ArtJob and ArtImage receipt; return t-012 ready for real GPU runs. No mesh submission, inference or delivery claimed. t-013 still requires actual relay transport, recovery and completion before mesh admission.

Conductor PR #8915 merged at 08a581745c5ed564c74555f0e3b146b13f753694; all 17 latest-head checks successful. Canonical pilot ledger records Krea2 ArtJob 83859 PENDING and no ArtImage ID. Reference enqueue proven, not mesh inference. Return ready for actual leased benchmark after t-013 supports live dispatch and delivery. No production or GPU completion claimed.

Owner reports CinemAI.uproject UE5.6, installed UE5.7, priority pack counts and requests automated local conversion. Holodeck worker/holodeck-t012-unreal-eae7b1 at e10287ca51044dff9c2beb7e4f288ce6d9add904 adds disjoint package-only staging, unattended UE5.7 disk registry metadata scanner, per-pack types/dependencies, metadata-only candidate manifest with all license gates unreviewed/executable false, Node tests and host runbook. No original project modification, source assets committed, conversion, actual engine execution or license clearance. Return ready after green merge for real host preflight, approved export and benchmarks.

Holodeck #37 merged 3a7b210a after all three latest-head checks passed at e10287ca. Isolated Unreal inventory tooling landed. Host inventory, licensing review, approved export and actual benchmarks remain; no engine execution or deployment claimed.

Holodeck worker/holodeck-t012-export-f6b42c9e at 1bab728dd14978b75bc19a318d0671cbdb7ab88b adds non-executable static mesh export planning, inventory-bound pack rights evidence, cross-pack dependency traversal, deny-by-default unresolved and external dependencies, five fixture tests and host instructions. Actual inventory, rights verification, Unreal export, Blender validation and benchmarks remain. Return ready after green merge; no live asset export or deployment.

Holodeck #38 merged 00aef4fd after bootstrap-tests, client-build and GitGuardian completed successfully at 1bab728d. Static export planner delivered. Owner terminal evidence: installed E:/Games/UE_5.7 UE 5.7.4, isolated package copy 4292 files and 3762448412 bytes, commandlet success with zero errors or warnings; inventory and candidate manifest written locally. AlchemistsHouse contains 167 static meshes; Alchemist_table is a candidate with a direct material dependency. E:/Fab recursive portable-file inventory reports four GLBs and no FBX/GLTF/BLEND. Rights review, transitive material dependency evidence, actual export, Blender validation and GPU benchmark remain; no assets converted or production deployment.

Holodeck worker/holodeck-t012-source-glb-7e31c8d4 at 8e7d130e adds opt-in 512 MiB read-only source bundle inspection, 1 MiB streaming SHA-256, unchanged default 64 MiB and JSON 4 MiB limits, fixture covering bounds, truncation and independent digest. Owner inspected portable files: 113.23 MiB wall pack rejected by original cap; 0.48 MiB mercenary has 15476 definition triangles and zero skins/animations; Underworld asset kit 107 meshes and 79493 definition triangles; scene 92 meshes and 74137 definition triangles. No licensed import, runtime budget change or asset conversion. Return ready after green merge.

Holodeck #39 merged 9a1a4e7e after all three latest-head checks passed at 8e7d130e. Confirmed main contains --source-bundle. Owner's previous invocation ran before merge on 00aef4fd and was rejected by old CLI; rerun after fast-forward. Source inspection only; actual wall bundle metrics, acquired rights, export, validation and GPU benchmarks remain. No deployment or production changes.

Owner's real --source-bundle inspection at main 9a1a4e7e succeeded: medieval wall kit 118730812 bytes, 48 mesh definitions, 20769 definition triangles, three embedded images, one material, no skins or animations. Holodeck worker/holodeck-t012-static-export-94c18e2b at bff0260a adds a single-object, explicit locally reviewed rights/dependency-gated static mesh GLB exporter, fresh isolated registry digest check before asset loading, Unreal 5.7 API integration, bounded post-export metrics and synthetic gate tests. No live engine export, license approval, GPU lease, asset registration or deployment; actual host pilot and validation remain. Return ready after green merge.

Holodeck #40 merged 37bc0360 at reviewed head bff0260a after client reconnect browser test timeout rerun passed, bootstrap tests and GitGuardian green. Local isolated one-object static exporter is on main, with explicit pack rights and object dependency audit gates. No real export, rights approval, host validation, GPU scheduling or catalog delivery. Owner requires sample-first curation and strict licensing; original house-style starter kit tracked independently in t-043. Remaining t-012 benchmark/host pilot evidence open.

Holodeck branch worker/holodeck-t012-pack-triage-5d92a7 at 725075ed implements metadata-only bounded five-candidate sampling, evidence-backed house-style scoring, independent license-operation decisions, exact inventory/sample binding and non-executable recommendations. All three local Node tests passed and committed blob hashes match tested sources. No actual pack scored, previewed, converted or cleared. Return ready after green merge for real host measurements and licensed sample review.

Holodeck #42 merged e133242b; all three latest-head checks passed. Metadata-only sample curation delivered. Actual rights review, visual sample evidence, GPU benchmark and licensed export remain. No assets converted or deployed.

Holodeck worker/holodeck-t012-license-7d5ac1 at 5b71e05c3b8c2cdf0e75ef4228c4ca59aa7b0970 documents pinned upstream weight license evidence for both installed Hunyuan profiles and TripoSR comparison; explicit output territory and AI training restrictions, provenance and private-candidate-only catalog boundary. Documentation only; no local checkpoint hash, legal clearance, new install, benchmark or distribution. Return ready after green merge for real host evidence.

Holodeck #52 merged 9468922e at head 9dd4cfaf after successful Holodeck CI. Owner ran vault intake on Ferngrotto: 162903 recognized files, 264 pack/folder groups, 4 inspected GLBs, zero rejected or pending; private inventory retained locally. Owner verified Fab packs have Content/OriginalMountName layouts for CuteUnicorn, Kobo_ForestVillage and Low_Poly_Sci-Fi_Corridor. Private family scope recorded; no export, rights clearance or catalog admission. Next direct pack staging and bounded export batches remain.

Holodeck worker/holodeck-t012-fab-ec8b31 at b15e8d9272623184094370da5272a9ce0d948a09 accepts standalone Fab Content pack directories for isolated registry inventory and existing reviewed static pilot, preserves original mounts including hyphens, expands non-executable candidate discovery beyond priority packs, and adds two regression tests. Actual owner-verified layout informed changes; CI pending, no live UE export or rights clearance. Return ready after green merge for host proof and batch exporter.

Holodeck #67 merged c7636eba at b15e8d92 after all three checks passed. Ferngrotto owner ran isolated direct Fab scan in UE 5.7.4 with zero errors and warnings: 248 package files, 356404153 bytes, 255 registry entries, 42 static meshes, 115 textures, 68 materials, two worlds. Owner provided direct mesh dependencies: all simple props include /Script/NavigationSystem. Need narrow audited engine-module handling and complete transitive dependency review; no export or catalog admission. Owner confirmed E: source vault, bounded D: scratch (100+ GB free), Alexandria output. Bulk conversion must avoid permanent duplicate staging, reclaim only owned workspaces after verified delivery, and enforce scratch/free-space limits.

Holodeck worker/holodeck-t012-pot-3b17ea at e1b6d4cb accepts and records exactly the six stock UE 5.7 references from owner-provided pot dependency chain; unknown external and missing game paths still block. Adds configured 10 GiB cumulative staging and 30 GiB free-space preflight, not runtime quotas or automatic deletion. Two regression tests, CI pending, no acquired license review or real export. Return ready after green merge for host pilot, owned-workspace reclamation and batch conversion.

Holodeck #81 merged 50303ef4f476e712c2500eb4c7b47b0a44fdaad7 at exact head e1b6d4cb2ca3b40d34d520235d18b8ad5d6aff9a after all three checks passed and scoped five-file review. Audited stock dependencies and scratch budget guards on main. Return ready for real host pilot and remaining asset acceptance; no live export, license clearance or deployment.

Owner host proved first Unreal GLB export UE 5.7.4 at D:/holodeck-work/unreal-inventory-85Ydmo/4e7a02ccdc8ec4ff2596239853656acc.glb: 6228284 bytes SHA256 98e2cf7bdd7977d186582ee707b9cb1327ba9dfcae963bd93bc4be65af755b6c, 3520 triangles, one material, two embedded images, no errors; engine log reports Subsurface to Default Lit fallback despite empty receipt warning array. Local candidate only, no visual validation, catalog, transfer or acquired entitlement verified (owner entered y in manual evidence prompt). Owner explicitly requests automatic licensing rather than per-mesh prompts. Holodeck worker/holodeck-t012-license-auto-a61e90 at 353e7481 adds reusable local entitlement ledger classifier and opt-in pack-level registry-only candidate pilot, fail-closed unknown/UE-only/mixed mounts and no AI permission, two synthetic regression tests. Actual acquisition metadata discovery adapter, batches, storage cleanup and visual validation remain. CI pending. Return ready after green merge.

Holodeck #94 merged 40dcf807 at exact head 353e7481 after bootstrap-tests, client-build and GitGuardian all passed. Noninteractive pack-level policy now on main. Actual acquisition metadata discovery, batch conversion, owned scratch reclamation, visual validation and verified private delivery remain; no new host execution or entitlement proof.

Holodeck worker/holodeck-t012-batch-1e6f83 at 41eb9365 adds one-copy one-engine-session deterministic static mesh windows of up to 25 using the reusable pack ledger and fresh exact registry. Shared single-pilot export helper, per-object receipts, held dependency rows, inspection and interrupted-run accounting. Two Node regression tests; CI pending, no actual batch, rights discovery, verified delivery, deduplication or cleanup. Return ready after green merge for acquisition metadata discovery and durable batch delivery/resume. First live pot proof recorded previously.

Holodeck #99 merged 7423421491acd3f1c13bf7f8e23bf0ccbb47c13a at reviewed head 41eb93658adf69e45084c65aeda84240abe83287 after actual CI checks passed. Partial private implementation; return ready for remaining real asset and device acceptance. No production deployment verified.

Holodeck worker/holodeck-t012-delivery-9a4de2 at 29a3be64 adds private candidate delivery from exact current pack-policy batch plan and per-item engine receipts, independently inspected GLBs, content-addressed exclusive copy and SHA readback, separate immutable provenance markers, safe repeat delivery and held failed/unconfirmed items. Two regression tests; CI pending. No actual Alexandria delivery, acquired entitlement discovery, legacy pot migration, Blender approval, pre-export deduplication or scratch deletion. Return ready after green merge for acquisition metadata discovery and persistent resume/cleanup.

Holodeck PR #106 merged ed2a67ca8ec43f509113306d8c8b03fab0dc571c at exact head 29a3be644775a1f91c22c345b7eb601fcb0e0038 after all three checks passed. Immutable private candidate delivery and resume landed. Real Alexandria delivery, acquired entitlement discovery, validation and scratch cleanup remain. No deployment.

Holodeck worker/holodeck-t012-resume-4c91be at 233ddd6e fingerprints package and sidecar bytes, editor executable, exporter scripts and current entitlement-bound plan; reuses only exact fully completed retained windows after matching engine receipts and reinspection, verifies staged package digest and source identity before launch. Two regression tests, CI pending. Not whole-engine/driver fingerprint, no partial-item resume, acquisition discovery, scratch removal, real host execution or delivery. Return ready after merge for remaining storage lifecycle and live benchmarks.

Holodeck #111 merged 6548a12d at reviewed head 233ddd6e after all three check runs passed. Exact source package and exporter fingerprint reuse of complete retained batches on main. Automatic entitlement discovery, partial-item resume, durable delivery-linked cache and scratch lifecycle, actual host benchmark remain. No deployment or host execution.

Holodeck worker/holodeck-t012-archive-a82c4f at d44426f2 archives exact complete batch evidence after current package/executable/script identity, staged bytes, receipts and verified private delivery match. Explicit optional reclamation restricted to exact completed scratch child, rejects unknown top-level files and redirects, rereads archive and delivery before retiring/removing. Two synthetic tests including refusal and successful reclaim; CI pending. No actual host deletion, production delivery or deployment. No concurrent writer protection, automatic archival lookup or legacy pilot migration. Return ready for remaining acquisition discovery, archived reuse and live benchmarks.

Holodeck #116 merged 35f18bb2 at reviewed head d44426f2 after bootstrap-tests, client-build and GitGuardian passed. Verified batch archive and explicit optional scratch reclamation now on main. No live removal, transfer or deployment. Remaining archived conversion reuse, acquisition discovery, live asset benchmarks and partial-batch resume.

Holodeck worker/holodeck-t012-archive-reuse-c43a89 at 2a7317db adds archive-first batch wrapper revalidating exact current entitlement-bound plan, source/tool fingerprint, content-addressed archive, engine receipts and every private model/provenance hash after scratch removal. Existing exporter fingerprint inputs unchanged. Integration regression checks scratch reclamation, archive hit and changed stored bytes rejection. CI pending; no real UE execution, Alexandria transfer, deletion or deployment. Remaining automatic acquisition discovery, partial windows, live benchmarks and host orchestration. Return ready after green merge.

Holodeck #124 merged de3a766a at reviewed head 2a7317db after all three checks completed successfully. Verified archive-first conversion reuse on main, including integration regression after scratch reclamation. Remaining acquisition metadata discovery, partial-item resume, real benchmark and unattended orchestration. No host execution or live deletion.

Split 2026-12-18 PT (owner-approved assessment): live benchmark receipts through the leased mesh path move to t-084, and the first live mesh delivery to t-085. This task closes when its remaining agent software scope merges: acquisition metadata discovery, partial-item resume and unattended orchestration. Live host evidence is not part of this task anymore.

Holodeck worker/holodeck-t012-pack-windows-9dbbc8a411 at a4defacfb57a66c6de1c960c804d49f053589c5f orchestrates bounded archive-first Unreal pack windows, immutable private delivery and archive verification, reports held items, stops at failed offsets or changed acquisition inputs, no automatic reclaim. Two local Node tests passed. No actual host conversion, entitlement discovery, partial-item resume or catalog promotion. Return ready after green merge.

Recovered previously stranded recorded branch as Holodeck #170; merged 4b156fd6febc11db5a72c5558f445454cfb484ac from exact head a4defacfb57a66c6de1c960c804d49f053589c5f. Holodeck CI run 50265980390 bootstrap-tests and client-build passed after rerunning unrelated browser timeout. Bounded archive-first pack windows and safe stop/resume landed. Acquisition metadata discovery and partial-item resume remain; live benchmark evidence belongs to t-084. No host execution or deployment.

Closed 2026-12-18 PT by owner-approved transfer, not by inference: the Unreal import work moves to its own milestone m11. Acquisition metadata discovery moves to t-088 and partial-item resume to t-089; live benchmark receipts stay with t-084. Everything this task delivered (benchmark tooling, asset contract, storage preflight, Unreal inventory, static export, pack policy, batch export, delivery, archive reuse and pack windows) is on Holodeck main and is the foundation for m11.
<!-- note:end t-012 -->

## t-085 — Deliver the first live mesh end to end (Mushroom Throne pilot)

<!-- note:begin t-085 -->
Split from t-013 on 2026-12-18 PT; the critical path for assets, the sisters, the hub pieces and Director. Mesh admission on the relay was enabled 2026-12-17 11:26 PST. Verified 2026-12-18 via the live queue API: ArtJob 84083 (holodeck:pilot:mushroom-throne:v1, mv-turbo, seed 93723, reference ArtImage 290125) reached DONE at 2026-12-17T23:13Z on attempt 1, claimed by Silas-PC, with a private-delivery receipt for model.glb (7,554,148 bytes, sha256 18f2e089db049304a16955aac28a29d8a49e3946709c831e7482e99b2307edc4), not catalogued. Remaining: show it on the Holodeck launch page (/admin/holodeck) through an admin-only route that re-verifies the delivered bytes against the receipt, then the Admin catalog record and placement in a Holodeck room, plus live Blender decimation evidence for this asset. Diagnose and fix failures through ordinary PRs. Where a host step is needed, hand Silas a ready-to-run script. No second queue, manual per-job GUI or deployment.
Kind Robots #7621 merged 637df2f6 and #7623 merged f84f5bc2 (all checks green); live production rendered the real throne signed out on kindrobots.org/play/holodeck at 1440x900 and 390x844 with no page errors. The /admin/holodeck launch page shows the Mushroom Throne as a rotatable three.js piece with its receipt state. Silas approved catalog entry and public viewing on 2026-12-18; approved through the new admin mesh-catalog route at 2026-12-18T02:51Z as "Mushroom Throne", public, bound to sha256 18f2e089. Without a catalog table yet (t-014), approval is a versioned meshCatalog entry on the ArtJob payload. Public /play/holodeck "First look" page and Projects tab; the public model route served the exact 7,554,148-byte GLB with a matching sha256. The asset is one 90,000-triangle mesh with no materials or textures (mv-turbo is shape-only), so it renders in neutral default shading; textured output is a follow-up for the pipeline. Remaining: placement in a Holodeck room, a proper Admin catalog (t-014) and Quest 2 budget evidence (well over a 10k-triangle prop target).

Conductor worker/holodeck-t085-runtime-d0af54565f at 263dbde604f687e3d1021e079e998b1b3d789d7b prepares a separate digest-bound <=10k-triangle private runtime candidate using the trusted Blender probe, preserving the original approved mesh. Seven local synthetic validation cases executed via a minimal pytest-compatible harness; Python compilation passed. Real Blender execution, silhouette/Quest budget verification and room placement remain. Return ready after green merge; no catalog, host or job mutation.

Room placement 2026-12-18 PT: Holodeck #169 merged c8f89354 (all checks green, including the headset-emulator browser suite). The local Threshold loads the newest approved public catalog mesh beside the central tableau through a dev-only, read-only, cookie-stripped Vite proxy of the Kind Robots catalog routes, checks bytes and sha256 before loading and leaves the room unchanged on any failure. Live check: the dev proxy fetched the real catalog and the 7,554,148-byte model (200/200), and the throne rendered with no page errors. It is still the 90k original with a flat tint; swap in the <=10k runtime candidate (Conductor #9052, host run on Ferngrotto) once it is reviewed. Colour output is split to t-086.

Conductor #9052 merged 6cd26680b4c5ea12b04e24b851c8b33d5c632 from 263dbde604f687e3d1021e079e998b1b3d789d7b after all four latest-head workflows and their jobs completed successfully. Digest-bound private 10k candidate tooling landed. Real Blender execution, silhouette and Quest budget verification, and candidate substitution remain; original approved artifact is unchanged.

Headset version 2026-12-18 PT: first runtime candidate (47428646) was torn, 61% open edges, because glTF import leaves the mesh unwelded and Collapse decimation pulled it apart; never recorded. Conductor #9055 (merged 20d1f060) welds before decimating and refuses torn output, reproduced byte-for-byte with Blender 5.2.5. Regenerated on Ferngrotto: 9,000 triangles, 221,316 bytes, sha256 7759c9d9, closed surface. Kind Robots #7625 (merged 792cc0bd, deployed) serves it at /api/art/meshes/84083/runtime; recorded by admin at 2026-12-18T10:27:59Z after a side-by-side render review. Live checks: kindrobots.org/play/holodeck loads /runtime (200, rendered, no page errors) and the local Threshold loads /kr-mesh/84083/runtime (Holodeck #172). Remaining: physical Quest 2 frame timing (t-084) and colour (t-086).

Done 2026-12-18 PT: delivered, shown on /admin/holodeck, catalogued and public, placed in the Threshold (Holodeck #169/#172), headset version 9,000 triangles / 221,316 bytes / sha256 7759c9d9 served at /api/art/meshes/84083/runtime after the weld fix (Conductor #9055). Physical Quest 2 timing moves to t-084; colour and budget-at-request move to t-015.
<!-- note:end t-085 -->

## t-088 — Vault Librarian: automatic pack-level entitlement discovery and ledger

<!-- note:begin t-088 -->
Lane A (Vault Librarian), m11 step 2. Transferred from t-012 (acquisition metadata discovery) 2026-12-18 PT. Policy already on Holodeck main: tools/fab-pack-policy.mjs (#94).

Partial t-088. Silas's read-only discovery on Ferngrotto 2026-12-18 PT found no machine-readable Fab purchase records: no Epic launcher .item manifests, and E:/Fab holds only readmes plus one Synty LICENCE.md, so there is nothing for an automatic adapter to read. Holodeck #181 merged 0d9f0804 from 9067c28f after all three checks passed: tools/fab-ledger.mjs writes the fab-pack-policy ledger from one owner attestation for the whole vault (one entry per single-mount Fab pack, Epic UE-only families Paragon/Infinity Blade/Automotive blocked, own-licence POLYGON held, never overwrites). Remaining: Silas runs the attestation command on Ferngrotto and the generated ledger is checked against the real vault; then close. No host execution or rights inferred by the agent.

Done. Host evidence 2026-12-18 PT: Silas ran tools/fab-ledger.mjs (Holodeck #181, merged 0d9f0804) on Ferngrotto as his explicit whole-vault attestation (Fab Standard License, personal tier, private household use). Ledger written to D:/holodeck-work/fab-entitlements.json: 219 single-mount Fab packs, 166 eligible, 52 blocked Unreal-Engine-only (Paragon 40, Infinity Blade 10, Automotive 2), 1 held on its own licence (POLYGON City), 24 skipped with a reason (no single Content mount). AI use not authorized for any pack. Read-only discovery had shown no machine-readable Fab purchase records exist on the host, so the pack-level ledger is attestation-based by necessity. The vault run then accepted the ledger and completed one pack (t-089). Agent inferred no rights.
<!-- note:end t-088 -->

## t-095 — Replace the First Light Threshold with a Kind Robots launch hub

<!-- note:begin t-095 -->
Owner direction 2026-12-19 PT after his headset test: a redone Kind Robots launch room instead of First Light, with a centre hub leading to all rooms. Holodeck PR #207 merged at d79aecdc368e81a43fca612e9284b653b1c17635 with all checks green: octagonal primitive hall, central core, seven doorways (Media Room, Cube World, Arcade Hall, Space Couch, Tarot Room, Hub Styles, Kind Robots World coming soon) opened by walking in, controller trigger or a nearby desktop click; spawn, reset and teleport floor unchanged; Media Room fires a cancelable holodeck:enter-room event for the room-access work. See holodeck docs/launch-hub.md. Preview rooms are still flat desktop pages; no physical headset evidence.
<!-- note:end t-095 -->

## t-106 — Join the launch hub, Media Room and Cube World into one walkable space

<!-- note:begin t-106 -->
Owner direction 2026-12-19 PT: "the rooms that are available (media, hub, cube) should be connected. That means their rules take place when walking into their space, but no teleporting. Don't waste my time with closing my app because I clicked on a door that isn't available. It's not friendly. Just build it and or say it isn't available in the meantime. We want one seamless space."
Holodeck PR #222 merged at 5f2a6f8 (it carries the closed #220); #226 steadied the browser smoke's jukebox stage first, and #231 (merge 1766093) fixed room visits past five minutes ending in "Access denied", which the longer smoke exposed. The hall moved south (centre z -14.8) so its north doorway opens, with no membrane, into a Media Room wing built around the world origin, where a default room's spawn, screen, jukebox and poster wall already stand; a joined room keeps its own coordinates. Its east doorway opens into a Cube World studio running a local, unranked sixty-second practice with the flat page's rules (point at the scoreboard to start or pause; walking out pauses). Joining a room no longer hides the hall or swaps the scene, joining in the headset moves nobody, and a dropped or refused room no longer ends the VR session. data-zone (hub, media-room, cube-world) applies each room's background, ambient light and t-105 sky inside its walls. Arcade Hall, Space Couch, Tarot Room, Hub Styles and Kind Robots World say "not built yet" in their doorways and never navigate or leave VR; flat previews are a new-tab link on desktop. See holodeck docs/launch-hub.md. Not done: Cube World's Carnage, Sprint and ranked modes in the room (flat page only), and rooms whose spawn is not the default one lining up with the wing. Emulated Quest checks only; no physical headset evidence.
Follow-up 2026-12-21, owner direction "Fix the drop": Holodeck #275 (merge 81f46f2) stops the room service ending every room session five minutes after joining, which #231 had turned from an error into a reconnect that still switched voice off and reset the media browser. The 15-second heartbeat's existing check of account, role and room access now renews the session when it passes and still drops the player when it fails. An integration test keeps two players in voice through twelve minutes of moved clock at the real limit, and failed at minute 5 on the old code. Not tried on a physical Quest.
Follow-up 2026-12-21, owner direction "Fix that too": Holodeck #277 (merge f7cf530) tells silence from Kind Robots (timeout, proxy or server error) apart from a refusal. A refusal still ends the visit at the next check. Silence keeps players, voice and shared media for at most five minutes after their last passed check, grants nothing new, and then shows "Kind Robots is not answering" and rejoins by itself instead of "Access denied". The virtual desktop keeps no such allowance, and media reads are still checked one by one. The page also stopped re-asking for desktop notices on every scene revision, the likely cause of a refused step in the browser smoke, whose job limit is now 20 minutes. Not tried on a physical Quest.
<!-- note:end t-106 -->

## t-110 — VR fit and walking, a mature switch for media libraries, and pruning Recent

<!-- note:begin t-110 -->
Owner direction 2026-12-20 PT, four notes after a headset session: "we need a mature toggle on the tablet that says whether we show mature items in directories when appropriate for role. I should be able to delete items from the recently played list. Should be able to move with thumb stick. We have teleport but no move. Should be able to change and have auto saved settings for hand and tablet rotations to fix mesh orientations. (Big desired fix)."
Merged on Holodeck main as #245 (merge 20ef3f0) and #248 (merge 96e5754), every check green on the merged heads (unit, room-service, client typecheck and build, browser smoke with the Quest emulators). #245: Tablet > Comfort > Fit and walking turns the hand gloves or the tablet in tilt, turn and twist presses of 5 or 15 degrees with a reset each, saved in the headset's browser on every press; the gloves' default turn lays them along a held controller by the WebXR grip-space convention (derived and unit tested, not measured); a chosen thumbstick (left by default; right or off) walks where the head faces at slow, normal or fast speed with wall and floor checks, and the other hand keeps teleport and snap turn. #248, reconciled before merge with the owner's default-off PIN switch from #253: the room service lists and serves a mature library (mature audio, personal folders, the adult film genres, any media-provision --mature-folder) only to an account on that library's list that Kind Robots itself shows mature content (its viewerShowsMature rule, read through the existing companion list; no answer means no; no Kind Robots change); the client keeps mature media off by default, with the switch and optional device PIN on Tablet > Library > Playback and in the media browser; one item can be taken off Recent from the browser tile or the tablet row. See holodeck docs/toolkit-comfort.md and docs/holodeck-media.md.
Not done, none of it blocking: no comfort vignette for walking; Recent cannot be pruned from the poster wall; items inside a general library are not rated individually, the switch works on whole libraries. Emulated Quest checks only; how the gloves and tablet sit on real Quest 2 and 3 controllers and walking comfort have no physical headset evidence.
<!-- note:end t-110 -->

## t-112 — Steady magnified dressing mirror, arms that follow the gloves, larger hands, and pictures of 3D assets

<!-- note:begin t-112 -->
Owner feedback 2026-12-21 after a Quest test: "Some issues: mirror is really funky, like wobbly. There should be some magnification, not a lot, but enough. Hands should be slightly larger. Your user body should be connected to the skeleton mesh and the gloves: the users picture has their arms limp at their side in the mirror. Hard to tell what objects look like without pictures. This is more of a serendipity issues, but I need to see an image of the assset in gallery. This is def missing in serendipity gallery, pretty sure in vr too."
Merged, every check green on the merged heads. Holodeck #262 (merge f47242a): the dressing mirror redraws per eye up close and from one eye in whole frames further off (the old every-third-eye-turn rate alternated left and right pictures); the reflected body's size settles over seconds and its body turns after the head, the head bone taking the difference; a 1.25x sideways stretch about the drawing eye's line into the glass magnifies it; a pure two-bone reach bends the rig's arms so wrists meet your gloves in the mirror and remote players' tracked controllers in the room; gloves draw at 120% by default with a Hand size button (100-140%) on Tablet > Comfort > Fit and walking, older saved fits keep their turns. Holodeck #265 (merge ebc3b02): Library model rows and flat tiles show a picture drawn from the model in a separate hidden canvas, one at a time, cached per browser, files over 12 MB keep the plain tile. Kind Robots #7735 (merge e5c7094): Serendipity's costume catalogue shows a picture on every Our meshes, Eidoverse and starter row, drawn from the verified model (runtime GLB, or pinned upstream file checked against its recorded hash), cached per browser, files over 24 MB on a tap. See holodeck docs/dressing-mirror.md, docs/model-pictures.md, docs/toolkit-comfort.md, docs/presence.md.
Not done: nothing measured on a physical Quest (mirror look and comfort, two eye draws up close at the 72 FPS floor, how the arms read, first-picture pause in VR); pictures are drawn per device, not on the server; Kind Robots change needs a deploy.
Follow-up 2026-12-21: owner said the magnifier made the mirror "even more funky" and asked for it to act "like a mirror looks", not like a mirror acts. Holodeck #267 (merge 7bb6a28) removes the magnifier and replaces the per-eye MirrorTexture with a flipped picture from a fixed camera at the glass, drawn once a frame for both eyes; the settling body and arms that reach the gloves stay. Why the reflection wobbled is in holodeck docs/dressing-mirror.md. Not tried on a physical Quest.
<!-- note:end t-112 -->


## t-125 — Kind Band: shared hero core for scoring, instruments, charts, songs and sound

<!-- note:begin t-125 -->
Owner direction 2026-12-21 PT (Kind Band channel): "It Should also have a play front end where it can be experienced 2d via the play link. So strongly desire that we have visuals that rival your expected aaa console video game experience. Desired first playable slice for modes should include our demo: triangle hero, which allows the user to 2d or vr play a triangle or cowbell (really love this idea, so silly). Obviously need don't fear the reaper. Additions are Spoons Hero and Harmonica Hero. Focus on single player for now". Personal and family use for now. Brief: KIND-BAND.md. t-125 to t-128 are held by Silas's Claude session for that channel; other workers leave them alone. Renderer-free packages/hero in holodeck, carried into kind_robots utils/kindBand/hero; the sax and accordion trainers score through it too. Extends t-111; no second beat, scoring or song engine.
Merged as silasfelinus/holodeck#278. Scoring, five songs as note data (two public domain, three original), three levels, all sound synthesised, beat finder. The sax and accordion trainers score through it. 13 behaviour tests.
<!-- note:end t-125 -->

## t-126 — Kind Band: Triangle Hero on the Kind Robots Play section

<!-- note:begin t-126 -->
kind_robots /play/kind-band, triangle and cowbell. Title, song choice, play, results, settings and timing calibration; keyboard, touch and gamepad. Staging, lighting, runway, hit effects, crowd and score feedback belong to this task, not a later pass. Phone and desktop.
Merged as silasfelinus/kind_robots#7747: /play/kind-band. Four songs played start to finish by a scripted player, pause, timing test and every screen drawn off screen at phone and desktop sizes. Merged is not deployed. Not checked by a person yet: sound by ear, frame rate, touch on a real phone.
<!-- note:end t-126 -->

## t-128 — Kind Band: play cowbell along to your own copy of a song

<!-- note:begin t-128 -->
The route for "(Don't Fear) The Reaper", which is under copyright. The player opens their own file, the beat is found on their device and can be nudged, and the file is never uploaded, committed or hosted. No lyrics, transcription or soundalike. In VR, from the authorized Holodeck media library; t-114 and t-116 keep library matching and chart editing.
2D in kind_robots#7747: open a file, the beat is found on the device, nudge, half, double, shift, preview, forget. VR in holodeck#278: reads the track open in Music through its signed-in grant. Tested with synthetic recordings only; the owner's own copy is still to be tried.
<!-- note:end t-128 -->

## t-129 — Kind Band: Spoons Hero

<!-- note:begin t-129 -->
Knee, palm and finger-rake lanes on the shared core, with its own songs and staging, flat and VR.
Merged as silasfelinus/holodeck#286 (shared core and VR theatre) and silasfelinus/kind_robots#7756 (/play/kind-band?hero=spoons). Two new songs, "Spoonlight Sonata" (after Beethoven) and "The Rakes of Marshmallow" (traditional reels). Whole songs played by simulated players in both versions, and both drawn off screen. Merged is not deployed. Not checked by a person yet: sound by ear, frame rate on a phone or Quest 2, reach in a headset, touch on a real phone.
<!-- note:end t-129 -->

## t-132 — Kind Band: Triangle Hero, Nam Edition

<!-- note:begin t-132 -->
Herman, a Vietnam veteran, debuts on the triangle at Carnegie Hall while part of him is back in 1968. Flat and VR.
Merged as silasfelinus/kind_robots#7761 (/play/kind-band?show=nam, and a button on Triangle Hero's title) and silasfelinus/holodeck#289 (shared core in packages/hero/nam, and the headset version on the Band Stage). Six scenes run as one seven-minute night: 1812 for the debut, the Mountain King while Sully begs him to stop tinging, Swan Lake in the marsh, Dies irae in the village, the Valkyries at the edge of the light, 1812 again. Montagues and Capulets is left out: it is probably still in copyright in the United States. Simulated players finished the whole night on every level in both versions, and both were drawn off screen. Merged is not deployed. Not checked by a person yet: sound by ear, Sully's acted voice, frame rate on phones and Quest 2, and reach and comfort of the ducking in a headset.
<!-- note:end t-132 -->

## t-133 — Image-first media library: picture categories, long scrolling galleries, Radarr, Sonarr and Jellyfin

<!-- note:begin t-133 -->
Owner direction 2026-12-21 PT: "The images can be larger in the browser. Like in the actual tablet we see mostly text and some very tiny images. I'd rather the opposite. Plus, we are in the 3D assets folder, they don't need to show the image files in the folders, just one link for each asset, mostly image, with a scrollable gallery, smartly loading with a skeleton loading structure? ... When we look at libraries, I want a front end that just shows me movies, comics, or tv, or 3D assets, or music, or mature (if set to show). Then we go into sub folders after that, but they need to be mostly images, with the movies and tv folders using the actual radarr and sonarr apis if reasonable ... With a generated full page image for each category, and a large vr friendly scrolling interface, with the tablet transitioning to also have long infinite scroll and image first presentations. We also have Jellyfin if it offers api, that would allow us to access an index of all mature content."
Slices: 1) gallery listing and tile pictures on the room service (Holodeck #294); 2) flat browser with categories, large tiles and placeholders; 3) tablet and in-room wall as long scrolling picture grids; 4) Jellyfin as a read-only index for the mature libraries; 5) category pictures through Kind Robots ArtJobs. Read-only toward Radarr, Sonarr and Jellyfin; keys stay in operator files on Ferngrotto. Mature stays hidden unless switched on, its category tile and picture included. Existing folder libraries keep working when a service is absent. Physical Quest checks remain with the owner.

Merged silasfelinus/holodeck#294 (one tile per 3D asset, long gallery listing), silasfelinus/holodeck#295 (library page), silasfelinus/holodeck#296 (tablet and VR wall) and silasfelinus/holodeck#297 (category pictures, read-only Jellyfin titles and artwork). The nine category pictures are art requests holodeck-library-*-2026-12-22 (silasfelinus/conductor#9226); a tile shows a cover until its picture is drawn. Jellyfin is off until the owner runs tools/jellyfin-setup.mjs once. Unchecked on a real headset: pull and flick feel, text size, Quest 2 frame rate. Not built: a comics library folder and opening CBZ/CBR files in Holodeck.
<!-- note:end t-133 -->

## t-134 — Comics in the media library: CBZ and CBR covers, and pages to read in VR

<!-- note:begin t-134 -->
Owner 2026-12-22: "we use kapowarr for comics, and the folder is / pc/comics". Merged silasfelinus/holodeck#301: the folder is read directly as a library of covers, and an open comic stands as one large page in front of the reader. The owner adds the folder once with tools/comics-setup.mjs. Unchecked: Windows' tar.exe on his own CBR files, reading comfort and frame rate on a headset. PDF and EPUB stay with Serendipity's reader.
<!-- note:end t-134 -->

## t-135 — Save private media favorites and browse them by type

<!-- note:begin t-135 -->
Owner direction 2026-12-22 PT: "I should have media favorites in holodeck. Mature or other, and sorted by type. So I can choose to view all favorites, respecting mature toggles of course".

Holodeck worker/holodeck-t135-media-favorites-6af1 exact staged head e9734646a9c436cfbbd0b60a8f1c5ec27ce5845a adds private account media favorites and All/type filters on flat browser and tablet. Room-service 35/35 and full local unit 751 passed, 8 optional skipped; client typecheck and build passed; HTTPS test checks persistence, account isolation, private-item revocation, and default-off mature reads. Browser smoke and protected CI pending. No physical Quest or host deployment.

Holodeck #305 merged at cf61e8c9eebdc7d48843dba4e30da9cc0f8f6736, exact tested head de3c1f2bdf1e9c422cbeb92c2b210b87a0859428. Bootstrap, full browser and Quest emulator, and GitGuardian checks passed. Favorites can be starred on the media browser and tablet, viewed together or by type, and are private to the account; mature items remain hidden while off or PIN locked. Synthetic tests covered account isolation, catalog eligibility and revocation. No physical Quest test or Ferngrotto deployment.
<!-- note:end t-135 -->

## t-053 — Superfamous city: powers that each have a game, 12 collectibles, play at a cafe table

<!-- note:begin t-053 -->
Owner direction 2026-12-22 PT (Silas, typing slips corrected): "Lastly, we want superfamous. It should be played on a cafe table outside. When in that space. The user should be able to fly around the city and cast fireballs, motion controls. Hide 12 glowing collectibles around the city to be found (so it needs to be complex enough to hide 12 balls. This is a colorful superhero city. Lots of cat themed stores. Lots of stores aimed to sell to superheroes or villains. This city is obsessed with fame and image, superhero build boards and wacky ads are everywhere. Like that fancy city area in Japan with all the electronic billboards that look like the future".
This replaces the earlier studio room. The flying, fireballs and collectibles are a new experience around the game; the board game itself is not adapted for native VR (Owner direction 2026-12-18 PT: "All games should have a room. But actually modified to play in vr: slime city only.").
Owner direction 2026-12-22 PT, later the same evening (Silas, typing slips corrected): "New plan expansion for superfamous. Let's have different elemental powers. So fireballs, stone blocking, air flight, and ice breath? I dunno, it just seemed we can add to the power set by having the abilities discoverable metroidvania style". Then, asked whether flight is there from the start: "Find flight later". Then: "But give me an admin toggle to have all powers".
Owner direction 2026-12-22 PT, replacing the discoverable-powers plan above (Silas, typing slips corrected): "Wait, better idea. There are several great powers I want to see, let's not bother unlocking them. But each one must be special and have a gimmick. Super speed: dodging object as you run through rapidly generated streets for leaderboard. Jetpack style flying. Spider-Man style swinging. Summoning creatures. Changing size big and small. The powers should mostly start unlocked. Maybe a few are special and hidden. The rest are the hidden objects. Not everything needs a minigame, but everything needs something fun you can do with it, and so, yeah, maybe each thing really should have a minigame. What other powers make great vr experiences? Other than beast mode transformation (nightcrawler teleport plus wolverine destruction)? Magic?" Names and looks stay original. Offered four more, he answered "All four": magic drawn in the air (fire, stone and ice as spells; spell duels), telekinesis (catch what is thrown and hurl it back), slow time (pluck bullets out of the air) and a super shout into the microphone (shatter the windows on a block; it listens only while the power is in use). Built in batches: swinging, jetpack and super speed first.
Shipped 2026-12-23 in Holodeck #327, #330 and #335, with the Blender set in Kind Robots #7803. Eleven powers in four slots ("Yes, those four": mobility, attack, utility, and a big power charged by fame), frog leaping added on his word, games with best scores, twelve hidden collectibles, and three places to fight after "Some City locations should be conducive to combat": a cemetery with zombies, a lab with mutants and a zoo with aliens where hurting an animal costs a life. The cafe table uses the shared game surface from t-052. Evidence: unit tests, the browser smoke, and playthroughs with emulated hands. Not done: no physical headset run, so Quest 2 frame rate, gesture feel and fight difficulty are unmeasured, and /play/superfamous has not been opened at the cafe table on Ferngrotto. The Blender buildings appear once the Kind Robots containers are updated; until then the city is built from its plan.
<!-- note:end t-053 -->

## t-137 — Movies and TV kept in step with Plex: place, watched marks, Watchlist and categories

<!-- note:begin t-137 -->
Owner 2026-12-22 PT: "Same situation with plex: can we actually get synced with plex playtimes? Watchlist? Categories?"
Holodeck #322 merged 2026-12-23. Tested with a stand-in for Plex in unit tests and the browser smoke on an emulated headset; not yet against a real Plex server, Plex's own Watchlist service (undocumented by Plex) or a physical headset. The owner still runs tools/plex-setup.mjs once on Ferngrotto.
<!-- note:end t-137 -->

## t-050 — Space Couch voyage room with playable screen/table sessions

<!-- note:begin t-050 -->
Priority first game room, /play/game-of-captains (stable game-of-captains). Red couch spacecraft, force bubble, crew seats, captain console, starfield and actual Classic/Expedition screen/table sessions. Demonstrate selecting/resuming voyage, crew/destination encounter and outfit action using real source rules and saves. Preserve private clues and local-vs-network mode limits. No forced motion or real-world wagering. Integrate the authored Space Couch scene and fixture presentation from t-078; actual source-controlled voyage remains required.
Owner direction 2026-12-18 PT (Silas): "Slime City is the one we care about. All games should have a room. But actually modified to play in vr: slime city only." Space Couch keeps its custom couch room and actual Classic/Expedition screen/table sessions, but is no longer the native-VR priority pilot; Slime City is. Native crew/encounter gameplay (former t-051) is cancelled.
Owner direction 2026-12-22 PT (Silas): "The space couch room. While I want to play space couch on a screen on a tv while sitting on a red couch, we also should have a secret armrest that opens the launch button that enters space mode. The ceiling opens, the couch lifts off into the atmosphere. See the ground, then go through clouds, get really cold, then have a translucent bubble and the environment stabilizes, then the user can fly around a mini solar system on the couch having encounters." The room is therefore a living room with a red couch and a TV, not the flight deck of t-078, and it no longer waits on t-045. The launch and the flight are t-138; t-051 (the game itself played natively in VR) stays cancelled.
Holodeck #329 merged 2026-12-23: a living room with a red couch, and the real Space Couch on its TV through the shared game screen of t-045. Tested on the page and on an emulated headset; not yet on a physical one.
<!-- note:end t-050 -->

## t-139 — Space Couch: a solar system worth flying round

<!-- note:begin t-139 -->
Owner 2026-12-22 PT: "much like we are expanding superfamous, I would like ideas for making the space couch solar system interesting. random encounters from pirates space bastards (police force) and refugees? Moral choices. Secret aliens to scan. mineral deposits to find that can be used for space couch upgrades." and "the casino should be usable. serendipity space bar should give quests. you should be able to buy upgrades to navigate automatically, speed up your couch, other quality of life upgrades, and get better gear and tv screens."
Holodeck #329 merged 2026-12-23. Tested with unit tests, on the page and on an emulated headset; not yet on a physical one.
<!-- note:end t-139 -->

## t-140 — Space Couch bounties: fetch, cargo, dogfights and squad shooters

<!-- note:begin t-140 -->
Owner 2026-12-22 PT: "we need bounty quests, which can include fetch quests, moving storage from one main location to another (given upgrades possible for speed and storage size), space combat (dogfighting turret style with blasts coming from either side of the couch. and planetary missions, which can include cover based squad shooters at places such as a space oasis, an alien zoo, an alien bordello (keep it pg-13), and a space casino"
Holodeck #329 merged 2026-12-23. Tested with unit tests, on the page and on an emulated headset; not yet on a physical one.
<!-- note:end t-140 -->

## t-138 — Space Couch: secret armrest, liftoff, and a mini solar system to fly the couch around

<!-- note:begin t-138 -->
Owner 2026-12-22 PT: "The space couch room. While I want to play space couch on a screen on a tv while sitting on a red couch, we also should have a secret armrest that opens the launch button that enters space mode. The ceiling opens, the couch lifts off into the atmosphere. See the ground, then go through clouds, get really cold, then have a translucent bubble and the environment stabilizes, then the user can fly around a mini solar system on the couch having encounters." The couch and rider stay still and the world moves round them, so the couch is a steady reference throughout. The earlier "no forced motion" comfort rule in SPATIAL-ECOSYSTEM.md was a session's own; the liftoff is asked for.
Holodeck #329 merged 2026-12-23, with a quick launch that skips the ride (owner, the same evening: "a quick launch to skip the animation when you launch the outer space couch, of course"). The living room is modelled and lit in Blender (silasfelinus/kind_robots#7804). Tested on the page and on an emulated headset; not yet on a physical one.
<!-- note:end t-138 -->

## t-147 — Add persistent guestbooks to the Holodeck and Superfamous city hubs

<!-- note:begin t-147 -->
Owner-directed Dec 22 Pacific. This is shared guestbook functionality, not permission to change private room access or launch a public feed.

Implement room-scoped guestbooks at the Holodeck hall and Superfamous City; preserve ephemeral chat and avoid public exposure.

Exact product head 230ffba329e432b380eab9f9f863e242960a485e adds both room-scoped persistent hub ledgers and browser/tablet access. Client build and typecheck, 36 room-service checks, storage unit test, real local HTTPS route fixture (anonymous, foreign origin, nonmember and revoked access denied), phone browser and synthetic tablet-keyboard fixtures passed. No physical Quest or rollout.

Holodeck #341 merged at 34b9e8f16202933e8f1b7d01fe1f6485c14c88fa, exact reviewed head 230ffba329e432b380eab9f9f863e242960a485e. Browser, bootstrap and GitGuardian CI passed. Synthetic HTTPS and browser/tablet fixtures verified durable room-scoped entry reads and writes, correct Hall/City selection and membership checks. Physical headset and production rollout not verified.
<!-- note:end t-147 -->

## t-142 — The Superfamous city is the hub: every game and room has its place in it

<!-- note:begin t-142 -->
Owner 2026-12-22 PT: "can we perhaps do this in an even more connected way? Why can't the entrance for slime city game be in the superfamous city. why can't the house with space couch?" and "let's connect each game in our play section to their eventual location in the city. tarot shop. video development studio. band. This will become the new hub, so we want a design where the places can be found in a 360 degree field. arcade. Etc." (typing slips corrected). He approved the map the same evening.
Holodeck #336 and #337 merged 2026-12-23: 36 places on four streets off one crossing, 28 games among them, with a ring of signs where everybody starts. Slime City is down a manhole and a ladder, and the Space Couch's room stands in a house on Encore Avenue. The hall that was the start is through the arch at the cafe (holodeck docs/superfamous-city.md). Tested with unit tests, on the page and on an emulated headset. Not yet tried: a physical headset, its frame rate, and the games of the new shop fronts streamed from the owner's PC.
<!-- note:end t-142 -->

## t-143 — Headset controls: the tablet on B or Y in either hand, and grips that only hold things

<!-- note:begin t-143 -->
Owner 2026-12-22 PT: "Default controls are a little odd for holodeck. Either hand should be able to reveal the tablet with b or y. Grips shouldn't also be the toggles".
Holodeck #339 merged 2026-12-23. Held, B or Y is the microphone once room voice is joined. Left X is play or pause, twice for the next one; in the Superfamous city a tap opens the powers and a hold uses the big one. The Cube World arena starts and pauses with A or X in place of a grip. The owner was told these new places before the build and has not answered on them. Tested with unit tests and, for the tablet, the microphone and the arena, on an emulated headset. Not yet tried: a physical headset, and whether 0.3 seconds is the right length for a hold.
<!-- note:end t-143 -->

## t-146 — Keep the Holodeck VR entry on the first screen

<!-- note:begin t-146 -->
Owner-directed Dec 22 Pacific: the front end should fit the screen without scrolling to the VR section.

Owner requested first-screen VR entry; implement standalone hosted launch viewport only.

Holodeck worker/holodeck-t146-fit-vr-entry-3d71 exact head 7dea08d8927f21624fa15feed812ecfcf95f659a moves the existing VR button and availability to the first row, fits the closed screen to the dynamic viewport and makes secondary controls scroll locally. Built-client Chromium rendered frames, passed no document overflow and visible VR plus Join accessibility at 390x760, 844x390, 1440x900 and four touch iPad portrait sizes including 768x620. Client typecheck/build and 1028 repo tests passed, 9 skipped. No physical device or live rollout verified.

Holodeck #342 merged at 355d4672247d8227dd434f8deb68bfc490686d39 after bootstrap, full browser and GitGuardian passed on 5e52711f18d4568b96d727d52c47d858211fa413. The clean combined build with main ffcf53b passed exact TypeScript and browser checks across phone, iPad and desktop sizes, including on-screen VR control, wardrobe mirror, and Arrange drawer with authorized object move. No physical headset or live host rollout verified.
<!-- note:end t-146 -->

## t-148 — The hub city is Slime City, with Superfamous far above its smog

<!-- note:begin t-148 -->
Owner 2026-12-22 PT: "the city in Superfamous should be slime city, or at least one of the Burroughs. Slime city has a lot more personality for the level design, and still can focus on the glitz over substance, commercialism, etc". "for now, the Superfamous world is far above the grit and grime of slime city, if they can avoid it". "it was originally 'Slim City' on the signs, but they've all been defaced by now".
Holodeck #343 and Kind Robots #7813 merged 2026-12-23. The place bible is holodeck docs/slime-city-streets.md; it says which lore was made up there and may be changed by the owner. Tested with unit tests, on the page and on an emulated headset. Not yet tried: a physical headset, the frame rate on a Quest 2, and the board game on the terrace streamed from the owner's PC. Open with the owner: whether the powers become mutations.
<!-- note:end t-148 -->

## t-149 — A lab accident opens onto Zuzu's wasteland

<!-- note:begin t-149 -->
Owner 2026-12-23: "Idea for the connection portal: it's a lab accident that opens a portal to zuzu's wasteland. We should have the Zuzu content there; as well as a weird west cover shooter and something that feels Logan's alleyish". The last was read as Hogan's Alley, the pop-up shooting gallery, and the owner was told so.
Planned as three merges: the town with the portal and the games, then the cover shooter, then the gallery. The place guide is holodeck docs/zuzu-wasteland.md; it says which lore was made up there and may be changed by the owner.
<!-- note:end t-149 -->

## t-151 — A farm and an enchanted wood at the edge of Slime City

<!-- note:begin t-151 -->
Owner 2026-12-23, to the suggestion that the city needed farmland and woods for the haystack and fairy hunts: "Add farm and woods".
Holodeck #346 merged 2026-12-23. Both lie at the south end, either side of the zoo, where the sewers come out. `outskirts()` in holodeck packages/superfamous/outskirts.ts gives each place's entrance: where a player stands and looks, the way in, and the spots for the poster, medals, best and quick start. Both ways in are nailed shut until their hunt is built, which is Finders Keepers work. The place names and the look are made up there and may be changed by the owner. Not yet tried: a physical headset and the frame rate on a Quest 2.
<!-- note:end t-151 -->

## t-152 — Superpowers with pictures, on a Powers tab that the tablet opens on

<!-- note:begin t-152 -->
Owner 2026-12-23 PT: "We need superpowers, with pictures on a dedicated tab on the tablet. Primary tab, on by default for testing"
Holodeck #364 (the Powers tab, first on the tablet, all twelve powers on) and #384 (two buttons on the page for powers without a keyboard) merged 2026-12-24. Pictures come from media images/holodeck/powers. Tested with unit tests and the emulated headset in CI. Not yet tried: a physical headset, a real iPad, the frame rate on a Quest 2.
<!-- note:end t-152 -->

## t-153 — The flat page: the headset's tablet beside a clear picture, and a tab to go to any place

<!-- note:begin t-153 -->
Owner 2026-12-23 PT: "Non-vr users should be given a flat interaction camera where they can teleport to different locations", "We should have access to the real in vr tablet outside, or at least have 1:1 parity", "We need a teleportation tab on the tablet anyway. We should be able to teleport to any main locale".
Merged with silasfelinus/holodeck#372 (d7a8742), which was built on #369 and #365 and holds all of both. The browser run looked at the page at iPad, phone and computer size with every tab, tapped the floor to walk, and went to places by the tablet on the page and in an emulated Quest. The six place pictures are on the media host. No real iPad, phone or headset yet.
<!-- note:end t-153 -->

## t-154 — The tablet worked by hand while it is open, with the free hand doing the moving

<!-- note:begin t-154 -->
Owner 2026-12-23 PT: "Let's change movement options if we have a tablet open. Then we should be able to navigate the tablet with the hand by using motion controls and buttons".
Merged as silasfelinus/holodeck#372 (d7a8742), which also carries the whole of #369 (t-153) and #365. Emulated Quest 2 and 3: the stick, trigger and X of the hand that holds it, a fingertip of the other, whose stick walks and turns, and hanging over the city; no physical headset, frame rate or real touch yet. The playback timeline cannot be reached by the highlight, only by pointing or touch.
<!-- note:end t-154 -->

## t-155 — One pair of hands: a drawn mesh hand for controllers and bare hands, and bare hands that work everywhere

<!-- note:begin t-155 -->
Owner 2026-12-23 PT: "We also need hand tracking. We even sometimes see a hand tracked model before the glove activates that looks better than the glove. Maybe a visual representation of a mesh? I don't know but I'd love it for hand models".
Merged 2026-12-24 (holodeck#373, kind_robots#7828). One pair of hands for controllers and bare hands: mesh (default), smooth, bones or glove. Bare hands press, hold, walk, teleport, turn and open the tablet. Checked by unit tests and an emulated Quest 3 only; a physical headset, the Quest 2 frame rate and how readily real hands make the gestures are untested.
<!-- note:end t-155 -->

## t-157 — In a game both thumbsticks clicked together are the tablet, and B and Y open nothing

<!-- note:begin t-157 -->
Owner 2026-12-23 PT, after a match of WizBattle: "we need to block the x button triggering menu when playing a game.  Maybe we change tablet inside games to toggle  to l and r 3 at same time?" Holodeck branch worker/holodeck-tablet-in-games-8e21.
Merged as silasfelinus/holodeck#377 (a2c5f3d). Emulated Quest 2 in a WizBattle match, in the couch's flight and on Boot Hill; the city's games, the hunt, the hero stage and the screens by reading only; no physical headset yet.
<!-- note:end t-157 -->

## t-158 — Items that do something, first in the assets tab: superball launcher, laser gun, cat bazooka, trampoline

<!-- note:begin t-158 -->
Owner 2026-12-23 PT: "Our assets tab needs to start with actual generatable items. These are special ones that have in game abilities. Example. Weapons. Start with superbAll launcher. Optional horde mode to test effects. Each weapon should have leaderboard. Should generate in the hand selected if pertinent, but these are all carryable, droppable objects if held. Lazer guns. Cat bazooka (cats still live). Think toon level effects and specials. A trampoline can be used to get to higher areas, these are what we want to think about." Takes over the superball launcher and the handheld registry of t-042; its fireball hands stay there.
<!-- note:end t-158 -->

## t-160 — Superpowers reworked: growing that lifts you, a meter you can touch, smoother swing and zip, spare arms and a black hole

<!-- note:begin t-160 -->
Owner 2026-12-23 PT: "As to powers: beast mode is boring and needs to be replaced. Is there a reason the growing effect looks like the city is shrinking instead of me growing? The cat summoning power is silly but we need something else. The web power and zip powers need finessing. I still have no idea why my left arm pulses but it looks like it should be interactive but isn't."
Done 2026-12-24 in Holodeck #393 and #396: eyes rise and sink with size over a city that is never scaled, a round button on the left wrist for the big power, swing with catch rings and a reel, leap, ZIP as its own power, spare arms for beast mode and a black hole for the cats. The three pictures are on the media host. Tried in an emulated headset only: a real headset, Quest 2 frame rate and a real iPad are untested. Follow-ups open in Holodeck: #404 (catch pull, momentum) and #405 (web button beside the camera). Known: a toy trampoline does not lift somebody who is carried by the spare arms.
<!-- note:end t-160 -->

## t-159 — Controls in settings: a drawn map for every way to play, and gamepads and the keyboard that really play

<!-- note:begin t-159 -->
Owner 2026-12-23 PT: "In general we need a tab reachable in settings for control schemes. We should be supporting motion controls, keyboard, keyboard + mouse, and various gamepads. With nice visual schema mapping controls. You know, for a nice game."
Merged as holodeck#387: Settings > Controls with a map for motion (controllers or bare hands), touch, keyboard, keyboard with mouse and gamepads in twelve places, and gamepad play from the same table. Not tried on a real gamepad, headset, Steam Deck or iPad.
<!-- note:end t-159 -->

## t-156 — Messages on the tablet, with voice notes that Serendipity or Sabrina answers

<!-- note:begin t-156 -->
Owner 2026-12-23 PT: "I also need a button on tablet menu. Admin only. It records audio, transcribes it, and is read by serendipity/sabrina for processing and response. I should later be able to see these posts as individual threads on the serendipity front end." and "This deserves a tablet tab. I should be able to message individual bots, select from whom I've chatted with, and see past messages. Also choose the text message responder. Optionally send a screenshot from my headset or screen? Pretty sure that requires inkling, but we have it as an option". Kind Robots #7829 merged; Holodeck #374.
Merged as holodeck#380, kind_robots#7829 and #7833: the Messages tab with chats, voice notes and the model picked for each conversation, and screenshots shown before they are sent. The owner chose Qwen3-VL 8B for reading pictures and dropped Inkling (2026-12-23 PT: "Never mind on inkling"). Pictures wait for him to download that model. Not tried in a real headset, with a real voice, or against the home computer's own models.
<!-- note:end t-156 -->

## t-165 — Restore illustrated Places and distinguish announced destinations from live rooms

<!-- note:begin t-165 -->
Direct owner request Dec 28 Pacific. Nuclear Sunset exists and is already routed in source; repair any card and rollout discrepancy instead of creating a second room. Bog Witch is not playable yet; Critical Garden deployment and access stay separate.

Application review handoff: silasfelinus/holodeck#488 for art and safe role-aware previews. Signed-out local Chromium on stacked #490 verified Bog Witch WebP, non-launching preview, no admin image request and the real Sunset teleport. Critical Garden has no approved integration URL; preserve admin-only preview and no trading access. No production rollout or headset verification. Scroll is a separately reviewable owner follow-up.

Original scoped artwork/play-state repair merged via silasfelinus/holodeck#488 (b36364c1). Standalone signed-out local Chromium at 7af3a27c opened the actual tablet Places, fetched the Bog Witch WebP with HTTP 200, verified the preview does not navigate and no admin-only artwork was requested, and teleported to Nuclear Sunset. Critical Garden stays an admin-only informational preview: no approved URL or trading access. Source WebPs were separately HTTP audited. Production rollout, headset and the separate scrolling PR #490 are not closed or claimed by this event.
<!-- note:end t-165 -->

## t-166 — Fit the desktop tablet in side-by-side and tablet-only views

<!-- note:begin t-166 -->
Owner follow-up to the flat layout, 2026-12-28 PT. Deliberately limited to fit and readability, not navigation or asset work in the tablet. Candidate silasfelinus/holodeck#489; browser checks passed at 1262x822, 1440x900 and 390x844. Verify exact head CI before merge. No production deployment or physical Quest verification is implied.

Holodeck PR #489 is ready for review at a70684af382e1762fa81ce37fd8543c91c835d2b. Focused Chrome Media Room and hit targets passed, with hosted client-build and bootstrap-tests green; no deploy.

Merged silasfelinus/holodeck#489 as 9ebb7fe47122ea4615a7cf4867f1e357e23b4030. At 1262x822, Media Room kept a 666px world pane and rendered a 558x372 tablet; tablet-only rendered 1098x732. Chrome also verified wider desktop, phone stacking, canvas hit targets, native sheet containment and launch controls. XR tablet rendering was not changed; no physical headset test or production deployment.
<!-- note:end t-166 -->

## t-169 — Scroll the tablet Places catalog without numbered pages

<!-- note:begin t-169 -->
Direct owner request Dec 28 Pacific, independent of the completed artwork task. Implementation review: silasfelinus/holodeck#490.

Scroll-only implementation handoff silasfelinus/holodeck#490 exact 3505d75b16b3774d0f1f83345a5b2436ea6a3499. Seven focused tests, hosted bootstrap/client-build/security, and signed-out local Chromium passed. Actual tablet wheel opens continuous catalog, Bog Witch art loads and remains non-launching, no admin preview URL is fetched, and Nuclear Sunset still teleports. Existing directional and XR control hooks retained. Physical headset and production deployment not verified.

The independent scroll change merged in silasfelinus/holodeck#490 as 559f8e9625bb21e4105247787602a480972ccfb6 after exact head 3505d75b passed hosted bootstrap, client build and GitGuardian. Seven focused tests passed. Signed-out Chromium on that exact head wheeled from the real Soundscape tablet map into the continuous Places catalog. Bog Witch WebP loaded with HTTP 200, its preview did not navigate, no admin-only preview image was requested, and reversing scroll then selecting Nuclear Sunset performed the real teleport. Existing XR directional hooks remain; no physical-headset or production deployment verification. Original artwork task t-165 unchanged.
<!-- note:end t-169 -->

## t-167 — One Media tablet with continuous catalog navigation

<!-- note:begin t-167 -->
Direct owner request. Existing scoped candidate 815be860 on worker/holodeck-media-navigation-dot has 45 focused tests and passed client typecheck and build; synthetic local browser timed out before startup. Claim and validate the exact implementation before review; no deployment.

Candidate Holodeck 815be860: 56 focused Linux tests, client typecheck/build, Chromium 1366x900 desktop and 390x844 touch guest and signed-in synthetic room navigation, stable categories, nested folder scroll and Back. In isolated same-site HTTPS desktop, the silent synthetic audio clock advanced on Shuffle and stopped on Pause. No physical XR, production or private media validation.

silasfelinus/holodeck#491 merged ecaf497842907a718562c7ed879417f2d5a2d796; its tree 0b81d704089e01e1f49dee9786c118d7eb07f27a equals the tested integration with Places #490. Hosted run 52470074255 passed bootstrap (1,935 unit tests, 10 skips, zero failures; 43 room-service tests), house kit, client build and typecheck; GitGuardian also passed. Real tablet Chromium at 1366x900 desktop and 390x844 touch kept category targets fixed through Music/Photos, opened and scrolled a 30-item synthetic folder with Back, and navigated Gallery and Settings. On that exact merged tree, Places mouse wheel and CDP touch drag worked without stealing Media scroll; same-site HTTPS synthetic audio advanced on Shuffle and stopped on Pause. No physical headset, real private media, or deployment verified.
<!-- note:end t-167 -->

## t-170 — One private Media queue for songs and videos

<!-- note:begin t-170 -->
Direct owner report: a played mature video was not in Queue and music and videos should be queueable together. No real mature media or rollout.

Mixed private queue implementation silasfelinus/holodeck#495 at 2385937b. Existing ordered queue holds typed song and video entries. Existing private grants play video; no new Watch Together behavior. Client typecheck, 37 focused tests, and targeted Chromium with synthetic ordinary video marked mature plus silent audio passed play/pause/finish, visible kinds, PIN lock/unlock, local queue privacy and account switch. Mature entries are kept in the session and not serialized in the queue; direct play remains separate from explicit Add. Existing Windows adjacent server fixture fails identically without the change. No production deployment or physical headset validation.

Mixed private Media queue merged via silasfelinus/holodeck#495 at 0ffdc408ace34c210d847026d5ab6d30736df824. Exact application head passed all three hosted checks, client typecheck and 37 focused tests. Local Chromium with synthetic ordinary footage marked mature and silent audio verified type labels, open/pause/resume/finish into audio, PIN lock and unlock, no mature queue metadata written, and no cross-account queue visibility. Explicit Add is separate from direct play; protected queue rows are kept only in session. Watch Together and grant boundaries unchanged. No production deployment or physical headset validation performed as part of this closeout.
<!-- note:end t-170 -->

## t-164 — Tablet Powers: illustrated tutorials by button

<!-- note:begin t-164 -->
Direct owner request: one tab for each button, with pictures and tutorials that show the correct button press. No changes to the separate tablet shortcut or Places work.

Integrated Holodeck candidate 8d98a54f: 16 focused Powers, Places, Media and layout tests, including synthetic XR canvas labels; client typecheck and build passed. Prior desktop and touch browser smoke exercised the same Powers UI. No physical headset or production verification.

Holodeck #493 merged at 0f88ab8a58eac0e1cea86d4e28758083a55f2561; exact head 8d98a54f passed bootstrap-tests, client-build and GitGuardian. Scoped tutorial tabs preserve loadout; worker reported actual desktop/touch browser test and synthetic XR, not physical headset or deployment.
<!-- note:end t-164 -->

## t-171 — Keep wide Infinite Gallery slideshows loading and moving

<!-- note:begin t-171 -->
Direct owner bug report: only the center showed a still, the other screens stayed loading with either GIFs or ordinary photos.

Scoped app review silasfelinus/holodeck#498 exact 5aacaf4d. One fixture used 739 synthetic private images, pinned across eight catalog pages and delayed thumbnails. Baseline rendered at most 9 of 16 JPEG and 9 of 32 GIF screens after 18 seconds, with no motion. Fixed browser runs populated all actual 16 and 32 screen textures, sampled visible pixel changes, advanced GIF texture frames, and cleared on maturity lock. Client typecheck and 23 gallery tests passed. Preview work remains bounded; full-length motion may be sampled/downscaled. No real media, physical headset or rollout verification.

Merged silasfelinus/holodeck#498 at 0b997dafeade6258f7598698a47f29e4bf092788 after exact head 5aacaf4d passed hosted checks. Actual GalleryRoom Chromium fixture used 739 synthetic mature-marked files, eight pinned pages and delayed thumbnails. Baseline painted at most 9 of 16 JPEG screens and 9 of 32 GIF screens over 18 seconds with zero motion. Fixed runs populated all 16 and 32 layers, verified rendered pixel changes and actual animated GIF texture paints, and cleared on mature relock. Typecheck and 23 focused tests passed. Preview animation remains bounded. No real files, production rollout or physical-headset verification.
<!-- note:end t-171 -->

## t-172 — Mirror Dream Theatre playback on its stage and optional screens

<!-- note:begin t-172 -->
Direct regression report from live build 5e464ca1: the main theatre screen does not play media but another opened screen does.

Candidate e3f8716a pins the authored Dream stage and renders standard auxiliary surfaces from the same authorized frame/texture and one playback clock. 17 focused tests, client typecheck/build, and real Chromium in the built Dream route displayed a silent synthetic fixture on the authored stage with optional screens off. No private media, physical headset or deployment.

Merged Holodeck #502 at d91eae8abde6b5ec6e412c91dca124b3d22884b9; exact hosted bootstrap, build and GitGuardian green (52520771168). Seventeen local tests, client typecheck/build and exact Chromium Dream route using synthetic silent 2D media: stage plays with auxiliary off; stage pauses, auxiliary resumes the same element/time, closing auxiliary leaves stage playing. Flat scope only; SBS mirrors tracked in t-174. No private media, headset or deployment.
<!-- note:end t-172 -->

## t-173 — Restore animated slides and live depth handoffs in Dream Theater

<!-- note:begin t-173 -->
Holodeck worker/holodeck-t173-dream-media at 628614ceb53f5a550ebd217ede212032f3509cf6 keeps authorized animated GIFs moving in 2D, gives cold 3D stills a bounded pre-advance window, and retains the previous photo and pauses on a refused Next instead of tearing the slideshow down. Actual synthetic Chromium desktop and tablet checked 12-second stereo preparation, GIF and real Theatre texture frame changes, eligible still stereo resumption, denied Next and grant cancellation. TypeScript and 13 focused stereo/photo tests passed. No production deployment, real media, headset or GPU run.

Holodeck #503 merged at 9a294285110b6f0484bb9569f06774db23c1537c after CI, exact head 2bd00c000e20b6aafa83167f534156dacb2ba39b. The combined stage-mirror and playback tree passed the actual Chromium desktop and 390px fixture with moving 2D GIF, Dream Theatre bitmap updates, 12-second cold stereo still, stereo resumption after GIF, and refused Next preserving the current photo. TypeScript and 21 focused tests passed. Engineering scope only: no production rollout, physical Quest test, real media or GPU run.
<!-- note:end t-173 -->

## t-174 — Mirror stationary per-eye 3D on both Dream Theatre screens

<!-- note:begin t-174 -->
Direct follow-up to the Dream Theatre dual-display playback regression and owner request to fix the rest; separate from animated art and depth handoff.

Candidate 8603a707 renders fixed stage and a portable stationary SBS mirror with one authorized source, upload texture, clock and caption texture. 27 focused tests, typecheck and actual Chromium GPU pixels from both synthetic camera eye layers on both surfaces: correct halves, swap, add/remove with same source/clock, immersive stays single, 2D-to-SBS returns with one texture. No live depth job, private media, physical XR or deployment.

Holodeck #504 merged at 506f9faae22fb641ffbe9e52e9fc28362f57e4ce, exact hosted run 52522279878 and GitGuardian green. GitHub confirms merged tree a7496fc5f59a75cbf27724e0ec5a30876914e741 equals the isolated combined #503+#504 tree that passed 29 focused tests/typecheck and both Chromium regressions. Real WebGL fixture verified stage and portable left/right eye pixels, swap, one authorized source/texture/clock and caption texture, removal without reload, single 180-degree view and flat-to-SBS with one upload texture. Separate GIF/private-photo fixture retained animated Theatre projection and private tablet Next authorization. No physical headset, live depth job, private media or deployment verification.
<!-- note:end t-174 -->

## t-175 — Launch Constellation Finder from the sky and return to the same spot

<!-- note:begin t-175 -->
Direct owner request. Reuse the shipped Constellation Prize; Constellation Garden remains a separate world.

Implement Constellation Finder in Sky settings, opt-in per-visit full dome and scoped return without changing room permissions, media or other hunts.

Holodeck #514 at 5801f5c1861620ceea52bf6102e7256e6bbae9bb adds Sky controls that launch the existing Constellation Prize with a local opt-in full dome and a temporary captured origin. 66 focused checks, typecheck and build pass. Draft until exact desktop/touch/Quest emulation and CI. No deployment.

Holodeck #514 merged at 45444bd446e213aa4acda661ab70b11afaf87bce. Sky settings now launch the existing Constellation Prize with landscape by default and an optional per-visit full dome. Desktop Escape, 390px touch Back, and the actual in-world Quest 2-emulated controller Back restored the captured position and facing. The browser fixtures verified unchanged local sky settings and no entitlement widening for signed-out users. 66 focused tests and exact hosted bootstrap/build/security checks passed. No live private media or physical Quest verification, and no deployment. Lesson: keep transient sky games out of persisted sky presets and only enable their controls after the game controllers have initialized.
<!-- note:end t-175 -->

## t-168 — Browse the continuous 3D asset gallery from the Holodeck tablet

<!-- note:begin t-168 -->
Paired draft candidates: Kind Robots #8001 (5cc1f5dfc814cc35826cd7e45c4e5c329214a56e) adds an admin-authenticated bounded runtime asset catalogue and exact approved-ID lookup; Holodeck #492 (fa4f5ce0e17df1e01b48901926cd82b1e075c290) adds progressive tablet browsing, existing authorized model library/Vault links and current placement rights. The exact KR fixture passed all 3 cases and changed-file Prettier. Exact Holodeck Linux build, typecheck and focused actual HTTP/WS room authorization, oversized ID and placement checks passed. Real Chromium through the actual tablet on loopback HTTPS with its test CA proved no eager second page, then loaded, selected and successfully placed a page-two item. Binary delivery is verified separately by the focused room fixture, not the browser fixture which uses no real model. Windows full room suite saw unrelated media-root failures and the Windows browser harness is not compatible with Linux NSS certutil flags. Linux full room-suite attempts showed unrelated friend-invite and simulated-outage timing failures in separate runs; exact-head hosted checks remain the merge gate. No physical headset, live data or deployment. Preserve upstream Kind Robots release dependency; parent owns readiness and merges.

Kind Robots #8001 merged and the compatible production catalogue route still returns signed-out 401 with private/no-store. Holodeck #492 merged after browser fixture verified paged placement and protected binary reads were verified separately. This is source closeout, not Holodeck rollout or physical headset verification. Prior completion event was rejected for a differently formatted session ID; this event matches the exact canonical claim.
<!-- note:end t-168 -->

## t-186 — Restore the signed-in family media access path

<!-- note:begin t-186 -->
Holodeck 85f83c79091bb5b50a5e4149db321fea1685f0cc restores the existing authorized family room picker/retry from Public Media, separates signed-in no-room and missing-library guidance, and removes stale choices on sign-out. 21 focused tests, 4 room-service cases, typecheck, build and actual HTTPS Chrome pass with Family room/media access, private photo decode, and guest/admin-only/mature/role-revocation denials. No grant, live account or deployment changes.

Holodeck #519 merged as 15f8e7f4 after exact green checks. Real HTTPS browser and disposable service verified a signed-in Family user can recover the assigned room picker, use an authorized ordinary library, and loses access on revoke; guest and adult/admin-only boundaries retained. No real household account, permission or live rollout was verified. Broader policy remains separate.
<!-- note:end t-186 -->

## t-187 — Keep adult-gated Holodeck media private to the unrestricted owner

<!-- note:begin t-187 -->
Direct owner clarification 2026-12-29 PT. Prioritize fail-closed room isolation; enabling ordinary guest presentation is separate.

Exact Holodeck a0763a4ff419a4aaaef3ec9bc61183020b3de426 rejects adult room media, requires explicit active admin owner plus prior ACL and consent for direct use. Full synthetic room suite 44/44 and 58 focused catalog checks passed; two optional dependency cases skipped. No host configuration or deployment.

Merged Holodeck #520 at 7df7b21bca6f9aae2bf45784816c59caaaa8cc5b from exact hosted-green head ca7e0354ba10c26ad8ee8845a4d67fa01ba0006f (run 52688193853). Direct adult playback now requires one configured admin owner and stored consent; catalog-driven Watch Together and Soundscape reject adult audio, video and photos even across owner sockets. Ordinary signed-in sharing unchanged. Verified with synthetic catalog, full room, client and provisioner tests. No deployment or host configuration; owner mapping remains a separate required rollout check. Desktop screen sharing not covered.
<!-- note:end t-187 -->

## t-189 — Expose eligible public browsing and local asset interaction to guests

<!-- note:begin t-189 -->
Direct owner clarification 2026-12-29 PT. No automatic publication or private-to-public asset changes; preserve existing asset and rights gates.

Exact Holodeck fc221f34f2f2b7c51424c843759886d5f4994019 verifies explicit public non-adult rights plus exact model SHA before bounded static self-contained GLB delivery. Guest local rotate and close preserve existing Effects, public art/classic and ordinary browse-only rules. Six focused service/manifest/tablet tests, typecheck and actual built desktop/touch Chrome and tablet interactions pass; no production publications or physical headset testing. Dry merge with #521 is clean.

Holodeck #522 merged 9e4a3bd97092a88d9190b7b60545587f7e3db3db at verified head fc221f34f2f2b7c51424c843759886d5f4994019. Six focused tests, typecheck and built guest desktop/mobile Chromium plus synthetic tablet actions verify exact authorized public GLB, local effects and no writes, with revoked/changed/private/unknown/malformed and regular playback denied. No production model publication or physical Quest test.
<!-- note:end t-189 -->

## t-188 — Let co-present guests see and hear ordinary host-shared media

<!-- note:begin t-188 -->
Direct owner clarification 2026-12-29 PT. Independent account browse/play is not the same as following a host's ordinary room presentation.

Exact Holodeck e56ad8a26e9919d3854c43606e7777a0d46e20cf: 45 room tests, Chromium touch fixture, client typecheck and build passed. Synthetic only; no live settings or deployment.

Reviewed exact head e56ad8a26e9919d3854c43606e7777a0d46e20cf, merged f7c01072d1e5736c52c030bbddfc1a89cd7282f0. 45 room tests, Chromium touch fixture, client typecheck/build and hosted checks; no deploy.
<!-- note:end t-188 -->

## t-190 — Add automatic and handheld bubble toys to Holodeck

<!-- note:begin t-190 -->
Owner requested both toys Dec 29 PT. No paid art, host change or deployment.

Scoped bubble toy pair at Holodeck bc516599b7b95435882883633dd71cc1bd5807ba, using the existing Party shelf and harmless local batched bubbles. Desktop actual tablet playback, place cleanup, focused toy tests and client build passed; emulated Quest reached the placement, auto-stop and deliberate trigger checks, and unattended XR exit is being retested after HMR interrupted the first run. No live or physical Quest test, no deploy.

Holodeck #523 merged as 57505742806d76c4902a59356c187944cedd19f7 after all hosted checks. Exact tested head bc516599b7b95435882883633dd71cc1bd5807ba passed 29 focused/existing toy tests, client build, and the built-preview desktop and emulated Quest 2 entrypoint checks. The placed machine starts, stops and restarts; the handheld toy requires a fresh deliberate trigger. Put away, drop and Place/XR exits were exercised. No production deployment or physical headset testing.
<!-- note:end t-190 -->

## t-191 — Add a playable rainbow butterfly robot toy

<!-- note:begin t-191 -->
Owner requested a rainbow butterfly robot Dec 29 PT. No paid art, host change or deployment.

Holodeck head 89092262 passed 15 focused tests, client typecheck and Vite production build. Production desktop Chrome and simulated Quest 2 verified Assets / Party equip, release, held press without repeating, recall and put away. Physical headset and live deployment not tested.

Holodeck #525 merged at 92f7aa5d with all hosted checks green. Production desktop Chrome and simulated Quest 2 verified the actual Party shelf, both bubble toys, robot release/recall, switching toys and cleanup. The final label-only change passed all 28 focused tests including the tablet catalog contract. No deployment or physical headset test.
<!-- note:end t-191 -->

## t-193 — Carry a private handheld video player in Holodeck

<!-- note:begin t-193 -->
Direct owner request for grab-and-go video, following the main screen or supplemental. Stationary mirrored screens t-172 and t-174 are evidence for reuse, not proof of a handheld. Mirror-first patch is partial until independent supplemental playback is verified.

Holodeck mirror-first candidate 02be4bdfa31953cdd744ccc6870189dc60aa71f0 adds the eligible local Pocket screen Media action, borrowed existing frame with no player/grant/audio, tracked grip and stow/scope cleanup, flat fallback for stationary stereo. Three tests, client typecheck and fixture syntax pass. Targeted real Chromium remains pending; headset hardware and independent supplemental playback are not done. No host or rollout.

Mirror-first partial merged in Holodeck #527 at d76674bbad69a85207e4279b30b8cbb21ada24d9. Exact head 457ed03e passed hosted bootstrap and client build (52701772980), GitGuardian, and loopback HTTPS browser tests for the unchanged decoder and playback, Quest 2 emulated grip and release, signed-out browse restrictions, and owner-only Mature toggle/stow. Supplemental clip, independent controls, and physical headset playtest remain. No deployment, paid media, or host changes.

Holodeck candidate 6f260d3ce8206f88a5c19baf0fde2d0be2a68660 adds private supplemental Pocket playback to merged mirror #527. Explicit clip selection uses the current signed-in, room-scoped media catalog. One separate muted playback grant closes on stop, stow, release or authorization loss; main playback is unchanged. Typecheck and production build passed. Loopback Chromium verified independent playback and revocation in the first fixture; exact video-only picker and owner-only Mature revocation rerun are underway. No production or physical headset work.

Mirror and supplemental Pocket screen are merged in Holodeck #527 and #528. Supplemental merge ee64920eabced8a5f36cab7de46c552682427cee, exact ab9b999e hosted bootstrap/build and GitGuardian green. Real isolated Chromium verified one separate muted grant and decoder, pause/resume/stop, unaffected main playback, grant revocation, no signed-out private catalog or Pocket, and owner-only Mature stow/revoke on disable. The same handheld renderer and grip/release paths passed in the Quest 2 emulator; no physical Quest, rollout, spend or host changes.
<!-- note:end t-193 -->

## t-192 — Fly by flapping tracked butterfly wings

<!-- note:begin t-192 -->
Owner requested actual arm flaps Dec 29 PT. Emulator proof is separate from physical headset testing.

Distinct Butterfly Wings wearable, tracked-arm gesture and desktop access; no deployment.

Candidate c0b5e5ab3f8d97d5f4e2961e93e5bb705f4eee64. Built desktop Sunset Tablet equip, real Space and native Flap button lift, land and unequip passed; 14 focused checks, client typecheck and build passed. Emulated headset smoke in progress; draft, not ready to merge until XR evidence.

Merged tracked Butterfly Wings after exact green checks and repeatable desktop and simulated Quest acceptance. Three real-frame XR runs rejected a one-arm gesture and reproduced 0.38 m lift, landing and exit cleanup. The test-only timing fix persisted; no physical headset verification or live rollout.
<!-- note:end t-192 -->

## t-203 — Add a licensed Unreal vault model to Animator Studio

<!-- note:begin t-203 -->
Direct owner follow-up to the shipped owned Studio shelf (Kind Robots #8059), related to broader t-093 without promoting its dependencies. Registration is private preview only. No bulk imports, direct folder browse, new conversion, paid rigging, live rollout or publishing.

Paired implementation ready for review. Holodeck exact local commit 0af95e2f9a9eb74d0080fa5756fb329bc1a50138 binds the selected library entry to the private approved receipt and hands off only a source digest fragment, with 18 targeted and 45 room-service tests, client typecheck/build, and synthetic touch/desktop Chromium. Kind Robots confirms the exact private prepared copy in Animator Studio with direct owner JWT and explicit button after preview; receipt and handoff regressions passed, no live private files read or writes. Keep both PRs coupled for release; no deployment or rigging was performed.

Kind Robots #8061 merged at 7be5863e6479a06efd262c3a0384a357da51a88f and that exact production version and Animator Studio HTTP 200 were verified before merging Holodeck #535 at 1e27831e3e178aa88ba0c2800b137d9fbda55b32. Exact Holodeck head passed bootstrap, client build, and GitGuardian; local targeted route/tablet and room-service tests, TypeScript and synthetic Chromium passed. The consumer's private owner confirmation and negative receipt tests passed. Closes the software scope only; no Holodeck restart, live user model registration, licensing change or queue submission occurred.
<!-- note:end t-203 -->

## t-204 — Queue selected Unreal Vault packs from the Holodeck tablet

<!-- note:begin t-204 -->
Direct follow-up to the owner's selectable Vault batch request; Studio intake and release remain separate and go first.

Holodeck worker/holodeck-t204-vault-batch at 883879b8fcba179e6e436ed4937524f545bcf356 implements bounded, confirmed selections on the admin tablet. Verified 24 focused protocol/tablet/converter tests, two loopback room tests, actual synthetic CLI invocation, client typecheck, and real desktop/phone Chromium fixture. Studio producer #535 has no merge conflict; release order stays Studio first. No live queue, worker change, or deployment.

Holodeck #536 merged after Studio #535 as 171c00c9c0c271db949159eaa5263e3d09ec5927. Exact 4b0240941694162fb9cfd2d1ca502d30200b9b9a tested on top of the Studio merge: 37 focused synthetic tests, two room Vault integration cases, TypeScript, hosted bootstrap and client build, and GitGuardian passed. Earlier desktop/phone Chromium fixture verified explicit review and confirmation. No real packs queued, license changes, or deployment.
<!-- note:end t-204 -->

## t-208 — Priority VR toy: returning boomerang

<!-- note:begin t-208 -->
Silas's highest-priority new VR toy, 2026-12-30 PT. Start with existing local toy plumbing, so this need not wait on a room scan, AR or shared inventory; conform to t-194 when sharing is added. The magic return is designed for fun, not real-world fidelity.

First local boomerang slice on worker/holodeck-t208-boomerang-85ab. Assets entry, bounded return and recall, one active toy, room/input cleanup, short-motion alternative. Client typecheck and build passed; 31 targeted toy tests passed. Browser and simulated headset checks remain under verification, no live or physical Quest proof.

Holodeck #540 merged at a2915fd388fcce7edfd00a751423a9fc249b0b69 after all three hosted checks passed on 79bc819db81b69de36899a93c2e7e2a21a04fcdf. Assets > Toys offers a local returning boomerang. Thirty-one targeted tests, typecheck/build, desktop Chromium and emulated Quest verified repeated throws, catches, recall or cleanup. Physical Quest and deployment were not tested.
<!-- note:end t-208 -->

## t-210 — Animator Studio: single-rig pose and keyframe practice

<!-- note:begin t-210 -->
Kind Robots Pose Practice on the bundled Serendipity rig is ready for source review. The actual admin-route Vue and Three fixture verified visible joint motion, keyframe capture, loop controls, save/reopen, account isolation, and return to normal clips. Synthetic authentication, local GLB only. No private data, asset publishing, generation, or deployment.

Kind Robots #8100 merged at c27e8227c3005011be5aeb4237b414967ba6d2e2 after exact 71912e746789a3c00909ce4c4374ca8146c4daf3 completed full TypeScript, contracts, formatting and schema parity. Actual locally compiled admin Animator Studio and real Three Serendipity stage verified visible keyboard-driven pose, two keys, interpolated loop preview, local save/reopen, separate accounts, role revocation and restored standard clips. Existing owned model/mature boundaries and raw art flow regression passed with synthetic accounts. Blender 4.3.2 confirmed the same 24-bone rig and the illustrated forearm keyframe loop. No deployed account, household mesh, protected media, upload, generation, spend, or live deployment. Future rig coverage and tablet rollout remain separate.
<!-- note:end t-210 -->

## t-225 — Animator Studio: owner-approved private model receipt foundation

<!-- note:begin t-225 -->
Kind Robots worker/holodeck-t225-private-receipt implements the deny-by-default owner private receipt contract, bounded GLB structural metadata and canonical Studio preview-helper reauthorization with an injected trusted resolver. Strict targeted TypeScript and eight synthetic plus existing legacy fixtures passed. Existing Fab handling unchanged. No producer installed, no registry write or access change, no watcher or deployment. Full server-side approval transaction/authorized producer remains later work; do not mark complete solely for this proof.

Partial foundation merged in Kind Robots #8105 at 0803f25cc91afd0a8e0d6248328b09ba30cd0a29. Final formatted head 560cc52476a964def17f1b7d0d69c0838821f499 passed TypeScript, formatting, contracts, schema parity and GitGuardian (conditional autofix skipped as expected). Strict focused TypeScript and eight private/legacy fixtures passed on exact head. The Studio preview helper now accepts a distinct privately staged receipt only with a trusted resolver and rechecks owner, rights, digests, bounded GLB metadata and explicit non-maturity. Current production paths have no such resolver; no real registration or host/access changes. Next scoped proof: canonical owner-approval transaction and duplicate handling through the existing HTTP entry point with synthetic fixtures, default source disabled. t-213/t-214 remain Waiting.

Kind Robots worker/holodeck-t225-study-approval-http exercises the existing Add to Studio HTTP handler with synthetic owner-private approval, exact-owner authentication, private no-store, generation of the canonical ArtJob import payload, revocation during approval and concurrent duplicate idempotency in an in-memory commit-bound transaction. Existing Fab handler and Prisma code are unchanged. Production has no private resolver or adapter configured. Leave t-225 open for a real commit-bound canonical database adapter and its separate authorized synthetic database proof before enabling a producer; no deployment or actual registrations.

Follow-up Kind Robots #8107 merged ef5b4a515b2212e14c18cea181fbced503ea6b5d. Exact cfccfb1f019ad69d8d1354d81fe9cef8b1007cab passed full TypeScript, contract verification, schema parity, formatting and GitGuardian. Ten local fixtures and strict targeted typing passed; actual loopback Add to Studio POST proved unchanged legacy routing, disabled-default and exact-owner policy, no-store, revocation between review and approval, concurrent duplicate idempotency with a synthetic transaction, and existing preview/helper revocation. Legacy Fab approval body and SQL unchanged. Actual canonical private database adapter intentionally remains open: bind to authenticated owner and hold exclusivity through commit/rollback, test concurrent dedup on isolated synthetic MariaDB data, and keep private resolver disabled until authorized intake is implemented. No persistent registration, live/private access, watcher activation or deployment. t-213 still waits on t-211 and t-225; t-214 waits on t-213/t-225.

Kind Robots worker/holodeck-t225-commit-bound-mariadb adds a dormant private-only Prisma registry adapter with exact owner scope and an InnoDB owner row lock under READ COMMITTED through commit/rollback. The installed route still has no private resolver. Tested the existing HTTP factory with real Prisma 7.8 and MariaDB 11.8.9 running only on 127.0.0.1 against a disposable schema/temporary scoped account: concurrent repeated approvals produced one committed row and the same ID, forced rollback did not leave a row, foreign writes and missing owners were refused. Eleven tests and strict focused TypeScript passed. Legacy Fab unchanged; no upload, live access or deployment.

Complete foundation: Kind Robots #8105 receipt and private preview proof, #8107 actual Add to Studio HTTP boundary, and #8112 commit-bound private registry adapter merged at d2b03e18693936fae03ba2b7bd9aada8766e5ad0. Final exact bbe1ea1f90cbddc7825198aef535204dd4260ca8 passed full TypeScript, formatting, schema parity, contracts and GitGuardian. Eleven focused tests and strict local TypeScript passed, including actual loopback HTTP using Prisma 7.8 and an isolated disposable MariaDB 11.8.9 with synthetic marker and no real credentials. Same-owner competing approvals waited through commit and returned one receipt ID with one row; rollback left no row and retry succeeded; foreign writes and missing owners failed. Legacy Fab transaction/access was not changed. Ingest/read supplier and activation remain unconfigured and owned by t-214; no real records, model upload, private exposure or deployment. t-213 remains Waiting on unfinished t-211; t-214 still waits on t-213.
<!-- note:end t-225 -->

## t-219 — Animation Foundry: versioned multi-object scene document

<!-- note:begin t-219 -->
Partial scene-document implementation: Kind Robots branch worker/holodeck-t219-af39 at f90102e705ac07c867ab7dc408a43cb713640809 adds strict versioned bounded data, allowlisted bundled assets, independent transforms, selection, duplicate/remove/reset and session-only admin Pinia state. Node 24 three behavioral regressions pass. Stage wiring and account-switch browser QA remain; no runtime publication or asset changes.

Merged kind_robots #8103 at 11a29e4f9c9837e7df695dfe92cf359140a63620; required checks passed and independent Node 24 tests 3/3 passed. Partial scene foundation only; stage/outliner integration and runtime account-switch verification remain.

Scene document version 2 merged in kind_robots #8106 (names, body-direction poses, keyframes, shared timeline, strict version 1 upgrade, undo, serialize and restore). kind_robots #8110 wires it into the existing Animator Studio stage as a Scene step with an outliner, which finishes this task and delivers the t-220 stage: several posable characters and props, selection, move, turn and pose handles with keyboard controls, per-character keys and one loop. 33 local tests pass. The real page was mounted over a software WebGL2 renderer and its frames were viewed, including failed loads and account switching. Page layout in a real browser is not yet seen.

kind_robots #8106 and #8110 merged (#8110 at 0f3576fc954e41b4dfeba193938eadeb1e8fe06f) with every required check green. The scene document, editor store, outliner and account-switch clearing are all on main and tested.
<!-- note:end t-219 -->

## t-220 — Animation Foundry: multi-object stage and selection

<!-- note:begin t-220 -->
Delivered by kind_robots #8110 with layout follow-up #8113. The existing stage and renderer now hold up to sixteen independent characters and props with selection, move, turn and pose handles, matching panel controls, framing, named load failures with retry, and disposal. Single-model preview, clips, push-up lesson and export were rechecked and are unchanged. Phone, tablet and desktop layout still needs a signed-in look in a real browser on the live site.

Delivered by kind_robots #8110 with layout follow-up #8113. The existing stage and renderer hold up to sixteen independent characters and props with selection, move, turn and pose handles, matching panel controls, framing, named load failures with retry, and disposal. Single-model preview, clips, push-up lesson and export are unchanged. The built page was run in Chromium at 390, 768 and 1440 wide with no page errors and no sideways scroll, and the pictures were looked at. One clipped key marker found there is fixed in #8118. The live signed-in site was not opened.
<!-- note:end t-220 -->

## t-211 — Animator Studio: verified rig picker and solo acro lessons

<!-- note:begin t-211 -->
Partial t-211: the Animate workspace now chooses verified bundled Serendipity or an already registered Unreal import using the existing exact-owner private endpoint. Inspects actual skin attributes, bound joints and embedded clips; acknowledges Ready to animate, Needs mapping, or Preview only without implying compatibility for a private import. Actual Chromium route and Three with two local GLB fixtures and synthetic owners verified the labels, disabled authoring/playback/export, account revocation and original clips. No private material, new permissions or deployment. Family/cat mapping and solo acro lessons remain Ready after this first slice.

Kind Robots #8101 merged at ed410cb922885c96e0f0c6a432e1be7a50e82e71 after exact ab3d60a214de613a21ee5276021fbcdb50e8cf6b passed all four hosted workflows. Real Chromium with the actual routed Vue/Three stage checked same-picker private authorized registered Unreal previews, Ready to animate for bundled Serendipity, Needs mapping for skinned imports, Preview only for static, disabled private authoring/play/export, and cross-account revocation. Existing private My Models and Pose Practice browser regressions passed. Generated Library rig audit only: four family avatars share 16 normalized humanoid joints and existing walk/run clips, but actual forearm rest orientations differ; one reusable map needs per-rig rest calibration. Ariel has 19 joints and a walk, Midnight a separate 22-joint rig and six native clips. Existing Debbie handstand action is verified as a potential source, not yet retargeted or contact-tested. Family/cat picker access, role calibration and solo acro lesson remain open. No sensitive photos, model uploads, generation, spend, publication, live signed-in or deployment work.

Partial t-211 solo lesson: added a grounded push-up in the existing Pose Practice frame/loop controls for bundled Serendipity only. Actual rig verified 41 phases with fixed wrist and toe anchors, matching endpoints, and a 12.6 cm hip drop; 9-phase skinned surface clearance passed for all four supports and core. Browser proved visibly different lesson phases, return to manual posing and draft save/reopen. Calibration is specific to the bundled rig, not a family map or Debbie handstand retarget. No uploads, publication, credits or deployment.

Kind Robots #8102 squash merged at 0d68f387751ae713ed2bb69a5fdcb7eed16e03bb after all four hosted workflows passed on exact 6b2e8e575398d2935d79a66d2497f54a0a1acd7f. Partial t-211 solo lesson on bundled Serendipity: inspectable via Animate → Pose practice → Push-up lesson. Actual wrist/toe anchors stable across 41 numerical samples; nine actual skinned phase tests keep the four contact zones close to the floor without crossing the 5 mm below-floor tolerance. Visually checked raised/lowered browser poses after palm/boot calibration and a 15 cm hip descent. Browser reuses 8 phase slots and loop, then restores manual authoring, local draft isolation, camera and standard clips. Family/cat authorization, rest mapping and authored handstand are separate remaining criteria, no actual retarget or deployment.

Partial t-211: explicit 16-role humanoid mapping with bound-chain validation and per-rig model/rest rotation calibration. Strict typed local tests use an actual bundled rig, a synthetic different bind pose and an optional authorized private owner fixture. The actual Silas generated avatar locally passed the same motion proof: 7.5 cm wrist arc, 11.0 cm weighted vertex arc and exact returned rest endpoint. No model bytes, photos, owner paths or privileges shipped. Production family picker is not claimed: current Studio supports own generated jobs and exact-owner licensed Unreal receipts, not the private Library bundle. Remaining profile support, contacts, avatar enrollment and handstand stay open.

Kind Robots #8104 squash merged at 51a7d8de5ae11d49d9e48064fe8c44a267bbd310 after all four exact latest-hosted workflows passed on 017655f2cb4780242ddffb85fb24ffc97b6ac719. Partial t-211: reusable explicit 16-role bindings, duplicate and parent-chain rejection, and model-space rest-axis calibration for an isolated rotation. Strict own/bundled and synthetic tests pass. Actual already-authorized owner-local avatar passed the same one-joint gesture with 7.5 cm wrist motion, 11.0 cm weighted surface deformation, unchanged opposite elbow and returned rest; local Chromium/WebGL rendered a distinct pose and byte-identical rest. No source photos, owner model bytes, privileges, new runtime endpoints, deployment or publication. Production picker remains unexpanded because own generated Studio jobs and licensed Unreal receipts do not admit the Library bundle; other family enrollment, quadruped maps and contact-verified handstand remain open.

Delivered by kind_robots #8118 on top of #8101, #8102 and #8104. Any upright humanoid rig whose joints match the shared map can be posed on the stage, including registered imports; props, lying, four-legged and unknown rigs are placed without pose controls. Animate has a handstand lesson beside the push-up, with palms that stay planted on all four bundled figures. Family avatars and the two cats need private files and moved to t-275 with their limits unchanged. No model file, permission or data change.
<!-- note:end t-211 -->

## t-212 — Animator Studio: anchored partner and group acro practice

<!-- note:begin t-212 -->
Delivered by kind_robots #8120. Scene has a Hold tool: a hand, foot or whole body stays on another character's joint, a prop, the character's own body or a stage spot, for the whole loop or part of it. Shared timing, separate rig selection and per-character placement came with #8106 and #8110. A test keeps five contacts across four different rigs and a prop within 1 mm through a moving loop. One button clears a single character. Scenes are now version 3 and older ones still open. Drafts stay with the account that made them and nothing was published.
<!-- note:end t-212 -->

## t-240 — A register of every toy that says what is real

<!-- note:begin t-240 -->
Starting values are the audit table in TOYBOX.md. An emulator or a passing test is never written down as a headset try.
Holodeck #621 merged 91e4791d0aa76ad54575afa161c4f437baceb5e0 after bootstrap-tests, client-build and GitGuardian passed. REGISTER in packages/toys/items.ts holds every toy, the cauldron, the decks, the three popup targets and Debbie; npm run toys prints 17 of 100. No headset try is claimed: six toys carry the first AR playtest, marked as changed since.
<!-- note:end t-240 -->

## t-223 — Animation Foundry: production timeline and reusable clip export

<!-- note:begin t-223 -->
Delivered by kind_robots #8123 on the timeline from #8106 and #8110 and the holds from #8120. A whole scene downloads as one GLB with one clip on each character's own bones, holds included. A test reopens the file, plays it and matches the stage within 1 mm, and the loop ends where it starts. Motion can be copied from one character to another. Scenes with a private or imported model are refused before anything loads. Native clips and the single character download are unchanged. Start, end, easing, play modes, undo and per-character reset are covered by tests. The live signed-in page was not opened, and holds aren't drawn on the timeline yet.
<!-- note:end t-223 -->

## t-221 — Animation Foundry: private saved scenes and dependency-safe visibility

<!-- note:begin t-221 -->
Private half merged with no migration, kind_robots #8111 and #8114: named scenes save, reopen exactly, restore one version and stay with the account that made them; owned models load on stage through the existing owner-only routes. Sharing half is tested and green as draft kind_robots #8117. Its merge runs an additive migration on the live database (new table AnimatorSceneShare, new Grant subject ANIMATOR_SCENE), so it waits for Silas's yes. Do not merge or mark it ready before that. The saved-scene part that t-223 builds on is already on main. No asset visibility changed.

Done. Private saving merged in kind_robots #8111 and #8114. Sharing merged in kind_robots #8117 (0726f637) with its additive migration after Silas said "Merge sharing" on 2027-01-02 UTC. kindrobots.org serves 9344eddc, which contains it, and its database health check reports a current schema with no failed or pending migration. Only administrator accounts have a page that opens a shared scene. There is no public or unlisted viewing page, and no asset visibility was changed.
<!-- note:end t-221 -->

## t-243 — Toys that knock into each other

<!-- note:begin t-243 -->
Today every toy meets only the room and trampolines (toyWorlds.ts, hold.ts). Keep the trace and under contract, so AR gets this for free.
Done 2027-01-02 in holodeck#622; cost before and after in docs/toy-contact.md (holodeck#631), which also says how a toy joins in (Play.solids, ToyScene.solids). Clubs and torches have two ends, stand when set down and are knocked over. Hat surprises join through solids() in t-245. Tilted tray tested in Node; there is no tray toy yet. Emulated Quest 3 only, no headset try.
<!-- note:end t-243 -->

## t-245 — The top hat: two dozen surprises that stay

<!-- note:begin t-245 -->
Today there are three surprises and each is gone after four seconds (toyMagic.ts). Rare ones use packages/resonance/rare.ts. Bodies follow the mesh rule in TOYBOX.md, and existing approved models count.
Merged as 53dc630c (holodeck#630). Twenty-four surprises: ten plain ones finished in code, six wearing approved models, eight stand-ins (rabbit, flowers, chicken, gloves; and teeth, umbrella, pumpkin, owl, which wait for t-247). Checked in simulated AR and VR and on the page, not on a real headset.
<!-- note:end t-245 -->

## t-205 — Play with loose decks of cards in Holodeck

<!-- note:begin t-205 -->
Direct owner request 2026-12-30 PT. This is free play, not a new game: no rules, effects, readings, battle actions or spawning what is on a card. Procedural prototype faces are not final illustrated art.

Partial tablet prototype exact head 9a453c8f5eb17fc447f76079924d00083beba4aa. Three focused unit tests, client typecheck/build, and actual Chromium desktop and phone-touch tests passed. Keep physical hand/table placement, durable recipes, final art and later canonical source adapters open. No deployment or paid art.

Partial tablet prototype merged in Holodeck #537 at b648bb2e5b5348d22ccd8b31cca7cc50a68c6a55. Reviewed exact head 9a453c8f5eb17fc447f76079924d00083beba4aa; client-build, bootstrap-tests and GitGuardian passed. Worker reported three focused unit tests and desktop/phone Chromium fixture. Session-local classic and Kind Robots decks, custom selection, draw/take/lay/reset and pagination shipped. Physical cards and room isolation, durable recipes, illustrated art and source integrations remain. No deployment or paid art. Return Ready.

Silas, 2027-01-01 PT: "I expect to be able to hold virtual deck that can be set to pull tarot cards, kind robots resource objects like characters, or standard cards." One held deck, its contents set on the tablet, is the next slice and comes first in TOYBOX.md: hold it in one hand, draw, fan, flip and deal with the other, put a card on a table or the floor and pick it up, in VR, in AR and on the page. That closes this task and frees t-206 and t-207. Saved recipes go with t-196, painted faces with t-206.

Done 2027-01-01 PT in Holodeck #626 at 4dc1c37806aede0deade1479367219b08007395a. One
deck to hold in VR, AR and on the page: shuffle, draw, fan, flip, deal, lay down, throw.
Classic and Kind Robots cards with painted faces; the tablet page works on the same
deck. Unit tests, typecheck and build passed; Chromium with mouse, finger and an
emulated Quest 3 in VR and AR passed. No physical headset try. Others in a shared room
do not see the cards yet (m14). Tarot (t-206) and resource cards (t-207) give the same
deck new cards: a card without a rank already gets a named plate in cardArt.ts for their
pictures. No card calls anything (t-252 is the owner's).
<!-- note:end t-205 -->

## t-277 — Holodeck Assets: private read-only standard gallery pilot

<!-- note:begin t-277 -->
Separate browse-only pilot for current owner direction. The full Add to Studio intake and authorized scene actions remain gated by t-215 and t-217, which this task must not change. No placement, import, mature catalog, entitlement, bulk download, host setting or deployment changes.

Private Assets browse only, fixed endpoint read with exact admin authorization and provider metadata filtering. 522-item paging and revocation unit coverage, real room-service admin/denial HTTP fixture passed. Desktop/controller browser check running; no live changes or waiting-task state changes.

Holodeck #667 merged at 4413247a4746ef9d06a03fe82888f28b4b6aa9be after both required exact-head CI jobs. Private Assets browse shows actual upstream 522 Poly Haven model rows, 59 pinned Eidoverse Worlds models, 139 pinned Eidoverse Toolkit models, and 89 licensed Standard Quaternius motions through the existing admin account room path. Nine focused tests, local authenticated HTTP/proxy tests, real Babylon tablet desktop and controller-ray fixtures, rendered clip changes, and sign-out/revocation all passed. Source only; no production account access, room deployment or physical Quest. t-215 and t-217 intake and actual placement gates remain Waiting unchanged.
<!-- note:end t-277 -->
