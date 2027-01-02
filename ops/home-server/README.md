# Home Server Supervision — ComfyUI auto-restart

Keeps the art backend on Silas's Windows box alive without hand-launching
`.bat` files: crash → auto-restart, reboot → auto-start, plus an optional
health watchdog. Uses **pm2**, which runs fine on Windows.

> **A1111 / Forge was removed 2026-08-29.** It had not been used in a long
> time, and its pm2 entry meant `pm2 restart ecosystem.config.js` silently
> started it and held VRAM that ComfyUI wanted. ComfyUI is the only engine this
> box runs. If you find an `sd-webui` process still registered from an older
> `pm2 save`, clear it with `pm2 delete sd-webui && pm2 save`.

Files in this folder:

| File | What it is |
|---|---|
| `ecosystem.config.js` | pm2 process definitions for `comfyui` (plus opt-in `kr-relay`, `kr-download`, `kr-folders` and `kr-lora-train`) |
| `healthcheck.ps1` | optional watchdog — probes the HTTP health endpoints and `pm2 restart`s a hung process |
| `restore-shares.ps1` | logon-time repair for **this box's** SMB drive letters after *it* reboots (healthcheck covers the NAS going away while this box stays up) |
| `preflight.ps1` | read-only "if I reboot now, does it all come back?" check — verifies the **saved** state (persistent mappings, `dump.pm2` and its env), not just the running state |
| `relay_agent.py` | pull-based bridge: claims ArtJobs from kind_robots and drives local ComfyUI (enable after art-generator-connect/t-010 deploys) |
| `relay_download_agent.py` | pull-based model downloader: claims queued LoRA/checkpoint downloads, fetches them onto the engine dirs, and catalogs them as Resources (the `kr-download` app) |
| `relay_model_install.py` | the downloader's lane for finished 3D models: puts a GLB in Holodeck's 3D assets, see `MODEL-INSTALLS.md` |
| `folder_agent.py` | Serendipity's hands on the files here and on Alexandria (the `kr-folders` app): she reads every drive and the `pc` and `personal` shares, single folders he opens in `appdata`, and changes or runs things only in folders with full access. Names listed as digests in `files_index.py` are kept away from her everywhere. `folder_agent.py setup` starts it, `status` says what she reaches and how far the map is. It starts itself again when a pull brings new code |
| `files_index.py` | the map of the drives that `folder_agent.py` searches, kept in `%LOCALAPPDATA%\KindRobots`. Reads Word, Excel, PowerPoint, e-book and text files, and PDFs once `pypdf` is installed |
| `files_change.py` | the changes and programs, with what was there before kept for 30 days in `.kindrobots-kept` on the same drive |
| `lora_train_agent.py` | pull-based LoRA trainer for Admin > LoRA Studio: claims queued trainings, pauses the art queue while it holds the card, trains with kohya sd-scripts, registers the LoRA and resumes the queue (the opt-in `kr-lora-train` app) |
| `watch-comfy-spawn.ps1` | diagnostic: records which process launches a second ComfyUI, captured while the spawner is still alive |
| `watch-window-spawn.ps1` | diagnostic: records which process opens each new console window on the desktop (the "cmd popups" triage), with parent chain and redacted command lines |
| `start-engines.bat` | double-click launcher: starts both engines (no-op if running) and attaches the live log stream — the old bats' echo, without owning the processes |
| `container_log_triage.py` (now in **kind_robots** `scripts/`, deployed to `/mnt/user/appdata/kind_robots/scripts/`) | daily Unraid User Script: reads every container's logs, collapses them to signatures, reports only what is new, spiking, or newly silent, and commits the digest into this repo in the same run — no pm2 entry, this box is not ferngrotto (see `CONTAINER-LOG-TRIAGE.md`) |

---

## Why not just keep using the .bat files?

You can — pm2 *can* supervise a `.bat` — but it's the worse option:

- pm2 monitors the `cmd.exe` wrapper, not Python. If Python crashes and the
  bat lingers (or has a `pause`), pm2 thinks everything is fine and never restarts.
- A bat that ends in `pause` blocks unattended restarts entirely.

