# Serendipity private playtest handoff

Owner-directed closure, 2026-12-12 PT. Development readiness only; no physical results, release approval, public exposure, or host changes claimed. Reopen for concrete defects.

## Landed evidence

- Voice installer #42 and scoped PM2/recovery #43; install/package checks passed in Windows CI.
- Voice #44 authenticated HTTP local text integration and #45 read-only runtime diagnostic passed Windows and Ubuntu CI.
- Kind Robots #7226 Family/Admin header controls and route checks passed; browser capture remains console-scoped and releases on navigation. Global shortcut opens the console.
- Text-generation roadmap is complete; actual GPU mixed-load receipt completed 12/12 text jobs, but the art queue was idle during the mixed window. Live simultaneous throughput remains unmeasured.

## Physical checks (all outstanding)

- [ ] Authorized Windows install, restart, logon recovery, single voice process, unchanged neighboring PM2 services; scoped rollback available. Use the private voice repository RUNTIME.md and versioned Windows CI artifact.
- [ ] Read-only preflight and runtime diagnostic; authorized local text configuration; confirm loopback and authentication, approved origin and no Alexa input.
- [ ] Native microphone, wake phrase, local STT, intent, receipt and spoken response; mute, false wake and no-command behavior.
- [ ] Local chat/status and Dream draft; confirmed private AI Todo receipt and art draft; invalid/unauthorized requests and retry deduplication.
- [ ] Family/Admin desktop setting, browser permission denial, native/browser and browser-tab contention, pause/release, lease expiry, offline recovery and runtime restart.
- [ ] Optional explicit output-device trial; never required for the core assistant.

Record sanitized pass/fail receipts only, not credentials, ambient audio or private transcripts. No new production changes or deployment authorization follows from roadmap closure.

## Commissioning observations, 2026-12-13 PT

Owner supplied terminal and cockpit receipts: all seven PM2 services online,
runtime diagnostic 12/12 passed (no inference or microphone tested), canonical
kindrobots.org API accepted TextJobs 28 and 29, Ollama exposed five installed
models, scheduler flag restored and relay logged activation. The disabled
PM2 Resurrect task was repaired, enabled, and manually executed at 14:35 PT
with exit code 0; actual reboot recovery is still untested. Later queue
screenshot shows zero pending/claimed, 24 done, three failed and no recent
text worker; do not infer successful inference from scheduler startup.
One-second scheduler poll PR conductor#8821 merged, host install unverified.
Owner requested dedicated conversation mode, character/voice selectors,
presets and local ComfyUI voice generation including reusable character
voice resources and optional actual audio LoRA. Reopened tasks t-024–t-030.
Target <3 s to first spoken response; not measured or guaranteed.
