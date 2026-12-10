# Serendipity Windows-first runtime audit (t-013)

Scope: private Windows microphone client and existing Ferngrotto PM2 voice
runtime; optional Echo playback only. Source evidence is from serendipity-voice
main at cbffa3ca92022645d9dfb94cb706563b6231b9f9. No live host access or
production changes were performed. Master issue kind_robots#7029.

## Existing implementation and cutover

| Source | Current behavior | Cutover |
| --- | --- | --- |
| src/voice-router.ts, handle-voice-request.ts | Prefix normalization, domain classification and safe-action policy; chat, character, dream, art, music, project, control | Preserve and regression-test; speech normalization is client-side, server validates canonical command |
| src/voice-bridge.ts, voice-response.ts | runVoiceRequest is the common entry, returns spokenText, transcriptText, command and confirmation state | Keep this entry and response contract; remove runAlexaEvent and person mapping from input |
| src/dev-web-server.ts | POST /api/handle, POST /api/alexa, command/message polling and bus snapshot; wildcard CORS, listen(port) without explicit loopback, unlimited request body, no local endpoint auth | t-014: loopback binding, authenticated local requests and reads, explicit origins, strict methods and size/time limits, disable inbound Alexa route |
| src/runtime-config.ts, identity.ts | Feature switches, service token, Alexa profile/default identity and signature configuration | Separate trusted server config from device auth; replace Alexa identity with an explicit authenticated local user binding; config diagnostics must redact secrets (never run old npm run config against real credentials) |
| src/relay-bus.ts | 200-entry bounded in-memory command/message buffers and cursors; resets on process restart | Keep ephemeral UI feed; add restart identity/cursor handling and do not treat this as durable Todo or idempotency storage |
| src/art-submit.ts, chat-submit.ts | Optional server-side KR service token enables actual art/chat; art supports conductor, queue and direct generation modes | Draft by default, prefer durable ArtJobs, require explicit authorized write, local text scheduling and no implicit paid fallback |
| src/project-work-status.ts | Project status read and draft Todo strings; no Todo write; old public endpoint assumptions | t-018/t-019: verify current authenticated API and projection shape, scope reads/writes to user and validate receipts |
| src/adapters/music-adapter.ts | Local library search, no player launch | Output adapter and explicit playback target; Echo is not a listener |
| ecosystem.config.cjs | serendipity-voice and serendipity-tunnel are two apps | One voice process; no tunnel in the new config |
| scripts/setup-windows*.ps1 | Installs dependencies, finds or installs Cloudflared, reloads both apps, saves entire PM2 list, registers PM2 Resurrect task | Reuse the existing host daemon and startup owner; don't create a second service or rewrite shared startup as a side effect |
| src/run-all-tests.ts | 13 imported suites covering config, identity, router, adapters, Alexa, relay, submit and bridge | Preserve non-Alexa regression coverage, replace input tests with local HTTP auth/limits/replay tests |

No evidence was collected about whether the old endpoints or tunnel are
currently running. Do not run the old setup or public tunnel command to find
out. Keep any existing running services untouched until a scoped cutover is
approved. Historical code remains in Git.

## Protocol contract for implementation

- Windows app runs in the interactive user session, not in the headless PM2
  daemon. Push-to-talk and opt-in local wake-word detection feed a transcript
  into a single normalized command: `Serendipity: <task>`. No audio upload by
  default. A missing/ambiguous command prompts clarification, not dispatch.
- Runtime listens on 127.0.0.1:4173 by default. No public tunnel or unauthenticated
  LAN interface. A future remote client requires an explicitly approved secure
  transport; never open a wildcard listener as a workaround.
- Preserve typed POST /api/handle and VoiceResponse shape. Version the local
  client contract; require application/json with bounded body (proposed 16 KiB),
  bounded command text (proposed 2,000 characters), request ID and authenticated
  device session. Reject malformed, missing-prefix, expired or reused request
  IDs before side effects. A retry with the same ID and same body returns the
  same receipt, not a second write; conflicting body is rejected. Bounded
  in-memory request tracking suffices for read/draft prototype only; real
  confirmed writes must use durable canonical idempotency in t-019.
- Use a dedicated local client credential, not KR service token; compare safely,
  fail closed if unconfigured, store client credential with Windows user-scoped
  protected storage. Bind device/session to an authenticated KR user; do not
  trust spoken identity or arbitrary userId fields. No administrator token in
  client, installer, logs or browser localStorage. Restrict polling/read and
  write access, validate Host and Origin, allow only explicitly configured
  browser origins, and never treat CORS alone as authorization.
- Server handles intent and returns spokenText plus transcript/receipt status.
  The client plays the result using selected local output, supports cancel and
  pauses wake detection while speaking. No private task details on a shared
  speaker without explicit selection. Optional Echo playback is t-023 and
  does not block local operation.
- Default adapters are read/draft only. Real writes need authorized scoped
  API, confirmation, stable idempotency and receipt. Never execute arbitrary
  shell or bypass a gate. No direct DB writes, public exposure or paid fallback.
  Local speech should use CPU-first recognition/TTS or the existing shared GPU
  lease if applicable; never start an independent GPU consumer.

## Ferngrotto topology and preflight

Conductor ops/home-server/ecosystem.config.js is the owner of existing art
processes, and the voice repository owns the voice runtime. The host's current
PM2_HOME and startup mechanism must be observed, not inferred from the old
voice installer. The existing service-readiness script targets a shared
C:\ProgramData\pm2\home service; the old voice setup assumes a per-user
.pm2. Do not start a competing daemon, register a duplicate logon task or run
pm2 save until the current owner is known.

Run the new read-only ops/home-server/serendipity-preflight.ps1 from the
interactive Ferngrotto session. It emits a JSON receipt with tool availability,
session class, expected PM2 PID file/process observations, saved-list presence,
port 4173 ownership/binding classification, audio endpoint counts and D: free
space. It neither starts PM2 nor reads its environment/dump contents, opens a
mic, changes tasks, or accesses tokens. PID files alone are not proof of PM2
ownership; corroborate with existing sanitized PM2 health monitoring. A missing
PID file is unknown, not proof a service is down. The old voice server may bind
all interfaces: a non-loopback listener is a cutover stop condition.

Host receipt: **not collected in this connector session**. Actual runtime,
microphone permissions, installed speech engines, audio routing, PM2 health and
Echo availability remain unverified. t-014 can be built and tested against
isolated fixtures without that host; t-021/t-022 require real host evidence.
