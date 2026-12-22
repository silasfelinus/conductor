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

## In-Holodeck walkthrough, 2026-12-19 PT

Owner asked for a guided way to try the built features from inside the
Holodeck, with each answer recorded as it is given. Holodeck #238 and
Kind Robots #7712 add an owner-only Walkthrough on the creator tablet and the
flat page: 25 steps covering the sisters and their wardrobe, the shared media
library, the PC screen, Serendipity's page following the step, a typed and
spoken reply, turn timing, conversation mode, both voices, lip sync and mouth
art, the Media panel, video, and the Operations tiles (God Button preview
only). See the Holodeck repository's docs/serendipity-walkthrough.md.

Reading results: `GET /api/holodeck/walkthrough/report` with an admin
credential, or the issue labelled `project:serendipity` that the owner files
from the walkthrough's Results page. Treat a Problem row as a reported defect.
A Works row confirms that one step; it does not replace the physical checks
above. Not in the walkthrough: the PowerShell speech benchmark, lip-sync timing
receipts, the Windows microphone app and the dedicated-conversation handoff.
Untested on a headset, a live database and the real host as of this note.

### Owner's results, 2026-12-20 and 21 PT (kind_robots#7733)

Quest headset, Holodeck builds fabe4dc and 63ad008. 11 worked, 12 had a
problem, 2 skipped. A Works row confirms that step on that build only.

- **Worked:** signed in and in the room; Serendipity and Sabrina in the hall;
  dressing each; saved looks after a reload; Style opens Looks; music from the
  Library; the PC screen; the page following the walkthrough; the inbox tile.
- **Skipped:** queue a short video (t-057); God Button preview (t-048).

| Problem step | Cause | Fix |
| --- | --- | --- |
| Library lists every library | Inferred: that hour the owner reported only two 3D models and none of Eidoverse's | holodeck #246, #252 |
| Film and photo: photo did not show | Inferred: photos took 20-30 s to open, as the owner reported that day | holodeck #252, #256 |
| Ask Serendipity: no answer | Turn expired after 2 minutes; the GPU answers between pictures, about 13 minutes each; pausing art also stopped chat | kind_robots #7768 (1f1cb6c), holodeck #293 (0f414ef) |
| How fast: Resumed turn | Same | kind_robots #7768 (1f1cb6c) |
| Conversation mode | Inferred: "voice relay offline" and no replies | kind_robots #7734, kind_robots #7768 (1f1cb6c) |
| Serendipity's voice; Sabrina's voice; portrait moves | Inferred: no reply to hear, and no PC sound in the headset | kind_robots #7734, #7768; sound is holodeck t-096 |
| Mouth shapes | Unknown; no reason given | Panel now says where each drawing is; t-053 |
| Media panel: not configured; play and read | Address never set; Holodeck refused the page | kind_robots #7768 (1f1cb6c), holodeck #293 (0f414ef) |
| GitHub tile empty | Repository list never set | kind_robots #7768 (1f1cb6c) |

None of the fixes has been tried on the live site or a headset yet.
