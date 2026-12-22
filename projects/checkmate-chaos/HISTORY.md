# checkmate-chaos — task history archive

Full `note:` prose for completed checkmate-chaos tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Audit Chessweeper and shared infrastructure

<!-- note:begin t-001 -->
Inventory original theme art, three worlds, story/ending content and chess engine; map concrete asset IDs and rights, preserve Chessweeper and saves; verify shared multiplayer, quests, saves, admin, dashboard and Project bootstrap paths.

Source audit committed on worker/checkmate-chaos-t001-9d4b72e1 at b87bcde2348927fa1f5d7466830f7f4ff76c8954; mapped art receipts, original story, engine constraints and shared integration paths. Live delivery verification remains downstream.

PR #8446 merged c0a5a6b99991f5187820675fc32b18e7a652496f; Worker PR CI, Security Audit and handoff template all completed successfully. REUSE-AUDIT.md maps concrete source assets and shared systems. Live art verification belongs to downstream art QA.
<!-- note:end t-001 -->

## t-002 — Define original rules and simple card timing

<!-- note:begin t-002 -->
Specify deterministic turn phases, play at most one of three OR discard any number, refill to three, reshuffle/exhaustion, chess move interaction, check/mate/draw, card point budget and draft fairness. Defaults adjustable in data; no opponent-turn reaction stack. Use age-friendly original names and text; distinguish playtest tuning from final requirements. Define instant versus ongoing/temporary effect types, explicit replacement and expiry, visible per-player slots (default two) and independent scenario modifier cap (default one). Permanent swaps/transforms into standard chess pieces consume no ongoing slot.

t-001 is done. Onboarding incorrectly used blocked instead of waiting for dependency-only tasks; resolve_deps.py only releases waiting tasks. No other gate or blocker exists for t-002.

RULES.md v1 committed at 6942fb777a8d1acd925ae16ce174fa2d74e1f9ae; deterministic turn, deck and draft, effect cap/expiry/replacement, king safety, terminal outcomes and test fixtures. Numeric defaults provisional. Documentation only.

PR #8457 merged at 643a616849a55c75a1569b9ce34f43769f6ef691 after Worker PR CI, Security Audit and handoff template passed. RULES.md v1 covers the complete task scope. Runtime engine and fixtures remain downstream.
<!-- note:end t-002 -->

## t-005 — Author original balanced card catalog

<!-- note:begin t-005 -->
Design accessible one-sentence effects and clear targets with point costs, categories, stable IDs and original art briefs. Classify cards as instant or ongoing; disclose duration, target and slot use; favor simple instant effects over persistent exceptions. Include starter deck options, counters, avoid unavoidable instant wins; target 160 distinct original cards with meaningful tactical differences; use reusable effect families and maintain roughly 75% instant effects.

Kind Robots commit e79cad3318a7eb407ca93c32cc55a8e3b307dc21 adds 24 original typed cards, art briefs, two starters costing 26 and 28 points, 30-card draft pool, rules mapping and catalog validation fixtures. Numeric balance provisional; simulation and actual effect execution belong to t-004/t-007. CI pending.

PR #6580 merged with all latest-head checks green. Owner now explicitly requests a substantially larger card library; target 160 distinct originals with about 75% instant, unique art briefs and executable typed effect families. Keep t-005 ready for expansion rather than closing at 24 cards. Existing starter decks and 30-card draft offers must remain valid.

Kind Robots commit 05b0fc41a89ee4b89c8225f02200bc5d240476cd expands typed catalog to 160 definitions (120 instant, 36 temporary, 4 continuous), preserving original 24 and fixed draft pool. 136 unique new effect descriptors and art briefs checked during generation. Catalog fixtures updated; CI pending. Variant execution, full-pool draft, individual legality, actual balance and art delivery remain downstream. Scope PR conductor#8467.

PR #6590 merged 8fc2a58831aa075a7aa5fac7ffbc74bfafc53a93; all latest-head CI succeeded including catalog/engine, formatting and TypeScript. 160 original typed definitions and art briefs delivered. Actual effects, balance tests and artwork remain assigned to t-004/t-007/t-019/t-020; collection rarity and economy to t-023.
<!-- note:end t-005 -->

## t-003 — Implement standard chess and Chess960

<!-- note:begin t-003 -->
Pure seeded engine with legal moves, promotion, castling including Chess960, en passant, repetition and draw rules; FEN/start-state fixtures, tests and deterministic replay; cards disabled in classic modes.

Kind Robots commit 9f52f9f9a9b064f58bc38f8a56c8c241d09675d0 implements separate orthodox/960 position and move engine, FEN, castling rights, seeded starts, terminal rules, test fixtures. Local runtime tests not run; CI pending. Review full scope including dead-position semantics and replay.

PR #6573 merged c3f0ff3555f8c23e6a49b06655476794b5e67df7; all latest-head checks passed including engine workflow 47503166664 and Chessweeper regression. Remaining scope: explicit deterministic command replay fixtures and broader dead-position handling beyond conservative insufficient-material detection. Do not count full task done yet.

Kind Robots commit a2f78f13ba8adf3a164f7e5b8411aa6947d82b7e adds versioned deterministic command replay, legal king-only graph proof for closed pawn positions, replay/draw/locked-wall fixtures and documented limitations. Standard material cases covered; arbitrary mixed-material dead positions are not solved by this proof. CI pending.

Merged kind_robots#6592 squash d69786d790712e80f60a0fb024ac1af975dd99fe after all latest-head checks on 0b45efea passed (shard 3 transient live-API 502 re-run green). Completes the two remaining items from #6573: versioned deterministic command replay fixtures and closed pawn-wall dead-position proof alongside insufficient material. Documented limitation: arbitrary mixed-material FIDE dead positions are conservatively not detected.
<!-- note:end t-003 -->

## t-011 — Design and author three themed story campaigns

<!-- note:begin t-011 -->
Adapt Sugarbomb Kingdom, Ashen Checkmate and Jackpot Apocalypse, using original Chessweeper world/story material where appropriate. Author escalating encounters, branching outcomes and illustrated endings; puzzle scenarios including best-move, asymmetric FENs and unusual rules.

Kind Robots commit e385a2328e94865208acd431d8d377d4335e1b23 authors three themed campaigns, 15 encounter records, six tactical puzzles, branching pacts and ending texts; adds FEN, objective, reward and route fixtures to CI. Art paths are references, not verified delivery; campaign execution and final art remain downstream.

Partial merged: kind_robots#6596 squash d697c210f3aca534c6da9398de11421f6f8324eb after all latest-head checks on f457c17a passed. Three adapted worlds, 15 encounters, six tactical puzzles, 12 ending texts and validated content fixtures. Scenario execution, full routes, balance, quest awards, illustrated endings and UI remain.

KR commit e9ef6af3e5cca86b4b636ba3275210ae55258077 adds six authored card-essential tactical puzzles (12 total), validates card-and-move witnesses and absence of bare capture solutions, and specifies 12 distinct ending illustrations with exact paths. Authored content scope complete subject to green CI; actual illustrated assets, full campaign/puzzle play and QA belong to t-019/t-020 and t-012/t-013. No artwork delivered by this commit.

KR #6617 merged 0e5e023f1d4a903d17e7356f33909c21f46c8567. Authored three worlds, fifteen encounters, twelve puzzles, six pacts, twelve ending texts and art briefs. Nine checks green. Actual art and runtime belong to downstream tasks.
<!-- note:end t-011 -->

## t-004 — Implement variant rule and card resolution engine

<!-- note:begin t-004 -->
Typed composable effects, destination color alternation, pawn placement after moves, explicit eligible squares, king safety, no-legal-move handling, conflict precedence, deterministic seeded commands and legal outcome validation. Support authored starting positions and modifiers. Enforce effect-slot limits, nonstacking rule keys, explicit replacement and expiry, and validate castling/en-passant rights when board-altering effects change pieces.

Kind Robots head 2db3d9907e73be673dfa39ea2a22469b865c31e5 implements 13 reusable typed instant board-effect families, target validation, immutable board updates, castling/en-passant invalidation and pawn double-step tracking. Representative fixtures and CI wired; partial task. Ongoing slots, variant-aware movement/attacks, complete-turn enumeration, mandatory modifiers, terminal evaluation and individual card legality tests remain. Return ready after merge.

KR #6603 merged 5bb38bc6943a9db74e5af113c7faa628f2ee65c6; nine premerge exact-head workflows green on 5e8e136211bfe67288022921348ff0e1d35f7d74 and branch janitor green. Thirteen typed instant board-effect families and representative tests delivered. Partial: effect slots, movement and attacks, full-turn enumeration, terminal evaluation and individual legality remain.

KR head 8149f26f08e802940debf614c872eabb58019650 adds two-slot install/replace/retire/expiry lifecycle, variant-aware normal move/attack rules, movement grants, pawn eligibility, scenario alternation and mandatory pawn placement, atomic board/rule turn transitions and CI fixtures. Partial scope: card-zone authority and complete-turn enumeration/terminal adjudication/seeded replay plus individual legality coverage remain. Return ready after merge; tests pending.

KR #6612 merged cb343dad9852c0c8c08a1e23304dbe1ed1f4257a. Ongoing slots and atomic board turns merged; nine checks green. Complete-turn enumeration and terminal evaluation remain.

KR commit 115d119f9cd7122e7d5880e3584d8991b63d5bec adds lazy complete-turn enumeration of supplied card instances and mandatory placements, variant mate/stalemate and 200-ply cap, and fixtures including card rescue from stalemate. Card zones, full-state repetition, seeded replay and per-card exhaustive tests remain. Return ready after green merge.

KR #6619 merged 582e7bd7f9ea7d1b9152b9d333a5c21bb3ab910b; all exact-head workflows and applicable checks passed. Complete-turn enumeration and variant outcome fixtures merged; card zones, recurrence, seeded replay and individual card coverage remain.

KR commit 575ee0fd23f628a41ae9959ae3bfac1b419ff31a adds stable private card instances, deterministic shuffled zones, hand ownership validation, discard/refill, retired-effect recycling, full-state recurrence, player projection and accepted-turn replay with CI fixtures. Partial: per-card coverage and performance, Shared adapter and authenticated multiplayer integration remain. Return ready after verified green merge; no deployment.

KR PR #6628 merged dbce0bc90e793d5b92b0f8102e95b141a44f0b58 after nine exact-head workflows green on d3b9d924840a0f0cd090ea90b0891947a460e4aa. Private seeded card zones, replay, recurrence and filtered projections now on main. Remaining t-004 scope is per-card legal coverage and performance/edge-case validation; Shared and multiplayer belong to downstream tasks.

KR commit 368a94f5665740e2e2775bf5e29513a8bc4ed620 adds CI fixtures seeking complete legal turns for all 160 catalog cards for both colors, with deterministic execution, invalid-command rollback and king safety checks. Engine task may close after actual green checks and acceptance review; broad balance/performance QA and multiplayer protocol remain downstream. No runtime execution claimed yet.

Kind Robots #6650 merged as 00a0faba691c3749261d51eb5f59a72115c970c5; all 9 PR workflows passed on adbb7b55c181ab57e71aed70903e9584b60bd830. Complete variant-engine catalog coverage passed for 160 cards in both colors, including legal completion, rollback, king safety and deterministic replay. Shared and broad balance/performance remain downstream.
<!-- note:end t-004 -->

## t-024 — Implement shared public three-card format

<!-- note:begin t-024 -->
Shared uses a single versioned curated deck and visible ordered row of three stable card instances, independent of ownership. Active seat may play at most one card before its required normal chess move, or skip; no private discard action. After legal turn commit replace only played slot with next seeded draw and keep both unplayed instances and positions unchanged for opponent. Skip leaves row unchanged. Active effects move out of draw/discard until retired, recycle discard deterministically when needed, empty slot if no card available. Public row, counts and active effects but never expose future deck order/RNG; illegal or stale turn never consumes a card or reveals next draw. Shared state, terminal detection, replay, AI legal action enumeration and server projections reuse variant engine, not a second rules implementation. Test same card IDs in different instances, persistent slots, both colors, expiry, deck exhaustion, replay, invalid plays and hidden future order.

