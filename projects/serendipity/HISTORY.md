# serendipity — task history archive

Full `note:` prose for completed serendipity tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-006 — Write story answers back to task progress

<!-- note:begin t-006 -->
Wiring design (projects/serendipity/docs/write-back-design.md, demoed on kind_robots PR #77) approved by Silas in a Claude Code session on 2026-07-03 on his explicit instruction ("update t-006 so we keep moving on it"). Implementation of the per-item Apply write path is now in progress under this task: honey-do answers mark the todo done; needs-human task decisions become AGENT todos; the app never edits roadmap YAML.
<!-- note:end t-006 -->

## t-008 — Expose the in-flight chat (pending chat id or ref) from kind_robots chatStore for streaming consumers

<!-- note:begin t-008 -->
FOR SILAS: I claimed this task, read kind_robots stores/chatStore.ts and the current serendipityStore streaming heuristic, and attempted the smallest safe helper file for exposing a pending chat reference. The GitHub connector safety filter blocked the write to silasfelinus/kind_robots before a PR could be opened. TO APPROVE: Either make the tiny helper manually in kind_robots or return this task to status: ready for a local-code Worker/Claude session with patch access. The intended change is to expose pendingChat, pendingChatId, and pendingText from chatStore so serendipityStore does not read the last chat array entry while streaming.
IMPLEMENTED 2026-07-18 (conductor Agent session, full git+GitHub MCP patch access): landed exactly the intended change in kind_robots PR #440 (branch claude/vigilant-edison-3a4jpp) -- pendingChatId/pendingChat/pendingText exposed from chatStore, serendipityStore streamingText reads pendingText directly, weaveStartChatCount removed as redundant. vue-tsc clean, eslint clean (2 pre-existing unrelated no-empty errors noted, not introduced by this diff). PR also carries t-011's implementation on the same branch. TO APPROVE: merge PR #440 once CI is green (or note if you want it split first).
<!-- note:end t-008 -->

## t-011 — Badge and filter Serendipity-created AGENT todos in the Todos surface

<!-- note:begin t-011 -->
FOR SILAS: I could not apply the actual Kind Robots UI patch because the GitHub connector safety filter blocked creating a worker branch in silasfelinus/kind_robots. I preserved the intended implementation at projects/serendipity/docs/t-011-serendipity-agent-todo-badge-filter.md. It explains the exact todoStore helpers, conductor-page.vue Story tab/filter, todo card badge, Serendipity metadata tweak, and verification checklist. TO APPROVE: apply that patch in a local-code/Claude session with kind_robots patch access, then set this task back to ready or done depending on whether you want another Worker pass. This is a soft tooling block; no live data, deploys, or roadmap YAML outside conductor were changed.
IMPLEMENTED 2026-07-18 (conductor Agent session, full git+GitHub MCP patch access): applied the preserved patch essentially as drafted in kind_robots PR #440 (branch claude/vigilant-edison-3a4jpp) -- isSerendipityAgentTodo/serendipityAgentTodos/regularAgentTodos added to todoStore, the story-decision createTodo call now sets icon kind-icon:sparkles, and conductor-page.vue gained the Story tab + card badge (badge shown in all filters, not just non-OPEN, per this note's own verification checklist item 4). vue-tsc and eslint both clean. PR also carries t-008's implementation on the same branch. TO APPROVE: merge PR #440 once CI is green.
<!-- note:end t-011 -->

## t-013 — Audit voice runtime and Ferngrotto topology

<!-- note:begin t-013 -->
Source audit and read-only Ferngrotto preflight prepared on worker/serendipity-t013-82cf. Host observations not collected; Windows syntax and roadmap CI pending. Actual interactive device and PM2 verification remain for t-021/t-022.

Conductor PR #8616 merged, all 23 check runs successful including Windows PowerShell syntax. Source audit and read-only preflight delivered; physical host observations explicitly unverified and assigned to existing t-021/t-022. No production services touched.
<!-- note:end t-013 -->

## t-014 — Replace Alexa input transport with secure local command protocol

<!-- note:begin t-014 -->
Windows-first authenticated loopback transport, typed cockpit, retired Alexa input and tunnel paths, replay controls, and Windows/Linux CI prepared in serendipity-voice commit e3ec0014f167b039ad084cd1eccb72bc3d52de05. HTTP adapters remain draft-only; actual host cutover is t-021. CI must pass before closure.

Serendipity Voice PR #27 merged at 268edd2201e9716f47369eeff056ff1685ed9652. Windows and Ubuntu npm ci, typecheck, HTTP regression suite and GitGuardian passed; Windows PowerShell parsing passed. Fixed Host spoof test to send the wire header via node:http. HTTP remains draft-only pending t-018/t-019. No live service or credentials changed.
<!-- note:end t-014 -->

## t-015 — Build installable Windows microphone client

<!-- note:begin t-015 -->
Native Windows tray app, selectable microphones, bounded push-to-talk capture, local Windows SAPI transcription, explicit reviewed send and typed fallback, protocol tests and per-user installer/uninstaller in serendipity-voice commit a0f992097ed74fc65a5788269d86e6b4f525a6a1. Windows CI pending; actual microphone and language availability require t-022 physical testing.

Serendipity Voice PR #28 merged at 0c7412bdb52587d3933f0a3986af819f113252f2; all four checks passed, including desktop compile, protocol tests, self-contained publish and clean Windows per-user install/update/uninstall smoke. Physical microphone, language and UI checks remain t-022; no Ferngrotto changes.
<!-- note:end t-015 -->

## t-016 — Implement local wake phrase and speech recognition

<!-- note:begin t-016 -->
Opt-in selected-microphone wake listener, bounded CPU-only SAPI recognition, exact wake prefix and six-second follow-up gate, conservative confidence, silence segmentation, cancellation, and optional one-shot auto-route prepared in serendipity-voice commit cb15c9aa11c654b47d37a30f0155ca17708f1703. Synthetic PCM and phrase tests added. Windows CI and real hardware evidence remain pending; t-022 covers hardware.

Voice PR #30 merged at 852db02dd0ad2d9085c67cbf82ae924173c008e9; all four checks passed, including Windows desktop build, synthetic wake/PCM cases, protocol tests, publish and installer smoke. Actual Ferngrotto acoustic performance remains t-022.
<!-- note:end t-016 -->

## t-017 — Implement spoken answers and conversation turn-taking

<!-- note:begin t-017 -->
Local SAPI voice selection, opt-in spoken replies, bounded receipt speech, cancellation and microphone/playback interlock with optional quiet-interval rearm implemented in voice commit 87a65c57701a19a0e2b460b774bb43c751509e0e. Mock speech and typed/spoken protocol tests added. Windows CI pending; actual acoustic verification remains t-022.

Voice PR #31 merged at 2b363429e876cc482f8bd357895b5dba858af50a; all four checks passed, including Windows desktop build, mocked speech and turn-taking tests, runtime tests, publish and installer smoke. Actual speaker feedback remains t-022.
<!-- note:end t-017 -->

## t-023 — Optional Echo playback output adapter

<!-- note:begin t-023 -->
Windows speech and approved-library music playback are already merged in serendipity-voice PRs #31 and #34. Output device selection is independent of local text inference. Keep Echo output optional and local-first.

Optional output-only Windows audio endpoint adapter implemented for local speech and approved music, exact render endpoint identity, per-destination opt-in, stream-only gain, privacy redaction, stop and fail-closed no-replay handling. Voice commit a53f377540616561b21a8385be3913a823f3e4dc. Mock privacy/gain tests added; CI pending. Physical Echo pairing, playback, disconnect and acoustic verification remain optional and must not block core installer. No Alexa input, cloud service or host change.

Voice PR #37 merged at 9dbd2677b956e1adf30552b9d89653f09a28814b; all four exact-head checks passed. Optional selected Windows render endpoint speech/music implementation and privacy/gain tests delivered. Actual compatible Echo availability, pairing, playback and acoustic testing remain optional physical playtest evidence, not blocking core installation. No Alexa input, cloud service or host change.
<!-- note:end t-023 -->

## t-019 — Implement authenticated private task workflows

<!-- note:begin t-019 -->
The authenticated local transport and project read/draft adapter are already merged. Private task reads and explicit confirmations do not require text inference. Keep this workflow deterministic and independent of the unfinished TextJob scheduler; t-018 retains all local text integration requirements.

Partial implementation: JWT-only account-owned bounded Todo read endpoint, no admin-wide access or delegated/service keys, explicit private/no-store, source contract checks and documentation. Kind Robots commit a1348171c5c830afe3fc13a3861c86a073921e65. CI pending. Native session binding, private transcript isolation and confirmed idempotent writes remain; return to ready after merge.

Kind Robots PR #7118 merged at 3e48c37221884ad45edaa854da8767d6c13bed05; all required exact-head checks passed, conditional autofix skipped. Private JWT-only agent queue retrieval with Worker priority order delivered. Owner clarification merged via Conductor #8666. Native account binding, private response isolation and confirmed idempotent work order creation remain.

Partial implementation: native Windows account-bound private agent queue reads, fixed HTTPS endpoint, in-memory JWT, exact read-intent routing without relay publication, generic spoken acknowledgement, disconnect and mismatch handling, mocked protocol tests. Voice commit 8a9813d5a709ad79fc5503e3fdb228cfa3e20b5d. CI pending; durable work-order creation, batch/deduplication and confirmation remain. Return to ready after green merge.

Voice PR #35 merged at 94c8d3b5cd2be236de10f3dedbd1a6ec0b656de2; all four checks passed. Native private account-bound queue read delivered. Durable agent Todo creation, confirmation, deduplication and Family/ADMIN web integration remain.

Partial implementation: additive nullable unique request key and batch hash on existing Todo model, atomic confirmed batch creation with requester ownership, deduplicated receipts, narrowly tagged administrator Worker read/completion APIs, archive preservation and CI contract tests. Kind Robots commit b084d123ddcef253254afcdf8dd763b561ea92ec. Dispatch creation defaults disabled until Worker scripts are integrated and verified. Schema-affecting; no migration executed. CI pending. Return to ready after merge.

Kind Robots PR #7133 merged at cef1349d3b57364756c3d30894204919f3a33930; all required exact-head checks passed including disposable MariaDB migration replay, production image build and contract shards. Dispatch remains disabled by default; Worker script integration, UI submission and command mappings remain. Production migration and deployment not verified.

Partial implementation: existing Worker fetch/complete scripts integrate the narrowly scoped Serendipity dispatch API, preserve requester attribution, deduplicate and prioritize combined queue, verify completion receipts and avoid credential redirects or ambiguous write retries. Mocked tests and Worker instructions included. Commit c9241c7123b6552cafcbd37a12533ed14e56c7e4. CI pending. Front-end submission, command mapping and live dispatch verification remain.

Conductor PR #8675 merged at 7b0c5df1e0f47e7a9e6b37c35e8697f705afc3b5; all 21 exact-head checks passed. Worker pickup and completion wrappers delivered. Web/native submission, command mappings and live verification remain.

Partial implementation: native explicit delegate command, private draft, confirmation, account-bound HTTPS submission and same-batch retry, receipt validation and mocked tests. Voice commit 718b9a277cbecf005093e81e19b813d6bbb85993. CI pending. Persistent custom command mappings and live dispatch verification remain.

silasfelinus/serendipity-voice PR #36 merged at bebc31be70d807ceb17b749cdb74aed802b70d27; exact-head required checks passed. Native confirmed voice delegation and same-request retry delivered. Persistent command mappings and live verification remain.

Account-owned persistent command registry, allowlisted mappings, JWT Family/Admin read/save, explicit run routing and Projects command editor implemented in Kind Robots commit fe3177298f449831bd0793ee144d99c86976d284. Additive table migration and DB-free contract coverage included. CI pending. Native alias resolution and live verification remain. Saving a command does not execute or queue work.

Reviewer merged kind_robots#7158 (squash fe3f216) after all latest-head checks completed green: account-owned Serendipity command mappings (additive SerendipityCommand table migration, no data change), Family/Admin JWT read/save APIs with an action allowlist and 100-entry limit, and a Projects Commands panel; saving never executes an action. Partial t-019 scope: native alias resolution and live API/visual verification remain.

Partial implementation on silasfelinus/serendipity-voice branch claude/ecstatic-wright-6b5hvd (0ba1c2f): native Windows resolution of "Serendipity: run <phrase>" against a fresh read of the connected account's Kind Robots command registry (fixed HTTPS endpoint, same JWT and account binding, allowlisted actions, unique phrases, at most 100), routing to the private agent queue, a reviewed delegate draft requiring explicit confirmation, or the matching local relay command (leased when spoken). Unknown, invalid or unreadable aliases are reported and never sent to the relay; foreign-account or denied reads disconnect. Compiled with .NET 10 (Windows targeting, 0 warnings) and new alias/registry checks run green in a Linux harness; full Windows test suite runs in desktop CI. Live API and device verification remain for t-022. After merge mark done if no t-019 scope remains.

silasfelinus/serendipity-voice#39 merged (squash 6583816) after all four latest-head checks including the Windows test suite completed green. Native "Serendipity: run <phrase>" now resolves the connected account's saved commands over the fixed HTTPS endpoint with account binding and receipt validation; unknown aliases never reach the relay. With the earlier merged account-bound queue reads, confirmed idempotent work orders, Worker pickup/completion wrappers, web and native delegation and the account command registry (kind_robots#7158), the t-019 scope is complete. Live API and device evidence belongs to t-022.
<!-- note:end t-019 -->

## t-020 — Restore private Family Projects Serendipity workspace

<!-- note:begin t-020 -->
Restored active Admin placement and updated Windows-first Voice Lab, browser bridge fixed to loopback with session-only credential, authenticated polling, boot-aware cursor baselines, retry and disconnect guards. Kind Robots commit 52cd7812341fadb05b540762a64c49bcde0b8001. Route and transport contract assertions updated. CI and real Windows-browser layout/connection verification pending; projection presentation fields not changed by this partial implementation.

Kind Robots PR #7081 merged at 44cf62a1e5c4b9663f449e775c6c530aa5adfd84; all required exact-head checks passed, conditional Prettier autofix skipped. Admin route and authenticated loopback bridge delivered. Project presentation and actual browser connection/auth/viewport evidence remain; return partial task to ready.

Canonical Kind Robots Project placement, exact-identity admin repair via existing Project API, updated Voice Lab adapter labels and bounded console panels implemented in 9fb1d2b2d737e4eb107fbd4ba5f4115945037a9c. CI pending. KR_API_TOKEN absent; live Project row and physical browser/auth/viewport verification remain unverified.

Kind Robots PR #7108 merged at 2f48d8595f45f4632c255173b65ea4226933561e; all required exact-head checks passed, conditional autofix skipped. Project placement and compact console implemented; live Project row and physical browser checks remain.

Owner-directed Projects placement with Family/Admin permission, signed-in account identity and private queue panel, independent optional Windows connection, and command draft editor. Kind Robots commit 73dcbf861f532fe3f823f8d040253deea1c6d94a. CI pending. Durable work-order creation, command mapping and explicit Family-to-Worker dispatch remain; draft editor is not a write path.

Kind Robots PR #7127 merged at 24a835550b82e93f0a0b56efe2a6a342a8d8db84; all required exact-head checks passed, conditional autofix skipped. Projects Family/Admin workspace, signed-in requester queue and optional device link delivered. Durable command mapping, creation and Family worker pickup remain, plus live verification.

Partial implementation: Projects browser batch editor and explicit delegate command, account-scoped confirmed submission, frozen retry identity, receipt validation and server dispatch availability flag. Kind Robots commit 5d7b6db7fb78ce500a94b9c44b9f738337f8d60d. CI pending. Persistent custom command mappings, native submission and live dispatch/device/viewport verification remain. No live data or settings changed.

silasfelinus/kind_robots PR #7147 merged at 7344a96681ca46df2849747f8762e6d5e5226407; exact-head required checks passed. Projects confirmed work-order editor and receipt validation delivered. Persistent command mappings and live verification remain.

Partial dual-input implementation: authenticated relay-owned exclusive microphone lease, monotonic expiry, acquire/renew/release, guarded recognized command route, explicit approved-origin private-network preflight, contention and expiry tests. Voice commit a8d4065a6c45375b97513ec072ac41f0b29413e8. CI pending. Browser and native capture integration, desktop toggle, native alias lookup and live verification remain. Protocol foundation alone does not prevent legacy client capture.

Reviewer merged silasfelinus/serendipity-voice#38 (squash c234514) after all four latest-head checks completed green: relay-owned exclusive expiring microphone lease (acquire/renew/release, monotonic 15 s TTL, 409 contention, no takeover, owner re-check inside replay guard, private-network preflight for approved origins) and native Windows capture/wake adoption with 4 s heartbeat and fail-closed stop. Partial t-020 scope: browser capture adoption of the lease, optional Family/Admin desktop microphone toggle in Serendipity settings, and live browser/device/viewport verification remain.

Partial implementation on kind_robots branch claude/ecstatic-wright-6b5hvd (4374603e): optional per-account Family/Admin desktop microphone button in Serendipity settings, explicit start/pause, browser adoption of the relay-owned microphone lease (acquire before capture, 4 s renew, local expiry, no takeover, release after recognition including after disconnect), on-device-only Web Speech (processLocally, no cloud fallback), recognized relay effects only via the leased speech route, fail-closed on hidden tab, disconnect, restart and account change. Verified with a contract test, full vue-tsc (0 errors), template compile and a headless Chromium run against the real merged serendipity-voice relay with fake on-device recognition, plus phone/tablet/desktop layouts without overflow. Physical microphone, real browser on-device speech and Ferngrotto verification remain for t-022. Return to ready after merge if any t-020 scope remains; otherwise done.

kind_robots#7168 merged (squash 580ab95) after all latest-head checks completed green (production image build passed on re-run after repo-wide heap OOM flakes also seen on main). Delivered the optional per-account Family/Admin desktop microphone button, explicit start/pause, on-device-only browser speech, browser adoption of the relay-owned lease merged in serendipity-voice#38 (native adoption included there), fail-closed handling and docs. Together with earlier merged Projects placement, account identity, private queue, command editor and auth work, the t-020 scope is complete. Headless checks covered navigation, auth, lease contention and phone/tablet/desktop layout; physical microphone, browser permission denial and Ferngrotto evidence are t-022 acceptance items.
<!-- note:end t-020 -->

## t-018 — Restore existing voice adapters independently of Alexa

<!-- note:begin t-018 -->
Partial implementation: restored optional read-only public Conductor projection adapter with current goal/source/sync fields, no false gate claims, degraded state and HTTP auth/replay tests. Commit f5c20d2bd8f374a2f44c521e56cf0175e913698c. Chat/character, Dream, durable art queue, music playback and scoped auth remain open; return task to ready after this PR merges, not done.

PR #29 merged at 710c93b2c9a5c86e313f386664d865a87d117bd7; all three checks passed. Public project read adapter delivered. Chat/character, Dream, durable art queue, local playback and receipt handling remain open; partial task returned to ready.

Partial implementation: canonical private ArtJob enqueue adapter, trusted confirmation boundary, user/scoped credential, stable request key, strict receipt validation and no automatic voice art submission, commit db3d007eda3ed5733e14db163592ef9930e6d1d9. CI pending. Return to ready after merge; local text/Dream and music remain. Trusted end-user confirmation transport belongs to t-019.

Voice PR #32 merged at 3f337f5ff6897353c4392bbea923b080f14bdbd6; all three checks passed. Confirmed private ArtJob adapter delivered; local chat/character, Dream, and music playback remain. Return partial task to ready.

Partial implementation: optional read-only public Dream context, honest story drafts and unavailable project readouts, no obsolete Alexa snapshots, and runtime-config-bound bounded local music discovery. Commit eff57211a05f253cb548abbd59cff16cd034c3cb. CI pending. Return to ready after merge; local text scheduler integration and actual music playback remain.

Voice PR #33 merged at 245452faa341a965e38d46be4bee5b585ec438ab; all three checks passed. Public Dream context and configured music discovery delivered. Shared local text integration and actual music playback remain. Return partial task to ready.

Partial implementation: Windows approved-library music playback, one-use unique-track receipt, bounded discovery and root/path validation, optional automatic playback, stop/mute and microphone/speech interlocks. Commit 7e2cec6ec9ef226409380efa92b63253da534cc3. Windows/Linux CI pending. Return to ready after green merge; shared text scheduler integration remains dependent on text-generation/t-016 and t-017. Actual decoder and speaker tests remain t-022.

Voice PR #34 merged at 4e641341d86db896c8ea6a18fe056c3cc078f36d; all four checks passed. Windows playback and discovery safety delivered. Shared text integration remains.

Scoped roadmap dependency correction at 5e4dd35055335fd3d345cfa090e0cde34a131b38: allow deterministic private task workflows and optional output device routing to proceed independently of the unfinished shared text scheduler. No acceptance criteria removed. t-018 remains incomplete until the local text integration is implemented.

Conductor PR #8661 merged at f8af2f3335778c10a40a187ea06ffa5ae1b34e30; all exact-head checks passed. Private task and optional output dependencies separated. Shared text scheduler integration remains open, so return t-018 to ready.

Voice branch worker/serendipity-t018-local-chat-a03e5c commit 551b9d788380ef1eaedb60fabff164dadabbef9f replaces botcafe generation with private Ollama TextJob enqueue and bounded receipt lookup, configurable model, honest queued or unknown response, no paid fallback. Chat/character tests adapted; Dream integration remains. Return ready after green merge. No live inference or deployment.

serendipity-voice#40 merged as 094dfc5323299f9637597846cf66f73e31280950 after both Windows and Ubuntu exact-head jobs passed. Chat and character use local TextJobs, no paid fallback. Remaining Dream adapter and bounded result delivery; partial, return ready.

Voice branch worker/serendipity-t018-dream-f31a8c commit 4adaf47b97be77add135ed31a1c1ef69cfe87560 adds named public Dream story draft generation through the same local TextJob queue, opt-in gates and bounded receipt polling for chat/character/Dream, one enqueue only, honest pending status and no Dream mutation. Updated regression fixtures and env documentation. Final offline t-018 adapter scope, subject to green CI; actual host acceptance is t-022.

Voice #41 merged as 3dfc03e88da3cf5373237dc0e6334a443a86e2ab; both Windows and Ubuntu jobs passed on 4adaf47b97be77add135ed31a1c1ef69cfe87560. Chat, character and public Dream drafts use shared local TextJobs with bounded result wait, no paid fallback or second GPU owner. Previously landed adapters preserved. Offline integration complete; real activation and end-to-end microphone tests remain t-022. No production changes.
<!-- note:end t-018 -->

## t-021 — Package Windows installer and Ferngrotto PM2 setup

<!-- note:begin t-021 -->
Voice branch worker/serendipity-t021-package-a9c61f commit 51aa497cd5c5bfe2545eaea3ad85fdcda19c2010 adds versioned win-x64 installer ZIP assembly, commit/SDK manifest, per-file and ZIP SHA-256, extracted-package install smoke and Actions artifact upload. No release publication or host changes. Partial t-021; scoped PM2 cutover and logon recovery remain. Return ready after green merge.

Voice #42 merged as 5fb2f6dedb4ec5113cc327800eb0b6549c02932a. Windows desktop build/package/install tests and Windows/Linux runtime CI all passed. Actions artifact 16638333454 exists (46 MB, not expired); no public release or host installation. Partial t-021; scoped PM2 and logon recovery remain.

Voice PR #43 head 00f6361a65cac5b709c8aaa19cf9e4bf06130c6b delivers scoped PM2 cutover, explicit one-instance config, loopback and neighbor verification, credential presence-only validation, optional idempotent logon recovery and rollback documentation. No host changes or tunnel stop. Residual PM2 daemon-crash race documented. Final offline t-021 scope after installer #42; Windows CI pending, actual Ferngrotto installation/logon verification belongs to t-022.

Voice #43 merged as c8ec8489d5c267c195dc92927f3e806d770cc81a; Windows and Ubuntu exact-head CI passed. Together with #42 this delivers the versioned installer artifact, scoped PM2 setup, optional logon recovery and rollback instructions. No host installation or tunnel stop performed; actual Ferngrotto evidence remains t-022.
<!-- note:end t-021 -->

## t-022 — Verify real end-to-end voice flow and deliver handoff

<!-- note:begin t-022 -->
'FOR SILAS: Software handoff is complete; voice #44 merged as e7ec9c7aa3f6b5a44d0169e175189d44d4b1c801 after both exact-head Windows and Linux runtime checks passed, including authenticated typed and leased local TextJob requests, replay deduplication, public Dream drafts and art confirmation. Installer #42, scoped PM2/recovery #43 and Kind Robots header #7226 are landed. Use the private voice repository RUNTIME.md and the Windows CI artifact. TO APPROVE: Actual host installation and coexistence, shared text activation (text-generation/t-021), microphone/wake/STT/TTS, browser/native contention and private Todo receipt tests require the existing Ferngrotto owner session and physical input/output. Run the documented read-only preflight before any authorized cutover; send sanitized pass/fail receipts, not credentials or transcripts. No live deployment, GPU activation, host changes or physical test results are claimed. This is an actual physical-access gate, not a subjective playtest verdict; no remaining independent agent implementation is identified. Close t-022 when the actual host acceptance evidence is recorded.'

Owner direction 2026-12-12 PT: close the development roadmap as ready for human playtesting, moving nonblocking physical acceptance to the handoff checklist under completion-lifecycle.md. This is an explicit scope disposition, not a passing physical test or permission to deploy. Agent-owned readiness: voice #44 merged e7ec9c7aa3f6b5a44d0169e175189d44d4b1c801 and #45 merged 0d3bb483a900812853812b8fafb1681a48a3879b after Windows and Ubuntu CI passed; installer #42, PM2 #43 and Kind Robots #7226 landed; text-generation roadmap is complete. No further agent implementation is known to depend on the physical verdict. PLAYTEST CHECKLIST (all actual physical results outstanding; use the private voice RUNTIME.md and installer): authorized Windows install/restart/logon recovery and neighbor PM2 coexistence; native microphone/wake/STT/intent/receipt/TTS and mute/false wake; local chat/status, public Dream draft, confirmed private Todo, art draft, invalid and unauthorized requests, retry deduplication; Family/Admin microphone setting, permission denial, native/browser and tab contention, pause/release, lease expiry, offline recovery and runtime restart; optional audio device trial. Read-only runtime diagnostic is a prerequisite, not physical evidence. Preserve the original acceptance and previous gate note in history; reopen for concrete defects revealed by playtests. No live host installation, physical test pass, approval of a production change or secret handling is claimed.

2026-12-12 PT: final event was held because active projects must have open tasks. Reconciled lifecycle and task atomically in a PR. Physical criteria are preserved in the checklist and original roadmap history; no actual physical result inferred.
<!-- note:end t-022 -->

## t-031 — Natural wake-word pauses, microphone selection and command normalization

<!-- note:begin t-031 -->
Partial browser wake fix on kind_robots worker/serendipity-t031-wake-c31e at 993bf898265f2411737603a9b614ec53d6314546: seven-second one-shot wake follow-up, visible armed label, confidence rejection and clear on playback, pause, lease loss or account reset. Added segmented recognition, expiration and consumption cases to the existing contract tests. Theme grammar, native listener parity, explicit input device selection and physical verification remain; return to ready after merge.

KR #7387 merged ff71a824; green checks. Seven-second wake pause landed. Remaining grammar normalization, native parity, explicit device selection and physical verification.

Partial microphone selection on kind_robots worker/serendipity-t031-mic-d62a at ba6ea1f03c2bc607e620a219d93949e0871848c3: account/browser-scoped device ID, device enumeration after permission and on refresh/devicechange, exact getUserMedia constraint and track verification before recognizer, fail closed rather than fallback, current input label retained, mocked wrong-device regression. No extra permission stream. Theme grammar, native parity and installed device verification remain. Return to ready after green merge.

KR #7391 merged e9ca0714 (squash of head cc54d171) after all exact-head checks passed, by the scheduled Conductor reviewer. Browser microphone selection with an exact device constraint and fail-closed track check has landed. Remaining: theme grammar normalization, native parity and installed physical-device verification (t-030). Partial t-031, back to ready.

Paired partial theme-command fix: serendipity-voice worker/serendipity-t031-theme-b71d at 4c31792b0e793e00da361600c28114365dfce770 anchors explicit theme grammar, consumes grammatical to/as separators, trims terminal speech punctuation and clarifies missing names; Kind Robots worker/serendipity-t031-theme-registry-b71d at 80d184be41e90cb1b793ef7af8c6fa043bf61a9e resolves against registered DaisyUI/shared theme names, preserving exact custom names and recovering legacy prefix errors only when unambiguous. Seventeen extracted pure-function checks passed; full native and application CI and installed verification remain. Return to ready after both merges for remaining native wake parity and physical playtest evidence.

Voice #55 merged 6705f27a (Windows and Linux CI passed), KR #7426 merged 28401613d0538eca1205edb6e6f287b8b2bb3fb8 with exact-head checks green and janitor success. Spoken theme grammar and registered-name resolution landed. Native parity and installed physical-device verification remain.

Native wake parity on serendipity-voice worker/serendipity-t031-native-wake-ac72 at 4c4fa652626a5498d0601ef0abf49bf13ebbe7a1. Existing six-second Windows window aligned to seven-second browser behavior, exact capture-start boundary, unclear/empty finalized utterance consumes old window rather than permitting a later passive command. Existing WinForms status timer now uses typed capture deadline, not receipt time, and rejects stale lease notices. Twelve native synthetic cases added. Full Windows CI and physical commissioning remain. No deployment. Reconcile to done for implemented t-031 scope after green review, with physical verification in t-030.

Voice #56 merged 91de248b1e3185e4cfd4ea35892b72c90bef0afc after exact-head Voice runtime CI (Windows and Ubuntu) and Windows desktop CI all succeeded. Earlier #7387/#7391/#7426 and Voice #55 completed browser segmented wake, explicit microphone selection and theme normalization. Native follow-up timing and one-shot consumption now aligned. Implementation complete; physical-device commissioning remains in t-030.
<!-- note:end t-031 -->

## t-056 — Reconcile Serendipity voice tasks with the shipped Chat Friend voice stack

<!-- note:begin t-056 -->
Roadmap-only branch worker/serendipity-t056-roadmap-audit-bf3a92c8 at d4e90b99a747dce4df567044f445a38e91496f12 audits both merged voice stacks, establishes shared lifecycle/lease/audio boundaries and measurable acceptance, and removes installed-shell bottleneck for independent fixture-backed adapters. No runtime, task retirement or host claims. Close t-056 after green merge and verify projection.

Conductor #8950 merged at 3baba47172ebec708cf222142cf71d88ff64ed96; all latest-head checks completed green. Verified scoped roadmap acceptance and dependency updates for shared Chat Friend/Serendipity stack. Audit complete; runtime tasks remain independent.
<!-- note:end t-056 -->

## t-038 — Implement server-side GitHub repository and CI adapter

<!-- note:begin t-038 -->
Discover existing GitHub integration, use least-privilege server-held app/token and explicit repository allowlist configurable by owner; paginate PRs/issues, distinguish draft/conflict/pending/failed/ready/unknown with actual latest-head required checks, reviews and protections. Rate-limit, cache and surface freshness; no browser credentials.

Initial read-only GitHub adapter on Kind Robots worker/serendipity-t038-github-read-c9b4f612 at defb38afc822ec20edd462bd0ddcdc9dbd360573. Admin-only server endpoint, explicit environment allowlist, existing server credential, bounded list and current-head check reads with cache and rate-limit cooldown, conservative fixture-backed readiness. Live protection and review evidence deliberately unknown; no merge actions or credential changes. Partial scope; return to ready after merge.

Kind Robots #7496 merged at 82d669de982a9aa0550e8cbb59aa25cfd56a885c; verified latest head 0615b72205d3474c174c2baf427fedc8aaa1613c all required checks green and prune successful. Initial read-only adapter landed; authoritative protection and review evidence remain. Return to ready.

Kind Robots worker/serendipity-t038-check-evidence-d378a1 at 3b4cc954e571491bad77f2052606ffd31eb762e9 adds individual commit-status contexts, exact-head check normalization, completeness checks against counts and pagination, rejects duplicate status contexts and foreign heads, adds PR author/created/base and observed mergeability metadata. Protection and review remain explicitly unverified; no merge action enabled. Three-file scoped diff and regression assertions added; CI pending. Return ready after merge.

Kind Robots #7593 merged at c1b3178498a5b276374158bc0a44f53e7df2e4d6 after reviewer verification of latest head 477c38367bad1dca36a403b93ae61d4d0e2a4a4a (TypeScript, Contract verifiers, verify and all other checks green). Exact-head check/status normalization and completeness evidence landed. Authoritative branch-protection and review evidence remain unverified; partial scope, return to ready.

Kind Robots #7679 merged at 99834a8e22d90ecb5015605f061862f808813375 after latest head 908f1798269afcaae806e8e4a01435191969340d passed TypeScript, Contract verifiers, verify, Changed-file Prettier and GitGuardian (autofix commit only). Completes the remaining scope: pull detail now reads base-branch rulesets and classic protection (required checks by name and app id, required approvals, stale dismissal, strict, merge queue, linear history) and latest per-reviewer review state; readiness is ready only on complete evidence and stays unknown when protection cannot be verified. Issue rows carry labels, assignees and comments, and ?issue=N reads one issue for t-041. Read-only, existing server GITHUB_TOKEN and SERENDIPITY_GITHUB_REPOSITORIES allowlist, no schema change. Live check against kind_robots #7676 read ready under the Main ruleset. Full scope done; unblocks t-039, t-040, t-041.
<!-- note:end t-038 -->

## t-033 — Shared Holodeck media catalog and authorized assistant search

<!-- note:begin t-033 -->
Partial shared media discovery on kind_robots worker/serendipity-t033-shared-media-c97e at 31ebbc45728f5f507398c63bf04ac7f331cf7504. Explicit typed find media/music/video/images commands and bounded Media panel consume existing Holodeck /media/libraries and /items contract using human JWT to operator-configured HTTPS origin (default disabled). Validate actor/library/kind/revision/opaque IDs, clear stale private results on scope change, no second crawler, raw paths, playback or actual live scan. Added synthetic receipt and intent regression assertions. CI, actual private host provisioning, folder/metadata search, native/leased voice intent, additional formats and playback remain. Return to ready after green merge.

KR #7436 merged f711380c0c14b2f45421446aedd90357c4125d85 after eight exact-head CI workflows passed and branch janitor succeeded. Private Holodeck catalog search and selection landed; typed commands, current actor and grants, bounded revisioned results. Actual host configuration, leased speech intents, metadata/folder search and extended document formats remain; playback is t-034.

Owner direction 2026-12-16 PT: Holodeck Entertainment & Media owns the shared Serendipity Media-tab connection. Alexandria /mnt/user/pc/music is music; proposed selective general roots under /mnt/user/pc include movies, tv, musicvideos, pictures, audiobooks and podcasts, rather than broad pc/personal access. /mnt/user/pc/kindrobots/images and animate are KR media; future 3D asset subfolders belong to the asset catalog, not the entertainment crawler. Ferngrotto E:/Fab is the asset foundry inventory. Sabrina's separately authorized private collections are graphic archive and graphic novels (images), video (video), and /mnt/user/pc/kindrobots/private; the first three's parent is not supplied. Do not index other Sabrina folders, activate restricted sources, assume mature authorization, share private media or expose operator paths in clients. All root mapping is advisory pending explicit provisioned read-only access and verified account/maturity enforcement. KR worker/serendipity-t033-media-tags-7f81d2c4 at 1b9f172f2eee94c3563280b1f5634e585b6edddc consumes Holodeck PR #70 optional title/artist/album metadata in existing Media tab and parser with bounded strict fields and filename fallback, plus route contract assertions. No second index, no live media or deployment. CI pending; return ready after green merge. Folder navigation, leased voice intent, approved roots, maturity and further formats remain; playback t-034.

Kind Robots PR #7517 merged ee222df5a23819cd62f0426035bae7af190eb7d0; final head d066fcf323399dd2cb16c5773d2940c7f45af0d9 passed Contract verifiers, all four shards, TypeScript, changed-file Prettier, canonical route, layout and other verify/security checks; autofix skipped on formatted head and branch prune passed. Shared optional title/artist/album display on main, with filename fallback and strict receipt validation. Folder navigation, leased voice intent, authorized provisioning, additional formats and maturity enforcement remain; playback t-034. No live media access or deployment verified.

Kind Robots worker/serendipity-t033-group-browse-4d9e71b2 at 6eea7da57f2c24ef254dc2714d7bf58cbd2e5939 adds Media tab artist/album group navigation using Holodeck's existing authorized groups and exact revision-bound item endpoints, group counts, pagination and scope/account invalidation. Strict receipt parsing and contract regression assertions for malformed, duplicate and stale groups. Scoped five-file diff inspected, CI pending. Folder traversal, leased voice intent, further formats, maturity and real host provisioning remain; actual playback t-034. Return ready after green merge; no live library access or deployment.

Kind Robots PR #7552 merged 471ffbe2d8d1816167e452ea79bff0f0e41db152 at final head b8094910e9a10883111551facc32b279467cf7c7; all contract shards, aggregate contracts, TypeScript, canonical route, formatting, layout, verify and security checks passed (autofix skipped on formatted head). Shared authorized album/artist navigation on main. Folder traversal, leased voice intent, maturity, further formats and real provisioning remain; playback t-034. No live media or deployment verified.

Kind Robots worker/serendipity-t033-folders-38c5e2b1 at 7b26bf9015a3b68ae30532d48902ced0d7fb54dd adds private Media-tab folder descent/up, root and child pages, direct file listing and scoped search via existing Holodeck catalog with pinned revision, strict parent and continuation validation. Scoped five-file diff inspected, synthetic parser assertions authored; CI pending. Leased voice intent, maturity, provisioning and further formats remain; playback t-034. Return ready after green merge. No live media access or deployment.

kind_robots #7560 squash merged 74f14c22effa9a175028bf012161f6f7cbf1b48d at exact head b7200fc4fb8ac96493aeb202a2dabf055566dae6; all substantive latest checks completed successfully and autofix was skipped. Reviewed five-file scoped folder navigation, direct files, revision-pinned opaque receipts and parser contract tests. Return ready for remaining discovery scope. No visual acceptance, live library scan or deployment verified.

Closed on the roadmap audit's close condition (2026-12-15 PT): read-only, fixture-backed search of allowed roots with denied roots and items, through the one shared Holodeck catalog; no second index or crawler.
holodeck#209 squash merged 7c0d97756181cecfe635e505637c13583c885bbc at head 531ee22474040e7aefdad316668c5ebac94a663d (bootstrap-tests and client-build green; client-build's Quest reconnect step timed out once and passed on its one re-run; the diff does not touch the client). Adds kind document to packages/media-catalog: PDF, EPUB, CBZ (page count), CBR, TXT and Markdown listed only after byte signatures prove the format; ZIP members checked from a bounded central directory (no parent/absolute/drive/backslash names, links, encryption, odd compression, scripts, executables, macro documents, nested archives, entry or total size bombs). Nothing extracted, rendered or served; readRange still refuses documents. Custom --folder libraries include documents; default and personal libraries unchanged. Synthetic fixtures only: allowed library, restricted library, unauthorized account, junction escape, hidden folder, renamed executable, macro comic, revocation, restart verdicts.
kind_robots#7681 squash merged 909efb27087defcb4361b74eada075f94c1775d7 at head 32cd6f9427d8d0eae967b324adde0bf91482e72e (TypeScript, Contract verifiers, changed-file Prettier, verify, GitGuardian green; autofix skipped). Serendipity Media tab accepts model and document kinds (fixing library-list failure on Holodeck 3D and mixed custom folders since holodeck#189/#199), ignores unknown well-formed kinds, strict document metadata, typed find comics/books/documents/3D models intents. No migration.
Not done here, not blocking: real Alexandria provisioning and live library checks (operator), a verified maturity contract before restricted sources can open, spoken (leased) find intents with the voice work. Opening and reading documents, models and other playback belongs to t-034.
<!-- note:end t-033 -->

## t-046 — Implement audited global override and preset contract

<!-- note:begin t-046 -->
Design explicit allowlisted typed setting registry and owner-authored presets; separate temporary effective override from personal defaults. Server-side Admin and owner authorization, target active sessions/site-wide semantics, message, preview, duration/expiry, versioned apply/restore, audit and concurrency checks. No arbitrary flags or destructive actions; validate with fixture/sandbox, never activate production override during development.

Kind Robots worker/serendipity-t046-override-4b21f9 at 3684ee1e9d35d856a7057595cabe8df3e4ecd28d implements a simulation-only typed global override contract: owner-admin check, bounded explicit audience and message, 1–60 minute expiry, reduce-only audio/motion settings, explicit confirmation and revision comparison, simulated audit receipt, restoration preserving personal preferences. Regression assertions wired into Command Center contract. No live endpoint, broadcast or persistence; CI pending. Real server authorization, persistence, preset editor and client propagation remain. Return ready after merge.

Kind Robots #7597 merged 031fa4463fd9c30f5396e25ca0027c07d2bc605b at 8a92ab18cb62e2d04b81818d97514e3582831f48; all 10 applicable checks passed, autofix skipped. Simulation contract landed; real server authorization, persistence and client propagation remain. Return ready.

Kind Robots #7684 (worker/serendipity-t046-global-overrides-c7d2, head f4cb9923d369) replaces the simulation removed by Essentialize #7654 with a persisted contract: typed reduce-only registry (reduceMotion, muteAudio, pauseScreenEffects), owner-authored presets with revision compare-and-swap, single-row effective override (GlobalOverrideState) applied and restored by the owner admin only with explicit confirmation, expected revision and serializable transaction, append-only GlobalOverrideAudit receipts, 1-60 minute lazy expiry, active-sessions versus site-wide audience, public GET /api/serendipity/overrides/active for client propagation, and personal settings combined via effectiveSettings without being written. Store stores/globalOverrideStore.ts and read-only God Button habitat status. Additive migration 20261219190000_serendipity_global_overrides. Typecheck and local fixture behaviour checks passed; routes not exercised against a database; no override applied anywhere. t-047 builds controls and propagation on the store; t-051 reuses requireOverrideOwner/commitOverride.

Kind Robots #7684 merged as 7f8d4dd763d5d5b5867fc9c9654bb4bd87878fda (head f4cb9923d369) with TypeScript, Contract verifiers, schema/migration parity, Changed-file Prettier and GitGuardian green. Full t-046 scope: allowlisted typed reduce-only registry, persisted owner-authored presets, owner-admin apply/restore with confirmation, revision compare-and-swap and serializable transactions, audit receipts, preview diff, 1-60 minute expiry, audience semantics and a public read contract; personal defaults untouched. Additive migration 20261219190000_serendipity_global_overrides ships with the next image. No override applied. Controls, preset editor UI and client propagation are t-047.
<!-- note:end t-046 -->

## t-047 — Build God Button habitat and connected-client propagation

<!-- note:begin t-047 -->
Owner-managed presets, preview diff, audience/message/duration, explicit confirmation, receipt, active override and restore. Deliver authenticated versioned changes to active clients and reconcile on reconnect/refresh; honor expiry, reduced motion/accessibility and preserve personal settings. Distinguish delivery from acknowledgement; test with simulated clients.

Kind Robots #7699 squash merged e9fc26c053812fa9073cf55511a74a687a7fd859 at head a736db8fb832 (TypeScript, Contract verifiers, verify, Changed-file Prettier, GitGuardian green; autofix skipped). Owner-only God Button controls (saved or custom preset, save/edit/two-step retire, preview with turn-on diff and end time, explicit confirmation checkbox for apply and for restore, receipts); non-owner admins read-only. Client plugin runs a revision-ordered sync of GET /api/serendipity/overrides/active (20 s visible, 60 s hidden, backoff to 2 min, immediate on focus/visibility/online), local expiry timers, per-tab client id and session start in session storage (reload stays inside active-sessions). Effects add to personal settings without writing them: reduce-motion root class with CSS kill switch, media muting plus a Web Audio output gain gate (analysis and offline contexts untouched), pause of screen effects and startup animation without clearing chosen effects; accessible role=status notice, dismissible per revision. Public POST /api/serendipity/overrides/ack accepts only the current revision; admin view reports delivered vs acknowledged vs affected pages (in memory, per process, bounded). No migration.
Verified: vue-tsc 0 errors, 1093 templates compile, ESLint and Prettier clean on changed files, contract verifiers green; local simulation of 43 pages (clock skew, offline, failed ack, late page, reload, expiry, restore of lapsed override, stale response and stale ack, site-wide new visitor, tracker cap). Not exercised in a real browser or against MariaDB; no override applied anywhere. Live browser and multi-device checks belong to t-048.
<!-- note:end t-047 -->

## t-039 — Build GitHub PR habitat and guarded merge submission

<!-- note:begin t-039 -->
Across configured repos show PR title, author, age, head SHA, checks, conflict, review and queue state; filter and focus details. Request supported merge/auto-merge only after eligibility revalidation and explicit owner action; expected SHA for immediate merge, honor protection, no bypass, show actual receipts and failures.

Serendipity GitHub delegation round (t-039, t-040, t-041) built together in one Kind Robots PR on the t-038 adapter.

Kind Robots #7694 merged as b346d8ddff171044f11668cd6306634cb806d167 (head 9c7bb2ba02ca) with TypeScript, Contract verifiers, verify, Changed-file Prettier and GitGuardian green. No schema change, existing server GITHUB_TOKEN and SERENDIPITY_GITHUB_REPOSITORIES allowlist, no new secret. Operations GitHub habitat lists PRs per allowlisted repo with title, author, age, head SHA, latest-head checks, conflict/merge state, review and auto-merge/queue state, with focused detail. POST /api/serendipity/github/merge (admin JWT, explicit confirm) re-reads uncached; immediate merge only when the adapter reads ready with verified protection, sending the expected head SHA; auto-merge (GraphQL expectedHeadOid) only while pending with verified protection and at least one required check; merge queue, unknown protection or disallowed method refused without sending. GitHub receipt or failure shown in page receipts. Live write scope of the server token not exercised.
<!-- note:end t-039 -->

## t-040 — Delegate PR fixes to durable agent Todos

<!-- note:begin t-040 -->
Create attributed Todo with repo, PR number/link, head SHA, failing check or conflict, desired outcome and optional owner notes; use existing Todo/Conductor pickup, deduplicate, show task receipt and progress. No direct code changes from the browser.

Serendipity GitHub delegation round (t-039, t-040, t-041) built together in one Kind Robots PR on the t-038 adapter.

Kind Robots #7694 merged as b346d8ddff171044f11668cd6306634cb806d167 (head 9c7bb2ba02ca) with TypeScript, Contract verifiers, verify, Changed-file Prettier and GitGuardian green. No schema change, existing server GITHUB_TOKEN and SERENDIPITY_GITHUB_REPOSITORIES allowlist, no new secret. POST /api/serendipity/github/delegation creates one attributed AGENT Todo per repo/PR/head (key serendipity:github:<sha256>), carrying repo, PR link, head SHA, failing checks, conflict, desired outcome and optional owner notes; repeats return the existing Todo; picked up by the existing Serendipity worker dispatch queue; follows SERENDIPITY_AGENT_DISPATCH_ENABLED like todos.post. GET shows the Todo receipt and status for the current head. No code changes from the browser.
<!-- note:end t-040 -->

## t-041 — Build editable GitHub issues habitat

<!-- note:begin t-041 -->
List/filter open issues by repo, assignment and labels; view details; edit title/body/labels, close with reason or reopen individually, confirm closure, preserve comments; protect concurrent edits and surface upstream results. Distinguish master roadmaps from ordinary issues; never silently mark Conductor tasks complete.

Serendipity GitHub delegation round (t-039, t-040, t-041) built together in one Kind Robots PR on the t-038 adapter.

Kind Robots #7694 merged as b346d8ddff171044f11668cd6306634cb806d167 (head 9c7bb2ba02ca) with TypeScript, Contract verifiers, verify, Changed-file Prettier and GitGuardian green. No schema change, existing server GITHUB_TOKEN and SERENDIPITY_GITHUB_REPOSITORIES allowlist, no new secret. Issues view filters open issues by label and assignee, shows detail with labels, assignees, comments and Conductor task mentions. PATCH /api/serendipity/github/issue edits title/body/labels, closes as completed or not planned (confirmed) or reopens, refuses when updated_at moved (concurrent edit), never touches comments, returns GitHub's result. Master roadmap issues ([ROADMAP] title, roadmap or conductor:skip label) are read-only and those labels cannot be added; closing never marks a Conductor task complete.
<!-- note:end t-041 -->

## t-058 — Serendipity voice on tablets and the Quest browser, and a talk point inside Holodeck

<!-- note:begin t-058 -->
Kind Robots #7734 merged 6bc96bc: Talk button on /serendipity when no relay answers, Whisper (Xenova/whisper-base.en, tiny.en on Quest) in a worker loaded from jsDelivr and Hugging Face like Kokoro, reply spoken with Kokoro in the saved voice; Chat Friend calls fall back to the same recognizer; relay absence and wake word no longer shown as errors. Holodeck #263 merged 2e8b77f: talk card beside the sisters (Talk, Type, Quiet, sister tabs), /account/companion-chat room-service relay to Kind Robots /api/serendipity/chat, headset Whisper tiny.en in a worker, browser voice with captions fallback, sister nods while speaking. Untested on a real iPad or Quest: Whisper speed, first load, mic prompt, whether the Quest browser has a speech voice.
<!-- note:end t-058 -->

## t-001 — Serendipity Holodeck walkthrough results (2026-12-21)

<!-- note:begin t-001 -->
FROM GITHUB ISSUE silasfelinus/kind_robots#7733 (https://github.com/silasfelinus/kind_robots/issues/7733), opened by @silasfelinus on 2026-12-21. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#7733`) so it closes on merge; the bridge closes it otherwise once this task is done.

## Serendipity Holodeck walkthrough results

25 of 25 steps answered: 11 work, 12 with a problem, 2 skipped.

| Step | Result | Reason | Note | Tested in | Holodeck build | Answered |
| --- | --- | --- | --- | --- | --- | --- |
| Signed in and in your room (`room-joined`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:08Z |
| Serendipity stands in the hall (`serendipity-standing`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:08Z |
| Sabrina stands beside her (`sabrina-standing`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:08Z |
| Dress Serendipity (`dress-serendipity`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:09Z |
| Dress Sabrina (`dress-sabrina`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:09Z |
| Saved looks survive a reload (`looks-persist`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:09Z |
| The Library lists every library (`library-all`) | Problem | Something else |  | Headset | `fabe4dc` | 2026-12-20 22:12Z |
| Style opens the Looks page (`library-style`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:12Z |
| Play music from the Library (`library-music`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:12Z |
| A film and a photo on the screen (`library-screen`) | Problem | The photo did not show |  | Headset | `fabe4dc` | 2026-12-20 22:14Z |
| Bring up the PC screen (`pc-screen`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:14Z |
| Open Serendipity on that PC (`page-follows`) | Works |  |  | Headset | `fabe4dc` | 2026-12-20 22:16Z |
| Ask Serendipity something (`companion-reply`) | Problem | No answer came |  | Headset | `fabe4dc` | 2026-12-20 22:19Z |
| How fast she answers (`turn-timing`) | Problem | It says Resumed turn |  | Headset | `fabe4dc` | 2026-12-20 22:19Z |
| Conversation mode (`conversation-mode`) | Problem | Something else |  | Headset | `fabe4dc` | 2026-12-21 08:49Z |
| Give Serendipity her voice (`serendipity-voice`) | Problem | Something else |  | Headset | `fabe4dc` | 2026-12-21 08:57Z |
| Sabrina's own voice and Cabaret (`sabrina-voice`) | Problem | Something else |  | Headset | `fabe4dc` | 2026-12-21 09:02Z |
| Her portrait moves as she speaks (`lip-sync`) | Problem | Something else |  | Headset | `fabe4dc` | 2026-12-21 09:02Z |
| Review the drawn mouth shapes (`mouth-art`) | Problem | Something else |  | Headset | `63ad008` | 2026-12-21 09:52Z |
| Serendipity's Media panel (`media-browse`) | Problem | Media service not configured |  | Headset | `63ad008` | 2026-12-21 09:53Z |
| Play and read from the page (`media-play`) | Problem | Something else |  | Headset | `63ad008` | 2026-12-21 09:53Z |
| Queue a short video (`video-create`) | Skipped |  |  | Headset | `63ad008` | 2026-12-21 09:54Z |
| Operations: GitHub (`ops-github`) | Problem | The tile is empty or shows an error |  | Headset | `63ad008` | 2026-12-21 09:54Z |
| Operations: inbox and Alexandria (`ops-inbox`) | Works |  |  | Headset | `63ad008` | 2026-12-21 09:54Z |
| God Button: preview only (`god-bu

[... truncated; read the full issue at https://github.com/silasfelinus/kind_robots/issues/7733]

Processed. All 25 answers are recorded in PLAYTEST-CHECKLIST.md. Fixes: kind_robots #7768 (1f1cb6c) and holodeck #293 (0f414ef), both merged with every latest-head check green; no migration. Earlier merges that answer other rows: kind_robots #7734 and holodeck #263 (voice without the Windows relay, talk card in the hall), holodeck #246 (3D models), #252 and #256 (folder and photo speed). Seven rows gave only 'Something else' with no note; apart from media playback their cause is inferred from the owner's messages the same day. Remaining work sits on t-024, t-025, t-053, t-057 and holodeck t-096. Not verified on the live site or a headset.
<!-- note:end t-001 -->

## t-051 — Tool registry: Serendipity uses each working service in chat as it becomes ready

<!-- note:begin t-051 -->
Split 2026-12-25 PT. It used to wait for twelve service tasks at once, so no service could become a chat tool until all of them had. Confirmed actions moved to t-072.
First slice merged in Kind Robots #7872 (server/utils/serendipityTools.ts): thirteen read-only tools over the merged adapters, used by the notebook (t-068), with the role checked again at each run and honest unconfigured, refused and unavailable states. Chat and voice do not call the registry yet, and no tool has been seen against a live service. Return ready.

Kind Robots worker/serendipity-t051-441795ae at 3bafe1c72ea2d103bb6eefd3b6a82e73ab1bbf9b: explicit single-service read questions in direct companion text and call turns use the shared registry, with fresh role, ownership and persona checks, a fenced saved reply and no upstream detail text in model history. Four Node behavior tests and a mocked service fixture passed. No actual host or database tested. Partial scope: general natural tool planning, full source details, quick chat/native voice and live commissioning remain; return ready after merge.

Kind Robots #7894 merged 9eceff6ce416040697394ff812bc0123d59de5c8 at checked head e9b419a1704709609ff8a4908779e1f67b171d69: TypeScript, schema parity, changed-file formatting and contract tests all completed successfully; branch janitor succeeded. Partial conversational read tools only; return ready for expanded routing, source receipts and commissioning. No live service or deployment claim.

Kind Robots worker/serendipity-t051-health-06d11657 at fb71e211ee386a9f6eb01096365dfc9194d6d0b6 exposes the thirteen registered read tools' role, input, configuration presence and bounded account/role-scoped health receipts, with explicit named probes, cooldown, deduplication, staleness and no credential values or upstream contents. Four Node tests and a synthetic registry fixture passed. CI and actual private host commissioning remain. Health receipts are process-local; no UI, general planning or native quick-chat routing yet. Partial scope; return ready after merge.

Kind Robots #7897 merged f147e467d2f28bd3c51d41f75d775dc9e7dd10f6 at checked head 46cd3def6fa289116e84f7f549bb3d26c68ae880; TypeScript, contract tests, schema parity and changed-file formatting all completed successfully and branch janitor succeeded. Health metadata and explicit checks on main; partial scope, return ready. No live service commissioning or deployment claimed.

Kind Robots worker/serendipity-t051-multi-1e2c46fc at 1e2c46fcdcd96463a63f54a6768635a2ea5d618d: bounded explicit multi-service read plans in direct companion text/call turns, with independent source receipts, per-dispatch role checks and final delivery fencing. Seven Node behavior tests and mocked service failure isolation, role loss, ownership, call and repeat-delivery fixtures passed locally. No private host, database, native quick-chat or live provisioning verified. Partial scope; return ready after merge.

Kind Robots #7900 merged 5f88e4c3544a6bb8ab0a5ce9ba93e18fd4609681 at checked head 702156ec1a835dce0a89ae07136730571dc8e2b5. TypeScript, contract tests, schema parity, changed-file formatting and branch janitor all completed successfully. Multiple independent conversational service reads with role fencing and separate receipts are on main. Remaining native quick chat and live commissioning. Return ready; partial acceptance only.

Kind Robots worker/serendipity-t051-health-ui-0e4ad535 at 0e4ad535e2b882860455d606defb7495693d1004: shared companion Settings rail registry consumer lists role-scoped read tools, input, configuration presence only, honest state and timestamps, refresh and independently requested checks; no credential entry, no host grants, no automatic probes. Five focused Node health tests plus mocked component transport checks for independent failure, role revocation and account switch passed. No actual Vue browser device or private service commissioning verified. Partial t-051 registry consumer, not full t-069 acceptance; return ready after merge for native quick-chat parity and live verification.

Kind Robots #7915 merged f8297d6864111a07d7cef830351422a33f4db492 and live on
kindrobots.org (GET /api/version, 2026-12-28 02:05Z): service connections list in the
companion Settings rail. Partial scope, return ready. Next session
(2026-12-28T0215Z-serendipity-t051-ask-2c9e) takes natural questions in every companion
chat, quick chat included, and the t-069 page.

Kind Robots #7921 merged cd6d7fc24a31a5efa2bbd8bdbd2a7a31d2129a3f, all required checks
green. Ordinary wording now reaches the registry in texts, voice notes, calls and quick
chat. The choice is made in code (utils/serendipityChatTools.ts); a question that sounds
like a service and matches nothing is sorted once by the standard local model, as a
request only. Two new read tools: alexandria_health (load, memory, uptime, root disk of
the site's own machine) and connections. A silent service says why. Seen on a scratch
database with stand-in services only. Not seen: any real service, the live site signed
in, Ferngrotto's own model, or the Windows microphone app, which still answers locally.
Live commissioning stays on t-037, t-042, t-043, t-044 and t-049.
<!-- note:end t-051 -->

## t-042 — Integrate Plex active playback summary

<!-- note:begin t-042 -->
Read-only server adapter for live session count, unique viewers, stream state and optional transcode breakdown; privacy-minimal overview by default, authorized detail, stale/offline/unconfigured states. Prefer existing private network or relay; no public exposure or credential changes.

Kind Robots worker/serendipity-t042-plex-f17c9b34 at fa4740f6761bde7ebf7af92b87c80c81acc00c2e adds Admin-only GET /api/serendipity/plex, server-owned URL/token, bounded read-only Plex session request, aggregate-only normalization, 30-second cache and bounded stale snapshots. Fixture tests distinguish idle, active, stale, unavailable, unauthorized and malformed responses; no raw identities, titles, playback histories or secrets returned. No production configuration changed. Partial: shared habitat UI and real private host commissioning remain. Return to ready after green merge.

Kind Robots #7519 merged 9bc1ec3e4a4229b13e2c4a87a2a53a4b1a0df261. All latest-head required checks passed at 7e90c98532c4871c6d8a121cfe7badc30a4d0ca8; no failed or pending checks. Read-only backend landed. Shared Operations UI and live private host commissioning remain; return ready.

Kind Robots worker/serendipity-t042-plex-7a9e31 at ce5f3e6f21f41be85a2c71140ab7dcfa14ce2ad8 connects the existing admin-only Plex aggregate API to the shared Operations habitat, compact and focused views, 30-second polling and manual refresh, account/role guarded request lifetime and explicit unavailable/unknown/stale states. Five-file scoped diff and fixture/route assertions added; CI pending. Actual host configuration, private live session evidence and visual verification remain. Return ready after merge.

Kind Robots #7591 merged 3227735681e3d613b9c267c2a7c419fc9c02288e at 1f94ec0ada553fbc95c7576c98fe7847234c6188; all 12 applicable checks passed, formatting autofix skipped. Shared Plex habitat landed; live host commissioning and visual acceptance remain. Return ready.

Live receipt 2026-12-28 03:57 PT: owner opened Workspace > Connections on production and
pasted the results. Plex: Working, a real read through readPlexSummary, the same adapter
as the Operations panel.
<!-- note:end t-042 -->

## t-043 — Integrate Sonarr and Radarr queues

<!-- note:begin t-043 -->
Read-only separate adapters for queue/download items, status, progress, remaining bytes/time where returned, stalled/import errors and counts; paginate, normalize without double counting; no download or deletion mutations. Bounded server calls and isolated failures.

Kind Robots worker/serendipity-t043-arr-queues-81d6b3a9 at de53132b8d96bea19ea94f81ed9c4fdfb42203d1 adds separate bounded server-side Sonarr and Radarr v3 queue reads, Admin-only combined endpoint, no client-controlled credentials or URLs, pagination with duplicate and changing-count detection, per-item progress and explicit partial/error/unavailable/unauthorized states. Added independent synthetic queue, timeout and authorization fixture tests to contract CI. No host configuration, writes or deployment. Partial: shared UI and live commissioning remain; return to ready after green merge.

Kind Robots #7529 merged 972c264ed97e5c07053db7ed79157a615af7688c. All latest-head required checks passed at e5bda4d7963f70ef9bed6df953e6c5b92dad54d4; no failed or pending checks. Read-only backend landed. Shared Operations UI and live private host commissioning remain; return ready.

Kind Robots worker/serendipity-t043-downloads-7be292 at 1fee6a101d75019cd9222009d1f9c585de538639 adds the shared Downloads habitat for Sonarr, Radarr and existing Kapowarr adapter (related t-044 UI scope). Separate status and record counts, detailed progress/error indicators, bounded Kapowarr pagination, independent request failures, account/role generation guards and 30-second refresh. No aggregate unique-download claim, no mutations. Five-file scoped diff and wiring assertions added; CI pending. Actual private host commissioning remains for both tasks. Return ready after merge; reconcile t-044 separately after merge.

Kind Robots #7592 merged f9cbaea8423cc746ca33f56e032631de66f88dfd; exact head f53ad8f669d11921bb999e66678cdaae1bf482d9 passed all 11 applicable checks, autofix skipped. Shared Sonarr/Radarr/Kapowarr habitat on main, preserving Plex. Live host commissioning and visual acceptance remain. Return ready.

Live receipt 2026-12-28 03:57 PT: owner opened Workspace > Connections on production and
pasted the results. Sonarr and Radarr: both Working, real reads through readArrQueue,
the same adapter as the Operations panel.
<!-- note:end t-043 -->

## t-044 — Integrate Kapowarr queue

<!-- note:begin t-044 -->
Inspect actual fork API and map active/pending/completed or failed downloads as supported; reuse private relay pattern and read-only credentials. Distinguish unknown from empty. Aggregate media habitat with per-service drilldown.

Kind Robots worker/serendipity-t044-kapowarr-3b9d1c72 at ffa81ef1c7d504db33e7fab532e420cf5941cf0d implements admin-only read-only Kapowarr queue summary against actual fork adb0b820; bounded full snapshot, local pagination, precise unknown-size bytes versus known-size percent semantics, explicit unknown/error/auth states, no source URLs or file paths returned. Fork requires a server-only query API key; no redirect or upstream error logs. Independent synthetic fixtures registered in CI. No host access or configuration change. Partial: shared UI and actual private host commissioning remain; return ready after green merge.

Kind Robots #7579 auto-merged at b8070c7d (stranded worker/serendipity-t044-kapowarr-3b9d1c72 ffa81ef1 picked up by reviewer; final head fdb7e323 after Prettier autofix). All latest-attempt checks passed including Changed-file Prettier, TypeScript and four contract shards; local verifyKapowarrQueue contract ok. Reviewer cross-checked against Kapowarr fork adb0b820 (/activity/queue envelope, api_key auth, todict fields, DownloadState). Admin-only read-only queue adapter on main, inert until server env configured. Remaining shared habitat UI and private host commissioning. No host access or configuration change.

Live receipt 2026-12-28 03:57 PT: owner opened Workspace > Connections on production and
pasted the results. Kapowarr: Working, a real read through readKapowarrQueue, the same
adapter as the Operations panel.
<!-- note:end t-044 -->

## t-049 — Integrate Alexandria host and container health

<!-- note:begin t-049 -->
Audit existing Alexandria/Unraid monitoring, Netdata or equivalent private read-only metrics source and existing Dozzle at logs.acrocatranch.com. Verify installed versions, authorized connectivity and supported endpoints before selecting adapters. Show CPU, RAM, disk/pool capacity, container state and restarts, active health alarms, uptime and data freshness where supported; do not invent unavailable metrics. Keep service failures isolated, link to native tools, avoid new installs, exposure, credential changes or Docker socket access from the application. Use existing private transport or bounded read-only adapter.

Kind Robots worker/serendipity-t049-health-8b321c at a8980bd440b3325926d3a0eafd02dd3d1366d80d adds a transport-independent bounded Alexandria metrics snapshot normalizer covering CPU, memory, storage pools, container state/restarts/health, uptime and alarms, with explicit unknown, partial, stale and unavailable states. Drops unrecognized fields, rejects invalid timestamps, duplicate names and oversized collections. Fixture assertions wired into Command Center contract. CI pending; installed monitoring source and authorized private transport, server route and UI remain. No live host calls. Return ready after merge.

Kind Robots #7605 merged c872d2ccc41a90552d1bd3e3b316cbec52c70e34 at head fa28587a9646e5eeea0a10fee5e8948d3a3d339d; 5 latest-head checks passed, one skipped. Bounded Alexandria health snapshot normalizer and fixtures on main. Installed monitoring source audit, authorized private transport, server route and UI remain; no live host calls yet. Return ready.

Live receipt 2026-12-28 03:57 PT: owner opened Workspace > Connections on production and
pasted the results. Alexandria: Working, but that check covers host load and memory
only. Containers, storage pools and alarms still need a private source.

Kind Robots #7969 (9a6a73d3): bounded read-only Netdata (disks, alarms) and Dozzle
(container state) reads join the host and memory check. Fixture and outage cases pass;
a value that is missing is said to be missing. The container view starts from a list of
known apps, so websites and databases are never shown. Tested with stand-ins only. The
owner's live check is t-074.
<!-- note:end t-049 -->

## t-075 — Serendipity asks with preset answers to tap

<!-- note:begin t-075 -->
Kind Robots #8023 (ce701f2a). Her chat model ends a question with one CHOICES line and
utils/chatChoices.ts turns it into two to five answers to tap plus a field for the owner's
own words, in Serendipity and Sabrina text chats. A tap sends an ordinary text through the
same route as a typed one. Film, show and audiobook requests use the same buttons for the
exact item to confirm. An answer the model worded cannot change a file or run a program.
One additive column, ChatMessage.choices. The saved text spells the answers out, so the
Holodeck and chat lists need no change.
Site: real routes and the migration passed on a scratch database with the model and the
request app stood in for; the card passed in a simulated page. Model: Qwen3 8B in a cloud
workspace used the line in every chat that asked for a choice, and also in some everyday
chat. Device: not yet seen signed in, on the iPad or with Ferngrotto's model.
<!-- note:end t-075 -->

## t-076 — Add optional checkpoint and prompt presets to Messages art requests

<!-- note:begin t-076 -->
Direct owner request Dec 29 PT; keep this separate from the texting receipts roadmap.

Kind Robots worker/serendipity-t076-message-art-settings-23bd at 84067c71a7717461aac4ee2795095a1c71b2a1ba adds account-owned opt-in Messages art settings. Existing art enqueue, private outputs, free-account rules and Krea 2 fallback are retained; explicit phrasing overrides the saved checkpoint. Structured LoRA groups order the model stack. Three focused actual drawing and payload composition tests, synthetic account route and enqueue payload tests, and exact phone 390/desktop 1440 Chromium Messages control save passed. No generation, production account edit, host change or migration.

Kind Robots #8039 exact revised head ec37d37dba9207c0daf6210f01bbc1349fc94832 recognizes an isolated Krea 2 question after an actual drawing request even when followed by additional visual detail. It preserves the garden question as caption detail, ignores incidental Krea 2 mentions and unrelated/non-art questions, and passes three focused actual-parser/selection tests. The previous exact browser-verified head 84067c71 differs only in the parser and its focused tests; browser UI is unchanged. No live jobs, deploy or host writes.

Kind Robots #8039 merged to main at 90616a9028b8cf8469e579cd2074e514745a4a4a. Hosted checks passed on final PR head ec37d37dba9207c0daf6210f01bbc1349fc94832; focused drawing parser, synthetic enqueue and preference authorization passed, plus the unchanged Art settings UI was exercised in actual Messages at 390px and 1440px. No live render, user-setting change, or manual deployment.
<!-- note:end t-076 -->

## t-077 — Replace the Messages token field with reply length presets

<!-- note:begin t-077 -->
Direct owner follow-up Dec 29 PT: reasonable reply lengths in a dropdown to mirror ordinary conversation; separate from t-065 and t-076.

Exact Kind Robots 25d1169da682b87ca34c65b8bdfa31ae342a8d4f uses the existing administrator Messages reply controls and unmodified API. Actual Vue/Pinia browser fixture passed at 390 and 1440, including no PATCH for a 337 saved cap, exact 96/512/null PATCHes, rejected save restore and preserved voice-note default. Existing texting regression passed at both widths; API contract 3/3. No production or host changes.

Kind Robots #8040 merged as 4a4a183b9b3345dec7c5c2838e27636c660b1819 after all applicable checks. Real browser fixture at 390 px and 1440 px verified named presets, no save when opening or refreshing a legacy 337 cap, exact 96/512/null patches, rollback after rejected save, and preserved voice-note defaults. Existing texting fixture and 3 API tests passed. No production deployment or configuration change.
<!-- note:end t-077 -->

## t-079 — Nest Art settings and wire default private video format

<!-- note:begin t-079 -->
Direct owner follow-up Dec 29 PT requested nested 3D and video settings. Existing private video workflow permits the two vetted WAN startup formats.

Exact Kind Robots 5c4f77055f6a7554f2c716cc3eb91127978b13ab nests Image, 3D and Video without a fake mesh control. Actual Vue and Pinia settings and private clip fixture passed at 390 and 1440: WebP saved and reached a synthetic queued request, a deliberate WebM override defeated late defaults, image still worked. Seven focused contracts plus the existing texting regressions passed. No real requests, jobs, live deployment, or host changes. t-080 separately tracks missing authorized mesh admission and capability wiring.

Kind Robots #8045 merged as 2bac89061d16dac565ed21ae40c97ddf968660d1 after all required hosted checks. Real desktop/mobile fixtures verified nested controls and preference reaching the exact intercepted private WebP request, a deliberate WebM override, and image/text regressions. t-080 alone tracks the missing confirmed 3D model path. No real job submission, host change, or verified deployment.
<!-- note:end t-079 -->

## t-080 — Add confirmed 3D references and supported mesh models to Messages

<!-- note:begin t-080 -->
The existing mesh route has no Messages or confirmed browser caller and requires admin, an authorized reference by ID, and lease-aware admission. Separate from video so it cannot silently ship a dead checkpoint dropdown.

Kind Robots 75432c6c90a8279f2141710d86eb87089ec32e6e connects the direct administrator Messages 3D section to authorized own stills and existing shared versioned mesh admission. Existing private completion and fresh relay preflight gate the model list; saved defaults and explicit overrides remain independent of confirmation. Browser fixtures passed 390 and 1440 through closed and waiting, owned preview, expiry and denial handling, explicit review/confirmation, and idempotent retry. Thirteen targeted mesh/art tests and the relay registry verifier passed; no actual generation, config, or live verification.

Reviewer 2026-12-31 PT: Kind Robots #8046 merged 2026-12-30T08:32:23Z with latest-head
Contract verifiers, TypeScript, Prettier, verify and GitGuardian green. Messages Art
settings 3D section, owned-reference confirmation, capability-gated profiles, saved
default/override and synthetic denial tests match t-080 acceptance. Re-ran
tests/chatMeshPreferences.test.ts: 3 passed. Live generation was not required by the
written acceptance.
<!-- note:end t-080 -->

## t-078 — Attach images and files privately in Serendipity Messages

<!-- note:begin t-078 -->
Direct owner request Dec 29 PT. The independent image slice can land before generic files.

Partial: Kind Robots worker/serendipity-t078-message-pictures-88e8 exact 49f15ac8e43adba479f3e9f7505a8104a7182ede adds local picture picker, preview/remove and optional caption, then reuses the private ChatMessagePicture with the existing Admin and ready local vision model gates. Real Messages at 390px and 1440px passed picker, preview/removal, MIME and size feedback, attachment-only/caption sends, page reopen and account switch. Actual HTTP route fixtures with synthetic data and real sharp verified authentication/thread ownership, Admin and maturity gates, malformed payload, no model, successful owner-only read; streaming body HTTP tests passed. Generic files still need a separate reviewed storage/schema plan; do not close t-078 after this PR. No host or production changes.

Partial slice: Kind Robots #8043 merged at 1ceeeda832ec65e2ee1b0582356bc596986a184c; exact reviewed head 49f15ac8e43adba479f3e9f7505a8104a7182ede passed all hosted checks, actual 390px/1440px Messages fixture and synthetic owner-only HTTP/sharp checks. This adds private image attachment preview/remove, caption or picture-only send, reopening and existing local vision gates with no production edits. Generic PDF/TXT/Markdown storage remains separately gated on explicit approval of schema draft #8044 and later runtime tests; do not apply its migration or advance analysis tasks.

Partial image enablement slice. Kind Robots worker/serendipity-t078-dot-vision-menu-my9xx7dx exact 2602c3d995b11cb500267cb030ce69f725576094 adds reviewed local Qwen3-VL 2B and 4B alongside existing 8B. Parser verified against both official manifests, including projector layers, with two focused picker/readiness tests. No weights downloaded, no jobs or server settings changed, and document migration remains separate and gated.

Partial image enablement merged at 9ae406c197e260d4181f5f8bcf0540202136580d. Reviewed Qwen3-VL 2B and 4B are selectable alongside 8B, with existing download confirmation and a served-only Messages gate. Both official manifests and focused tests verified; all relevant hosted checks passed. No model pull or live settings changes. Generic document schema PR #8044 remains separately gated.

Silas chose the private kindrobots folder for PDF, TXT and Markdown files on 2027-01-01
(over the database), so the #8044 table now records where a file is instead of holding
its bytes. Kind Robots #8098 merged at 075547480dae37f1b08a93d07feda770d11f029f from
checked head 3076d0bd3beef9914b23d8e2fc3c7e1c77850b75. Same Attach button as pictures,
one file per text, 25 MB a file, administrator sends, only the thread's owner downloads,
and deleting the text, chat or account deletes the file. Files are at
PRIVATE_PATH/serendipity-files/vault; the folder name keeps them out of the ops/home-
server folder reader. No model gets a name or contents (reading stays in t-071). Real
routes passed on a scratch database with made-up files: wrong owner, wrong chat, signed
out, Family, bad types, size limit, resend, folder missing and all three deletes; the
signed-in Messages window was seen at 390 and 1280 px. Not seen: the live site signed in
or Alexandria's real folder. Leftover: the unused nullable ChatMessageAttachment.bytes
column can be dropped later. This completes t-078; t-070 and t-071 stay open.
<!-- note:end t-078 -->
