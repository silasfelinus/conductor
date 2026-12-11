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