KR commit a00fa409c08a558ccf1c1483089fe7a799c62597 adds versioned curated 36-instance shared pool, stable public row, exact played-slot replacement, atomic stale-ply/ownership rejection, deterministic discard recycling and active effect expiry, full-state adjudication and replay, filtered public projection and CI fixtures. Verify all latest-head checks and scope before closure; CPU, graphical console and transport integration are downstream. No deployment.

Kind Robots #6658 merged as 3cc2d1b7858b430d485e770446a1181b75ee632e after all nine final-head workflows passed. Shared's seeded public row, exact slot replacement, legal-turn enumeration, hidden deck, expiry, terminal state and replay contracts are implemented. CPU, UI and transport remain downstream.
<!-- note:end t-024 -->

## t-019 — Queue original art and audio production

<!-- note:begin t-019 -->
Durable art ledger for all 160 distinct card faces, rarity treatment, card backs, booster packs and opening art, plus three skins, boards/pieces, splash, icons, portraits, encounters, endings and achievements; reuse verified suitable assets and queue missing ones through existing ArtJobs. Original or approved soundtrack and sound cues; no SVG or unlicensed art.

Conductor commit e2ac357ed0d8f13258b97f8ae15c53792715460c adds opt-in automatic art ledgers for 160 catalog faces, 12 endings and nine interface assets. Card IDs, target paths, and prompts distinct; mirrored shared-word threshold check passed on card ledger. Actual enqueue receipts and delivery not yet verified. Partial t-019: achievement art, additional encounter/portrait inventory and audio still outstanding; return ready after green merge and reconcile submission receipts.

Conductor PR #8478 merged ddcfb0c097fd544a82975ba146cc11e81b575e27; all three PR workflows green. 181 private original art requests on main with auto_submit enabled. No ArtJob receipt observed yet; reconcile auto-art intake and delivery, then achievement/encounter/portrait inventory and audio remain.

Conductor commit 4bdc32882a0eaea3caa4b5bffdf77c2b25fd96b7 adds 34 original art requests, 15 encounter IDs matching authored content, six portraits, twelve provisional achievement medallions and project portrait; documented source-verified six original Chessweeper WAV loops and delivery/rarity/sound cue mapping. Round one 181 ArtJobs recorded, nine DONE at inspection. Round two preflight authoring checks pass; actual submission receipts and delivery remain unverified. Return ready pending complete queue receipts.

Conductor #8487 merged fc66299e4aae51c6eb333d5014fea278fd2def14 after all three premerge CI workflows passed. 34 additional art requests and audio inventory on main. Confirm new ArtJob receipts and close queue-production task when scope met; actual delivery and binding downstream.

Verified all three merged art ledgers: 160/160 card faces, 21/21 ending/interface, 34/34 encounter/portrait/achievement/project images have ArtJob receipts and DONE render status. All 215 requests rendered. Six original Chessweeper audio loops and three board/piece skins inventoried; remaining delivery, image attachment, sound cue integration and runtime verification explicitly belong to t-020. Conductor #8478 and #8487 merged with green CI. Queue production complete; no claim of deployed assets.
<!-- note:end t-019 -->

## t-008 — Implement variant-aware CPU

<!-- note:begin t-008 -->
Stockfish only for compatible orthodox/960 positions; use authoritative variant legal-action generator and bounded search/evaluation over chess moves plus card use, discard and mandatory effects. Difficulty levels; CPU supports constructed and shared card formats, never gets private opponent information, unseen draw order or illegal privileges.

KR commit 53bc3d768018d1f47509c8ec2a2b27321a269270 adds three CPU levels for Classic/960, Constructed and Shared. Uses authoritative complete turns, per-card bounded target sampling, material/effect evaluation, reply beam, mandatory placement and exact rescue fallback. Projected own hand/public row only; hidden-state invariance and legal-turn fixtures added. Partial pending actual CI, full-match performance, difficulty balance and UI/transport integration. Return ready after green merge.

Kind Robots #6672 merged as 84d34ba87a95404511d6fcc0991ed57ff43a232c after all nine final-head workflows passed. Variant-aware CPU selection supports all four formats. Full-match performance, difficulty calibration and runtime integration remain.

KR commit fb2abf56eb8be4653a509ecc233f95baa90cb50b wires CPU selection into all four private preview formats via cancellable dedicated worker with seat-filtered requests, guarded authoritative commit, retry and 30-second deadline; Shared uses the existing board and preserves public slots without discard or concealed handoff. Verify CI and worker bundling/runtime, performance and difficulty calibration before task closure. No deployment.

KR #6679 merged c6c5e7510ab323a143a876ff15f28732fe347eaf with all seven exact-head workflows passed and branch janitor success. All four private modes now wired to CPU worker. Full-match performance and difficulty verification remain; return ready.

KR commit ad424cb2242ef0a025e3d097079df52e09f2a8b0 adds complete seeded CPU-vs-CPU simulations in all four formats, hard/normal opening plies, easy continuation, terminal assertions, per-turn 30s deadline check, card conservation, stable Shared slots and full replay assertions. Verify actual CI outcomes and timings; no claim of runtime or device acceptance yet.

KR #6687 merged dd94342474dce4b605763efa102fd27e99cf57f0 after nine premerge workflows and branch cleanup succeeded. Actual engine run 47658403867 completed four full games in 3621ms (Classic 67 ply, 960 21, Constructed 61, Shared 109; peak CPU decision 252ms). All four modes and three difficulty levels use legal moves, seat-filtered inputs and worker integration (#6672/#6679); replay/conservation passed. CPU implementation scope complete; statistical balance, browser worker/device and multiplayer parity remain in t-007/t-010/t-021. No deployment claim.
<!-- note:end t-008 -->

## t-006 — Build constructed deck builder and optional draft