The fix is to point pm2 at **the same Python command the bat runs**, so pm2
watches the real process. The ecosystem file does exactly that; you only need
to fill in your install paths. (A bat-wrapper fallback is documented at the
bottom if you'd rather not unpack a bat.)

## One-time setup (PowerShell, as your normal user)

```powershell
# 1. Install pm2 (needs Node.js; you already have it for kind_robots)
npm install -g pm2

# 2. Verify COMFY_DIR at the top of ecosystem.config.js
#    (pre-filled from startcomfyfast.bat, 2026-07-05: D:\comfy\comfy-fast)

# 3. Stop any copies still running from the old bats, then start under pm2
cd <this folder>   # wherever you checked out conductor/ops/home-server
pm2 start ecosystem.config.js

# 4. Verify
pm2 status          # comfyui should say "online"
pm2 logs comfyui    # watch ComfyUI boot; Ctrl+C to detach
curl http://127.0.0.1:8188/system_stats       # ComfyUI health

# 5. Freeze the process list so pm2 can restore it
pm2 save
```

### Start on boot

Two options, pick one:

**Option A — pm2 as a real Windows service (recommended for a server):**
survives reboot with no login. Uses [`pm2-installer`](https://github.com/jessety/pm2-installer):

```powershell
# In an *admin* PowerShell:
git clone https://github.com/jessety/pm2-installer
cd pm2-installer
npm run configure
npm run setup
# then, back as your user: pm2 save  (the service resurrects the saved list)
```

**Option B — start at logon (RECOMMENDED — simplest, fine if the box gets logged into):**

```powershell
npm install -g pm2-windows-startup
pm2-startup install
pm2 save
```

> Field note (2026-07-05): Option A's `npm run setup` looped "Stopped…" on
> Silas-PC — pm2-installer's service fails to start unless `npm run configure`
> ran first (it unifies `PM2_HOME` at `C:\ProgramData\pm2\home` for the service
> AND your shell; otherwise the service resurrects from an empty home while
> your `pm2 save` wrote to your user profile → reboot brings up nothing).
> To back out a half-installed service: `cd pm2-installer; npm run deconfigure;
> npm run remove`, then use Option B. Tradeoff: Option B starts apps at
> *logon*, not boot — a machine idling at the login screen runs nothing.

### Gotcha: WSL pm2 ≠ Windows pm2

There are two pm2 worlds on this box and they don't see each other. A shell
prompt like `silasfelinus@Silas-PC:/mnt/d/...$` means WSL — its pm2 daemon
(`/home/<user>/.pm2`) has its own empty process list, and `pm2 status` there
will happily show a blank table while the Windows engines are running fine.
The engines are Windows apps: **always run pm2 commands for them from
PowerShell/cmd**, and if a fresh Windows daemon comes up empty after a
reboot, `pm2 resurrect` restores the last `pm2 save`d list. (`pm2 kill` in
WSL cleans up an accidentally spawned Linux daemon; harmless either way.)

### Optional: health watchdog

pm2 restarts a process that *exits*, but not one that hangs (e.g. CUDA wedge
where the process is alive but the API stops answering). `healthcheck.ps1`
covers that gap. Register it in Task Scheduler to run every 5 minutes —
**through `healthcheck-hidden.vbs`, not `powershell.exe` directly**:

```powershell
schtasks /Create /SC MINUTE /MO 5 /TN "AI-Backends-Healthcheck" `
  /TR "wscript.exe \"C:\path\to\conductor\ops\home-server\healthcheck-hidden.vbs\""
```

`wscript.exe` is a GUI-subsystem host and the wrapper calls `shell.Run(..., 0,
True)`, which asks for a hidden window. Prefer it over pointing the task at
`powershell.exe` directly — but **do not expect it to hide anything.**

> **MEASURED 2026-09-19, and it does NOT hide the console.** An earlier version
> of this section claimed the wrapper hides PowerShell and every child it shells
> out to. That is false on this box, and it was written without being tested.
> `watch-window-spawn.ps1` over 15 minutes caught all three ticks of a task
> registered to the wrapper, each opening **two** visible consoles in session 1:
>
> ```
> 15:16:03  POPUP  owner: powershell.exe -NoProfile ... -File healthcheck.ps1
>                  parent: wscript.exe healthcheck-hidden.vbs
>                  parent: svchost.exe -k netsvcs -p -s Schedule
> 15:16:06  POPUP  owner: powershell.exe -Version 5.1 -s -NoLogo -NoProfile
>                  parent: powershell.exe ... healthcheck.ps1
> ```
>
> The second is the `Start-Job` child that bounds `pm2 jlist` (conductor/t-177).
> The first is the watchdog's own console, which the wrapper was supposed to
> hide and does not.
>
> **The default terminal application was ruled out**, not assumed. Windows
> Terminal ignores `SW_HIDE`, so it was the leading suspect; Silas set
> Settings > System > For developers > Terminal to "Windows Console Host" and
> the trace above was captured AFTER that change. Same two popups per tick.
>
> What DOES make a window impossible is session 0 — the same trace caught
> `conhost.exe pid 6728 in session 0 - session 0, not visible`. See the logon-type
> note below, including why that is not a free win here.

If you already registered the direct-PowerShell form, repoint it in place rather
than deleting and recreating (that keeps the schedule and run history):

```powershell
schtasks /Change /TN "AI-Backends-Healthcheck" `
  /TR "wscript.exe \"C:\path\to\conductor\ops\home-server\healthcheck-hidden.vbs\""
```

Do **not** "fix" the popup by switching the task to *Run whether user is logged
on or not* without checking the log afterwards. That does make windows
structurally impossible (session 0 has no desktop), but pm2's daemon is
**per-user**, and a task running under an account that does not own the daemon
gets an empty `pm2 jlist` and logs `WATCHDOG BLIND` while ComfyUI dies
unattended — the 2026-08-27 incident, recorded under "Why you cannot just have a
service fix this for you" below. If you do change the logon type, keep `/RU` on
the *same* user and confirm the next tick still lists the apps:

```powershell
Get-Content logs\healthcheck.log -Tail 5
```

A line reading `tick as <you> - pm2 apps: comfyui, ...` means it still sees the
daemon. `pm2 apps: NONE VISIBLE` means it does not, and the popup fix has
silently cost you the watchdog.

**The watchdog never runs `pm2 jlist` (2026-12-25).** Every pm2 command starts a
new PM2 daemon when it cannot reach the running one, and a daemon started from
an administrator window refuses this task (`EPERM`). Each 5-minute tick could
then leave another daemon behind; about 60 had piled up on 2026-12-22. Reproduced
with PM2 7.1.4: two ticks of the old script against an unreachable daemon went
from one daemon to three, and the new script stayed at one. `pm2-read.js` talks
to the existing daemon's socket, prints the same safe projection, and exits 3 (no
daemon), 4 (refused) or 5 (no answer) without starting anything. Any script that
runs by itself must use it, and must not run another pm2 command after it fails.
Refused connections on Windows itself were not reproduced here.

ComfyUI can miss both HTTP probes while processing work. If PM2's own
process still owns the port and its CPU or read/write counters advance during
the probes, the watchdog logs `BUSY` and leaves it alone. A listening process
without observed activity gets one more watchdog tick before a restart.
A continuous 30-minute HTTP blackout still triggers recovery even if the
process is active. A successful HTTP response clears that history. The
separate startup limits for an engine that has not opened the port are unchanged.

### Email alerts on restart

The watchdog can email you when it has to restart a hung backend (and, more
importantly, when a restart *doesn't* bring it back). It reuses the same Brevo
transactional-email account as the daily digest — no new provider. Set these
once on the box, then open a **new** shell so `schtasks` picks them up:

```powershell
setx BREVO_API_KEY "your-brevo-key"
setx DIGEST_TO     "silasfelinus@gmail.com"     # or ALERT_TO to override
setx DIGEST_FROM   "ops@your-verified-sender"    # or ALERT_FROM; must be a Brevo-verified sender
# optional: setx ALERT_COOLDOWN_MINUTES "60"     # min gap between repeat emails per backend (default 60)
```

With no `BREVO_API_KEY` set the watchdog still restarts — it just won't email.
A per-backend cooldown (default 60 min, in `logs\alert-state.json`) keeps a
flapping process from emailing every 5-minute tick.

Two layers of coverage:

- **This watchdog** catches a *hung or crashed* ComfyUI/SD backend on a box
  that's still online, restarts it, and emails the outcome.
- **CI** (`auto-art-generate.yml`) catches the box being *entirely
  unreachable* — it probes `media.acrocatranch.com` each run and emails on the
  down↔up transition (a dead box can't email you itself). Those alerts use the
  repo's existing `BREVO_API_KEY` / `DIGEST_*` GitHub Actions secrets.

## Day-to-day commands

```powershell
pm2 status                  # what's running
pm2 restart comfyui         # bounce the render backend
pm2 stop all                # free the GPU (e.g. before gaming)
pm2 start all
pm2 logs comfyui --lines 200
```

> **`pm2 restart` never re-reads `ecosystem.config.js`.** It reuses the app
> definition pm2 already stored — including the `script` path — so a change to
> this file does NOT reach a running app, however many times you restart it and
> whether or not you pass the file and `--update-env`. Editing the config means:
> `pm2 delete <app>`, `pm2 start ecosystem.config.js`, `pm2 save`. A changed pm2
> **id** afterwards is the proof it took. This cost a full day on 2026-09-06 —
> see the port-8188 triage section below.

## What carried over from the old bats (and what deliberately didn't)

Checklist against `startcomfyfast.bat` / `webui-user.bat` (2026-07-05):

| Old bat behavior | In the pm2 kit? |
|---|---|
| ComfyUI: venv python, `--listen 127.0.0.1 --port 8188 --enable-cors-header` | ✅ verbatim in `ecosystem.config.js` |
| Forge: full `COMMANDLINE_ARGS` | ❌ **removed 2026-08-29** — the app was unused and its pm2 entry cost VRAM. |
| Tailscale Serve (`serve --bg` → 443 for comfy) | ⚠️ **not pm2-managed — it doesn't need to be.** `tailscale serve --bg` config persists in tailscaled across reboots. Run the two commands once (below), confirm with `tailscale serve status`, done. |
| `pause` at the end | ❌ dropped — it's what makes bats un-automatable. |

### Tailscale Serve (one-time)

```powershell
& "C:\Program Files\Tailscale\tailscale.exe" serve --bg http://127.0.0.1:8188
& "C:\Program Files\Tailscale\tailscale.exe" serve status   # verify the mapping
```

If the mapping already shows in `serve status` from your old bat runs, there's
nothing to do — the config is already persistent.

## The relay agent (kr-relay) — enable after t-010 deploys

### Coat Dance VACE pilots use the same kr-relay process

`kr-relay` (pm2 `relay_media_agent.py`) claims Coat Dance `video-restyle-vace`
ArtJobs through the normal `/api/art/queue/claim` pull loop. It is **not**
a separate service. The relay's one-slot queue serializes motion-control work
with existing image, audio, and video jobs.

On each capability refresh, it checks the actual ComfyUI `/object_info` for
native video nodes and `wan2.1_vace_1.3B_fp16.safetensors`, the WAN VAE and
UMT5 encoder, plus FFmpeg and the local ComfyUI input folder. The new claim
field `supportsVideoRestyle: true` is sent **only** if all requirements are
ready. If they are absent, the pilot stays PENDING without burning attempts,
and the kr-relay log explains which dependency is missing. A standard relay
cannot claim it.

The existing PM2 ecosystem derives `KR_VACE_INPUT_DIR` from `COMFY_DIR`
so no new token or sidecar worker needs installing. The relay downloads the
privately stored original source via a claim-authorized URL, executes its native
65-frame Comfy VACE windows, splices the sample with FFmpeg, preserves the
source audio, and sends progress/result back to Kind Robots. Failed GPU jobs
are reported; source bytes remain untouched.

**Operational caveat:** changes to `conductor` GitHub do not automatically
prove that the Windows pm2 process has reloaded the new files. Verify the
actual relay build, Comfy inventory, and host log after normal agent
deployment. We have not installed models or restarted the Windows process
from a cloud-only GitHub session. Do not mark the pilot rendered until its
private MP4 is playable.

**Fast draft (optional).** Coat Dance projects set to *Render speed: Fast
draft* sample each window in 8 steps at cfg 1 with the CausVid distillation
LoRA, instead of 20 steps at cfg 6 — about a fifth of the GPU work per window.
It needs one 91 MB file, placed at the root of the local LoRA folder:

```
D:\comfy\comfy-fast\models\Lora\Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors
```

from `https://huggingface.co/Kijai/WanVideo_comfy/resolve/main/Wan21_CausVid_bidirect2_T2V_1_3B_lora_rank32.safetensors`.
Restart ComfyUI so its LoRA list includes it, then kr-relay. The relay sends
`supportsVideoRestyleFast: true` only while ComfyUI lists that exact filename.
Until then, Fast draft jobs wait PENDING and standard jobs are unaffected.
Strength (0.6) and steps (8) are starting points in `coat_dance_vace_worker.py`.
Judge them on a pilot before trusting a full film.



`relay_agent.py` closes the autonomous loop: it polls the kind_robots ArtJob
queue outward (claim → generate on localhost → upload via
`/api/art/save-generated` → complete). Pull model, so nothing dials into your
network and queued jobs simply wait whenever the box is down.

The queue endpoints are **live** (kind_robots PR #90, merged 2026-07-05). To
enable: uncomment the `kr-relay` block in `ecosystem.config.js`, set
`KR_RELAY_TOKEN` (your admin user's apiKey) and `KR_RELAY_USER_ID` (that
user's id), then `pm2 start ecosystem.config.js --only kr-relay && pm2 save`.
Needs any Python 3.9+ — stdlib only, no pip installs. Watch it with
`pm2 logs kr-relay`.

**Rotating that token:** run `.\Rotate-KrToken.ps1` from this folder. kr-relay and
kr-download read `KR_RELAY_TOKEN`, not `KR_API_TOKEN`, and a plain `pm2 restart`
keeps the old value (as does every reboot, via `pm2 resurrect`) — the 2026-09-20
rotation missed exactly this and the renderer sat dead for about half a day. The
script sets both names, restarts with `--update-env`, runs `pm2 save`, and never
prints the value.

## The download agent (kr-download)

`relay_download_agent.py` is the relay's companion for *models*. When you queue
a LoRA or checkpoint from the Discover browser (`/models` → Discover), the
server writes a `DownloadRequest` (PENDING). This agent polls
`/api/lora/download/claim`, downloads the file, drops it into the right engine
directory (LoRA → `Z:/ai/models/Lora`, checkpoint → `Z:/ai/models/Stable-diffusion`,
picked from the row's `resourceType`), catalogs it as a Resource via
`POST /api/resources`, then reports `.../complete` with the new `resourceId`.

Same pull model and stdlib-only footprint as the relay — it reuses
`relay_agent.py`'s `log`/`http_json`/token, so no new setup beyond the token
you already set for kr-relay. To enable:

```powershell
# KR_RELAY_TOKEN is already set (shared with kr-relay). For gated Civitai
# downloads, kr-download accepts either existing CIVITAI_TOKEN (scanner) or
# KR_CIVITAI_TOKEN. Reuse the existing secret; do not paste it into logs or code.
# Only if neither exists, configure a token before starting the worker:
pm2 start ecosystem.config.js --only kr-download
pm2 save
pm2 logs kr-download --lines 20   # expect: "download agent … polling …" idle loop
```

Override `KR_LORA_DIR` / `KR_CHECKPOINT_DIR` only if your engine loads models
from non-default paths. Like the relay, it runs whatever was on disk when pm2
started it — `git pull && pm2 restart kr-download` to update. A normal
`pm2 restart kr-download` reloads Python code but does not re-read changes to
`ecosystem.config.js`. If PM2 already contains `CIVITAI_TOKEN`, the updated
script needs only a pull and restart. Use the Downloads tab to retry previously
failed 401 requests afterward.

### Updating a running relay (e.g. the 2026-07-10 Hair Studio upgrade)

The agent runs whatever `relay_agent.py` was on disk when pm2 started it —
it does not hot-reload. After pulling a conductor update:

```powershell
cd D:\code\conductor   # or wherever the checkout lives
git pull
pm2 restart kr-relay
pm2 logs kr-relay --lines 20   # expect: "claim got 404/None — waiting" idle loop
```

Why the 2026-07-10 update matters: Hair Studio (kind_robots `/stylist`)
enqueues image-to-image Kontext jobs whose payload carries
`images: [{name, imageData}]`. The updated agent uploads those to ComfyUI's
input folder before posting the workflow AND declares
`supportsInputImages: true` when claiming — kind_robots only hands image
jobs to agents that declare it, so a stale agent leaves them waiting
instead of failing them. Verify end-to-end by running a styling in
`/stylist` and watching `pm2 logs kr-relay` for
`uploaded input image kr_kontext_queue_...` followed by the save-generated
upload line.

### Triage: a Hair Studio job enqueues but never completes (2026-07-10 incident)

Observed on the first live test: the job appeared as an ArtJob and sat
there. The /stylist job tile shows which case you're in:

| Tile says | Meaning | Fix |
| --- | --- | --- |
| `queued` (never flips) | No capable agent is claiming. The relay is offline, OR it's running a pre-handshake script (pulled before conductor PR #326 merged) — capable or not, it isn't *declaring* `supportsInputImages`, so kind_robots skips it. | `git pull` (must include #326), `pm2 restart kr-relay`. The stalled job is still PENDING and completes on its own within ~10s of the new agent starting. |
| `rendering` then `failed` | An agent claimed it and the workflow errored. | `pm2 logs kr-relay` has the ComfyUI error (missing model/custom node, upload failure). The tile's Retry re-enqueues. |
| `failed` with a mana/auth message | Enqueue-side problem, nothing to do with the relay. | Check the signed-in user's mana balance / session. |

Timeline of the incident: kind_robots #141 (claim guard) merged 08:47,
conductor #326 (agent declares the capability) merged 08:53 — a relay
pulled/restarted between the two knows *how* to handle image jobs but never
*receives* them. One more pull + restart resolves it.

**Future option — local fast path:** the engines, kind_robots, and conductor
checkouts all live on the same physical drive, so the relay could someday
write finished images straight into the local kind_robots
`public/images/{...}` folder (and just POST the DB record) instead of
round-tripping base64 through the API. Skipped for now — the API path is
simpler and works from anywhere — but the option is recorded in
art-generator-connect/t-012's note if generation volume ever makes it worth it.

### Triage: every render fails and the errors blame the model files (2026-08-25 incident)

Symptom, in the order it actually appeared over ~15 hours — all three are **one
broken `Z:` mount**, and none of them is a prompt problem:

1. `ComfyUI POST /prompt failed ... [WinError 1117] The request could not be
   performed because of an I/O device error: 'Z:\ai\models\unet'`. Raised from
   `folder_paths.get_filename_list()` inside `INPUT_TYPES()`, which enumerates
   the models the box *has* — it runs before ComfyUI looks at anything in the
   submitted graph. WinError 1117 is `ERROR_IO_DEVICE`: the connection object
   exists and its transport is dead.
2. `ComfyUI has no matching file for: CLIPLoader.clip_name='qwen3vl_4b_fp8_scaled
   .safetensors'` for models that are registered and were rendering an hour
   earlier. `folder_paths` re-enumerated a half-readable share and cached a short
   list. The relay now prints how many files ComfyUI listed for that input —
   a name missing from a healthy list is a misnaming; the same name missing from
   a list that has shrunk is a lost mount.
3. `dir Z:\ai\models\unet` → `The system cannot find the path specified`
   (`ERROR_PATH_NOT_FOUND`), i.e. the mapping is simply gone.

**Diagnose in this order:**

```
net use                      REM what is Z: mapped to, and is it "Disconnected"?
dir Z:\                      REM does the root list at all? is `ai\` under it?
dir \\alexandria\<share>\ai\models\unet   REM does the UNC path work when Z: doesn't?
```

If the UNC path works and `Z:` doesn't, that is the whole bug.

**Why it recurs: a mapped drive letter belongs to one Windows logon session.**
A pm2 service, an elevated shell, and your desktop shell can each see a
different `Z:` — or none. That is exactly the split above: ComfyUI held a dead
handle while an interactive `dir` said the path did not exist. Re-running
`net use Z: ...` in your own shell does not fix what the service sees.

**The durable fix is to stop using the letter.** Every model path in
`ecosystem.config.js` derives from `KR_SHARE_ROOT` (default `Z:`), so:

```
setx KR_SHARE_ROOT "//alexandria/<share>"
```

then open a **new** shell (setx only affects new processes) and
`pm2 restart ecosystem.config.js --update-env`. Override `KR_MODEL_ROOT`
instead if the models and the media share live in different places.

ComfyUI's own model paths are **not** in this repo — they are in
`extra_model_paths.yaml` under `D:\comfy\comfy-fast`. Point that at the UNC
path too, and restart ComfyUI so `folder_paths` rebuilds its cached filename
lists; a restart is required either way, because those caches survive the mount
coming back.

### The 2026-08-26 recurrence, and the guard that now stops it

Same root cause, one day later, with a new consequence. alexandria was rebooted
several times while replacing a failed array disk. Each reboot dropped all four
of Silas-PC's SMB mappings:

```
Unavailable  Z:  \\192.168.7.172\pc
```

kr-relay kept polling, kept claiming, and every job died at
`node 3 (CLIPTextEncode): hostbuf_file_reader_read failed` — a *read* failure,
not a not-found: ComfyUI resolved the path from `folder_paths`' cached filename
list and then could not pull bytes through a dead session. **PENDING drained
straight into FAILED at ~5 jobs/min** (7 → 71 in fifteen minutes) while every
health signal stayed green: relay heartbeat checking in, `/system_stats`
answering, `pm2 status` all `online`.

Two guards now exist, both on by default:

**1. The relay will not claim what the box cannot render.** `KR_SHARE_PROBE_PATH`
(defaulted to `KR_MODEL_ROOT` in `ecosystem.config.js`) is read as a directory
before each claim, cached for `KR_SHARE_PROBE_SECONDS` (30). While it fails, the
relay logs once and idles instead of burning the queue:

```
⚠ model share Z:/ai/models is unreachable (OSError: ...) - NOT claiming jobs
  until it returns. Renders would fail on model load and burn their retry
  budget. Check the mount on this box (net use), not the queue.
```

It is a `scandir`, not an `isdir`: a stale SMB handle can satisfy `isdir()` and
still fail every read, which is precisely the 2026-08-25 split above. Unset
`KR_SHARE_PROBE_PATH` to disable the gate entirely.

**2. The LoRA import watcher survives a dead share.** It used to call
`os.makedirs(LORA_IMPORT_DIR)` *above* its poll loop, outside the `except` that
guards every cycle, so a share that was down at startup killed the thread:

```
FileNotFoundError: [WinError 67] The network name cannot be found: 'Z:/'
```

Python kills only that thread, so kr-relay carried on rendering with no importer
and nothing said so. The `makedirs` moved inside the guarded body, and the
thread now runs under a supervisor (`_supervised_lora_watch`) that logs and
restarts anything that escapes.

**Neither guard removes the need to restart ComfyUI once the mount is back.**
`folder_paths` caches its filename lists and does not re-enumerate just because
the share returned — the recovery log line says so on purpose. Order is: fix
the mount → `pm2 restart comfyui` → `pm2 start kr-relay`.

**The mount fix itself is still the `setx KR_SHARE_ROOT` UNC change above.** The
guards convert a NAS reboot from a silent backlog into a visible pause; they do
not stop the mapping from being lost.

**3. `healthcheck.ps1` closes the loop.** A share watchdog now runs *before* the
other two, because both misread a dead mount: the liveness probe sees ComfyUI
answering `/system_stats` with a 200 and is satisfied, and the render-failure
watchdog sees the failure spike and would restart ComfyUI straight back into the
unreadable share, repeatedly. It:

- probes `KR_SHARE_PROBE_PATH` by **enumerating** it (a stale SMB handle passes
  `Test-Path` and still fails every read)
- remaps the drive from `KR_SHARE_UNC` if configured, with stdin redirected from
  `NUL` so a missing credential fails fast instead of blocking a Task Scheduler
  run on an unanswerable username prompt
- **restarts ComfyUI when the share returns** — the step that matters, and the
  one a human kept forgetting
- suppresses the render watchdog's restart while the share is down, and says so
  in the spike email

Configure with:

```
setx KR_SHARE_PROBE_PATH "Z:\ai\models"
setx KR_SHARE_UNC        "\\192.168.7.172\pc"
cmdkey /add:192.168.7.172 /user:silasfelinus /pass
```

`KR_SHARE_UNC` is optional — leave it unset to detect and alert without touching
the mapping. The remap needs the credential in Credential Manager; without it
`net use` has nothing to authenticate with and the watchdog will alert rather
than silently fail.

Together with the relay's share gate the sequence becomes: NAS reboots → relay
stops claiming → healthcheck remaps and restarts ComfyUI → renders resume. No
human in the loop, and the queue is paused rather than consumed throughout.

**4. The watchdog can now tell you it is blind.** On 2026-08-27 ComfyUI was
dead — nothing listening on 8188 — while `\AI-Backends-Healthcheck` ran every
five minutes and exited 0 throughout. The per-target lookup was:

```powershell
$status = (& pm2 jlist | ConvertFrom-Json) | Where-Object { $_.name -eq $t.Name } ...
if (-not $status -or $status.status -ne 'online') { continue }
```

With `$ErrorActionPreference = 'SilentlyContinue'`, **a `pm2 jlist` that returns
nothing is indistinguishable from "the app is deliberately stopped."** The
`.vbs` launches PowerShell `-NonInteractive` under Task Scheduler, so if `pm2`
is not on that context's PATH — or the task runs as a different user than the
one owning the pm2 daemon, which is per-user — every target is skipped and the
script reports success. Same per-logon-session trap as the mapped drive letters,
one layer up.

Now: `pm2 jlist` is read **once** per tick, an empty result is treated as a
fault (logged, emailed once per cooldown, all checks skipped explicitly), and
every tick writes a heartbeat naming the user it ran as and the apps it could
see. A silent log previously could not answer "did the watchdog run?" — the
question that mattered. The log is trimmed to 4000 lines once it passes 8000.

If you get a `WATCHDOG BLIND` email, fix the task's *Run as* account to match
the pm2 daemon owner, or give the `.vbs` an absolute path to `pm2`.

### The 2026-08-29 recurrence: the *client* rebooted, not the NAS

"I rebooted ferngrotto and lost access to my network drives, again." Same
symptom, a different cause from 2026-08-25/26 — and worth separating, because
the fixes are different and the earlier ones don't cover this.

The two failures:

| | 2026-08-25/26 | 2026-08-29 |
|---|---|---|
| What rebooted | alexandria (the NAS) | ferngrotto (this box) |
| What was lost | the *sessions* behind live mappings | every mapping in every logon session, at once |
| Who notices first | ComfyUI, mid-render | you, opening Explorer |
| What covers it | `healthcheck.ps1` share watchdog, 5-min tick | `restore-shares.ps1`, at logon |

Three specific reasons the existing watchdog does not close the client-reboot
case, all of them structural rather than bugs:

1. **It may not be running yet.** A `schtasks /SC MINUTE` task created without
   `/RU` runs only while its creating user is logged on. A box sitting at the
   login screen after a reboot runs no watchdog at all — the same trap as pm2
   Option B starting at *logon* rather than boot.
2. **It repairs one letter.** `KR_SHARE_UNC` remaps whatever letter is in
   `KR_SHARE_PROBE_PATH`. There are four mappings on this box; a reboot takes
   all four, and the watchdog was only ever asked about the models one.
3. **It cannot repair a letter into your session anyway.** See below.

**Why you cannot just have a service fix this for you.** A mapped drive letter
belongs to one Windows logon session. Letters mapped by a task running as
SYSTEM, or as "run whether user is logged on or not", land in a session you are
not sitting in — your desktop still shows nothing, and pm2 running under your
account still sees nothing. This is the same per-session trap that produced the
two misreads already recorded here: a `net use` listing from Terminus showing
everything `Unavailable` while the console session was fine (2026-08-25), and
`pm2 jlist` returning an empty list under a Task Scheduler account that did not
own the daemon (2026-08-27). There is no configuration that makes one process
restore letters for everybody.

So the split is:

**The pipeline is *supposed* to be off drive letters — verify, do not assume.**
`extra_model_paths.yaml` and `ecosystem.config.js` both default to
`//192.168.7.172/pc`, and a UNC path has no logon session to lose. But
2026-08-29 caught the box still running on `Z:` regardless: ArtJob 10258 failed
with `[WinError 3] The system cannot find the path specified: 'Z:\'` at 09:50,
two days after this repo recorded the move as done. Documentation of an intended
state is not evidence of the deployed state. Check the running process, not this
file:

```powershell
pm2 logs kr-relay --lines 40 | findstr /i "share gate"
```

`share gate armed on //192.168.7.172/pc/ai/models` means it took. `armed on Z:`
means it did not. `share gate disabled` means `KR_SHARE_PROBE_PATH` is unset in
that process and the relay will claim jobs it cannot render, converting PENDING
into FAILED at the rate the queue feeds it.

**Why the change can silently not take: `pm2 resurrect` replays the environment
captured at the last `pm2 save`.** A `setx` performed after that save never
reaches the resurrected process, and every reboot faithfully restores the stale
env. That is the mechanism that kept this box on `Z:` for two days while the
config on disk said UNC. Applying it needs both halves:

```powershell
setx KR_SHARE_ROOT "//192.168.7.172/pc"
setx KR_SHARE_UNC  "\\192.168.7.172\pc"
# open a NEW shell -- setx only affects new processes
cd D:\code\Conductor\ops\home-server
pm2 restart ecosystem.config.js --update-env
pm2 save
```

Leave `KR_SHARE_PROBE_PATH` unset on purpose. Unset, the relay inherits the UNC
path from `KR_SHARE_ROOT` while `healthcheck.ps1` falls back to `Z:\ai\models`
and can still auto-remap via `KR_SHARE_UNC`. Setting it machine-wide collapses
both consumers onto one path and disables the remap.

Whichever path the pipeline is on, it needs the **credential**, and that is the
part to check first when the box comes back:

```powershell
cmdkey /list          # is there an entry for 192.168.7.172 at all?
```

A bad credential presents *identically* to a dead NAS — every path unreadable,
the host plainly up, `folder_paths` enumerating nothing. It has been wiped here
before (ai-art-academy/t-033, 2026-08-25: "`cmdkey /list` was empty and all four
alexandria mappings showed Unavailable"). Three traps, all hit on 2026-08-29:

1. **A listed credential is not a working credential.** `cmdkey /list` showed
   entries for both `192.168.7.172` and `alexandria`, and every share still
   answered `The user name or password is incorrect`. The entries were present
   with a stale password. Re-adding replaced it and the share read immediately.
   Treat "an entry exists" as telling you nothing; only a successful `dir` of
   the UNC path counts.
2. **You cannot fix this over SSH.** `cmdkey /add` from a network logon session
   fails with `CMDKEY: Credentials cannot be saved from this logon session` —
   Credential Manager refuses to write from one. A Termius/SSH shell also reads
   its own (empty) drive-letter table, which is how a `net use` listing showing
   everything `Unavailable` got misread as "the array is down" on 2026-08-25.
   Confirm where you are before believing anything: `echo %SESSIONNAME%` should
   say `Console` or `RDP-Tcp#N`. Do this work from the console.
3. **`cmdkey` is per-user**, so the account pm2 runs as needs its own entry. If
   the engines run under a different account than your desktop, adding it in
   your shell fixes Explorer and nothing else.

Errors do not agree with each other across shells, and only one of them is
honest. For the same broken share on the same box: cmd said `The user name or
password is incorrect` (true), PowerShell said `Cannot find path ... because it
does not exist` (misleading — the path exists, the session could not
authenticate to it), and ComfyUI reported `no matching file for` a model that
was registered and present. Believe the cmd error.

**The letters are for you**, and `restore-shares.ps1` restores them at logon:

```powershell
cd <this folder>
.\restore-shares.ps1 -Save     # once, while the mappings are healthy:
                               # snapshots letter -> UNC into shares.json (gitignored)
.\restore-shares.ps1 -Check    # report only: what is mapped, readable, credentialed
.\restore-shares.ps1           # restore anything missing or unreadable
```

Register it — **as your normal user, not elevated, not SYSTEM**, or it will map
letters into a session you are not in:

```powershell
schtasks /Create /SC ONLOGON /TN "Restore-SMB-Shares" /RL LIMITED `
  /TR "powershell -NoProfile -ExecutionPolicy Bypass -File \"C:\path\to\conductor\ops\home-server\restore-shares.ps1\""
```

It waits up to 90s for TCP 445 on each file server before touching anything (a
logon trigger fires while the NIC may still be negotiating), reports any host
missing a stored credential, remaps only what is actually unreadable — it
*enumerates* rather than trusting `Test-Path`, for the stale-handle reason
above — and restarts ComfyUI if it restored anything and can see the daemon,
because `folder_paths` caches its filename lists and will not re-enumerate just
because a share came back. Logs to `logs\restore-shares.log`.

`-Save` deliberately refuses to record a mapping it cannot read, so running it
during an outage cannot bake today's breakage into the config as if it were the
intent. Which means: run `-Save` once now, while things are working, or it has
nothing to restore from next time.

**`extra_model_paths.yaml` is now tracked** at `ops/home-server/extra_model_paths.yaml`
as a reference copy of what belongs at `D:\comfy\comfy-fast\extra_model_paths.yaml`.
It was audited 2026-08-26 against a full directory listing of the share: dead
paths removed, case-duplicates removed (SMB is case-insensitive, so `models/VAE`
and `models/vae` were the same directory scanned twice and listed twice), and
seven real directories added that had never been declared. Every declared path
is a directory scan across SMB on each `folder_paths` refresh, so the duplicates
were costing exactly the I/O that fails first when the mount degrades.

**Then requeue the backlog** from the conductor checkout:

```
python scripts/drain_failed_art_backlog.py --live
```

It renders a canary batch first and refuses to drain if the host is still
broken, so it is safe to run before you are sure the mount is fixed.

### Triage: two cmd windows pop up every 3-5 minutes (2026-09-19)

**Symptom.** Silas, 2026-09-19: *"I'm still getting two cmd popups about every
3-5 minutes."* Confirmed bursts at 05:26 and 05:36.

**RESOLVED 2026-09-19, and the popups were the small half of it.** Root cause
was a PowerShell **parse error** in `healthcheck.ps1`: three `Write-Log "$name: ..."`
lines in `Restart-Supervised`. PowerShell reads `$name:` as a scope- or
drive-qualified variable (the `$env:PATH` / `$script:foo` syntax), so it raised
`InvalidVariableReferenceWithDrive` and **refused to load the file at all**.

A parse error fails the whole script, not one line, so the consequences were
total and completely silent:

- The watchdog did nothing from **2026-09-08 00:36 until 2026-09-19** -- 11 days
  with ComfyUI unsupervised. Its log's last entry is a normal, *complete* run
  (through the `render watchdog:` line), so it does not read as a crash; it just
  stops.
- Every 5-minute trigger still fired and still launched. Task Scheduler recorded
  `action "wscript.exe" with return code 2147942401` -- that is
  `HRESULT_FROM_WIN32(1)`, i.e. plain exit code 1, which is what
  `powershell.exe -File` returns when the file will not parse.
- `LastTaskResult: 1` alongside a healthy `NextRunTime` and `NumberOfMissedRuns: 0`.
  The task looked perfectly scheduled the entire time.
- **The popups were this failing run.** Registered as `powershell.exe -File ...`
  under "Interactive only", each doomed 5-minute launch flashed a console on the
  desktop. They were the only outward sign the watchdog was dead.

Two guards were missing and now exist: `tests/test_powershell_variable_interpolation.py`
catches `$var:` in every `.ps1` here (the existing ASCII and brace-balance guards
could not -- the file was valid ASCII and perfectly balanced, it simply did not
parse), and the registration snippet above now points at the `.vbs` wrapper.

**The lesson worth keeping:** a silent log and a green-looking Task Scheduler
entry are compatible with a script that has never run. `LastTaskResult` and the
`Microsoft-Windows-TaskScheduler/Operational` event log are the fields that
tell the truth; the sections below were written before that was understood, and
are kept because the reasoning still applies when the cause is different.

**Start here — one command, no waiting.** The watchdog writes a timestamped
heartbeat line on *every* tick, so the cheapest possible test is whether the
bursts and the ticks are the same events:

```powershell
Get-Content logs\healthcheck.log -Tail 40 | Select-String "tick as"
```

Compare those timestamps against the times you saw windows. **If a tick lines up
with each burst, the watchdog is the source and you are done diagnosing** — go
to the fix below. Note that `schtasks /SC MINUTE /MO 5` anchors its cadence to
the minute the task was *created*, not to :00, so a genuine 5-minute tick
legitimately lands on times like 05:01/05:06/.../05:26. A burst at 05:26 is
consistent with the tick; it does not rule it out for not being on a multiple of
five.

If the ticks do **not** line up, the popups are something else — most likely
ComfyUI relaunching itself through the venv redirector, which is a separate open
question with its own instrument (`watch-comfy-spawn.ps1`). The redirector is
two processes, a stub plus the re-exec'd base interpreter, so it can also account
for windows arriving in pairs.

**Why two windows, not one.** Each tick can create several console processes, and
a console process whose parent has no console of its own gets a brand new,
visible one:

| Per tick | What it is |
|---|---|
| `powershell.exe` | the task itself, if registered as `/TR "powershell ... -File healthcheck.ps1"` |
| `powershell.exe` | the `Start-Job` child that bounds `pm2 jlist` (a second process, not a thread) |
| `cmd.exe` | `pm2` is `pm2.cmd`, a batch file, so every `pm2` call is a `cmd.exe` |
| `node.exe` | the `pm2-jlist-snapshot.js` projection |

**Fix.** Register the task through `healthcheck-hidden.vbs` rather than
`powershell.exe` — see "Optional: health watchdog" above for the exact
`schtasks /Change` command and the `WATCHDOG BLIND` caveat about *not* reaching
for "run whether user is logged on or not" instead. The wrapper hides the whole
tree in one place, because the children inherit the hidden console.

**If the windows persist after repointing the task**, the popups are coming from
the watchdog's *children* rather than from the task's own window, and the fix is
in `healthcheck.ps1` (give the `Start-Job`/`pm2.cmd`/`node.exe` calls an explicit
windowless launch). Prove it before changing the watchdog's process handling:
that code is bounded on purpose, and an unbounded rewrite of it wedged this
watchdog for days once already.

**RESOLVED 2026-09-21 (conductor/t-177).** Confirmed by process trace that
repointing the task alone does not stop the second popup: `Start-Job`'s
backing `powershell.exe -Version 5.1 -s -NoLogo -NoProfile` process opens its
own console regardless of the parent task's registration. `healthcheck.ps1`
no longer uses `Start-Job` for the pm2 read at all -- both the `pm2 jlist`
call and the `pm2-jlist-snapshot.js` call now go through a small
`Invoke-HiddenProcess` helper (`System.Diagnostics.Process` with
`CreateNoWindow = $true`, `UseShellExecute = $false`), keeping the same
bounded-timeout guarantee (`$pm2TimeoutSeconds`, still killed and disposed
rather than left to leak on a hang) without a second PowerShell process. A
`.cmd`/`.bat` target is routed through `cmd.exe /c` because `CreateProcess`
cannot launch a batch file directly; `CreateNoWindow` still applies to that
whole child chain, which is consistent with the trace only ever showing one
new console owned by the `Start-Job` child, not a separate one for `cmd.exe`
or `node.exe`. The first popup (the watchdog's own console, which the
wrapper claims to hide and does not) is unrelated and still open.

**Naming the culprit exactly**, when the log correlation above is not conclusive:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\watch-window-spawn.ps1 -Minutes 15
```

Run it **elevated**. It dumps the scheduled task's actual registration first
(which on its own resolves the common case), then records every new console
window with the full parent chain that owned it. It keys on `conhost.exe`
starts — on Windows 10/11 one new visible console is one new `conhost.exe`, so a
popup is not inferred, it is observed — and it reports `SessionID`, since only
session 1+ can put a window on the desktop. Command lines in its log are
redacted (AGENTS.md hard rule 15); it is still your call what you paste back.

### Triage: the ComfyUI console keeps reappearing, and art jobs fail (2026-09-02 incident)

**Symptom.** A `comfy-fast` console window recycles on the desktop every ~30
seconds, and the art queue drains into FAILED while the model share is
perfectly healthy. `pm2 logs comfyui` shows a full, normal-looking startup —
GPU detected, custom nodes loading, model paths added — that simply *ends*, and
then begins again.

**Cause.** A Python `UnicodeEncodeError` on a log line, taking the whole
interpreter with it:

```
UnicodeEncodeError: 'charmap' codec can't encode character '\u26a1'
  File "D:\comfy\comfy-fast\custom_nodes\comfyui-mnemic-nodes\__init__.py", line 102
  File "D:\comfy\comfy-fast\main.py", line 571, in <module>
```

Windows takes stdout's encoding from the locale codepage (cp1252) whenever
stdout is a pipe, and under pm2 it always is. A custom node printed a `⚡` from
its `__init__` and that raised. `load_custom_node()` *does* catch a failing
import — but it reports it with `logging.warning(traceback.format_exc())`, and
the traceback it formats contains the same un-encodable character, so the
handler raised too. That second raise escaped `init_extra_nodes()` and killed
`main.py` **before the Prompt Server ever bound 8188**. pm2 restarted it, and
around it went.

Two things make this nastier than it looks:

- The engine never binds its port, so the relay's claims have nowhere to land.
  Each one waits out `COMFY_RECOVERY_SECONDS` at `POST /prompt` and burns an
  attempt. Nothing is wrong with the queue or the share.
- Each crash comes ~26s in, which is under the comfyui app's `min_uptime`
  (30s), so pm2 scores every restart as unstable. At `max_restarts` (50) it
  stops trying and parks the app in `errored` — the recycling console you were
  using to notice the problem disappears, and the box goes quiet rather than
  green.

**Fix (already in `ecosystem.config.js`).** The comfyui app now sets
`PYTHONIOENCODING: 'utf-8'`, which kr-relay and kr-download have carried since
2026-08-13. ComfyUI needed it most and had it least: it is the process that
loads ~60 third-party custom nodes whose banner text nobody here controls.
Pull the checkout and reload:

```powershell
cd D:\code\Conductor
git pull
cd ops\home-server
pm2 restart ecosystem.config.js --only comfyui --update-env
pm2 save
```

Note the second `cd`: `ecosystem.config.js` lives in `ops\home-server`, not at
the repo root, and pm2 resolves that argument relative to the current directory.
Running it from the repo root fails to find the file (and a bare `pm2 restart
comfyui` "works" while silently keeping the old environment, which looks like
the fix not taking).

`pm2 restart comfyui` alone does **not** pick up a changed `env` block — a
bare app name reuses the environment the process was started with. Pass the
ecosystem file *and* `--update-env`. If you want to be certain (and a few
seconds of downtime is fine, which it is here):

```powershell
pm2 delete comfyui
pm2 start ecosystem.config.js --only comfyui
pm2 save
```

Confirm it took:

```powershell
pm2 env 3                          # the app id from `pm2 status`; dumps its real environment
pm2 status                         # comfyui's restart count should stop climbing
curl http://127.0.0.1:8188/system_stats
```

Use `pm2 env <id>`, **not** `pm2 describe`. `describe` prints a summary table
and does not include environment variables at all, so grepping it for
`PYTHONIOENCODING` returns nothing whether the variable is set or not — an
answer that looks like a diagnosis and is really just silence.

If a custom node later dies on a *file* read rather than a print, add
`PYTHONUTF8: '1'` to the same block — that also switches `open()`'s default
encoding, so it is the bigger hammer; `PYTHONIOENCODING` alone only covers
stdout/stderr.

**Guard.** kr-relay now runs an **engine gate** alongside the share gate: it
probes `/system_stats` (cached `KR_ENGINE_PROBE_SECONDS`, default 15s) and will
not claim a job while ComfyUI is not answering. Jobs stay PENDING through an
engine outage instead of burning their attempts against a port nothing is
listening on, and the block is logged once per transition rather than once per
poll. The relay had in fact been posting `COMFY ok:false` on every heartbeat
throughout this outage — it simply never consulted its own signal before
claiming. Set `KR_ENGINE_GATE=0` to restore the old always-claim behaviour.

**Then requeue the backlog**, exactly as for a share outage:

```
python scripts/drain_failed_art_backlog.py --live
```

### Triage: `Port 8188 is already in use` (2026-09-06 incident)

**Symptom.** `pm2 logs comfyui` shows a complete, healthy-looking startup —
custom nodes load, `Adding extra search path ...` scrolls past — and then, in
the `.err` stream:

```
[ERROR] Port 8188 is already in use on address 127.0.0.1. Please close the
        other application or use a different port with --port.
```

…followed a few seconds later by another full startup, and another. Every
signal *except* the pm2 restart counter says the box is fine, because it almost
is: something is listening on 8188 and answering `/system_stats` perfectly well.

**Cause.** Two ComfyUI processes, one port. ComfyUI logs that line and calls
`sys.exit` — there is no traceback, so the usual "read the FIRST exception"
advice finds nothing. Usual sources of the second copy:

- a stray engine from the old `startcomfyfast.bat`, double-clicked out of habit;
- a previous ComfyUI that outlived the pm2 daemon that started it (`pm2 kill`,
  a daemon restart, or the WSL/Windows pm2 split — see the gotcha above);
- a `pm2 restart` whose old process had not released the port yet, when the new
  one is already trying to bind.

Three things make it nastier than a plain crash:

- **The liveness probe stays green.** The squatter answers `/system_stats`, so
  the watchdog's HTTP check — and the relay's engine gate — see a healthy
  engine. Renders may keep working the whole time.
- **The engine that works is unsupervised.** pm2 is not watching the process
  that owns the port, so when it dies nothing restarts it.
- **It ends in `errored`.** Each attempt dies well inside `min_uptime` (30s), so
  pm2 counts every restart as unstable and gives up at `max_restarts` (50).

**What in that log is *not* the problem.** The same startup is full of louder
red herrings, all of them ComfyUI-Manager reaching for the network at boot:
`Cannot connect to comfyregistry`, `FETCH DATA from: ...custom-node-list.json`,
`[ComfyUI-Manager] Due to a network error, switching to local mode`, and the
tqdm bar crawling at ~6s/it (that is eight HTTP fetches each waiting out a
timeout). None of it stops ComfyUI. `cannot schedule new futures after shutdown`
is the *consequence* of the exit above — an in-flight Manager fetch landing on
an interpreter that is already on its way out — not a second fault.

**Diagnose.** Find out who actually owns the port, and whether it is the process
pm2 thinks it is running:

```powershell
netstat -ano | findstr :8188          # last column is the owning PID
tasklist /FI "PID eq <pid>"           # what it is
pm2 status                            # comfyui's own pid + restart count
```

`pm2 status`'s pid matching the netstat pid means the port is not your problem.
A *different* pid is the whole diagnosis.

**Fix.** Stop the squatter, then let pm2 own the port:

```powershell
taskkill /PID <pid> /F
pm2 restart ecosystem.config.js --only comfyui --update-env
pm2 save
```

Run this from `ops\home-server` (pm2 resolves the ecosystem path relative to the
current directory), and confirm with `curl http://127.0.0.1:8188/system_stats`
plus a `pm2 status` whose restart count has stopped climbing. If pm2 had already
parked the app in `errored`, `pm2 restart` still revives it — the counter resets
on a successful start.

**Where the orphan comes from — SOLVED, 2026-09-06.** pm2 was supervising the
venv *launcher stub*, not ComfyUI. Proven by the process tree:

```
6116   venv\Scripts\python.exe main.py ...     <- the stub, what pm2 held
16744  Python310\python.exe main.py ...        <- the real ComfyUI, its child
```

`venv\Scripts\python.exe` on Windows is a redirector: it re-execs the base
interpreter with the same arguments and sits there as its parent. pm2 killed
6116 on every stop and 16744 sailed on, holding port 8188, the `comfyui.db`
lock and the GPU. Every "immortal" process this section describes was that
child. `pm2 stop all` reported `[comfyui] OK` each time and left the engine
running.

**Why it survived every fix.** `ecosystem.config.js` has launched the BASE
interpreter (with `__PYVENV_LAUNCHER__`) since 2026-07-05 precisely to avoid
this. The running app predated that and never picked it up, because
**`pm2 restart` does not replace a stored `script` path** — not `pm2 restart
comfyui`, and not `pm2 restart ecosystem.config.js --only comfyui
--update-env` either, which updates the environment and nothing else. Every
restart re-launched the same stale definition. Only this re-reads the file:

```powershell
pm2 delete comfyui
pm2 start ecosystem.config.js        # from ops\home-server, or give the full path
pm2 save
```

A changed pm2 **id** (here 3 -> 4) is the tell that the definition was actually
replaced rather than reused.

**The banner is not a diagnostic — the command line is.** ComfyUI prints

```
** Python executable: D:/comfy/comfy-fast/venv/Scripts/python.exe
```

in BOTH arrangements: `__PYVENV_LAUNCHER__` makes the base interpreter report
the venv path too. Reading that line as evidence of how the process was started
is a dead end (it cost several rounds here). Ask the OS instead:

```powershell
Get-CimInstance Win32_Process |
  Where-Object { $_.Name -like 'python*' -and $_.CommandLine -like '*main.py*' } |
  Select-Object ProcessId, ParentProcessId, CommandLine | Format-List
```

Healthy is **exactly one** process, its command line naming `Python310\python.exe`,
its parent `node.exe`. A stub/child pair — or any command line naming
`venv\Scripts\python.exe` — means the definition is stale. Do not filter that
query on the string "comfy": pm2's real command line is
`C:\Users\...\Python310\python.exe main.py --listen ...` and contains no
"comfy" anywhere; the cwd is what makes it ComfyUI. A filter that requires it
finds nothing even while ComfyUI is running.

**Proof it is fixed.** `pm2 stop comfyui`, then `netstat -ano | findstr :8188`
prints no `LISTENING` line. (Rows in `TIME_WAIT` with PID `0` are spent
connections from kr-relay's 2-second poll; they own nothing and clear on their
own.) Before the fix, that same check returned a live LISTENING pid every time.

**This is the failure that looks like a haunted desktop.** pm2's copy boots ~60
custom nodes for ninety seconds, fails to bind, exits, and is restarted, over
and over - painting a fresh console onto the screen each time. Renders keep
working throughout, because the orphan serves them. From the desk it reads as
"ComfyUI keeps popping up a window after every image."

**Guard.** `healthcheck.ps1` now **kills the squatter and restarts the app**,
rather than only reporting it. Reporting left the box broken until somebody was
physically at it, which is not a recovery plan. Every one of these must hold
before anything is killed:

- pm2 is crash-looping on this app, or has given up on it (`errored`) - never on
  a healthy one;
- something owns the port and it is **not** the pid pm2 is supervising;
- that something's command line names **both** `main.py` **and** the ComfyUI
  install directory (`COMFY_DIR`, default `D:\comfy\comfy-fast`);
- the last reclaim was more than `COMFY_PORT_RECLAIM_COOLDOWN_MINUTES` (15) ago.

Anything else is logged as `REFUSING to reclaim` and left alone. Set
`COMFY_PORT_RECLAIM=0` for the old report-only behaviour.

It can end a render in progress. That costs one ArtJob, which the queue retries.
The alternative costs every job until someone gets home.

**If it keeps firing**, the orphan is being *created*, not merely surviving:
the pm2 daemon is going down. Check whether pm2 runs at logon rather than as a
service (see "Start on boot"), and re-run `pm2 save` from `ops\home-server` so a
resurrect restores the CURRENT ecosystem definition - a stale `dump.pm2` also
brings back the venv-python launcher, whose redirector spawns a visible console
that `windowsHide` cannot suppress.

### Triage: the SLOW crash loop that pm2 never gives up on (2026-09-20)

**Symptom.** Silas: *"something happens where it fails, then a second process
starts, and they fight for ports. it keeps happening, and we keep thinking
it's fixed."* Renders keep working the whole time.

**This is the same shape as the 09-02 and 09-06 entries above and it behaves
completely differently, because the crash is SLOW.** That one difference
disables both automatic recoveries, and it is the reason this recurrence
outlived every fix that came before it.

```
min_uptime:        30000   (30 seconds)
boot to the error: ~234 seconds
restart_time:      89
unstable_restarts: 2
```

ComfyUI lived nearly four minutes before failing, i.e. **8x over `min_uptime`**,
so pm2 scored all 89 restarts as *stable*. `unstable_restarts` stayed pinned at
2, `max_restarts` was never approached, and the app could not reach `errored`
— which is the terminal state `healthcheck.ps1` treats as its cue to reclaim
the port. **The loop was infinite by construction.** Every earlier incident
burned out at `max_restarts` and went quiet; this one simply never stopped.

Read `min_uptime` against a measured boot, not against a guess. The 09-02 entry
reasons from a 26-second crash and its conclusions do not transfer.

**Cause, in order.**

1. Something makes pm2 restart the engine.
2. The kill misses. `kill_timeout` was 15s; a process 200 seconds deep in a
   custom-node import does not die in 15, so pm2 gave up silently and started
   the replacement anyway. **One failed kill is all it takes.**
3. The survivor holds 8188, the `comfyui.db` lock and the GPU — and serves
   renders perfectly, so every external signal stays green.
4. Each replacement boots for four minutes, hits `Could not acquire lock on
   database` and `Port 8188 is already in use`, and exits. pm2 restarts it.
   Forever.

**Why the watchdog did not stop it, though it was running and correct.**
`Invoke-OrphanSweep` sat at the BOTTOM of the per-target loop, below four
branches that `continue`: crash-looping, errored, stopped, and any status that
is not `online`. **So it ran only when pm2 read `online` and the restart
counter was calm — never in the states that produce orphans.** From the log:

```
12:26:03  comfyui: CRASH LOOPING - restart count climbed 82->86
12:26:03  comfyui: nothing is listening on port 8188
12:31:06  comfyui: ORPHAN SWEEP - killing engine pid 20492
12:36:03  comfyui: pm2 status is 'waiting restart' - in transition
```

The 12:31 sweep fired by luck. 12:26 and 12:36 skipped it, and the loop ran on
for another 49 minutes. A second defect compounded it: the sweep opened with
`if (-not $expectedPid) { return }`, and pm2 reports pid 0 for the whole of
`waiting restart` — so it also stood down whenever it *was* reached in that
state, and the stale engine it declined to kill was the thing blocking pm2's
next start.

`Invoke-PortReclaim` is not a backstop for this either: it needs a live port
owner to act on, and at 12:26 it correctly found none because every copy was
mid-boot. Detecting `CRASH LOOPING` and then doing nothing is the observed
behaviour.

**Diagnose.** The import-times block at the tail of every boot is the fastest
read, and nothing else reports it:

```powershell
Select-String -Path logs\comfyui.err.log -Pattern 'seconds: .*custom_nodes' |
  Select-Object -Last 30
```

Then the two numbers that decide whether pm2 can ever give up:

```powershell
pm2 jlist | node pm2-jlist-snapshot.js | ConvertFrom-Json |
  Where-Object { $_.name -eq 'comfyui' } |
  Select-Object pid, @{n='status';e={$_.pm2_env.status}},
    @{n='restarts';e={$_.pm2_env.restart_time}},
    @{n='unstable';e={$_.pm2_env.unstable_restarts}}
```

Pipe through `pm2-jlist-snapshot.js`, not straight into `ConvertFrom-Json`:
PowerShell 5.1 is case-insensitive and throws on pm2's `username`/`USERNAME`
pair. **`restarts` climbing while `unstable` stands still is the whole
diagnosis** — it means pm2 considers every one of those starts a success and
will never stop.

**Recover.**

```powershell
cd D:\code\conductor\ops\home-server
pm2 stop comfyui
Get-CimInstance Win32_Process |
  Where-Object { $_.Name -like 'python*' -and $_.CommandLine -like '*main.py*' } |
  Select-Object ProcessId, @{n='Started';e={$_.CreationDate}}
# taskkill /PID <each survivor> /F
netstat -ano | findstr :8188        # must print no LISTENING line
pm2 delete comfyui
pm2 start ecosystem.config.js --only comfyui
pm2 save
```

A changed pm2 **id** is the tell that the definition was actually replaced
(here 5 -> 7, with the restart counter back at 0).

**Guards.** Three, all landed 2026-09-20:

- `ecosystem.config.js` now sizes `min_uptime` (300s), `max_restarts` (6) and
  `kill_timeout` (60s) against the measured boot. A doomed start scores
  unstable as it should and parks the app in ~25 minutes, where the `errored`
  branch reclaims the port instead of looping silently forever.
- `Invoke-OrphanSweep` runs **before** every branch that continues, exempting
  only a deliberate `pm2 stop`, and no longer stands down when pm2 owns no live
  engine — in that state every engine past the grace period is a previous
  generation by definition.
- `$orphanGraceMinutes` is 8, which must stay above a full boot or the sweep
  starts killing engines that are merely slow to start.
- `tests/test_healthcheck_orphan_sweep_ordering.py` locks the ordering, the
  pid-0 behaviour and all four numbers, because every one of them is a silent
  failure when wrong.

**Still open: the 234-second boot itself.**

```
201.7 seconds: D:\comfy\comfy-fast\custom_nodes\was-node-suite-comfyui
  4.2 seconds: comfyui-easy-use
  1.1 seconds: comfyui-manager
  ...everything else: 0.0-0.6 seconds
```

**One custom node is 86% of the boot.** A normal WAS Node Suite import is
5-20 seconds. It is the amplifier behind all of the above: it is what makes a
kill miss its timeout, what makes each doomed boot cost four minutes instead of
forty seconds, and what pushed the crash past `min_uptime` in the first place.
`was_suite_config.json` was checked and is entirely local paths with
`run_requirements: false`, so the obvious SMB explanation is **ruled out**.
Not yet measured; `python -X importtime` against the module is the next
instrument. Fixing it shrinks every failure window here by roughly 6x.

### The DOWN alert that fires on every restart (2026-09-20)

**Symptom.** An email saying the watchdog restarted comfyui *"but it is still
not responding. This one likely needs a look (GPU/driver, disk, crash-loop)."*

**Ignore that verdict on comfyui — it was structurally always the same.** The
old code did:

```powershell
Restart-Supervised $t.Name
Start-Sleep -Seconds 8
$recovered = <one probe>
```

Eight seconds, against an engine whose measured boot is **234 seconds**. From
healthcheck.log that day: replacement launched 14:27:44, DOWN email sent
14:27:57 — thirteen seconds later. The alert fired on every watchdog restart of
this app whether or not it recovered, so it carried no information and trained
you to ignore a channel that should mean something.

**The real cause that day was ordinary and the alert actively hid it.** Silas
was copying ~2,200 LoRA files off the model share, so ComfyUI's boot-time
`folder_paths` scan crawled and the engine never bound its port. Nothing was
wrong with the GPU, the disk, or pm2. The correct response was `pm2 stop
comfyui` until the copy finished — which the alert's three suggested causes
point away from.

**Fix.** A slow-booting engine cannot be judged on a stopwatch the tick itself
is holding. The watchdog now records that a restart is awaiting a verdict
(`restartpending_<app>` in the alert state) and lets a LATER tick decide with a
real probe, using the same startup-grace and progress logic that already knows
how to wait. `DOWN` is sent only when a previous watchdog restart was given a
full grace and the engine still is not answering — and that email names the
hanging-boot case and the `pm2 stop` remedy. A tick that finds it answering
sends `RECOVERED` and clears the flag. Dropping the sleep also stops each
restart from blocking the tick for eight seconds.

**A boot that hangs leaves no error line**, which is what makes this class hard:
`comfyui.err.log` shows a normal startup that simply stops. Read the LAST line
the boot reached rather than searching for an exception:

```powershell
Get-Content logs\comfyui.err.log -Tail 30
Measure-Command { Get-ChildItem \\192.168.7.172\pc\ai\models\loras | Measure-Object }
```

A `loras` listing is ~2,233 files and takes about 3.6s warm. Much longer, or a
hang, means the share — and while the share is degraded or under copy load,
leave the app stopped. **The watchdog never fights a deliberate `pm2 stop`**
(`stopped` is exempt in both the status branches and the orphan sweep), so a
stopped app stays stopped and stays quiet.

### Moving models off the share: what has to move together (2026-09-20)

Measured on alexandria, `/mnt/user/pc/ai/models` = **1.7T**:

| dir | GB | files | what it costs |
|---|---|---|---|
| checkpoints | 650 | 59 | disk + render reads. Boot: nothing |
| **Lora** | 422 | **3,858** | disk + essentially the whole boot cost |
| diffusion_models | 331 | 27 | disk. Boot: nothing |
| text_encoders | 144 | 23 | disk. Boot: nothing |
| unet | 73 | 9 | disk. Boot: nothing |
| wildcards | 0.003 | 645 | free on disk, real boot cost |
| Stable-diffusion | 0.2 | 95 | free, small boot cost |
| hypernetworks | 3 | 82 | free, small boot cost |

**LoRAs are 3,858 of roughly 4,900 files.** Everything that made boots slow is one
directory; the 1.2TB of big-file directories is nearly free to enumerate. So
"move the models local" is the wrong frame — move the FILE COUNT local and leave
the bytes where they are, unless render bandwidth is the goal.

**Copying the files changes nothing on its own.** The scan is a property of the
DECLARATION in `extra_model_paths.yaml`, not of where the bytes live. A UNC
`loras: models/Lora` entry is enumerated at every startup whether or not a local
copy exists. The entry has to go.

**The tree structure is load-bearing.** `Resource.localPath` in kind_robots is
RELATIVE to the model root — `SDXL/foo.safetensors`,
`ARCHIVE/CyberRealistic_Pony/bar.safetensors` — set from `e.relpath` in
`scan_loras.py` and `e.target_rel` in `scan_models.py`. Mirror the share's layout
under the new root (`D:/comfy/comfy-fast/models/Lora`, not `.../Lora`) and every
catalog row keeps resolving untouched. Flatten it and the catalog orphans. Copy
with `robocopy /E`.

**Repoint the import agent in the same phase as the files, not later.** From
`ecosystem.config.js`, everything derives from one constant:

```
KR_MODEL_ROOT  ->  MODEL_ROOT, LORA_ROOT (${KR_MODEL_ROOT}/Lora),
                   LORA_IMPORT_DIR, CHECKPOINT_IMPORT_DIR,
                   KR_LORA_DIR + KR_CHECKPOINT_DIR (kr-download),
                   and KR_SHARE_PROBE_PATH
```

That is a clean one-variable repoint **once everything is local**. During a
partial migration it is a trap: set `KR_MODEL_ROOT` local while checkpoints are
still remote and the checkpoint inbox moves too. Move only what matches the
phase. For LoRAs alone:

```powershell
setx LORA_ROOT        "D:/comfy/comfy-fast/models/Lora"
setx LORA_IMPORT_DIR  "D:/comfy/comfy-fast/models/Lora/import"
setx KR_LORA_DIR      "D:/comfy/comfy-fast/models/Lora"
pm2 restart ecosystem.config.js --only kr-relay --update-env
pm2 restart ecosystem.config.js --only kr-download --update-env
```

`CATALOG_OUT` and `CACHE_DB` follow `LORA_ROOT` automatically. Leave
`MODEL_ROOT` and `CHECKPOINT_IMPORT_DIR` alone until checkpoints actually move,
or new LoRAs get filed where ComfyUI no longer looks.

**`KR_SHARE_PROBE_PATH` defaults to `KR_MODEL_ROOT`.** Repoint that root at a
local disk and the share watchdog starts probing a directory that always
succeeds — share-down detection stops working without saying so. Pin it
explicitly while anything remains on the share:

```powershell
setx KR_SHARE_PROBE_PATH "\\192.168.7.172\pc\ai\models"
```

**Capacity, for reference.** D: is 1862.5GB total. Copying all 1.7T leaves ~16GB
free, which is not viable once ComfyUI writes outputs and `comfyui.db`. Moving
only the file-count directories (everything except checkpoints,
diffusion_models, text_encoders, unet) costs ~524GB and fixes the boot; the big
four are optional render-speed upside, in that order, stopping while the free
space is still comfortable.

### Outcome: moving ONLY the LoRAs fixed it (2026-09-21)

Measured on a quiet box, LoRAs local at `D:/comfy/comfy-fast/models/Lora`, the
UNC `loras:` declaration removed, and **every other model directory still on the
share**:

```
10.5 seconds: was-node-suite-comfyui      <- was 201.7
 6.6 seconds: comfyui-easy-use
 2.8 seconds: ComfyUI-Crystools
02:02:08  Starting server
02:02:27  got prompt
```

**19x, from one directory.** All 26 remaining UNC declarations together now cost
less than eleven seconds, which settles the question the tier plan was built
around - *for boot time*. The planned steps 2 and 3 (checkpoints 650GB,
diffusion_models 331GB) buy nothing there and were not done for that reason.

They are still being done, for a different one. Boot enumerates a directory
once; every generation then READS the model it picked, and at share speed a
6.9GB checkpoint takes about four minutes to load before the first step runs
(Silas, 2026-09-21: *"load times are an issue and it will affect later gens"*).
Startup cost and per-generation cost are separate budgets, and moving the bytes
only ever addressed the second one. Do not read the boot result as a reason to
leave the big directories remote.

### The slow copy was a wireless mesh hop, not the array (2026-09-21)

Every copy off this share ran at 11-12 MB/s for weeks - Explorer during the
LoRA move, robocopy, the user share, the disk shares, all of it. The cause was
a **wireless eero mesh backhaul sitting in the middle of the network path**:

```
alexandria -> switch -> eero ~~(wifi)~~ eero -> switch -> ferngrotto
```

Re-cabling switch-to-switch, removing the mesh from the path entirely:

```
11.4 MB/s   ->   97.1 MB/s      8.5x, same disks, same SMB, same everything
```

That turned steps 2 and 3 from a 20-hour copy into 2.5 hours. Nothing on
either machine was ever misconfigured.

**The mistake that cost three hours: local `dd` does not measure a network
copy.** A `dd` on alexandria read 27.9 MB/s off `/mnt/user` and 109 MB/s off
`/mnt/disk13`, so shfs was blamed and the disk shares were exported to bypass
it (see below). Both numbers were real and both were irrelevant: they measured
what the ARRAY can produce locally, while the copy was limited by a hop neither
figure touched. Over SMB the disk shares delivered the same 12 MB/s as the user
share, because 12 MB/s was never the array's number. **Measure the transport
you are actually going to use, end to end, before optimising anything behind
it.**

**The signature to recognise.** Two symptoms together identify a capped path:

* **Flat throughput.** 12.29, 12.08, 11.86 MB/s across samples. A degraded
  cable or packet loss gives *jitter*; a rock-steady ceiling means something in
  the path is running at that speed on purpose. ~12 MB/s is ~98 Mbps, which is
  100BASE-TX saturation - so look for a 100 Mbps hop even when both endpoints
  report 1 Gbps, because `Get-NetAdapter` and `ethtool` only ever describe the
  link to the nearest switch.
* **Latency inflation at that throughput.** 11 MB/s on a real gigabit link is
  9% utilisation and should show sub-millisecond ping. Seeing queuing delay
  there means the pipe's true capacity is about what you are already pushing.

**`ping` is the cheap test, and it is decisive for a wireless hop:**

```
ping <host> -n 20
```

Sub-millisecond and steady is wired. 3-15ms with visible variance between lines
is WiFi in the path. Here it went from `time=4ms ... time=10ms ... time=3ms` to
`time<1ms` on every line the moment the mesh came out.

**Two robocopy behaviours this exposed**, both of which make a copy look
healthier than it is:

* **Windows preallocates the destination to full size when a copy opens it.**
  A file reads as complete while it is still filling, so summing
  `Get-ChildItem ... Length` reports bytes that have not arrived. A
  size-based progress watcher is useless here; read
  `\Network Interface(*)\Bytes Received/sec` instead. `Get-Process robocopy`
  is worth no more than "it exists" - watch its CPU column climb, or the
  counter.
* **`/R:2 /W:5` abandons a file after ~10 seconds of link loss**, logs one
  error, and moves on. With `/NFL /NDL` that error scrolls past in a summary
  nobody reads, and the copy finishes with holes in it. Any run that spanned a
  cable change or a share hiccup needs a second pass - cheap, because robocopy
  skips what already matches.

#### The disk-share export (kept, but it bought nothing)

Exporting the individual disks was the wrong fix for this problem. It is
documented because it is now in place on alexandria and has to be cleaned up,
and because the enable path is genuinely non-obvious.

*Settings -> Global Share Settings -> Enable disk shares* was ALREADY `yes`
(`shareDisk="yes"` in `/boot/config/share.cfg`) while `testparm -s` listed zero
disk shares. The global toggle only makes disks appear on the Shares page; each
disk still needs its own SMB export. Rather than clicking 17 of them, the
stanzas went into `/boot/config/smb-extra.conf`, which Unraid includes verbatim:

```
for d in /mnt/disk[0-9]*; do n=$(basename "$d"); printf '[%s]\n   path = %s\n   browseable = yes\n   public = yes\n   writeable = no\n\n' "$n" "$d"; done >> /boot/config/smb-extra.conf
smbcontrol all reload-config
```

Three things that file demands:

* **It had no trailing newline** (19 bytes, `min protocol = SMB2`). Appending
  without `printf '\n'` first produces `min protocol = SMB2[disk1]` and breaks
  both.
* **`smbcontrol all reload-config`, not a Samba restart** - it re-reads config
  in place, so ComfyUI's open handles on the share survive.
* **Clean up by RESTORING the backup, never `rm`** - deleting the file silently
  drops `min protocol = SMB2` and re-allows SMB1.

`writeable = no` is load-bearing: a read-only export cannot bypass Unraid's
allocation and split-level rules, which is why disk shares default to off.

Do not parallelize a multi-disk copy. The link is 1 GbE (~112 MB/s) and a
single disk reads at 109, so one sequential stream saturates the wire;
concurrent jobs add seek contention and buy nothing.

The tree is spread across most of the array (16 disks hold checkpoints, 11 hold
diffusion_models), so a disk-share copy is one pass per disk merging into the
same destination - `/E`, never `/MIR`, which would delete the previous disk's
files on each pass.

**Check the pools before trusting a disk-share copy.** Anything the mover has
not yet relocated sits on the cache pool: it appears in the `/mnt/user` union
but on no `/mnt/diskN`, so a disk-share-only copy skips it silently. The check
is one command, because `/mnt/user0` is the same union with the pools excluded:

```
du -sh /mnt/user/pc/ai/models/checkpoints /mnt/user0/pc/ai/models/checkpoints
```

Equal sizes mean the array holds everything and the disk shares are complete.
They were equal here on 2026-09-21 (581G checkpoints, 271G diffusion_models),
so nothing needed a `mover` run first.

**A union total is only comparable to a disk sum from the same moment.** The
tier plan's 650GB/331GB figures were measured BEFORE the duplicate sweep, and
comparing them against a post-sweep disk-share sum produced an apparent ~120GB
of missing files that had simply been deleted (650-581=69, 331-271=60). Re-`du`
both sides before concluding anything is unaccounted for - the cheap explanation
for a gap is usually that the two numbers are from different days.

**Check free space first - steps 2 and 3 do not automatically fit.** D: is
1862.5GB total and the LoRAs (422GB) already landed there. Checkpoints plus
diffusion_models is another ~852GB after the duplicate sweep (1247.5GB was free
when the copy started, so it fit with ~395GB to spare), so whether it fits
depends on what else has been cleared off the drive first (a ~400GB Steam
library was being moved out for exactly this reason). Robocopy will happily run
the disk to zero, and ComfyUI needs room on D: for outputs and `comfyui.db`.
Confirm the headroom before starting the pass, not after it stalls.

**The rule this confirms.** Boot cost is file COUNT per declared directory.
LoRAs were 3,858 of roughly 4,900 files; everything else is big files in small
numbers and is nearly free to enumerate. Move the count, not the bytes.

**Revert the emergency timeouts afterwards.** `ENGINE_STARTUP_GRACE_MINUTES=30`,
`ENGINE_STARTUP_CEILING_MINUTES=240` and `COMFY_ORPHAN_GRACE_MINUTES=240` were
set while boots ran for hours. On a sub-minute boot a 240-minute ceiling means a
genuine wedge sits unnoticed for four hours - the exact failure the ceiling
exists to bound. Set them back to the in-code defaults explicitly -
`ENGINE_STARTUP_GRACE_MINUTES=5`, `ENGINE_STARTUP_CEILING_MINUTES=20`,
`COMFY_ORPHAN_GRACE_MINUTES=8`. `setx VAR ""` does NOT clear a variable; it
fails outright with `ERROR: Invalid syntax.` and leaves the old value in place,
which looks like a revert and is not one.

**pm2 did not come back immediately after the reboot.** Four consecutive
`pm2 status` calls showed an empty table (the first spawning a fresh daemon)
before all four apps appeared at once with restart counts of 0. The logon-start
resurrect works, but not instantly - consistent with the SLOW RECOVERY section
above, and the reason `preflight.ps1` exists.

### ComfyUI cannot finish a boot during a bulk copy off the share (2026-09-20)

**Symptom.** The engine is `online` in pm2, holding ~1.2GB, at 0% CPU, and the
watchdog reports it as a healthy slow boot tick after tick — while
`comfyui.err.log` has produced no line in over two hours and `Starting server`
never appears. Off-box, the COMFY heartbeat goes DOWN and stays there.

**Cause.** Every path declared in `extra_model_paths.yaml` is a directory scan
at startup. With ~500GB copying off `//192.168.7.172`, those scans stop
completing. Observed: pid 11912 ran **150 minutes** past its last log line
without binding 8188.

**Waiting does not work, and that is the point worth remembering.** The boot
cannot complete while the copy runs, so the watchdog's ceiling eventually
restarts it and the next boot does not finish either. Raising the ceiling only
lengthens the treadmill. This is the one case in this file where the
slow-boot guards are working perfectly and the answer is still elsewhere.

**Boot cost is driven by file COUNT per declared directory, not by size.**
Measured warm and uncontended via `folder_paths.get_filename_list`:

| type | files | scan |
|---|---|---|
| loras | 2,233 | 3.6s |
| checkpoints | 58 | 0.3s |
| vae | 23 | 0.0s |
| upscale_models | 10 | 0.0s |

LoRAs are 40x the file count and 12x the scan cost of checkpoints, which is why
`was-node-suite-comfyui` alone imported in 201.7s even on a healthy share. The
two goals pull apart: **boot speed** favours moving LoRAs (many small files),
**render speed** favours moving checkpoints (few enormous ones).

And the saving is **per declared directory, not per file relocated** — moving
half the LoRAs local saves nothing at boot while the UNC `loras:` entry is
still declared and still enumerated. Only un-declaring a path removes its cost.

**Options, in the order they were considered:**

1. Let the copy finish and throttle the remainder (`robocopy /IPG:n`), leaving
   the config alone. Slower copy, working engine. **This is what Silas chose on
   2026-09-20**, since the run in flight was only the Lora folder.
2. Drop the UNC block so the boot touches nothing remote. Fastest boot, but
   models not yet copied go missing, and a full local set is not always
   possible — *"I cannot just have models on the local drive. I don't have the
   space."*
3. Stop the engine until the copy finishes. Correct and unacceptable when the
   copy runs for ten hours.

**Known blind spot in the progress guard.** `Get-EngineProgress` counts I/O
from the WHOLE process, so any background thread keeps a stalled boot looking
alive. During this incident the counters read:

```
ReadOperationCount   33199 -> 33199   (frozen)
OtherOperationCount 568033 -> 568198  (+165)
```

Nothing was being read; only ancillary operations moved, almost certainly
ComfyUI-Manager's thread and pm2's IPC. The guard correctly reported "counters
advanced" and drew the wrong conclusion from it. A process with a heartbeat
thread can therefore never be judged wedged before the ceiling. No fix is
attempted here, because the right discriminator is not obvious from one
sample — read/write ops alone may miss a genuine directory enumeration — and
guessing at it would repeat the mistake this file keeps recording. **Until it
is understood, the ceiling is the only real bound**, so keep it within the
time you are willing to lose to a false "still booting".

### Why no fixed timeout works here (2026-09-20)

Silas, moving the models off the network drive: *"we should be concentrating our
work on making sure that long delays don't retrigger the early fire bugs."*
Right question. Boot time on this box is not a constant — 167s on 09-19, 234s on
09-20, ~75s during some stretches of the same afternoon — and **every guard
whose threshold was pinned to it failed in one of two directions.**

**Early fire.** Past `$engineStartupGraceMinutes`, a failed probe reads as
"hung" and the engine is restarted. Restarting a *booting* engine does not
rescue it, it starts the boot over, and the loop sustains itself. That is the
09-19 incident verbatim: the watchdog was repaired after 11 days dead and
immediately drove ComfyUI into a crash loop. The fix then was a 5-minute grace
— which on 09-20 left 66 seconds of margin.

**Never fires.** `$crashLoopRestarts` needs 3 restarts *inside* one 5-minute
tick. At a 234-second boot pm2 manages about 1.25. The per-tick gate is
**inversely sensitive to boot time**: the slower the boot, the less likely it is
to notice the loop. It fired on 09-20 only because that stretch cycled at ~75s.

**And the guard meant to cover that had never worked — for two stacked
reasons.** `check-pm2-restart-trend.ps1` read `$process.restart_time`, but
`pm2-jlist-snapshot.js` nests it under `pm2_env`. PowerShell returns `$null` for
a missing property rather than raising, `[int]$null` is `0`, so every app scored
zero restarts forever — never reaching the absolute threshold (25) or the trend
delta (10). On a box sitting at 89 restarts it read 0.

Correcting the path alone was not enough, and the box said so immediately:

```
Cannot convert the "System.Object[]" value of type "System.Object[]" to type "System.Int32".
+         $restarts = [int]$process.pm2_env.restart_time
```

**Windows PowerShell 5.1's `ConvertFrom-Json` emits a JSON array as ONE object
rather than enumerating it.** `foreach ($process in $processes)` therefore ran
once with `$process` bound to the whole four-app array, and every
`$process.<field>` was member enumeration returning `Object[]`. That is also why
the first read scored 0 rather than erroring: the missing top-level property
member-enumerated to nothing. Fixing the path turned a silent wrong answer into
a loud one.

`healthcheck.ps1` consumes the same helper and has always piped it through
`ForEach-Object` for exactly this reason (`$pm2List | ForEach-Object { $_.name }`).
The trend check now matches it, and extracts a scalar before casting so an
unexpected shape skips that app with a warning instead of throwing the whole
check away. Note what saved the watchdog here: `healthcheck-runner.ps1` runs this
check inside a `try/catch` precisely so an advisory cannot take health recovery
down with it, and it did its job.

**The same trap bites interactive commands.** A one-liner like
`pm2 jlist | node pm2-jlist-snapshot.js | ConvertFrom-Json | Where-Object { $_.name -eq 'comfyui' }`
prints one row whose every field is an array (`restarts : {2, 3, 0, 0}`) rather
than the one app asked for. Add `| ForEach-Object { $_ }` after
`ConvertFrom-Json`.

`tests/test_pm2_restart_trend.py` asserted the broken path was *present*,
pinning it in place. It now derives the expected field path from the
projection's own output and the enumeration requirement from `healthcheck.ps1`,
so neither can drift again — and it strips comment lines before checking for
forbidden patterns, since these files quote the broken code they replaced.

**The rule.** Where a threshold would have to track boot time, measure the thing
directly instead:

| Guard | Was | Now |
|---|---|---|
| Startup grace | age < 5 min | age < 5 min, **or** CPU/IO counters advanced since the last tick, up to a 20-min ceiling |
| Crash loop | 3 restarts in one tick | that, **or** any restart on 3 consecutive ticks |
| Restart trend | read a field that does not exist | reads `pm2_env.restart_time` |

`Get-EngineProgress` fingerprints `KernelModeTime + UserModeTime` **and** the
three `Win32_Process` I/O counters. CPU alone is not enough: an engine walking
an SMB directory burns almost no CPU while its I/O counters climb steadily, and
that is exactly the case that has to be told apart from a wedge. The comparison
requires the same pid — a changed pid means a restart, which says nothing about
progress. The ceiling bounds it so a livelock cannot buy grace indefinitely.

Moving the models local makes boots fast again, which makes these settings
safe-but-sluggish rather than dangerous — an orphan lingers a few minutes longer
than it needs to. The dangerous direction is the slow one, and that is the
direction a degrading share pushes.

### Triage: "something keeps resetting" — heartbeats arriving minutes apart (2026-09-06, open)

**Symptom.** ComfyUI, the relay, or "something" appears to restart on its own.
Renders stall and resume for no visible reason. `pm2 status` shows no crash to
explain it, `healthcheck.log` simply skips stretches of time, and ComfyUI's own
log has no error at the moment the gap starts — every log just *jumps*.

**The signal that does show it** is the COMFY heartbeat series on
kindrobots.org, because it is recorded off the box:

| Window (local) | What arrived |
|---|---|
| 09-05 11:46 – 15:06 | no heartbeat at all — 200 minutes |
| 09-05 18:22 – 18:43 | no heartbeat — 21 minutes |
| 09-05 18:51 – 21:10 | **one beat every ~7 minutes**, for 2h20m |
| 09-06 00:15 – 02:39 | no heartbeat at all — 143 minutes |

The middle row is the diagnostic one. `relay_agent.py`'s heartbeat runs on its
own daemon thread: `time.sleep(60)`, with a 10-second engine probe and a
15-second post. **85 seconds is the widest gap a running relay can produce.**
Seven minutes, metronomically, for two hours, is not the relay pacing itself.

Check the resolution before reading any such table: `GET /api/server/uptime`
caps at 500 samples and downsamples to fit (confirmed by asking for 5000 and
getting 500), which invents ~6-minute gaps in a 24-hour window. The rows above
were re-confirmed against uncapped 9-hour and 12-hour windows.

**Ruled out: the box is not sleeping.** This was the first hypothesis and it is
wrong. On Silas-PC, `powercfg /q SCHEME_CURRENT SUB_SLEEP` reports **Sleep after
AC = 0** and **Hibernate after AC = 0** (both disabled), `powercfg /lastwake`
reports **Wake History Count - 0**, and the newest Kernel-Power 42/107 pair in
the System log is **7/6/2026** — two months before these gaps. The box was awake
the entire time.

**Also ruled out: Kind Robots was not down.** `render-box-watchdog.yml` read
`/api/server/uptime` successfully from GitHub Actions at 08:48Z — inside the
143-minute blackout — and wrote `state: silent` from the result. The API was up
and reachable from the public internet throughout.

**What the relay log showed (2026-09-06).** `pm2 describe kr-relay`:

```
status    online          restarts   0
uptime    44m             created at 2026-09-02T22:46:25.750Z
```

and the last startup lines in `kr-relay.out.log`:

```
Sep 5  2:50:47AM  relay agent Silas-PC (...) polling https://kindrobots.org every 2.0s
Sep 5  9:11:34PM  relay agent Silas-PC (...) polling https://kindrobots.org every 2.0s
Sep 6  2:39:12AM  relay agent Silas-PC (...) polling https://kindrobots.org every 2.0s
```

That splits the symptom into **two independent faults**, which is why the
pattern looked so strange:

**1. The box reboots unattended, and does not always come back.** Confirmed
from the System log:

```
9/6/2026 12:16:37 AM  1074  shutdown.exe (SILAS-PC) has initiated the restart
9/6/2026 12:17:12 AM        LastBootUpTime
9/5/2026  2:49:19 AM  1074  RuntimeBroker.exe (SILAS-PC) has initiated the restart
9/2/2026  4:17:14 PM  1074  RuntimeBroker.exe ...
9/1/2026  2:29:35 AM  1074  RuntimeBroker.exe ...
8/30/2026 (x3)        1074  RuntimeBroker.exe ...
```

Seven restarts in a week, six of them initiated by `RuntimeBroker.exe` —
Windows Update's automatic restart, which is why they cluster at 2-4 AM and
mid-afternoon.

**The reboot is not the interesting number. The recovery lag is.** The box
finished booting at **00:17:12** and kr-relay did not start until **02:39:12**
— 2h22m of a machine that was up, awake and idle, rendering nothing. That is
the 143-minute hole in the heartbeat series almost exactly. The 09-05 02:49
restart, by contrast, had the relay back in **88 seconds**.

Same box, same week, two orders of magnitude apart. The likely difference:
`pm2-windows-startup` (README Option B) starts apps at **logon, not boot**, and
an *update*-initiated restart can sign the last user back in automatically
(Windows' auto-restart sign-on) while a plain `shutdown /r` cannot. A box
sitting at the sign-in screen runs nothing, for as long as it sits there.

Two fixes, in order of value:

- **Make pm2 survive a boot with no sign-in** — README Option A, pm2 as a real
  Windows service. Run `npm run configure` *before* `npm run setup`; the field
  note above explains why that order matters. This is the durable fix.
- **Reduce the reboots** — Windows Update active hours, or "Notify to schedule
  restart", so an update does not take the render box at 2 AM.

Then verify with `preflight.ps1`, which exists to answer exactly this question
*before* the next reboot asks it for you.

**2. When it IS running, some cycles take minutes and still succeed.** There is
not one `failed to post` line on 09-05 or 09-06. Every beat that was attempted
arrived; they were attempted ~7 minutes apart. Nothing in the relay can pace
itself that slowly — `sleep(60)` plus a 10-second probe and a 15-second post is
85 seconds — so the excess was spent inside a call whose timeout did not bind
it. The suspect is DNS: `urlopen(timeout=N)` sets the *socket* timeout, and the
socket does not exist until `socket.getaddrinfo()` has already returned, so a
slow resolver blocks unbounded. This box has form — the same log carries
`[Errno 11002] getaddrinfo failed` on 09-02, alongside `timed out`,
`WinError 10061` and `Remote end closed connection` on 09-01 and 09-04.

`relay_agent.py` now times each heartbeat cycle and logs the phase breakdown
when one exceeds `HEARTBEAT_SLOW_SECONDS` (30):

```
heartbeat cycle took 384.2s (dns 379.1s, post 5.1s) - over the 30s that a
healthy cycle cannot exceed; beats will look sparse off-box
```

One line, and the next occurrence names its own culprit instead of being
inferred from a chart on another machine. If it does read `dns`, point the box
at a resolver that answers (`1.1.1.1` / `8.8.8.8`) rather than the router's.

**Guard.** Two additions, one on each side of the box, because neither works
alone:

- `healthcheck.ps1` records the time of every tick and, when the next tick is
  more than 12 minutes later, reads Kernel-Power 42/107 across the gap. The log
  now says either `the BOX SLEPT` or `NO Kernel-Power sleep/resume event - the
  box was awake and this task did not run`. That distinction was previously
  unavailable — an empty stretch of `healthcheck.log` meant both things at once
  — and it is what would have refuted the sleep theory in one line instead of a
  round trip.
- `check_engine_heartbeat.py` gains a **DOZING** state next to SILENT and DOWN.
  It scores the *spacing* of the beats rather than their content, so a box that
  contributes nothing for most of an hour no longer reads as healthy just
  because each beat it manages to send is fresh and `ok:true`. It refuses to
  score a downsampled series, so a wide `--window-hours` cannot manufacture an
  alarm. It deliberately names no cause — that is what this section is for.

## Why a 24-hour outage produced no alerts (2026-09-02), and what watches now

The ComfyUI crash loop above ran for about a day before a human noticed. Four
things could have caught it. Each was quiet for a different reason, and the
first one is the one that matters:

**1. The on-box watchdog was not running.** From `logs/healthcheck.log`:

```
2026-08-31   288 ticks
2026-09-01    30 ticks, last at 02:26:07
2026-09-02    (nothing)
```

It stopped ~37 hours before the outage was noticed, while the box was still
healthy — so it was already gone when ComfyUI started failing. Its email path
was fine (23 alerts delivered, 0 skipped for missing Brevo config); it simply
was not running. **A watchdog cannot report its own absence**, and this one was
the only thing watching. If the watchdog log's newest line is not within the
last ~10 minutes, nothing on this box is being monitored, whatever else looks
green. Check the Task Scheduler entry first:

```powershell
Get-ScheduledTask -TaskName *health* | Get-ScheduledTaskInfo
Get-ScheduledTask -TaskName *health* | Select-Object -ExpandProperty Actions
(Get-ScheduledTask -TaskName *health*).Settings |
    Select-Object ExecutionTimeLimit, MultipleInstances
```

**This check is now automated** (conductor/t-180) — see "Automated: watchdog
liveness check" below for registration. The manual commands here still work
for a one-off look; the automated version is what emails you instead of
waiting for someone to run them.

`LastTaskResult` is the field that matters, and **a non-zero one alongside a
healthy `NextRunTime` is the trap**: the task is firing on schedule and failing
every time, which from the outside looks identical to a task that works.

`1073807364` (`0x40010004`) means the run was **terminated** rather than
finishing.

The settings on this box (verified 2026-09-02) are `ExecutionTimeLimit PT72H`
and `MultipleInstances IgnoreNew`, and that pair is what turned one bad minute
into 37 hours of silence. Under `IgnoreNew`, a run that hangs is **not** killed
by the next trigger — the next trigger is simply *skipped*, and so is every one
after it, for up to the full 72 hours before the stuck run is force-ended. So a
single hang stops the watchdog completely, for days, while Task Scheduler goes
on reporting a healthy `NextRunTime` and the log stays empty because the tick
line is never reached.

Reading an unresponsive per-user pm2 daemon is the likeliest place
to hang, which is why that call is bounded by `$pm2TimeoutSeconds` (60s).
Restarting pm2 clears the wedge and the watchdog resumes on the next trigger,
as it did at 16:46 on 2026-09-02.

Two log lines tell these apart. `run starting` is written before anything that
can block; `tick` is written after the pm2 block. **`run starting` with no
`tick` after it means the pm2 block hung.** Neither line at all means the task
never really ran — check its run-as account and the "run only when user is
logged on" setting, the usual casualties of a reboot or a profile change.

**2. The render-failure watchdog needs work to fail.** It alerts on per-tick
deltas of new FAILED jobs. Once the PENDING backlog drained there was nothing
left to claim, the delta went to zero, and it went quiet. A dead box with an
empty queue is indistinguishable from a healthy box with an empty queue.

**3. `check_render_box.py` actively reported UP.** With a drained queue its
throughput verdict was `None, "queue idle"`, which `main()` treated as fine.
`RENDER-BOX-STATUS` read `up` throughout, so the state-change email in
`auto-art-generate.yml` never had a change to fire on.

**4. The heartbeat was arriving the whole time and nothing alarmed on it.**
kr-relay posted `COMFY ok:false` to `/api/server/heartbeat` every 60 seconds —
roughly 1,440 explicit "the engine is down" messages — into a
`ServerHealthCheck` table whose stated purpose is charting uptime. The daily
digest, the one message guaranteed to reach Silas, said nothing about render
health at all.

The shape they share: every check was **edge-triggered** (a delta, a state
transition) or **work-conditional** (it needed queued jobs to have an opinion).
None asked *"when did a render last succeed?"*, so silence meant health
everywhere.

### What watches now

| Layer | Where it runs | Catches |
| --- | --- | --- |
| `check_engine_heartbeat.py` via the **Render Box Watchdog** workflow (every 30 min) | GitHub Actions | Engine down OR silent, on an idle queue, **even if this box is off or its watchdog is dead** |
| Render-engine banner at the top of the daily digest | GitHub Actions | A daily positive assertion of health, so absence of an alert means something |
| `check_render_box.py` engine-heartbeat gate | GitHub Actions | "Queue idle" no longer reads as UP |
| `healthcheck.ps1` crash-loop + `errored` detection | this box | A climbing pm2 restart counter, and pm2 giving up entirely |
| `check-watchdog-liveness.ps1` via its own Task Scheduler entry (conductor/t-180) | this box | The watchdog itself going silent -- non-zero `LastTaskResult`, or a stale `healthcheck.log` -- the exact 2026-09-08..09-19 gap none of the rows above catch, since the engine itself stayed healthy the whole time |

The first row is the important one: it runs **off the box**, so it survives the
exact failure that made this outage invisible. It alerts on transition and then
re-alerts every 6 hours while the problem persists, rather than emailing once
and going quiet. State lives in `ENGINE-HEARTBEAT-STATE.json` beside this file.

Run it by hand any time:

```
KR_API_TOKEN=... python scripts/check_engine_heartbeat.py
```

Exit 0 healthy, 1 a real problem, 2 unresolved (no token / API unreachable).
2 is deliberately not 1: a broken credential must never look like a broken
render box.

### Automated: watchdog liveness check

`check-watchdog-liveness.ps1` reads the two signals in "Check the Task
Scheduler entry first" above — `LastTaskResult` on `AI-Backends-Healthcheck`,
and how long ago `healthcheck.log` last wrote — and emails if either looks
wrong. It never restarts anything; it only reports.

It is deliberately a separate script from `healthcheck.ps1` and defines
everything it needs itself, so a parse error or a hang in `healthcheck.ps1`
cannot also take this down — the exact failure class it exists to catch.
Register it as its **own** Task Scheduler entry, not as part of the existing
one, for the same reason:

```powershell
schtasks /Create /SC MINUTE /MO 15 /TN "AI-Backends-Watchdog-Liveness" `
  /TR "wscript.exe \"C:\path\to\conductor\ops\home-server\check-watchdog-liveness-hidden.vbs\""
```

It reuses the same Brevo env vars as the main watchdog (`BREVO_API_KEY`,
`ALERT_TO`/`DIGEST_TO`, `ALERT_FROM`/`DIGEST_FROM`) — nothing new to
configure if alerts are already set up. With no `BREVO_API_KEY` set it still
runs and updates its own state file, it just doesn't email. Two settings
control sensitivity, both optional:

```powershell
setx WATCHDOG_STALE_MINUTES "30"              # log older than this = a finding
setx WATCHDOG_ALERT_COOLDOWN_MINUTES "60"     # min gap between repeat emails
```

State lives in `logs\watchdog-liveness-state.json`, separate from the main
watchdog's `logs\alert-state.json` so the two scripts never contend for the
same file. A repeat alert is suppressed within the cooldown; recovery clears
it immediately so a future break alerts promptly rather than waiting out a
cooldown window that started before the fix.

## Reboot-readiness check (`preflight.ps1`)

```powershell
cd D:\code\Conductor\ops\home-server
.\preflight.ps1
```

Read-only; changes nothing. Exit 0 clean, 1 if something would break on reboot.

It exists because **working now and surviving a reboot are different
questions**, and every failure in the 2026-08-25 → 08-29 run looked fine right
up until the box came back. What survives is the *saved* state, so that is what
it checks:

| Running state | What a reboot actually restores |
|---|---|
| `net use` shows `Z:` working | `HKCU:\Network\Z` — absent means the mapping was made without `/persistent:yes` and is gone |
| `pm2 status` lists the right apps | `~\.pm2\dump.pm2` — the list *and the environment* frozen at the last `pm2 save` |
| `setx KR_SHARE_ROOT` succeeded | the env inside `dump.pm2`, which a `setx` after the last save never reached |
| a credential is listed by `cmdkey` | nothing — presence is not validity; only a UNC read proves it |

It reports the logon session as INFO rather than a warning: `SESSIONNAME` is
empty in plenty of good shells (Windows Terminal among them), and warning on
that alone cried wolf on a session whose drives, credential and pm2 all worked.
It only matters as an explanation for a failure, so the summary raises it there
instead — a network logon session (SSH, Termius) reads its own empty drive
table and cannot save credentials at all, so a FAIL from the wrong shell may be
an artifact rather than a fault.

**Reading fields off `DeserializeObject` output: index, never `.Contains()`.**
It returns `Dictionary[string,object]`, which implements the non-generic
`IDictionary` *explicitly* — so `-is [IDictionary]` is true while `.Contains()`
is not publicly bound and, under `SilentlyContinue`, resolves to nothing rather
than erroring. That returned `$null` for every field and printed a wall of
`[FAIL]  is , not online` on a completely healthy box. The indexer is public on
both shapes; use `$obj[$key]`. The pm2 checks now also refuse to report
failures at all when no app name could be read — "cannot tell" is the honest
answer there, and it is indistinguishable from "everything is down" otherwise.

**On PowerShell 5.1, do not parse pm2's output with `ConvertFrom-Json`.** There
it is `JavaScriptSerializer` with a `MaxJsonLength` cap it will not tell you
about, and `pm2 jlist` — every app with its full environment — goes straight
past it. The first version of this script reported "pm2 returned no usable
process list" on a box where pm2 was working perfectly, silently losing exactly
the two checks that read the reboot-restored state. `ConvertFrom-JsonBig` raises
the cap and parses directly; capture `pm2 jlist` with `2>$null` rather than
`2>&1`, since merging its stderr chatter corrupts the JSON before parsing.

## Notes & gotchas

- **`--listen` / `0.0.0.0`** binds beyond localhost so the tailscale interface
  can reach the backend. Tailscale is the only route in; do not port-forward
  this on the router.
- **VRAM:** ComfyUI is now the only resident backend, which is the point of
  removing Forge — nothing else on this box competes for VRAM at load. Add
  `--lowvram` if a single large model still will not fit.
- **Model updates / git pulls:** pm2 only supervises the process. Update the
  apps the way you always have, then `pm2 restart <name>`.
- **Logs** land in `ops/home-server/logs/` next to the config (gitignored —
  they stay on the box).

## Fallback: supervising the existing .bat directly

If you'd rather not extract the Python command, this works with caveats:

```js
{
  name: 'comfyui',
  script: 'C:/AI/ComfyUI/run_nvidia_gpu.bat',
  interpreter: 'none',
  windowsHide: true,
  autorestart: true,
}
```

Caveats: remove any `pause` from the bat first; pm2 restarts only when the
*bat* exits (pm2 does kill the whole tree on Windows via `taskkill /T`, so
stop/restart is safe, but crash *detection* is weaker). The healthcheck
watchdog becomes more important in this mode.
