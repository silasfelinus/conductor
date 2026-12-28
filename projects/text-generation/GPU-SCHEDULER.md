# Shared GPU scheduler (t-017)

How Ferngrotto's single RTX 3060 is shared between ArtJobs (ComfyUI, via
`kr-relay`) and TextJobs (Ollama, default engine per t-015). Offline-built and
tested; **not activated**. Turning it on is a host change for the owner (see
[Activation](#activation-owner-step)).

## Pieces

| Piece | Where | Role |
| --- | --- | --- |
| Shared GPU lease | `ops/home-server/gpu_lease.py` | One host-wide OS lock (`~/.kind-robots/gpu.lease`, override `KR_GPU_LEASE_FILE`). Released by the OS if the holder dies, so it is never stolen. Sidecar `gpu.lease.owner.json` names the holder (diagnostics only). |
| Scheduler | `ops/home-server/gpu_scheduler.py` | Pure policy `decide()` plus `TextScheduler`, which runs inside the existing relay loop at art-job boundaries. |
| Relay hook | `ops/home-server/relay_agent.py` `main()` | `build_text_scheduler()` returns `None` unless `KR_TEXT_JOBS_ENABLED=1`. With `None`, the loop is the art-only loop. |
| Warm batch | `ops/home-server/relay_text_executor.py` | `OllamaExecutor.begin_batch/end_batch`: one model stays resident across a bounded batch, with one verified unload at the end. Default per-job mode is unchanged. |
| LoRA trainer | `ops/home-server/lora_train_agent.py` | After its existing art pause and ComfyUI idle wait, also waits for the shared lease. Ollama batches are invisible to the ComfyUI idle check. |
| Benchmark window | `ops/home-server/text_benchmark_window.py` | `--live` holds the shared lease for the whole window. |
| Queue summary | kind_robots `/api/text-jobs/worker` `summary` | Read-only. For the work this worker could claim now, returns pending count, max priority, earliest deadline and oldest job per provider/model. Claims nothing. |
| Text-lane control | kind_robots `GET/POST /api/text-jobs/control` | Pauses or resumes TextJob claims (QueueControl row id 2). It is independent of the art queue pause (row id 1). |

## Every GPU consumer goes through one lease

- **Art relay:** with the scheduler enabled, each art claim and render runs inside `art_lease()`. With it disabled, art takes no lease, exactly as before.
- **Text batches:** these hold the lease from handoff until VRAM is verified back.
- **LoRA trainer:** holds the lease for the whole training.
- **Benchmark window:** holds the lease for the whole window.
- **Direct chat:** direct chat on the local GPU goes through TextJobs only. Interactive requests are TextJobs with a short `deadlineAt` (2 minutes or more), and deadline escalation serves them at the next art boundary.
  - User-registered text servers cannot reach Ferngrotto: kind_robots blocks loopback for user URLs (`server/utils/networkSafety.ts`), and `kr-ollama` binds `127.0.0.1` only.
  - **Keep `kr-ollama` loopback-only.** Exposing it would create a path around the lease.
  - A manual `ollama run` on the box is the remaining bypass. The scheduler then refuses to start a batch (Ollama must be empty), and startup recovery unloads leftovers.

## Turn at each art-job boundary

The relay asks `turn(art_idle)` before every art claim. Preemption happens only
at job boundaries: a running art or text job is never interrupted.

1. **Quarantined?** Hold both art and text. Every 60 s, try recovery under the lease: unload everything Ollama has resident, verify it is empty, then clear the marker.
2. Read the TextJob summary at most every `KR_TEXT_POLL_SECONDS` (default 1 s; relay idle loop and network latency still apply). Inventory is the exact Ollama `/api/tags` list, and groups outside it are dropped.
3. **`decide()`** picks the first rule that matches:
   - No summary, lane paused, or no work: **art**. Text never blocks art.
   - Art queue paused by its owner (LoRA trainer, benchmark window or human): **hold**. Text yields too.
   - A group holds interactive work (priority at or above `KR_TEXT_INTERACTIVE_PRIORITY`): **text**, that group first. Someone is waiting and the answer is short, so it goes ahead of background text that is due.
   - A group's earliest deadline is within `KR_TEXT_ESCALATE_SECONDS`: **text**, earliest deadline first. This is deadline escalation.
   - The last art claim came back empty (art idle): **text**, in order of deadline, then priority, then age.
   - The oldest text job is at least `KR_TEXT_STARVATION_SECONDS` old, and art has had `KR_TEXT_ART_QUANTUM_JOBS` jobs since the last text batch: **text**. This is fairness both ways.
   - Otherwise: **art**.
4. **Text handoff.**
   - Take the lease. If another holder has it, hold.
   - ComfyUI must be idle. Then call ComfyUI `/free`.
   - Free VRAM must reach `KR_TEXT_MIN_FREE_VRAM_MIB` within 60 s; otherwise hold. Nothing has been claimed at this point.
5. **Bounded warm batch (model affinity).**
   - `begin_batch(model)` requires Ollama to be empty.
   - Claims name only that model, up to `KR_TEXT_BATCH_MAX_JOBS` jobs or `KR_TEXT_BATCH_MAX_SECONDS`.
   - Any job failure ends the batch with an immediate verified unload.
   - Between background jobs the batch steps aside when chat waits on another model.
6. **Return the GPU.**
   - `end_batch()` unloads and verifies that Ollama is empty.
   - Used VRAM must return to within `KR_TEXT_VRAM_TOLERANCE_MIB` of the pre-load baseline.
   - Only then is the lease released and the art quantum counter reset.
   - **Any unverified step quarantines** (marker `~/.kind-robots/gpu.quarantine`, override `KR_GPU_QUARANTINE_FILE`). Art does not resume on an uncertain release.

## Restart recovery

- The quarantine marker survives restarts. A restarted relay starts quarantined and clears the marker only after a verified unload.
- On first enable, before any text, the relay unloads anything resident in Ollama under the lease and verifies it is empty.
- A crashed batch's TextJob leases expire server-side (5 min) and are reclaimed; attempts count, and deadlines still apply.
- A crashed lease holder frees the OS lock with its process.

## Queue controls

| Control | Effect |
| --- | --- |
| `POST /api/text-jobs/control {"paused": true, "note": "…"}` (admin or server key) | Stops text claims. Queued TextJobs stay. The scheduler sees `paused` and gives the GPU to art. |
| `POST /api/art/queue/control {"paused": true}` | Unchanged art pause. With text work queued, the scheduler also holds text. |
| TextJob cancel (`/api/text-jobs/{id}/cancel`) | Unchanged. Cooperative cancellation is checked at heartbeats. |

## Admin console (t-018)

The ArtJob dashboard tab now has an **Art queue | Text queue** lane switch (`?lane=text` opens the text lane directly). The text lane, `components/art/textjob-queue-browser.vue`, shows:

- **Status filters** with counts, plus the oldest pending job.
- **Results** (text, tokens, duration, finish reason) and **errors**, with cancel for pending or claimed jobs.
- **Pause/resume** for the text lane, and an **art paused** indicator.
- **GPU status**: what the scheduler last reported on its summary poll. The values are `art`, `text · <model>`, `hold` or `quarantined`, with the reason in the tooltip. It reads **no text worker** when no scheduler has polled in 2 minutes. The status is held in memory (`server/utils/textWorkerRegistry.ts`) and resets on server restart.
- **New job form**:
  - Model choices come only from active, private, verified `LANGUAGE_MODEL` Resources (`GET /api/text-jobs/models`). GGUF Resources are listed but disabled, because the live scheduler serves Ollama only.
  - Due targets run from 2 minutes to 5 days.
  - Priority runs from −100 to 100.
  - Max tokens is capped at 2048, under the executor's 4096 limit.
  - Output is text or JSON.

`GET /api/text-jobs/status` (admin) backs the overview.

## Tuning (all optional; clamped)

| Variable | Default | Meaning |
| --- | --- | --- |
| `KR_TEXT_JOBS_ENABLED` | unset (off) | `1` enables the scheduler. **Unset is the rollback.** |
| `KR_TEXT_WORKER_ID` | `<AGENT_ID>-text` | TextJob lease owner |
| `KR_TEXT_POLL_SECONDS` | 1 | Summary read interval (1–600 seconds); actual polling occurs at relay boundaries |
| `KR_TEXT_ESCALATE_SECONDS` | 600 | Deadline horizon for escalation |
| `KR_TEXT_STARVATION_SECONDS` | 1200 | Text age that forces a turn |
| `KR_TEXT_ART_QUANTUM_JOBS` | 3 | Art jobs guaranteed between starving text batches |
| `KR_TEXT_BATCH_MAX_JOBS` / `_SECONDS` | 8 / 300 | Batch bounds |
| `KR_TEXT_MIN_FREE_VRAM_MIB` | 7168 | Headroom before loading a model (8B Q4_K_M peaked at about 6.3 GiB) |
| `KR_TEXT_VRAM_TOLERANCE_MIB` | 768 | Allowed used-VRAM drift after release |

## Rollback

1. Remove `KR_TEXT_JOBS_ENABLED` from the user environment, or set it to `0` (see Activation).
2. From a new shell, run `pm2 restart ecosystem.config.js --only kr-relay --update-env` in `ops\home-server`.

The relay is then the art-only loop: it builds no scheduler and takes no lease, and `tests/test_relay_agent_scheduler.py` pins that sequence. Optionally, also pause the text lane, so queued TextJobs simply wait or expire by deadline.

The LoRA trainer and benchmark window keep taking the lease. With no other holder, it is immediate.

## Activation (owner step)

Not done by t-017. Activating means real text inference on the shared GPU, so
the owner decides when.

Run on Ferngrotto (PowerShell), one line at a time:

1. `git -C D:\code\Conductor pull --ff-only origin main`
2. `[Environment]::SetEnvironmentVariable('KR_TEXT_JOBS_ENABLED','1','User')`
3. Open a new PowerShell tab, so it inherits the variable.
4. `cd D:\code\Conductor\ops\home-server; pm2 restart ecosystem.config.js --only kr-relay --update-env`. kr-relay's env block passes `KR_TEXT_JOBS_ENABLED` through explicitly.
5. `pm2 logs kr-relay --lines 60 --nostream`, then look for `text scheduler ENABLED` and, after the first job, `text batch … GPU back to art`.

Rollback: `[Environment]::SetEnvironmentVariable('KR_TEXT_JOBS_ENABLED',$null,'User')`, then step 4 again from a new tab.

Mixed-load verification is t-021 ([MIXED-LOAD.md](MIXED-LOAD.md)).

## Tests

- `tests/test_gpu_lease.py`: exclusivity across processes, release on kill, deadlines.
- `tests/test_gpu_scheduler.py`: policy rules and every handoff, bound, quarantine and recovery path.
- `tests/test_relay_agent_scheduler.py`: art-only regression and the turn/lease gate in the real `main()` loop.
- `tests/test_relay_text_executor.py`: the warm-batch executor.
- `tests/test_lora_train_agent.py` and `tests/test_text_benchmark_window.py`: lease integration for the trainer and the window.
- The kind_robots contract test covers the summary shape and the paused-claim gate.


## Dream Studio local pitch integration (daily-dream-studio/t-006)

The existing scheduler can optionally make one metadata-only pitch reconciliation
call at a normal poll boundary (at most once every 15 seconds, or the configured text poll interval if longer), after successful recovery and a nonempty
installed-model inventory and before its ordinary TextJob summary. The server
resumes the worker's current live parent lease or claims one fair local pitch
request; it enqueues or reconciles the existing private TextJobs and returns only
a status. It never calls inference itself. The regular scheduler still owns GPU
admission, execution, cancellation and verified unload.

This integration is disabled by default on both sides. After Kind Robots #7221
is merged and the shared scheduler has passed live-host acceptance, the owner can
explicitly configure the server's `DAILY_DREAM_LOCAL_PITCH_ENABLED=true` and
verified `TEXT_JOB_DEFAULT_OLLAMA_MODEL` (exact installed tag), and set
`KR_DREAM_LOCAL_PITCH_ENABLED=1` on the relay alongside its existing
`KR_TEXT_JOBS_ENABLED=1`. No flags were changed by this code patch. Missing
models, disabled server or failed metadata requests do not block normal art or
text; the parent lease is recoverable after expiry. Unset the Dream-specific flag
and restart the relay to stop new reconciliation without disabling ordinary text.
Long art jobs may exceed the 15-minute parent lease; live mixed-workload
acceptance must cover recovery. No second GPU consumer or paid fallback is added.


### Independent worker liveness

The relay reports its cached model inventory and GPU state through the
authenticated TextJob worker `telemetry` operation every 30 seconds, including
during long art renders or inference. This does not perform a summary poll,
release a job lease, run schedule reconciliation, or probe hardware. Older
servers may reject the new operation until the corresponding Kind Robots
update is deployed; ordinary scheduling remains unchanged. A fresh heartbeat
means the relay is alive, not that the GPU is idle or inference has succeeded.


### Dedicated conversation window

A same-user local Serendipity runtime may request a short conversation window
with an atomic JSON file at `~/.kind-robots/conversation-request.json` (override
both processes with `KR_CONVERSATION_REQUEST_FILE`). The file contains only
version 1, the configured Ollama model, and an integer UTC expiry in milliseconds.
Missing, malformed, expired, future-dated beyond 30 seconds, or uninstalled-model
requests are ignored. This is an intent, not the GPU lock.

At a safe art boundary, with both queues unpaused and a confirmed summary,
the scheduler admits the selected model under the existing OS GPU lease and
keeps the batch open across empty claims while the request remains valid.
The scheduler preloads the exact installed model under the lease immediately,
before claiming the first TextJob. It reports warming and ready phases and
logs preload and emits structured numeric TextJob timing receipts keyed by
job ID and claim attempt (no prompts, generated content or lease tokens).
Receipts distinguish confirmed claim, cold load, first nonempty streamed
content, first content since executor entry, generation completion and
confirmed durable terminal transition. First content is not necessarily the
first token. On a private host log window, run
`python ops/home-server/text_latency_report.py <log-path>` to produce
aggregate cold/warm medians, p95 and sample counts. Failed attempts, missing
terminal or first-content receipts and conflicting duplicates are counted
separately, not mixed into successful latency samples. These instrumentation
changes do not themselves constitute a Ferngrotto measurement.
Each local window is bounded by the existing batch job limit and configurable
KR_TEXT_CONVERSATION_WARM_SECONDS (default 90, range 15–900 seconds; a
running inference finishes normally); release verifies model unload and VRAM
recovery, then yields an art admission boundary even if the request renewed.
Disconnect/expiry or pause ends the window at a safe boundary.
No request means unchanged shared scheduling.


### Interactive latency and overlap commissioning (2026-12-21)

Historical host evidence is in [FERNGROTTO-BASELINE.md](FERNGROTTO-BASELINE.md)
and [t-021 history](HISTORY.md#t-021): first cold 4B load 75.53 s,
87.68 tokens/s; sustained mixed-load receipt 12/12 local DONE, 4B median
84.6 tokens/s and 8B 42.2 tokens/s. The mixed host window had **zero running
Comfy samples and an empty art queue**. The local drill proved serialization,
not co-resident inference. The prior still-image cadence of 114.91 seconds
per delivery is not a controlled overlap baseline.

An explicit renewable conversation intent can now warm its model before the
first request at the next safe boundary. Ordinary TextJobs with priority at
or above KR_TEXT_INTERACTIVE_PRIORITY (default 80) are eligible at a boundary
even without an imminent deadline, and go ahead of due background text. No running
art is interrupted. A longer reservation trades art throughput for latency;
the reservation ends at expiry, pause, job/window bound, or verified release.
It does not reserve VRAM for 15 minutes after disconnect.

The new text_overlap_benchmark.py defaults to a 12-cell unexecuted plan:
4B/8B × image/video/mesh × GPU/CPU-only text. Live cells require an explicit
authorized maintenance window, a vetted synthetic local Comfy API fixture,
and measured incremental solo VRAM/RAM peak budgets. The combined budget
must fit with 1 GiB VRAM and 2 GiB RAM headroom before prompt submission.
For each cell compare with that exact fixture's solo art duration and the
same model/context's solo text latency and throughput. The benchmark holds
the existing host-wide lease plus its own art queue pause and waits for the
exact test prompt to run before issuing a streamed text request. It reports
actual first chunk, tokens/s, peak VRAM, minimum available RAM, and sampled
overlap only when the exact Comfy prompt is running and Ollama placement
matches the selected route. CPU placement must report zero size_vram.
It never logs prompt contents, generated text, or output paths.

Run the plan with `python ops/home-server/text_overlap_benchmark.py`.
An authorized host cell has the form
`python ops/home-server/text_overlap_benchmark.py --live --authorize-window --kind image --model qwen3:4b --route gpu --workflow <vetted-api-json> --art-peak-mib <measured> --text-peak-mib <measured> --ram-peak-mib <measured>`.
Save aggregate output privately. No real cells have been executed by this
patch. If any cell does not fit, fails, or cannot prove overlap and release,
do not enable that combination. Unconfirmed prompt submission or release
leaves the owned pause intact; never clear it blindly. Benchmark workers
must have exclusive control of the private engine endpoints during the
window. Production concurrent GPU admission and CPU fallback remain
disabled pending host evidence and integration with durable job leases.


### Browser Chat Friend reservation

The existing authenticated TextJob summary may include a live connected-call
hint containing only the exact model and UTC expiry. The scheduler accepts it
only when that model is locally installed and the expiry is within 45 seconds.
Local explicit conversation requests take precedence. Between every dedicated
claim the worker refreshes the hint and both queue controls; disappearance,
invalid expiry, API loss or pause releases the batch safely. No summary poll runs
during a live TextJob lease. A call without any known model (e.g. before its first
turn) remains ordinary queued work until the server can identify the model.
The same bounded warmup, exclusive lease, verified handback and art fairness
apply. No separate call scheduler or queue is introduced.

While the site reports a live call, the model stays loaded for the whole call
instead of one 90-second, 8-job window at a time. The site already holds the art
claim empty during a call, so ending the window gave art nothing and made the
caller wait for another cold load. The engine's own keep-alive stays at the
short window and is renewed while the call is quiet, so a crashed relay still
frees the GPU by itself. The window ends within one poll of hanging up, on a
pause, when the site stays silent past the call's last confirmed expiry (45
seconds at most), or after KR_TEXT_CALL_WARM_MAX_SECONDS (default
1800, range 15-7200), when the usual verified release and art boundary run and
the call may be admitted again. Local request files do not hold art, so they
keep the shorter bound above. Not yet measured on Ferngrotto.


### Art delay after a companion's text (2026-12-27)

Silas asked for an optional wait, five minutes by default, between a companion's
text and art taking the GPU back. Kind Robots owns it, and the relay needs no
new code: while the wait runs, the site's art claim hands out nothing
(`heldFor: art-delay`) and the TextJob summary carries the same conversation hint
a live call sends, renewed on every poll and never more than 30 seconds ahead.
The scheduler therefore keeps the model loaded as it does for a call, with the
same 30-minute cap per stretch, and does its usual verified release when the
hint stops.

- A text sent during the wait starts it again. Protect art, Unpause art and the
  Off choice on the art queue page end it. The art queue's own pause still holds
  both lanes and is never changed.
- The hint names another model as soon as someone texts a companion who uses it,
  and stops for background text due within ten minutes.
- Checked with this scheduler against a test copy of the site, not on Ferngrotto.


### Replies that survive interruptions (2026-12-25)

The site replaces itself after every merge, so a worker request can get no
answer for a minute or more. No answer (a dropped connection, 5xx, 408 or 429)
is not a refusal. While the last confirmed lease has more than 30 seconds left,
a missed heartbeat no longer stops the reply, and a finished reply is offered
again for up to four minutes. A 4xx refusal still stops at once. The server takes
one completion per lease, so repeating cannot deliver twice.

At a boundary, one missed model list or summary is asked for again before a
picture gets the GPU.

`relay_guard.py` holds two guards for the relay process. Only one relay per
agent works at a time (`~/.kind-robots/relay-<agent>.lock`): two copies share a
worker id, so each poll by one ends the other's leases. A second copy waits and
says so. If the loop does not move for `KR_RELAY_STALL_SECONDS` (default and
minimum 1800, 0 turns it off) outside a render, the relay exits and PM2 starts a
fresh one. A render or mesh recovery is never cut off by this.


### Chat on the CPU while a picture is drawn (off until measured)

`KR_TEXT_CPU_WHILE_DRAWING=1` lets `cpu_text_lane.py` answer chat during a
render instead of after it. It uses no GPU, so it neither takes nor bypasses the
GPU lease, and it proves that: the model loads with `num_gpu: 0`, and if Ollama
reports any `size_vram` it is unloaded before it answers and the lane turns off.

- Only while `process(job)` runs, only priority at or above `KR_TEXT_INTERACTIVE_PRIORITY`, one reply at a time, under its own worker id (`<worker>-cpu`).
- Only when the site says it filters claims by priority (`minPriorityClaims` in the summary).
- Only with `KR_TEXT_CPU_MIN_FREE_RAM_MIB` free (default 10240, minimum 8192), checked before every claim.
- After the picture it finishes the reply in hand. A GPU text batch waits for that; the next picture does not.
- One failed answer rests the lane until the next picture and two turn it off, so a job keeps tries for the GPU.

Not measured on Ferngrotto: reply time, memory use, and the effect on render
time. Compare a few renders with and without it before leaving it on.

`python ops/home-server/reply_check.py` takes those numbers by hand without
switching the lane on: during a real picture it writes a made-up reply through
the same processor-only path, then compares that picture with earlier ones of
the same kind. It first leaves exactly one relay running, and touches none when
there is already one.


### Checking the computer

`ops/home-server/Check-ChatReadiness.ps1` prints whether chat can be answered
right now. It is read-only and runs no pm2 command.