<!-- note:begin t-006 -->
The authoritative owned-card and saved-deck APIs are already merged (Kind Robots #6614, #6637, #6653, #6682). Deck construction can use them now; t-023 remains required at final QA, and t-018 must still integrate trusted gameplay and quest awards. This removes only the premature whole-task dependency, not the collection or reward acceptance criteria.
Enforce owned-copy counts, configurable point budget and copy caps (initial 30 points, 15 cards, two copies), deck constraints, saved deck presets, fair seeded draft with CPU or friend, validation on server, hand/discard/refill interactions, deck previews and accessible targeting.

KR commit 8129780d177c0fdfa892d1906aab2400d827075f adds owned-card deck editor, live 15-card/30-point/two-copy limits, named preset save/edit/remove and durable recovery, saved White deck selection in local/CPU Constructed, and deterministic validation fixtures. Partial t-006: seeded draft, expanded seat setup, targeting/performance and rendered QA remain. Verify CI before merge; no production release.

Owned-card deck builder, named presets and White deck setup merged d3d798cc3bb1d2007895dc77dbc82d7f0b61da2b; nine premerge checks and cleanup passed. Optional draft and both-seat setup remain.

KR commit 8f6646bc3b6ee4390c2d2dbc654e93ce06cd40dd implements the RULES.md identical private 30-card draft pools, feasibility checks on every pick, deterministic CPU selection, stale pick guards, private local handoff, four-card paged art hand, legal match setup and both local seat saved presets. Added seeded expensive-pick, privacy, determinism and legal completion tests. Online authorization/validation, configurable limits and device verification remain; no production release.

KR #6710 merged 4a9183a0c3e08b7baa2775539831a435ad49f51d after ten exact-head workflows and branch janitor passed. Fair seeded draft and both local seat presets delivered. Configurable limits and rendered device QA remain; online authorization and server validation are also required for network integration. Return ready rather than closing unverified scope.

KR commit e254e82519969aa2f98f8a29367f2a6177c58f08 adds selectable Standard and Compact local draft formats, shared validated deck size/points/copy constraints, feasibility checks, CPU drafting, format-aware match/replay, UI counters and deterministic fixtures. Compact is provisional 12 cards/24 points/singleton. Saved owned decks retain standard constraints. Partial t-006; online validation and rendered QA remain. Verify CI before merge.

KR #6741 merged 2bdaf3c168c075c2d972a1a0d86ad004e871500c after nine successful workflows and fifteen completed green or legitimately skipped checks. Standard and Compact draft formats implemented with shared deck limits, deterministic feasibility and replay fixtures. Online validation and rendered QA remain; return ready.

KR commit 349d122c3ea71c21762913b4187a0873c7252fed adds server-owned account preset resolution, independent secure seeds, participant-bound draft views and picks, and authoritative match configuration. Fixtures cover cross-account preset rejection, forged seat, stale picks, outsiders and both completed compact decks. Network routes must use server-owned participants and CAS; adapter alone is not online multiplayer. Return ready after green merge; rendered QA and network integration remain.

KR #6753 merged fb633a8d686ac7ccff59df96895fbd71ac6d3d4d. Ten workflows passed; server-owned account deck and draft validation delivered. Network integration and rendered QA remain.

KR commit f35489c940b3940ce793d237b61f2a4ea4423 registers Standard and Compact two-seat draft adapters with shared persistent online match service, admin-only creation, accepted friend/CPU opponents, private draft projections, revisioned picks and automatic transition to Constructed battle. CI fixtures exercise invite, duplicate CAS, forged seat, reconnect, replay, hidden hands, first battle move and CPU draft. Private API implementation only; no live requests, public release or deployment. Online saved preset lobby UI, rendered QA and all other network modes remain. Return ready after verified merge.

KR #6770 merged 6563183ab532a21d1e8d0a3847f2c12b37f5c46d after thirteen successful exact-head workflows. Persistent private online standard and compact draft adapters, revisioned picks, invitations, CPU and replay regression coverage delivered. Online board/lobby and saved preset selection, other network modes and rendered QA remain; return ready.

KR commit 498677756b601620993b81a775d6329350837c80 wires private online Standard and Compact draft lobby, match inbox, invitation lifecycle, art-led private draft picks, server-projected board and card hand, effect/target and discard selection, move confirmation, resign/rematch and polling into admin launcher. Existing server canonical legal actions remain authoritative. Follow-up KR commit 4189456d8f805d89ded49aef3a5fa774c645f186 adds an unlisted, authenticated membership-verified invitation route, copyable invite link, account-switch invalidation and stable move selection across same-revision polling. Partial t-006; CI, rendered QA, saved preset network lobby and invited-player artwork verification remain. No deployment or public release. Return ready after verified merge.

KR #6792 merged 031077409e08240fbbb4d68dccd43918a2ca8540; six exact-head workflows plus branch janitor completed successfully. Private online draft and battle console and dynamic authenticated invitation route delivered. Online saved preset setup, invited-player artwork and rendered QA remain; return ready.

KR commit 07c48a767ddf4f8a3341cdd18a900b948f3940c0 adds a membership-authorized draft-match artwork endpoint restricted to 160 active non-mature catalog card receipts, separate from admin preview art. Online hand and draft use match-specific cache cleared on account/match change and refreshed before signed URL expiry. Lifecycle fixtures cover invited member, outsider, guest and unrelated game. Partial t-006: saved-preset network setup and authenticated rendered QA remain; CI pending. Return ready after green merge.

KR #6805 merged 428aa4b67e36366a6cfc08c53468a22b8d88a00e after twelve exact-head workflows passed. Match-authorized catalog card thumbnails delivered; content visibility registry explicitly recognizes tested membership guard. Saved-preset online setup and authenticated rendered QA remain. Return ready.

KR head ddf938de241a9001e94ccf2365460483b238902f adds private online Constructed mode: independent accepted-member starter or saved preset selection, authoritative revalidation at start, private immutable deck snapshot for replay, CPU starter, shared readiness and own-only selection projection, invitation and match art compatibility, and launcher/lobby controls. Tests cover outsider and foreign preset rejection, forged raw deck rejection, readiness, removed preset before start and replay. CI and authenticated rendered QA pending. Return ready after green merge if QA remains; no public release.

KR #6815 merged e4657c4c7766840f25bee6d89c56e595e08afe5a after eighteen exact-head workflows passed, including engine, shared online DB and existing browser suites. Private online Constructed saved-deck lobby delivered. Authenticated rendered acceptance remains; return ready.

KR commit 132637d9c677ead46aebe7c82ab7e9e8013cae88 adds Chromium browser acceptance for actual invitation route, online console, account collection and art stores, shared online client and match engine at four viewport sizes. Isolated identity, in-memory persistence and synthetic artwork; verifies owner/friend saved-deck selection, guest/outsider denial, account change, two real moves, board bounds and decoded own-account card images. CI pending. No production access or deployment; if green this supplies rendered acceptance for saved-preset setup, with final delivered-art and production device QA retained in t-020/t-021.

KR #6819 merged 6cb0b86de254a0b2e5d2a8f5026390605d5e087d after 15 completed non-failing checks, including the Chromium online constructed acceptance matrix. Owned preset builder, seeded drafts, local/CPU/friend setup, server validation and rendered online preset acceptance landed; final delivered-art/production device QA remains under t-020/t-021.
<!-- note:end t-006 -->

## t-009 — Implement asynchronous friend matches

<!-- note:begin t-009 -->
Reuse existing match/invite service where appropriate; authoritative server commands, versioned turns, private hands/decks, retries/idempotency, reconnect, resign/draw, rematch, notifications, account isolation and replay. CPU and friend modes support Classic, Chess960, Constructed and Shared; reuse the same revisioned session protocol for live play.

KR head cfd1730ad5ae8f213f373a75b8fbcca37c29a751 adds authoritative Classic, Chess960 and Shared online modes, orthodox draw claims, shared public row with hidden future draws, common friend/CPU lobby and invitation console. Tests cover each format lifecycle, wrong seat, duplicates, private projection, replay, rematch and CPU response. CI and rendered acceptance pending. Draw agreement, notifications and remaining parity work remain; return ready after verified merge.

KR #6824 merged af204b17d5d0317e270b71e354f2db6886182c3e after fifteen exact-head workflows passed. Classic, Chess960 and Shared online adapters, CPU and friend lifecycle, replay, orthodox draw claims and console entry delivered. Mutual draw agreement, notification integration and new-format rendered acceptance remain. Return ready.

KR head 1e7d5b9c36352af46d3bd2fc096c81ffa52a7f16 adds two-human revision-bound draw offer/accept/decline, terminal agreement metadata preserving replay, and private best-effort in-app invite/accept/turn/finish/draw notices after committed transitions. Service tests exercise stale offers, outsider/self acceptance rejection, move invalidation, duplicate suppression, terminal enforcement and replay. CI pending; rendered acceptance for all formats remains. No production writes. Return ready after verified merge.

KR #6827 merged d34efe9a7453c0c484d355c2a7c55b210f692274 after seventeen exact-head workflows passed, including engine, online browser and shared DB. Mutual draws and match inbox notifications delivered. Remaining new-format rendered acceptance. Return ready.

KR head a4e9b9df2dbd8739bb73d9a2291a671b21ebd9bf extends real-component Chromium acceptance at four viewport sizes from Constructed to Classic, Chess960 and Shared. Tests both friend seats, canonical moves, shared row projection, decoded art fixtures, draw decline/accept, exact notification recipients, rematch and outsider denial. Isolated identities, in-memory persistence and synthetic artwork, no production actions. CI pending. If green and merged, t-009 implementation criteria are met; wider CPU/notification parity and production acceptance remain in t-010/t-021.

KR #6828 merged bd03dc275f326184e3245d3d6bb49aa387b76dff after nine exact-head workflows passed, including Chromium online viewport matrix job 147219192187. All four core online modes, private invitation, authoritative revisioned commands, CPU and friend lifecycle, reconnect, draw/resign/rematch, account isolation, in-app notices and replay delivered across #6792/#6805/#6815/#6819/#6824/#6827/#6828. Rendered fixture acceptance passed. Broader CPU/notification parity and production/device QA remain under t-010/t-021; no public launch.
<!-- note:end t-009 -->

## t-007 — Test card mechanics and deck balance

<!-- note:begin t-007 -->
All 160 target cards have legal/illegal effect fixtures; test discard any, refill to three, no card option, deck exhaustion, invalid targeting, simultaneous modifier effects, slot limits, replacement, expiry, duplicate rejection, permanent transformations, replay and point-budget abuse. Simulate constructed deck archetypes and shared-pool strategies; test public row replacement and skip, and tune costs.

KR head ad18aa516ad0318e3fa5dd2536c69f34963997e7 adds twelve deterministic mirrored 24-ply balance probes (four legal constructed archetypes, shared card-aware vs card-conserving policy), conservation/replay assertions, point-budget/copy abuse and structured balance logs. Engine CI wired. CI pending; inspect actual results and tune costs only where supported, preserving versioned replay compatibility. Return ready after green merge.

KR #6831 merged 2b005d3e4669f299cf31b7a112b97cccd11f4429 after all nine exact-head workflows passed; branch janitor succeeded. Engine job 147227260434 confirms 320 color/card legal and illegal execution witnesses, card-zone/effect/target/replay fixtures, four complete CPU matches, twelve mirrored archetype/shared strategy probes and budget/copy rejection. Initial cost review: persistent rules had higher usage than the 21-point instant toolbox; shared card use improved material in mirrored seeds. Short 24-ply easy CPU probes with unequal budgets do not isolate individual card cost, so retain initial costs rather than break versioned replays on speculative changes. Further competitive tuning belongs to human playtests. Automated mechanics and initial balance acceptance complete.
<!-- note:end t-007 -->

## t-023 — Implement collection, rarity, booster packs and duplicate sales

<!-- note:begin t-023 -->
Add editable explicit rarity for every catalog ID (Common, Uncommon, Rare, Epic provisional), starter grant, pack eligibility, duplicate sale values, and collection/deck ownership metadata. Grant each account starter copies sufficient for legal beginner decks once, not every login; collection browsing by rarity/owned count with card art. Server-authoritative soft currency, quest/achievement rewards, five-card booster opening with disclosed versioned odds and idempotent transaction, owned counts and duplicate selling at lower value than pack acquisition. Never remove last copy or reduce below max copies needed by saved legal decks or protected starter grant; sale cannot mint currency via a pack/sell loop. Starter cards excluded from initial booster pool unless explicitly configured. No paid purchases, billing, or real-money cash-out. Integrate account saves without trusting uploaded balances, add packs and collection screens, deterministic test fixtures for grants, pack odds, roll boundaries, races, sale guards, retries and unauthorized actions.

Kind Robots commit d6f5920eba7c8aa6786977df134606c7b2730091 adds explicit rarity for all 160 cards, 48 starter copies, immutable pack/duplicate-sale transitions, owned-deck checks, configurable economy and CI fixtures. Partial implementation: authenticated durable account transactions, idempotent reward integration and collection/Packs screens remain. Return ready after merge, not done.

PR #6597 merged d69f122730a7f09046dee0e1fa26ab0c1183eb18 after all nine latest-head checks succeeded. Pure collection and pack engine, rarity and starter data complete; authenticated persistence, reward receipts and collection/Packs UI remain.

KR commit 1548b45cf80b808a405c9324c6ad37f5a0d9ad69 adds authenticated collection GET/POST, atomic existing account-save CAS, trusted RNG, retained request receipts, saved-deck ownership validation, protected sales and race fixtures. No schema change. Partial: verified reward integration, collection/Packs UI and end-to-end route QA remain. Return ready after verified merge.

KR #6614 merged 854567b60a2f178e89c95f7d3de4917e8a98ba40. Authenticated collection and decks merged; twelve premerge checks green. Reward integration and Packs/Collection UI remain.

KR commit 8fa4421bfd2318572bbd2cd40212b0496e99afc9 adds authenticated account collection/Packs UI, owned and rarity filters, protected duplicate sales, configured odds, server-receipt card reveals and same-request retry recovery. Partial: reward grants, recovery across reload and rendered/device verification remain. Return ready after verified merge.

KR #6637 merged 1b4a6ef8ede6559bf4ca230d4407e34795c6594b; all six exact-head workflows and branch janitor passed. Collection and Packs UI merged. Server reward grants, durable pending receipt recovery and rendered verification remain.

KR commit 5f6a2b74b936f774cfc6c281d66f805d007390ac persists account-scoped pending request IDs/revisions/commands before posting, restores explicit retry after reload, clears matching receipts and fails closed when storage is unavailable. Added deterministic recovery fixtures and CI. Server CAS remains authoritative; storage is not a cross-tab lock. Partial: verified rewards and rendered/authenticated route QA remain. Return ready after green merge.

KR #6653 merged a45afa20d72e522085d9df56ee4c3a5028314243 after all nine workflows passed on 5591fb8885695b39e6e8c62dc17e7b2e5316c50d. Durable transaction recovery delivered; server reward grants and authenticated rendered QA remain.

KR commit 1f0c80f3df5c645012c4694bd5fde874dc68311f adds two actual collection-backed achievement grants, server-computed amounts, durable one-time award ledger independent of receipt eviction, CAS/race/unauthorized/unearned tests and UI claims with recovery. Quest and match reward sources must follow trusted authoritative gameplay, not client assertions. t-023/t-006/t-015/t-018 have a logical reward dependency cycle; after CI and core account QA, reconcile scope so gameplay reward source integration remains t-018 without blocking deck construction. No deployment.

KR #6682 merged 536362a05e7441198cebf704b9cefafd09365994. Ten exact-head workflows passed; one-time server-verified collection awards delivered. Gameplay and quest reward integration and authenticated rendered QA remain. Return ready.

KR commit 193a5e77b94892153d48501b1c463863d7e7f42e extends the existing CI fixture with competing distinct pack purchases, cross-account receipt-ID isolation, ignored client-supplied identity and currency, concurrent sale/deck writes, protected sale rollback and guest write rejection. Partial t-023; authenticated rendered route QA and downstream trusted gameplay rewards remain. Return ready after green merge.

KR #6728 merged 8ec118f607e0b62cf2d34f3620b4e0c1d9eed097 after nine exact-head workflows passed. Collection concurrency, account isolation and protected write tests delivered. Authenticated rendered QA and trusted gameplay rewards remain.

KR commit 0160698a7b8fae7912e66955e8352f3e7422dd86 records first-acquisition flags at each booster draw in the atomic receipt; marks new cards and duplicates accurately even when recovered after other purchases or sales, preserves the reveal across unrelated actions, opens Packs after recovery, and clears account-specific results on account switch. Legacy receipts show neutral reveals. Added engine and CAS receipt replay fixtures. Partial t-023: trusted engagement rewards and authenticated rendered QA remain; return ready after green merge.

KR #6797 merged 780d85a6f3155c9b17d4d120a7d9fc1dc5bb6c4a after ten exact-head workflows and branch janitor passed. Booster reveal flags and recovery delivered; trusted engagement rewards and authenticated rendered QA remain. Return ready.

KR head 89bd4ee1f39e9a076ed88bc5883310f6412d87f9 adds four-viewport Chromium collection test using real Pinia component, recovery storage and actual server collection CAS service with isolated account table. Commit booster then lose receipt, reload and retry same request, verify five cards and new/duplicate flags, sell duplicate, preserve reveal, switch accounts and guest, no stale inventory. CI pending. Trusted gameplay/quest rewards remain downstream t-018; real production route/device acceptance remains t-021. No production writes.

KR #6838 merged a1df2e4cf4b82285835c34f1dc804247178359ff after all nine exact-head workflows passed. Chromium job 147257958665 confirms all four viewport collection fixtures against real transaction service, isolated CAS table, lost receipt recovery, duplicate sale, account isolation. Core collection, rarity, booster, starter and protected sales complete; trusted gameplay/quest reward sources remain t-018 and final live QA t-021. Existing collection-derived awards and account CAS remain authoritative. No production writes.
<!-- note:end t-023 -->

## t-013 — Implement story and puzzle play

<!-- note:begin t-013 -->
Validated best-move or multi-solution objectives, partial positions, custom win conditions, narrative pacing, clear tutorials and hints, no assumption of full starting board. Test each authored encounter.

KR commit b942c587a34067d14bd8a6d42417c1bfcede2d51 implements authoritative objective resolution for 15 authored encounters and six extra card puzzles, legal solution hints, CPU turns, replay, pact branches and four ending states. Added CI for 12 puzzle solutions, all 15 encounter openings and six routes. Partial t-013: graphical story/puzzle console, all full battle completions and rendered QA remain. No production release.

Story and puzzle adapter merged afb86cbb27865b321548d9c40ec7758133f5576f; nine premerge checks passed. Narrative console and full scenario battle testing remain.

KR commit f016ad332e2423731115bbcee1ab5c975627a235 wires three worlds, six pact choices and twelve tactical puzzles into private launcher, real legal board turns, card targets, promotion, mandatory placement, hints, free retry, ending plates and separate in-memory resume. Existing cancellable CPU worker extended for scenario-only replies. Shared choice-hand contract updated; CI, full scenario completion and rendered QA remain. No production deployment or persistent rewards.

KR #6707 merged 2d2614a161dfb9a121be4ee81615471b61b8e88b after all ten exact-head workflows passed. Private campaign/puzzle console now integrated. Full scenario battle completion tests and device verification remain.

KR commit e0590a8b8d3d6acac8ff1d750de99f4e40ebb804 extends the existing engine CI fixture through terminal outcomes for all nine authored checkmate battles, checks authoritative result, replay, ply progression, immutable history and rejection of post-terminal turns. Uses actual authored CPU opening reply and bounded easy play thereafter; not a proof of victory or rendered/device QA. Partial t-013, return ready after green merge. No deployment.

KR #6719 merged 35ed3ce29d1ac24d6aa9786460214abdfdbd313b after all nine exact-head workflows and branch janitor passed. Nine full authored battles reach verified terminal outcomes and replay. Victory-route proof and rendered device QA remain.

KR commit 806d4b9292b469ef4813087e031e9bc0060bbb01 adds campaign battle move suggestions, remaining half-move limits, cardless battle CPU terminal-aware scoring and correct resumed world identity. Tests exercise legal advice for all nine battles and mate-in-one across three CPU difficulties. Puzzle hints remain exact; battle advice explicitly heuristic. No change to hidden-hand CPU evaluation. Victory-route proof and rendered QA remain; return ready after green merge.

KR #6756 merged b4fd7d51df465e1c15d9c8ee74e110252da9bd30. Nine workflows passed; campaign suggestions, correct resume and cardless mate-aware CPU delivered. Victory-route proof and rendered QA remain.

Reviewed engine CI job 146524479127 from run 47788465595: all nine authored battle smoke simulations ended in failure (eight ply-limit outcomes and one draw). This establishes legal terminal/replay coverage, not victory reachability against the authored CPU. No story code changed in this session; retain victory-route proof and rendered device QA. Repaired the independent t-006 invitation route CI failure in KR #6792 instead; returning this claim to ready.

KR commit 200ea1652068848a8e3213a636bc66d272bb27af adds a Chromium workflow mounting the real story console and shared choice hand, actual store/engine, synthetic artwork bytes only, exercising all twelve puzzle solutions and entering all six campaign branches via visible controls at four viewport sizes. Captures screenshots and result matrix. CI has not run; no full-battle victory or delivered artwork proof. Partial t-013; return ready after verified merge.

KR #6798 merged 343b966cab44c8f5be9c655fe331f449661e4092 after nine exact-head workflows including Checkmate Chaos story browser and branch janitor passed. Browser fixture covers twelve puzzle solutions and six campaign branch entries at four viewport sizes with synthetic artwork. Full battle victory proof and live delivered-art verification remain. Return ready.

KR commit c7e89ce07cb37a8919d15b63ab5bce198a6d951c improves battle advice by ranking every legal underlying move and its best pawn placement, exact mate checks, bounded opponent replies, endgame king pressure and repeat-move penalties. Authored opponent policy unchanged. Adds Royal Shelter simulation using actual authored CPU for every opposing turn, replay assertion and result diagnostic; no unverified victory claim. Remaining all-battle victory proof and live delivered-art QA. Return ready after green merge.

KR #6810 merged 0ec17ff45b7697b3aaa70fe8d2726612bc3dcd68 after ten exact-head workflows passed. Engine job 147114393475 logged Royal Shelter success in 43 half-moves against actual authored CPU; replay verified. Eight other battles and live art verification remain. Return ready.

KR head 253d3bbf24376a9691e03101711b9d7ac9e85f3d makes campaign advice draw-aware and adds independent three-world CI matrix playing all nine battles against actual authored CPU, replaying terminal receipts through six story routes. Royal Shelter prior victory is a required regression, other results are diagnostic until victory demonstrated. CI pending; no claims of new victories yet. Return ready after verified merge.

Kind Robots #6843 merged as 47e9d1c3c8442bdbe3fb11f1f59e395add3e7963 after all final-head workflows passed. Draw-aware advice and the three-world victory matrix landed. Review diagnostic outcomes and improve failed routes before closure.

KR head 6c47944ab19a187a9583d02ccd0a120aabecbf48 tunes exactly four failed campaign openings from #6843 diagnostic logs: Glitter Dare, Iron Oath, High Roller and Sugar Crown. Retains scenarios, CPU difficulties, ply limits and checkmate objectives; adds player material and reduces pawn crowding in the two spawn scenarios. All five previously demonstrated victories are now required regressions. CI pending; inspect all nine results and six route endings before closure. No production writes.

KR #6850 merged 65ee16c08a57c1e0a2eb328da59ea90b162c9745 after twelve exact-head workflows passed. Campaign matrix jobs 147308445321, 147308445584 and 147308445753 confirm nine victories versus actual authored CPU, exact replay and all six complete story routes reach victory. Half-moves: royal-shelter 43, glitter-dare 13, sugar-crown 21, ember-vigil 25, iron-oath 3, iron-judgment 35, house-insurance 25, high-roller 75, final-spin 63. Earlier Chromium tested 12 puzzles and six branches across four viewports. Iron Oath is provisionally easy; human balance feedback and live asset/device QA belong to t-020/t-021, not unfinished story mechanics. No release.
<!-- note:end t-013 -->

## t-014 — Build private launcher and project navigation foundation

<!-- note:begin t-014 -->
Create one-screen image-first private splash with Classic, Chess960, Constructed, Shared, Campaign, Puzzles, Solo roguelite, Continue, Collection, Decks, Packs and settings. Opponent picker: CPU, Pass and Play and Async Friends; optional draft is a constructed setup. Provide private project placement, optional dashboard icon preference, role-protected admin entry, and four-viewport launcher acceptance. Preserve the remaining original launcher obligations explicitly in their owning dependent tasks: t-016 launcher-linked card review; t-017 durable Continue and settings; t-018 launcher-linked scrapbook and achievements; t-026 live head-to-head opponent entry; t-020 original generated icon/highlight and other delivered art; t-021 final device acceptance; t-022 Play link and approved Project row bootstrap. No public release without approval. This breaks the implicit dependency cycle without dropping requirements.

KR commit 46171cbe5f974e299ae6b5610f92299c5a512a3e adds admin-only image-led launcher, local Classic/960 playable board preview, handoff/rotation, in-memory resume, 160-card filterable gallery and shared choice-hand contract coverage. Partial: final art, all modes, Play/project registration, dashboard pin, persistent saves and device verification remain. Return ready after merge. No public release.

KR #6615 merged a0a4a1ac15a47feff96d78894a4b1e9929a3602b. Private launcher and local preview merged; ten premerge checks green. Final art, mode wiring, project registration and rendered QA remain.

KR commit fe9979292e720df29d26b44c719920c8cd02b618 enables a private playable local Constructed starter-deck match from the launcher, with legal card choices and board preview, private handoff, discard/skip, promotion and placement, rotation and in-memory resume. Tests extend constructed fixtures. Partial launcher scope: remaining modes and options, final artwork, public/project registration and device verification remain. Return ready after green merge.

KR #6666 merged e350941f1685d74f4737c3f07969d34e95c2f21d after all nine latest-head checks passed and branch janitor succeeded. Starter Constructed graphical local preview delivered. Other modes, final art and project registration, device QA remain.

KR commit 8fc1cb1b35e64224906dc240bedfc6b9b097720e maps all 215 DONE ArtJob/ArtImage receipts to exact runtime paths, adds admin-only fixed-ID preview thumbnail lookup reusing existing signed gallery capabilities, and binds collection/booster art to that lookup with static fallback. Unique ID/path and catalog/ending/encounter mapping tests added. Partial launcher task: final launcher and board bindings, full-resolution delivery, project registration and rendered QA remain. No production request or public visibility change.

Private artwork receipt binding merged 471a016bf3727e7d88546a4b2b2e3e656fc0b962 after twelve latest-head checks passed. Remaining launcher modes, project registration and device QA.

KR commit 06630a1d3925013590697d6c7a56d03a93434806 binds original splash and mode artwork via existing private art lookup, separates Battles/Adventures choice hands, improves responsive layout, adds settings for existing board rotation and artwork refresh, and updates stale admin guide. Partial t-014: project registration, online launch modes, dashboard pin, full asset/device QA remain. Verify CI before merge; no publication or production mutation.

KR #6716 merged 6b8648947056908f623a9a1fd24b806868accbd6 after seven exact-head workflows passed; draft cleared after verified review handoff. Original launcher art, grouped mode choices and rotation settings merged. Project registration, online launch, dashboard pin and rendered QA remain.

KR commit 466f8f40560992f47e10d75ce40f242710cc7bde separates Classic/960 setup from the illustrated launcher, provides explicit start/replace and resume actions, hides irrelevant 960 controls in Classic, and makes interrupted draft sessions resumable from home. Partial launcher; network modes, project/Play registration, dashboard pin and rendered QA remain. No public release. Return ready after verified merge.

KR #6746 merged d8f07a83328bf84356aa4048d5e385955fa8ca70 after six exact-head workflows passed. Explicit Classic/960 setup and in-memory draft resume delivered; network modes, registration, dashboard pin and device QA remain.

KR commit 6d0882c1f1595d3a4d6fe060aa3f5d8732f603e2 registers canonical private project placement, adds the existing optional header pin in settings and role-filtered navigation eligibility, promotes Online Draft into the illustrated Battles choice hand, updates tutorial copy, and adds pin persistence and access regression assertions. Partial t-014: remaining network modes, Play promotion, approved Project row bootstrap and rendered device QA remain. No release or production writes. Return ready after verified merge.

KR #6803 merged 7c75c534a602b0cdee661bb924d10149e79ee4cc after nine exact-head workflows and branch janitor passed. Private launcher placement, optional pin, illustrated online draft delivered. Remaining network modes, Play promotion, approved Project row bootstrap and rendered device QA remain. Return ready.

KR head 1a199ed49ca882b1741a6a44dcc618ecfae47c11 adds a four-viewport Chromium fixture mounting the actual private launcher and child consoles, checking eight mode entries, six online options, local handoff and resume, collection/packs/decks/settings, solo opening mate and reward/route resume, and non-admin denial. Corrects obsolete online copy and duplicate Continue label, hides unavailable classic Continue and uses distinct art. CI pending; no publication or production mutation. Public Play promotion and live assets remain separate release/QA concerns.

Kind Robots #6859 merged at 03d785cbbd527a6e90c27c967441928baf1a78f3 after all nine exact-head workflows passed. Four-viewport private launcher coverage and the solo move journal fix are in main. Public registration and live device and artwork acceptance remain.

KR head 2c8c60a8820e7e72842b7ecac4c291625d5cb3e5 gives Classic/960/Constructed/Shared setup direct friend-lobby entry preserving the selected draft format, without replacing a local match or sending an invite. Updates tutorial and documents private-launcher evidence and outstanding downstream feature and release obligations. CI pending. No public registration or production writes. Live presentation, scrapbook, complete saves/skins and final release/QA remain; do not infer completion or approval.

Kind Robots #6881 merged at fe4041e2a25e8e4ca79abb1fb4f84d02b72a356e after all exact-head PR workflows passed. Format-specific private friend lobbies are in main. Remaining release registration and live acceptance stay open.

Conductor head 417c647cb2dfe5a2de509d84d0d77b3f979d5a2f explicitly allocates original launcher acceptance to private foundation and existing downstream owners without removing any feature, release restriction or final QA. Private foundation evidence KR #6859 four viewport browser and #6881 direct friend lobby green. CI pending; verify merged scope and projection before closing foundation. No publication or production changes.

Conductor #8586 merged at 903832903d79b61792c14dc83cb7ba8e56ed3c00 with applicable CI green. Private launcher foundation was verified by Kind Robots #6859 and #6881. Remaining features, device acceptance and release registration retain their downstream owners.
<!-- note:end t-014 -->

## t-012 — Build solo roguelite progression

<!-- note:begin t-012 -->
Start with a modest deck; after wins choose new cards, allow remove/upgrade where balanced, escalating opponents and conditions, branching routes, bosses and distinct endings. Loss/retry, seeded replay, permanent collection distinct from run state.

KR head 8855930037c2a65341011ca6e025167968ba234f adds separate versioned solo run engine, eight-card starter, legal variable deck constraints without weakening constructed validation, three rounds and six branches, seeded reward add/remove/upgrade/skip, escalating CPU difficulty, terminal outcomes, replay and retry. Tests opening wins, branch entry, real CPU response, reward validation and immutable replay. CI pending; launcher/store, durable resume and full boss acceptance remain. Return ready after verified merge.

KR #6834 merged c910ce062d612555f3bb1e62b66776cf4fa027a8. Seeded roguelite engine, branch/reward/retry/replay fixtures delivered; playable launcher console and durable resume/full boss acceptance remain. Return ready.

KR head 2f9572cd5c79fd05f7619ce5116f6b73fda8c0b7 adds Adventures launcher solo run, illustrated world/route/reward/ending screens, reused board/card targeting/discard/pawn placement and CPU worker, in-session continuation across modes and account-switch clearing. CI pending; durable account save and complete boss/rendered acceptance remain. Return ready after verified merge.

KR #6840 merged a54ac088aadd59e5160b219b01982a2dafc3bc0b after six exact-head workflows passed, including corrected disabled-affordance contract. Branch janitor succeeded. Playable solo console and launcher delivered. Durable account saves and boss/rendered acceptance remain. Return ready.

KR head b4a033ee57ea38e8cbc3aff7e3d25be1c096b7c7 adds versioned command-log checkpoints scoped to the signed-in device account, shared account-save registry and explicit cross-device save/restore via existing revision CAS endpoint, generation checks and conflict handling; preserves other envelope keys and never trusts uploaded board/economy. Pure replay/invalid-save fixtures. All nine story victories and six endings now mandatory regressions. CI pending; full roguelite boss/rendered acceptance remains. No production writes. Return ready after verified merge.

Kind Robots #6854 merged at da7ddd921df41958a61e29ada495e9a5e50f5391 with the engine, campaign victory, story and online browser checks and all four contract shards and the verifier green. Durable account-scoped run saves and victory regression gates are in main. Full roguelite boss and browser acceptance remain.

KR head 95bea9ee8f07adf88f6ba7184045c47e35f6a6bf extends the real launcher browser fixture through local reload, account save and restore without local checkpoint, stale revision rejection via actual shared CAS helper, and account isolation. New six-route matrix plays actual card-aware CPU through terminal outcome, rewards and bosses where reachable, verifies command replay/checkpoints/retry; outcomes diagnostic until victories demonstrated. CI pending; no production writes or new victory claim. Return ready if any route or rendered acceptance remains.

KR #6878 merged 27fd20b8ae155c85055f9d4069b9e840fea4c348, all ten exact-head workflows and janitor green. Four viewport browser save/restore/CAS/isolation passed. Solo matrix 48072171872 confirms six opening victories but all six routes defeat in round 1, including limits, draws and opponent checkmate; no boss reached. Tune solo-specific encounter progression and player policy before closing. Return ready.

KR head 74590590e971ff66695542d6c9d92bb9a3c0d847 versions solo-specific asymmetric encounter positions and defensive six/eight/ten-card opponent decks, retaining real CPU, scenarios, objectives and limits. V1 journals still replay with original encounter/deck setup; tests cover legacy and new replay. Matrix now uses the player's actual hand for tactical mate/card moves. CI pending; inspect six terminal receipts before closure. No production changes.

KR #6889 merged 21b2f6e7695e0f8b312b2cdb35fd4b84886655ae, all twelve premerge workflows passed. Matrix 48160636724 proves five complete solo route victories with replay/rewards/retry, including all three bosses; Ashen bold Iron Oath stalemated in nine plies. Several wins were one-move mates, so balance remains provisional. Preserve witnesses, improve Iron Oath and retain actual card-aware CPU. Return ready.

KR head 89254cebb883caa5cfe4db9f69facee3a75eac61 promotes the six-route diagnostic to a mandatory full-boss victory regression, avoids known terminal draws and probes bounded two-turn Iron Oath continuations against actual deterministic CPU replies. No encounter, journal or production rule change. Verify six actual wins before closure; final difficulty polish belongs to full QA. CI pending.

KR #6903 merged bf854cd2eb052fb665a95c6b54c9eb45ead1606f; all nine exact-head workflows green, branch ref 404. Mandatory matrix 48176471590 proves six full route victories with actual CPU, legal card turns, rewards, boss endings, checkpoints and retry. Iron Oath won in three plies; all three bosses defeated both routes. Earlier #6878 four viewport account-save/CAS/isolation acceptance passed. Final difficulty polish, including short mate witnesses, remains in t-021. All original finite solo functionality verified.

KR #6903 merged bf854cd2eb052fb665a95c6b54c9eb45ead1606f; all 20 exact-head checks completed without failures. Verified actual SOLO_ROUTE victory at round 2 in all six jobs 147867713685, 147867713493, 147867713456, 147867713455, 147867713424 and 147867713064, including Ashen bold. Replay, save roundtrip and retry assertions retained. Some routes are short tactical wins; final difficulty tuning remains full QA, not proof of balanced encounters.
<!-- note:end t-012 -->

## t-016 — Implement card review admin and Todo loop

<!-- note:begin t-016 -->
Admin-only linked from launcher, catalog with art, rules, point values, rarity, owned/starter/pack eligibility metadata, filter reviewed/unreviewed, per-card and general comments, submit-and-continue. Use existing feedback/Todo workflow with stable card ID, deduplication, status and authorized server writes; test owner and non-admin.

KR head 6c59e95e923b25520d2c1bf6428cebaed71e6a9e adds launcher-linked private review for all 160 cards and general feedback, art/rules/points/rarity/ownership/starter/pack eligibility, reviewed filters, submit and advance, durable Todo status, human-admin API guard and serializable deduplication/retry into existing account-private Conductor Todo workflow. Unit fixtures cover owner/nonadmin/guest, stable IDs, exact retry and receipt projection. CI pending; rendered acceptance and real isolated API integration remain. No production writes.

KR #6899 merged 51ffa67ba937c22d0188bc3edf1903e216720c38; all fifteen premerge workflows and janitor green. Private card review implementation and unit fixtures in main. Complete rendered and isolated actual service acceptance before closure. Return ready.

KR head dcdac41981dcbfe2ac7273a1cb4b81ce368c7e56 extracts the actual private Todo service for isolated browser testing, with real owner scoping, serializable conflict retry, exact-note dedup, persistent reviewed status and role guard. Four-viewport launcher acceptance exercises individual and general comments, repeat receipt, filters, refresh, non-admin GET/POST denial and unrelated account isolation. CI pending; close after actual green acceptance. No production writes.

KR #6922 merged 912a22b7994b6b253dd8682ceb0852864660d5c0, all thirteen exact-head premerge workflows and branch janitor passed. Browser workflow 48209429440 verifies real private review service against isolated data across four viewports, including individual/general comments, exact dedup, conflict retry, durable status, reviewed filters, unrelated account exclusion and unauthorized GET/POST. Earlier #6899 implementation merged green. All finite acceptance met. No production Todo writes.
<!-- note:end t-016 -->

## t-015 — Build responsive art-led board and card console

<!-- note:begin t-015 -->
Board dominant, three visible cards with full art/text on selection, discard and skip controls, legal targets and effects preview, CPU/friend status, history and accessible keyboard/touch input. Display both players' active effect slots, duration and explicit replacement choice; scenario rule shown separately. Constructed hand private; shared row public and persistent across turns. Head-to-head display with both seat identities, turn, both active effect lanes, board oriented to viewer; compact local handoff screen and optional automatic board flip. No scrolling primary play; phone portrait/landscape, tablet, desktop and XL.

KR head 780b6bfc5631f81e942663dc1267d3e15a4c20a0 adds shared always-visible White/Black effect lanes with capacity, duration, rule text and separate scenario explanation; selected card full art/details; readable target/replacement labels; online seat identity labels and expanded viewport assertions. CI pending. Move history, primary console fit and final art/device acceptance remain; return ready after merge unless fully verified.

KR #6894 merged f27167e5f15a7a98c19aad3d8f830a36da218ad2; all twelve exact-head workflows and janitor passed. Effect lanes, scenario, selected card detail and browser tests in main. Move history and primary console layout acceptance remain. Return ready.

KR head 10af66590015575b0ce9caeaa62ce77c53c0b848 adds bounded committed move history across Classic/960, Constructed, Shared and solo, server-authoritative public projections for online, coordinate/promotion/castle/card/pawn placement display without exposing private discard instances, raw repetition keys or RNG. Unit and online browser assertions cover history and privacy. CI pending; primary console fit and final layout acceptance remain. No production changes.

KR #6916 merged 27ac921590668718d0b0a364a05d911faa0f759b, all twelve exact-head workflows green. Public-safe move history across all board modes, online two-seat and privacy regression acceptance passed. Remaining primary console fit and layout acceptance. Return ready.

KR head 483c870524861c2e636aa6f09eac9d6936edd110 keeps three-card hand, status, skip and online confirmation outside scrolling secondary details, scales art for short landscape, preserves rule/effect/history and draw controls. Online browser regression asserts actual visible card row and confirmation geometry. CI pending; close only after actual viewport and engine checks, retaining any outstanding QA. No publication or production writes.

KR #6931 merged b52a2f4ec6c39a0c2515ff4ba2d0aa7f770b553d, all ten exact-head premerge workflows green after cancelled shard retry, branch janitor passed. Online browser 48210976422 and launcher browser 48210976560 validate four viewports, board and fixed hand/confirmation geometry. Prior #6894 and #6916 deliver card details, per-seat effect lanes and private-safe history. Final device and rendered art polish belongs to t-021; live and durable local handoff acceptance belong to t-025/t-026. Finite console foundation complete.
<!-- note:end t-015 -->

## t-025 — Build local pass-and-play on one device

<!-- note:begin t-025 -->
Two local human seats with guest-friendly setup for Classic, Chess960, Constructed and Shared. Use same pure legal-turn transition and versioned save/replay as other formats. After commit conceal constructed hand and previews, show explicit Pass to White/Black confirmation, then reveal only incoming seat hand and optionally auto-rotate board 180 degrees; public shared row stays available across handoff. Provide both players' labels/effects and turn indicator, optional fixed board or tabletop orientation, local resume/undo policy (no undo after hidden draw or handoff), resign/rematch. Do not grant ranked or farmable online rewards to anonymous local play. Guest decks use permitted starter inventory, not another account's collection. Test privacy in rendered UI, focus, back navigation, reload at handoff, touchscreen and landscape/portrait on phone/tablet/desktop.

KR head 37966b0946e3edb541370a60ee199176eb0c0d48 introduces versioned device-local command journals for Classic, 960, Constructed and Shared; replay legal commands instead of accepting saved board state; account/guest-scoped keys; preserve handoff and rotation across reload; restore Continue on launcher; browser fixtures for concealed handoff and shared public row. CI pending. Finish card-mode resign/rematch, reset policy and guest surface acceptance before closure. No production writes.

KR #6937 merged 6484038440e853ff887a92ddc389103fcc27bccd, twelve exact-head workflows green. Device-local replay journals and four viewport handoff recovery acceptance in main. Remaining card-mode resignation/rematch, reset policy and guest surface acceptance. Return ready.

KR head 8e93edd8132c1e6d41aeee2a8b79bcbc83f7918b adds card-mode resignation with validated terminal journal recovery, rematch using original deck configuration and fresh seed, confirmed checkpoint replacement and account-change saved deck clearing. Browser regression tests exercise terminal reload, rematch and cancelled/confirmed reset in both card modes; unit fixtures reject wrong-seat and hidden-handoff resignation. CI pending. Guest entry remains private until launch authorization; guest checkpoint/starter isolation needs acceptance. No production writes.

KR #6946 merged 6bb17216b71d978b042669e659f5e7623a66e1f1 after all 23 exact-head checks completed without failure. Local card-mode resignation, rematch, checkpoint confirmation and account deck clearing delivered. Guest checkpoint/starter isolation and acceptance remain; return ready rather than close.

KR head 6d102832532b83fe9c9166c0a59db5a7c1bff50c restricts guest Constructed to starter decks at start and journal restore, hides account deck/draft/online options, focuses Ready after concealed handoff, and extends four viewport browser fixture with real guest component and stores, checkpoint recovery across four formats, no account/economy requests or cross-account writes. Existing private production launcher gate unchanged. CI pending; close after green acceptance and merge.

KR #6952 merged 8ca0addeaeed0a714f7801445d14c09729f2ec51; all twelve exact-head premerge workflows passed. Guest starter isolation, concealed handoff focus, four-format checkpoint recovery and guest no-account/economy request acceptance complement #6937/#6946. Private production launcher boundary retained until launch. Finite local pass-and-play work complete.
<!-- note:end t-025 -->

## t-026 — Build synchronous head-to-head friend play

<!-- note:begin t-026 -->
Launcher opponent picker exposes live head-to-head. Live two-device match lobby with invite/join and ready status, both player identities and colors, board oriented to each viewer, public turn/effects/status, private own constructed hand or public shared row. Push committed revisions promptly using existing safe realtime transport or bounded polling with reconnect fallback, never require manual refresh. Only active seat can submit a complete move; do not reveal local previews or next draw. Atomic compare-and-swap and idempotent commands, duplicate/out-of-order event handling, stale rejection, reconnect/resume same match ID, optional continue asynchronously, rematch/resign/draw and clear presence/disconnection status. No mandatory chess clock in v1; optional timed play is backlog unless requested. Two-browser tests must assert mirrored board, same revision and result, hidden hands, shared replacement, disconnect/reconnect, race behavior and complete game; verify both head-to-head layouts on mobile/tablet/desktop.

KR head 47cd98df6f016d1a8d60a69013aad14d0903f8d3 adds optional live head-to-head 1.5-second polling, same-match asynchronous fallback, explicit server connection/reconnect state and focus/network recovery. Four viewport independent-browser Classic fixture uses one actual authoritative match service, mirrored board, automatic acceptance/start/turn propagation, disconnect recovery and complete draw. CI pending. Expand live independent-browser card-mode privacy/shared replacement/races and presence semantics before closure. No production writes.

KR #6942 merged 0950f1ea5e37051d6a140bead045ea81936cdd19; fourteen exact-head workflows green, online browser 48227495765 confirms independent live Classic browsers, mirror, reconnect, and terminal draw across four viewports. Expand card-mode independent browser acceptance, races and peer presence. Return ready.

KR head 59c69abfde9f54ec98e99e201b1e2d31b5c027bd extends independent browser acceptance to Constructed and Shared on all four viewports; checks private hand projections, rendered card identity, shared row replacement, exact retry/competing request CAS, mirrored board, reconnect and terminal agreement. CI pending. Presence currently indicates server connection only, not actual peer availability; peer presence remains outstanding. No production writes.

KR #6957 merged f423dec8f8cdeacb5c1c4d2c3a2c4bdb8f8be630; all nine exact-head workflows passed including live independent card-mode browser privacy, shared replacement and race fixtures. Peer presence remains distinct from server connectivity and requires implementation/acceptance. Return ready.

KR head ba2cf910f0d541213b6f52dc58b9bdc1067595bd implements authenticated match-scoped opt-in presence leases without changing durable revisions or DB schema; bounded 15-second process-local activity, honest recent/not-seen/unknown labels, private no-store GET, independent browser fixtures for expiry and reconnect across three live formats and four viewports. CI pending. Presence is best-effort on the current server process, not definitive offline detection. No production writes. Close after exact-head green acceptance and merge.

Owner-directed takeover of draft KR #6966; exact head 1712a4fbaa1113abea4bbc170b1913a45697bfa5 had 18 successful workflows and 23 successful check runs (autofix skipped), including Checkmate Chaos online viewport matrix 48264607628, engine and TypeScript. Removed draft, squash merged ad34727aef7ef34f5ff53bd65468e1eb246372b6 and verified merged state. Prior #6942/#6957 and this final PR satisfy live polling, same-match reconnect, card-mode privacy, shared row and recent presence acceptance. Presence is best-effort process-local, not a definitive offline signal. No direct production writes or publication.
<!-- note:end t-026 -->

## t-017 — Integrate shared global saves and skins/settings

<!-- note:begin t-017 -->
Versioned account saves across devices, guest fallback, progress/collection/decks/settings separation, server-authoritative ownership and currency (never trust client save for economy), local two-seat match resume, conflict choice, autosave, continue, reset confirmation. Multiple selectable board/piece/UI skins using suitable original Chessweeper assets; settings with sound/music and accessibility. Launcher Continue and Settings expose these completed features.

KR head f0560f5024f19641167ece2b50f35b1e6689b7dd adds shared device/account-isolated preferences for four board palettes, symbol/letter pieces, coordinates and larger pieces across Classic/960, Constructed/Shared/solo, story and online boards. Settings restore after reload; unit and browser regression fixtures. CI pending. Shared account save integration and sound/music controls remain. No production writes.

KR #6951 merged 3aacbc79b6b727324845f92e5de5ee5fea467d6b, twelve exact-head premerge workflows and branch janitor green. Board skins and accessibility preferences across all modes delivered. Shared account saves, sound/music and final acceptance remain. Return ready.

KR head 95d8df7a42bde3a36bb231e55974b53f624f3d9e integrates account-scoped local chess/card checkpoints and board settings in existing shared save envelope using validated canonical keys, CAS, explicit divergent-copy choice and 45-second autosave after first sync; preserves solo-run and quest data and excludes collection/economy and other local accounts. Browser acceptance checks shared row preservation and fresh-device restore. CI pending. Campaign/puzzle persistence, sound/music and final acceptance remain. No production writes.

KR #6960 merged ee8e871efd04f4a29a7d42720d55451cbefd658e; twelve exact-head workflows and janitor green. Cross-device local match/settings sync delivered. Remaining campaign/puzzle persistence and audio preferences. Return ready.

KR head 4c2a72d0597a74f0428c50ece300fdc9993ceede persists account-scoped campaign/puzzle journals, replays all completed and current campaign turns, validates outcomes and integrates the canonical shared-save key with existing CAS and conflict choice. Tests cover tampered journals, guest/account isolation, account restore and reload at four viewports. Connector diff inspected; CI pending. Audio preferences and final settings acceptance remain. No production writes; return ready after this partial scope merges.

KR #6984 squash merged 32dbf7ea271d6cd04aa20bb4d11bf6c3e1c3419f after 13 successful workflows and 25 successful non-skipped exact-head checks at 4c2a72d0597a74f0428c50ece300fdc9993ceede, including story browser 48293372311, campaign victory, engine and TypeScript. Campaign and puzzle persistence delivered. Remaining audio preferences and final settings acceptance. No direct production writes.

KR head 77b52a73878a0623ab670e41b1e1dec532d24b89 adds persisted independent music/effects choices, shared gesture-unlocked synth and Kind Radio coordination, route and visibility cleanup, original menu/battle loops and move cues. Canonical shared settings automatically carry both preferences; browser fixtures assert local reload, music mute/re-enable and account-copy restore; pure fixtures validate defaults and loop parsing. Scoped seven-file implementation inspected; exact-head CI pending. Close t-017 only after green acceptance and merge; t-020 retains final art/audio delivery and verification. No direct production writes.

KR #6993 squash merged d57f90f4942e0d8174e23b5502d9a4a48efd300b; all 12 exact-head workflows and 22 non-skipped checks succeeded at 21f17f727a2ec06ed4645b946b92cb87a2d196b3. Earlier #6951, #6960, #6984 and final audio preferences cover the task's settings and save scope. Final delivered art/audio verification remains t-020. No direct production writes or publication.
<!-- note:end t-017 -->

## t-010 — Validate multiplayer, CPU and notification parity

<!-- note:begin t-010 -->
Automated two-account tests, stale and duplicate commands, hidden state, turn notification deduplication, concurrent sessions, illegal moves/cards, full matches and resume. Verify live and asynchronous state parity, both head-to-head displays, local handoff privacy, device rotation, reconnect during pending command, and shared-row continuity.

KR head a17db9c1832a8d77a3a2aa76a89c609406059422 adds four-format live/async persisted-state parity, server restart, stale/exact retry and racing-command notification assertions; extends independent browser matrix to Chess960 and simulates a committed move whose response is lost, recovering the authoritative board without a duplicate move. Existing engine full CPU runs, local handoff and two-account coverage retained. Exact-head CI pending; assess all acceptance before closure. No production writes.

KR #6998 squash merged 61b26c0495348fee923c5491cef99498c8835a9e after all 10 exact-head workflows and 15 non-skipped checks succeeded at 8f114c0fade96c45b2b37500e10cb153eda3a030. Online browser matrix 48414358874 passed four-format live/async and lost committed response recovery; engine 48414358631 passed parity, CPU and replay coverage; contract suite passed. Existing local handoff, privacy and device rotation coverage retained. No production writes.
<!-- note:end t-010 -->

## t-018 — Implement tutorial and shared engagement

<!-- note:begin t-018 -->
Interactive tutorial introducing constructed and shared card play, pass-and-play, live head-to-head and optional draft, variant rules and puzzles in approachable language; 12+ live achievements with original badges, daily/weekly/evergreen quests, collectible scrapbook (cards, skins, story/ending plates and run history), shared registries, award deduplication, quest and achievement rewards connected to the server-authoritative booster/currency economy. Add scrapbook and achievements entries to the launcher.

KR head 05d405a8217e8ad3e25ca41c70bff9c04409ed31 implements a launcher-accessible seven-lesson interactive course plus real engine-validated card puzzle with board preview and retry feedback, using existing art and settings without mutating active saves. Unit and launcher browser regression checks added. Partial scope: achievements, quests, scrapbook and authoritative rewards remain; return ready after green merge. No production writes.

KR #7005 merged 4158bba5518a7ab0d6225df22cb3cc4609f86a24 after all 23 exact-head checks completed without failure. Seven interactive lessons and engine-validated card puzzle delivered. Return ready for achievements, quests, scrapbook and authoritative rewards.

KR head 335e9fbc08163dfc725f42c9563dff69635d7a14 expands the existing authoritative collection award ledger to 12 real collection/deck milestones, retains existing award IDs and replay/dedupe guarantees, adds a dedicated launcher-accessible achievement panel and shared main-game achievement catalog with unique badge prompts. Tests cover all 12 eligibility/claim paths, unauthenticated/forged deck awards, persisted duplicate prevention and browser claiming. Scoped partial implementation, CI pending. Actual original badge delivery, shared global award-record synchronization, gameplay achievements if needed, quests and scrapbook remain; return ready after merge. No production writes.

KR #7012 merged 0b42b8de2c6616cdb3f28fb4ada22b0716272d21 after all 13 premerge workflows and 23 non-skipped premerge checks passed on 471d2cfebf24a31543df2711ea37e3e84525a157; branch janitor succeeded. Twelve server-verified collection/deck rewards and launcher panel delivered. Remaining shared quests, scrapbook, global achievement records and badge bindings. Return ready.

KR head 61aa4b76d573ab573d37ced3e7bc4ebacd232bb4 implements a shared quest book (3 daily, 3 weekly, 5 evergreen), server-recorded collection transaction counters, Pacific calendar rollover, atomic coin reward claims with period identity and replay protection, launcher quest tabs and unit/API/browser regressions. Partial scope: gameplay quest metrics, scrapbook, global achievement record synchronization and badge bindings remain. Return ready after green merge. No direct production writes.

KR #7021 merged 7e871295f2dd7f71fec8e2da292ae1991691b89d after all 14 premerge workflows and 24 non-skipped premerge checks passed on 4676486ea89883c63560c81a771805386f38ff3b; branch janitor succeeded. Rotating authoritative quests and account-scoped scrapbook delivered. Remaining gameplay credit, global achievement records and badge binding. Return ready.

KR head 1d710e429d94165ddd59e81ff5c04844f2a6ed69 projects claimed collection achievements to shared records with per-user locking, rejects unearned direct create/confirm, protects permanent records from repeatable reset awards, and reconciles on collection load/claim. Binds three original badge receipts and resolves later catalog art using active nonmature rows. Added read-only ledger eligibility tests. Partial: actual nine new badge deliveries and gameplay quest credit remain. CI pending. No production writes or schema changes.

KR #7005, #7012, #7021 and #7038 deliver interactive tutorial, twelve authoritative achievements, daily/weekly/evergreen quests including server-verified online outcomes, scrapbook, shared account progress and global achievement projection with deduplication. #7038 merged 3706e0c5336544de89c5ec6e29a3b20b50de3fd6 after all 17 premerge workflows and 27 non-skipped premerge checks passed on ea5ab2cf2db12bc55c7428a651b4dcc969267d2f; janitor successful and branch absent. Achievement catalog maintenance 48488756772 succeeded, reconciled all 12 current Checkmate Chaos codes and reported no missing Checkmate Chaos image paths (only one unrelated outstanding catalog image); initial job IDs 82133-82144. All badge selectors implemented. Actual media, image provenance, public/admin runtime binding and full device audit remain expressly in t-020/t-021; no claim of live visual verification. No direct production writes.
<!-- note:end t-018 -->

## t-021 — Full adversarial game and device QA

<!-- note:begin t-021 -->
Exercise complete Classic/960, Constructed, Shared, optional draft, CPU, pass-and-play, live head-to-head and async matches and all story/roguelite runs to outcomes; collection ownership, pack odds, duplicate sale, guest/account boundaries and reward idempotency; puzzles, skins, card catalog, admin comments, saves, notifications, awards, device input and accessibility. Fix material defects and record actual automated/device evidence including final launcher and settings on all device classes; no subjective approval gate. Gameplay QA can proceed independently of media delivery (Silas, 2026-12-10 PT); t-020 retains actual media acceptance and t-022 requires both lanes, including a final combined smoke check.

KR head fccdf162da79bbca3b73c6e5105095476493a520 extends the four-viewport browser matrix: local Classic resumes after reload and completes Scholar's Mate through every actual private handoff and board rotation, verifies 64 disabled terminal squares and persisted victory; independent live Classic completes Fool's Mate after disconnect and committed reply loss, asserts both authoritative terminal views, no legal actions, one finished notification, reload and rematch control. Existing other live formats retain draw coverage. Prior verified engine run 48631777461, story viewport 48631777582, online 48631777740 and six victorious solo branches 48631778170 are evidence, not final acceptance. Fresh CI pending. Return ready after green merge for remaining QA; no production writes.

Kind Robots #7104 merged at 2cea75e7ddcd1a33f8c92766f21d4c006934a717; latest head 2ae38e29dc70d9ae489a35aed6ff40b081863411 passed all 15 non-skipped checks including story and online viewport matrices and contract verifiers; branch prune passed. Local and independent live Classic checkmate, terminal persistence and notification checks complete. Partial QA; remaining terminal variant coverage and final combined media/device acceptance retained.

KR head 1391cbc1e84c126765aacf0a39603df0bd0bd3fb extends the four-viewport local browser matrix from merely starting orthodox Chess960 position 518 to checking the genuinely different position 514, completing a checkmate with real private handoffs, asserting 64 disabled terminal squares, reloading and verifying the original nonorthodox pieces and final queen location. CI pending. Partial gameplay QA; no production writes. Return ready after green merge unless all other QA is verified.

Kind Robots #7120 merged at 441d0060f20a32bbbc113e766d6288952a1dddad after 14 non-skipped latest-head checks passed on 1391cbc1e84c126765aacf0a39603df0bd0bd3fb. Four viewport nonorthodox Chess960 checkmate and reload passed. Return ready for final gameplay acceptance; no production changes.

KR head 76eb6af9396e81c9c7373d4f3213e82c271e8fe1 replaces static collection mock with actual production collection service backed by isolated CAS table. Four viewport matrix checks disclosed odds, five-card booster with committed lost reply, reload and same-request recovery, duplicate classification and sale, achievement and daily quest claim, revision/balance/receipt exactness and account isolation. CI pending. Partial QA; no production writes. Return ready after green merge unless remaining acceptance is verified.

KR #7130 merged a0974d6c7027d6bc2e202ba0ea6d2e9fbd41ffcb; all 14 applicable latest-head checks passed on 2f69747ff0ada4ce39d46a1c0fd571921342cc42, including four viewport browser matrix. Collection lost-response recovery, same request receipt, exact wallet revision, duplicate sale, award and daily quest claim verified. Return ready for remaining final gameplay/device acceptance. No production writes.

Final scope reconciliation (Silas authorized 2026-12-10 PT): engine run 48714591151 green on merged 5f725b0726a1fceceec0cf2625346dfc42f3b995, logs verify four full CPU matches, 320 card/color witnesses, 12 puzzles, nine complete battle simulations, six story routes, private drafts, card conservation, collection CAS/recovery/decks/awards, local replay and authorization. Online matrix 48703541742 passed all four viewport classes with independent live Classic/960/Constructed/Shared, async friend battles, checkmate and draw outcomes, reconnect/lost reply, notification recipients, rematch and account isolation. Solo victory run 48703541686 passed six world/route combinations. Latest launcher matrix job 149753527578 green across 390x844, 844x390, 768x1024, 1440x900; artifact 16488609046, merged KR #7130 a0974d6c7027d6bc2e202ba0ea6d2e9fbd41ffcb with 14 applicable checks, verifies actual collection service booster recovery, odds, duplicate sale, award and quest claim, local terminal and save restoration, settings/skins, guest privacy, tutorial, scrapbook and admin feedback. KR #7104 and #7120 terminal acceptance merged green. These automated browser viewport tests are not physical-device human playtests. No material gameplay defect identified requiring further work; close finite gameplay QA, retain final integrated real-media smoke under t-022 and corrected atlas under t-020. No production writes or public release.
<!-- note:end t-021 -->

## t-020 — Deliver and bind all art and audio

<!-- note:begin t-020 -->
Verify every required render receipt/ArtImage or original committed asset, including generated launcher icon and highlight art, actual runtime bindings and no missing/placeholder art; audio transitions, browser unlock and persisted controls. Queued jobs are not delivery.

KR head b3a0807ec7eab026f4527882f6dc1484354fee5c unifies story and scrapbook encounter art selectors so collected chapters display their original commissioned plates instead of reused Chessweeper art. Adds manifest coverage for 209 required paths (160 cards, 15 encounters, 12 endings, 12 current badges, 10 launcher/interface paths), duplicate receipt checks, and exact missing-path reporting in admin settings. All twelve achievement rows have nonempty image paths per maintenance 48488756772, but production image decode, portrait/skin/atlas and workspace bindings, audio audit remain. Return ready after green merge. No direct production writes.

KR #7049 merged 4063a685e0603f42290c95f67f311eadfcc1b2bb after all 12 premerge workflows and 22 non-skipped premerge checks passed on 6774cf085f21ac8cc8bd458a7bdcbd342794a6f1. Branch janitor passed. Commissioned encounter art selectors now shared with scrapbook; admin settings list missing required paths and perform bounded actual browser decoding of authorized sources; fixture tests distinguish decoded, corrupt and missing images. Fixed ESLint ratchet and repeated contract shard timeout without reducing checks. Current production media remains unverified; six original Chessweeper WAV files verified intact by Git blob SHA against committed manifest. Remaining campaign audio integration, live media delivery, skin/portrait and workspace bindings. Return ready; no direct production writes.

KR head d63293ddb315159040e13861f302ca4045c3110f selects six existing original stage/finale scores by active campaign and progress, using shared recorded soundtrack mixer with gesture unlock, crossfade, synthesized fallback, mute, visibility and route cleanup. Retains original menu and ordinary match loops. Tests check all six WAV blob hashes and RIFF/WAVE headers, selection, browser recording decode and return to menu. No generated audio or direct production changes. Partial scope: remaining production image delivery, atlas/portrait and workspace bindings. Return ready after green merge.

KR #7072 merged 471c2aad2763283b0512447153aa3cc780dd6c09 after all 12 premerge workflows and 22 non-skipped checks passed on 826c7807bf67f742086ae952381c88530268254c; branch janitor succeeded. All six original WAVs integrated with campaign stage/finale selection, shared mixer, decoded browser playback, fallback and gesture/route cleanup. Actual bytes verified against the committed original score manifest. Return ready for remaining themed atlas/portrait and workspace bindings and live media audit. No direct production writes.

KR head fd27bfc291ea267c8cc949fc2d4d0c37381c5862 adds opt-in painted board/piece mode across Classic/960, Constructed/Shared, online, tutorial and story; reuses the three existing Chessweeper boards and atlases with decode and dimension checks, generation cancellation, glyph fallback and contrast override. Media audit also checks the nine reused board/atlas/world images; browser fixtures and atlas mapping tests added. Actual production atlas composition and image availability still require verification; remaining workspace icon/highlight/portrait bindings. No direct production writes or public visibility changes. Return ready after green merge.

kind_robots#7076 merged at 8e4b238ff4e49c4bb6a6f1efded976663a1af234. All 22 latest-head checks passed; merged opt-in painted atlas skins. Remaining workspace art and live media verification remain.

KR head 9b86a804e697db660536307505ae6e0d7c6942f0 binds commissioned icon to pinned admin shortcut, portrait to workspace hand and admin Conductor project gallery, and splash to help and gallery hero, via existing admin-only art source map. No public route or role change. Six commissioned cast portraits appear at story pact selection; 215 required original art paths plus nine reused paths now audited. Added receipt and route/role-bound selector tests; browser fixture audit counts updated. Actual production image decode, original variant sizes and visual atlas composition remain outstanding. Return ready after green merge unless production acceptance can also be demonstrated.

Partial delivery merged in silasfelinus/kind_robots#7094 (reviewer session_01L5NKxcYdhzHhpZETWKbM81, latest-head checks green). Remaining per PR: verify production media, exact derivative dimensions and visual atlas composition.

Kind Robots head 9d84a43546ed0ef664a03dcec1fcd2809227f625 adds a main-only read-only production media workflow using the existing CI credential, signed thumbnail manifest, exact runtime path list, bounded decode and dimension validation, and public atlas evidence. PR fixture validates source restrictions and corrupt/undersized image handling without credentials. No production data changes or visibility changes. Return ready after merge until live delivery, exact workspace derivative sizes and visual atlas composition are verified.

Kind Robots #7113 merged at 7a9f4ea7f56ce24bb30f48776acf6cb9d15df676; 14 latest-head non-skipped checks including media fixture and contract verifiers passed on d70b3f16c58f176b69428c3fae5aac7329824943. Live production audit now triggered on main. Return ready for production decode, exact workspace derivatives and visual atlas acceptance; no production writes or visibility changes.

Production audit 48686311396 completed 224/224 decoded; artifact 16473404738 confirmed old workspace thumbnail dimensions and an ambiguous Ashen black rook. KR head d4b92f00ebe8575c1659120078f249a4f57db2ea implements exact private workspace derivatives at 256x256, 512x768, 1280x720 from original receipts, separately signed fixed variant endpoints, cache separation, and exact audit fixtures. No public visibility changes or production writes. Return ready after green merge for live dimension acceptance and Ashen replacement art.

KR #7125 merged 5f725b0726a1fceceec0cf2625346dfc42f3b995 after 26 applicable latest-head checks passed on 3358ebd4123dc70e6bfd728119b59dcd1feea7b8. Conductor #8668 merged 6cc1cd08bcab569f5c2f7d0b3831e85bf1f30551 with 17 passing checks; corrected private Ashen atlas ArtJob 82491 submitted PENDING. Return ready for live exact-size workspace verification and rendered atlas visual acceptance plus runtime binding. No production data or visibility changes.

Production audit 48714591155 attempt 2 succeeded 224/224 live images including exact workspace derivatives; evidence 16496382209. All six original scores previously delivered/decoded. ArtJob 82491 still pending; instead of requiring an entire rerender, visually inspected original atlas from artifact 16473404738 and derived a corrected 256x512 dark rook by extracting ivory tower cell and selectively darkening its stone texture, preserving background. KR head f392d4c41cd3826f64298592dbfaad72c8c587fb binds embedded WebP only for Ashen black rook across shared settings store; source/derivative hashes recorded, actual decode and four viewport browser sprite assertions added. Existing shared Chessweeper atlas is untouched; pending generated atlas is optional alternative, not claimed delivered. Review after green CI and close t-020 if corrected runtime binding verified. No production writes or publication.

KR #7144 merged 8dd20acdaed426ee1235dfa8e96a6a068c4f926e; 23 applicable latest-head checks green on c8f949d5964dd15c1037902d5fffe89e7f91e0af. Media job 149822762794 confirms actual corrected Ashen rook WebP decode and checksum; launcher matrix 149822759130 verifies bound dark rook in four viewport classes. Prior production run 48714591155 attempt 2 verified 224/224 live sources and exact workspace dimensions, evidence artifact 16496382209. Six soundtrack bytes, decode, transitions and settings previously accepted in #7072. All required artwork/audio delivered and bound; ArtJob 82491 remains an optional alternative and is not required for acceptance. Shared Chessweeper atlas unchanged. Final combined smoke and project graduation remain t-022; no public release or production writes.
<!-- note:end t-020 -->

## t-022 — Reconcile project and graduate to human playtesting

<!-- note:begin t-022 -->
Audit all applicable main-game standard rows, full content/art/QA and projection; verify role-safe Play navigation and approved Project row bootstrap, without exposing unfinished work or publishing without approval. Set playtest/normal and flag/close issue #6555 only after verified finite completion; separate publication/deployment and genuine gates.

Final acceptance reconciled: t-020 and t-021 closed; KR #7144 merged 8dd20acdaed426ee1235dfa8e96a6a068c4f926e after 23 applicable checks green. Postmerge media run 48746112156 green, artifact 16501765993, 224/224 live images and corrected rook checksum/decode. Four viewport launcher/online matrices and six solo victory routes green on same PR head. Projection run 48746702105 succeeded. Prepare atomic final task/milestone and playtest/normal lifecycle PR to avoid invalid active-zero-task or playtest-open-task intermediate state, preserving private admin access and separate public release. No direct production writes.

Final readiness: all 26 finite tasks satisfied; KR #7144 merged 8dd20acdaed426ee1235dfa8e96a6a068c4f926e, 23 applicable latest-head checks green. Live media audit 48746112156 passed 224/224 real sources, exact workspace dimensions and corrected rook decode (artifact 16501765993). Six soundtracks verified; engine, six solo victory branches, local/online gameplay and four viewport acceptance green. Role-filtered Admin launcher and pin preserved; public Play release remains separate. Projection run 48746702105 succeeded (105 existing projects updated, zero created); master issue indexed. Detailed evidence and optional human playtest checklist: PLAYTEST-HANDOFF-2026-12-11.md. Set playtest/normal atomically with this final task and milestone; automatic issue closure and projection follow merge.
<!-- note:end t-022 -->

## t-027 — Close main-game standard gaps found in post-graduation audit

<!-- note:begin t-027 -->
Owner-directed final audit (Silas, 2026-12-11 PT: assess that planned tasks were actually met and fill gaps before closing). Re-checking every applicable main-game standard row against merged code found three unmet original requirements that t-022 had waived or missed. Row 4: all 12 achievements and every daily/weekly quest were collection-only, so CPU story, puzzle and solo-run play earned nothing. Row 2: settings lacked volume levels, text size and reset progress with confirmation. Row 11: one move click played for every event. These were original build requirements, not playtest iteration.
KR #7151 merged a029a1ed273093c5705dc5e260277645426dd277. It adds server-verified solo play credit: the journal is replayed from its seed, every CPU reply must equal the deterministic CPU's choice, and forged replies are rejected. It adds nine gameplay awards (21 total) whose badges reuse existing commissioned plates by ArtImage ID, with no new renders, and eight puzzle/chapter/run play quests across all three tiers. It also adds music and effects volume, three text sizes, reset with confirmation that never touches the server-owned economy, and six distinct turn cues. Reduced motion and reading speed are not applicable (no animation or timed text). Row 7 (customizable characters) is recorded as optional owner feedback in PLAYTEST-HANDOFF-2026-12-11.md. Project remains playtest/normal; master issue #6555 stays flagged and closed. No deployment, publication or schema change.
<!-- note:end t-027 -->

## t-028 — Redesign the board and paint original piece sets for the three worlds

<!-- note:begin t-028 -->
Owner-directed (Silas, 2026-12-20 PT): "Much better style upgrades for the board and pieces. Ours currently look like glorified icons. Maybe they are. They need to be special". Playtest iteration; the project stays playtest/normal. Rule timing and stacking powers are separate later work and are not part of this task.

Found: the default pieces were Unicode chess symbols, the optional painted atlas drew opaque grey cells stretched into each square, and five screens each carried their own copy of the board grid.

Board: KR #7721 (draft at the time of writing) replaces the five grids with one shared board component: a framed board per world, rank and file labels in the rim, move dots, capture rings, a lifted selected piece and solid two-tone silhouettes as the fallback piece. No schema change. Not yet viewed in a browser.

Pieces and surfaces: art/BOARD-PIECES-ROUND-1.yaml requests 36 single-piece sculptures (six shapes, two sides, three worlds) in a Z-Image and a Krea 2 lane, 72 cells, each alone on flat grey for cut-out. art/BOARD-SURFACES-ROUND-1.yaml requests nine flat materials (light square, dark square and surround per world). Queued is not rendered and rendered is not reviewed.

Delivery contract for the follow-up: review each subject, record keep_lane, cut the kept piece out of its grey ground, trim to its alpha bounds, anchor it bottom-centre and commit it to kind_robots at public/checkmate-chaos/<asset>.webp (pieces/<world>/<side>-<piece>, boards/<world>/<light-tile|dark-tile|frame>). The board component then draws those sprites in place of the silhouettes. Close only after the installed art is seen at phone, tablet and desktop sizes.

Installed (2026-12-21): KR #7721 (shared board) merged as e215b1fd, KR #7732 (pieces and surfaces) merged as d51cebc6. Krea 2 kept for all 36 pieces (keep_lane recorded); the Z-Image lane was set aside because its queens and rooks drew crosses and its shapes varied between sides. The nine surfaces are installed as rendered. Pieces were cut out with rembg isnet-general-use, trimmed and bottom-anchored on 288x384; tiles are 768px. Seen in Chromium at 390x844, 768x1024 and 1440x900 on the local match board for all three worlds. Weakest renders, worth a second pass: the Sugarbomb black king (red and white stripes read light) and the Jackpot white pawns (all gold, not ivory). Not yet seen: Campaign and Online boards, and the board on the live site (deploy is manual). Status stays review until the owner has played on it.

Second takes (2026-12-21, owner said yes): BOARD-PIECES-ROUND-2.yaml rendered two Krea 2 takes each of those two pieces. Take A of each (ArtImage 290833 king, 290835 pawn) now reads as its side and replaced the round-1 file in KR #7736, merged as 9ec6af2d; takes B (290834, 290836) were set aside.
<!-- note:end t-028 -->

## t-029 — Land a chaos rule every third move, trading sides

<!-- note:begin t-029 -->
Owner-directed (Silas, 2026-12-20 PT): "Rules should be every three moves though". Asked whether that meant single turns or full rounds, he answered "Single turns" (2026-12-21 PT). Playtest iteration; the project stays playtest/normal.

Found: nothing landed on a timer. Rules changed only when a player played a card, or stayed fixed for a whole authored scenario.

KR #7739 merged as eea90d1f. Constructed, Shared, draft and new solo-run battles (run version 3), local, CPU and online, now run a chaos clock: after every third turn, both players counted, a rule lands for White, then Black, and so on. The 22 rules reuse existing card effects. The schedule is frozen per match, so matches and saved runs already in progress continue without a clock. Classic, Chess960, campaign chapters and puzzles are unchanged. A counter beside the board shows the turns left, the next owner and the active rules; the move history names each landing; the tutorial gained a lesson.

Verified: 26 CPU games (owner and timing of each landing, king safety, replay and save equality), all five online rule sets for new and in-progress matches with no hidden data in player views, and 24 solo runs with the clock against 24 without. Played in Chromium at 390x844, 768x1024, 1440x900 and 844x390: pass and play, CPU, and online Shared through the real match service with an in-memory store. Not seen: the live site (deploy is manual), and a draft or solo run on screen. No schema change.

For the later stacking-powers work: `keep` in the schedule already allows several landed rules per player. What limits stacking is the duplicate rule-key check in effectSlots.ts and ACTIVE_LIMIT for played cards.
<!-- note:end t-029 -->

## t-030 — Let powers stack without a cap and write a more flavorful set

<!-- note:begin t-030 -->
Owner-directed (Silas, 2026-12-20 PT): "More flavorful and interesting power changes. Multiple stacking powers instead of the power cap." Started on "Start stacking powers" (2026-12-22 PT). Playtest iteration; the project stays playtest/normal.

Found: played ongoing cards stop at two per player, a rule can never be held twice, and a landed chaos rule replaces that player's previous one.

Art: art/POWER-EMBLEMS-ROUND-1.yaml requests 20 round emblems, one per new power, in one Krea 2 lane. The runtime will bind each render by ArtImage id at /images/checkmate-chaos/<asset>.webp. Queued is not rendered and rendered is not reviewed.

KR #7786 merged as bc5c347d. The powers: Moonwalk, Full Gallop, Secret Passage, Haunted Bishops, Revolving Door, Battering Rams, Running Shoes, Battlefield Promotion, Powder Keg, Dress-Up Box, Breadcrumbs, Booby Traps, Nine Lives, Marching Orders, Magnetic Rooks, Heavy Landing, Stage Fright, Royal Umbrella, Short Leash and Party Crashers, each with two to four levels, plus Pawn Skates, Knight's Boots, Bishop's Compass, Rook's Ballet and Queen's Wings as permanent landings. See the RULES v4 addendum. Pieces carry a glow and a count, frozen pieces ice over, and a rack of medals beside the board explains each stack. No schema change.

Verified: matches without stacking replay move for move the same on the old and new engine; more than 130 stacked games by CPU and random players, up to 70 effects in play, with king safety, pawn ranks, castling rights, replay and save equality checked every turn; 39 checks of single powers; all online rule sets for new and in-progress matches; run versions 1 to 4. Solo-run win rates by round matched version 3 in a small sample (6/12, 4/6, 2/4 against 6/12, 4/6, 1/4). Played in Chromium at 390x844, 768x1024, 1440x900 and 844x390: local, CPU and online Shared through the real match service with an in-memory store. Seen on the live site 2026-12-22 against the computer in Shared: powers land every third move, two powers on one rook, Magnetic Rooks pulling a pawn, Full Gallop reaching level 2. Not seen: a draft or solo run on screen, two people playing each other.

Emblems: 16 of 20 rendered (ArtImage 291016 to 291031) and bound in KR #7791. All 16 were reviewed on the live site and kept. The painted discs fill 60 to 87 percent of their frames, so KR #7796 adds a measured zoom per emblem.

Remaining: Stage Fright, Royal Umbrella, Short Leash and Party Crashers (jobs 84892 to 84895) were still queued, so those four medals show initials. When they render, review them, add their ArtImage ids to kind_robots server/utils/checkmateChaosArtReceipts.ts and their zoom to EMBLEM_ZOOM in utils/checkmateChaos/powers.ts (480 divided by the painted disc's inner width in the 480 pixel thumbnail), and look at them on the live board.
<!-- note:end t-030 -->
