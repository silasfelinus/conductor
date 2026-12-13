# Mixed-load reliability (t-021)

t-021 has two parts:

- **The drill:** a reproducible, local stack that runs the real code, mixes art and text work under load and injects faults. It stands in for production and finds defects before the host sees them.
- **The host run:** an owner-run receipt from Ferngrotto that compares art throughput with and without text load on the real GPU.

Neither part deploys or publishes anything.

## 1. Local drill (`projects/text-generation/drill/`)

What runs for real:
- The Kind Robots dev server (`nuxt dev`) on MariaDB, with the TextJob routes and reaper from main.
- Conductor's `TextScheduler`, `OllamaExecutor`, `run_one_text_job` and `GpuLease`, unmodified.

What is simulated:
- Only Ollama. `fault_ollama.py` listens on loopback :11434 and injects faults from directives in the prompt.
- The art renders: the worker's `--art` loop runs a relay-style turn (`art_lease()` around a short "render", then `note_art_job()`), so art and text compete through the same scheduler as on the host.

Faults live only in the harness (`drill_worker.py` flags and stub directives), never in the code under test.

### Mixed phase: 2 relay-style workers, 24 text jobs, art rendering throughout (run 140325)

| Check | Result |
| --- | --- |
| Every job DONE | 24/24, 1 attempt each |
| Duplicate execution | none: exactly 1 generation per job (stub request log) |
| Both workers served | yes |
| GPU contention | 79 lease holds (6 text batches, 71 art renders), **0 overlaps** |
| Art during text load | 71 renders kept flowing |
| Urgent jobs (2-minute deadline, priority 50) | 4/4 met; average 8.0 s, max 13.6 s |
| Normal jobs (30-minute deadline) | 32/32 met; average 155 s, max 227 s |
| Throughput | 8.2 jobs/min over 175 s (stub generations, so this measures scheduling, not the GPU) |

Text waits for an art boundary unless a deadline forces it: the urgent jobs jumped the queue, while normal jobs waited for art idle or the starvation quantum. This is the designed behaviour (GPU-SCHEDULER.md).

### Fault phase (run 142158, with kind_robots#7214: 15/15 pass)

| Fault | Expected | Result |
| --- | --- | --- |
| Duplicate enqueue (same idempotency key) | same job id returned, `created: false`, one completion | PASS |
| Malformed JSON output | FAILED, generic error, no retry storm | PASS (1 attempt) |
| Stream names the wrong model | FAILED, generic error | PASS (1 attempt) |
| Generation timeout | FAILED, generic error | PASS (1 attempt) |
| GPU after each failure | released, no quarantine | PASS |
| Lost `complete` request | job stays CLAIMED, not falsely DONE | PASS |
| Worker killed mid-generation | job stays CLAIMED under its lease, OS lock freed at once | PASS |
| Lost `complete` response (server got it) | DONE once, single generation | PASS |
| Forged lease token | refused (HTTP 400) | PASS |
| Lost completion, after the real 5-minute lease | DONE on attempt 2 by a new worker | PASS |
| Worker restart, after the real 5-minute lease | DONE on attempt 2 by a new worker | PASS |
| Paused lane, job passes its deadline | FAILED by the reaper, never generated | PASS (`attempts 0`, 0 generations) |
| Stuck jobs | none CLAIMED past their lease | PASS |

**Defect found and fixed:** the reaper ran only inside `claimTextJob`, and a paused lane skips claiming. A job whose deadline passed during a pause therefore stayed PENDING (`attempts 0`) until the next claim. It could never run late, because the claim filter excludes past-deadline rows, but the queue showed it stale. Fixed in kind_robots#7214: summary and paused polls now reap too. The first run (140629) recorded `PENDING, attempts 0`; the rerun with the fix recorded `FAILED`.

**Harness bug found and fixed:** the first restart drill gave the crash job `[slow:20]`. The executor's 15 s stream I/O timeout correctly failed the recovered attempt. The drill now uses `[slow:6]`, which still kills the worker mid-generation.

### Re-running the drill

1. Start MariaDB with a throwaway `kindrobots` database (root/root) and run `prisma db push`.
2. Run `nuxt dev --port 3111` against it with a local `JWT_SECRET`.
3. Seed an admin user and the `language-model:qwen3:4b` resource, then mint an admin JWT into a token file.
4. Start the stub: `python3 fault_ollama.py $DRILL_OUT/requests.log`.
5. Run the drill: `DRILL_OUT=<dir> python3 drill.py <conductor checkout> <token file> all`.

`restart` and `cold` run the same-id restart and cold 8B load cases alone (about a minute each). The mixed phase takes about 3 minutes. The fault phase takes about 12, because it waits out the real 5-minute lease with no clock tricks. The report is written to `$DRILL_OUT/report-<run>.json`.

## 2. Host run on Ferngrotto (owner step)

`ops/home-server/text_mixed_load.py`, launched by `TextGen-5-MixedLoad.ps1`, does the following:
- Observes an art-only baseline.
- Enqueues a mix of urgent, normal and json-todos jobs across qwen3:4b and qwen3:8b.
- Can restart kr-relay mid-run.
- Observes art throughput during the text load.

It checks:
- Ollama is bound to loopback only.
- An unauthenticated read is refused.
- Duplicate keys return the same job.
- A cancelled job never runs.
- All jobs end terminal, run on a local provider and worker, and meet their urgent deadlines.
- json-todos output passes the t-020 preview.
- No GPU quarantine is reported.

The receipt `t021-mixed-<stamp>.json` holds aggregates only (no prompts or outputs): art deliveries per hour (baseline vs mixed), latency by kind, tokens/s by model and throughput.

Activation and rollback are in GPU-SCHEDULER.md, "Activation (owner step)". The mixed run needs `KR_TEXT_JOBS_ENABLED=1` in place before it will start.

### First host receipt (Ferngrotto, run 20261212T200734Z)

Passed: cancelled job never ran, all jobs terminal, every DONE job ran on a local provider and worker, relay restart recovered, no GPU quarantine. Text: 12 jobs, 11 DONE, 1 FAILED, 22 jobs/h; urgent median 18.8 s.

It did not pass. The per-job rows showed the urgent qwen3:8b job FAILED on attempt 1 at 341 s (past its 300 s deadline), two other 8B jobs DONE only on attempt 2, and cold-looking 8B rates (1.7, 4.2, 6.3 tokens/s) against 35–37 for warm 8B jobs. Four findings, all fixed:

1. **Abandoned lease after the relay restart (product defect).** kr-relay restarts under a stable worker id. A text job it was running at the restart stayed CLAIMED for the full 5-minute lease. When the lease expired, the urgent job's 5-minute deadline had also passed, so the reaper failed it. Fixed in kind_robots: a worker runs one TextJob at a time and polls only between jobs, so its next claim or summary poll releases any lease it still holds. The drill case `same_id_restart` (phase `restart`) fails on the old code (still CLAIMED after 45 s) and passes with the fix (DONE on attempt 2 in 15 s). The drill's lost-completion case changed for the same reason: the worker's next poll re-runs that job at once instead of waiting out the lease.
2. **Cold 8B load inside the 15 s stream timeout (executor defect).** Ollama sends no bytes until a cold load finishes. The median cold 8B load on Ferngrotto is 17.4 s (BENCHMARK-RESULTS-2026-12-12; 4B is 10.8 s), past the executor's 15 s stream timeout. Every first 8B attempt of a batch therefore failed; the retry usually succeeded because the weights were by then in the OS file cache. The executor now loads a non-resident model with a prompt-less `/api/generate` under its own 180 s budget, then streams. The drill stub now blocks 18 s on a cold qwen3:8b, as Ollama does. The new case `cold_load` (phase `cold`) fails on the old executor (attempt 1 failed, attempt 2 still loading at 75 s) and passes with the fix (DONE on attempt 1 in 21 s).
3. **Art deliveries 0.0/h in both windows (collector bug).** kr-relay runs `relay_media_agent.py`, whose DONE line ends `; media <destination>)`. The collector's pattern accepted only the bare `relay_agent.py` form, so it counted no live receipt, although ArtJobs 82904 and 82905 rendered in the window. The pattern now accepts the suffix, with a test.
4. **tokens/s counted the model load (metric).** `durationMs` was Ollama's `total_duration`, load included. It now excludes `load_duration`; the load still shows in queue latency.

The receipt rows now carry the server's error for any job that did not finish (reason only, never output).

### Passing host receipt (Ferngrotto, run 20261212T233235Z)

Run after conductor#8761 and kind_robots#7231 (production e0389350 includes it), with `-RestartRelay`.

All 9 checks true: Ollama loopback only, unauthenticated read refused, duplicate key returns the same job, cancelled job never ran, all jobs terminal, every DONE job on a local provider and worker, urgent deadlines met, relay restart recovered, no GPU quarantine.

| | qwen3:4b | qwen3:8b |
| --- | --- | --- |
| Jobs | 6 DONE | 6 DONE |
| Attempts | 1, except the job the relay restart interrupted (2, deadline met) | 1 for every job |
| Median tokens/s | 84.6 | 42.2 (first receipt: 6.3) |

Latency is dominated by waiting for an art boundary, as designed: 4B jobs 55–63 s, 8B jobs 124–127 s, the restart-recovered job 172 s. The relay log shows the 8B batch running 6 jobs in 27.1 s.

Art: the baseline window counted 8.0 deliveries/h (2 relay deliveries, 3 ComfyUI completions in 15 minutes). The mixed window counted 0.0 because the art queue was empty, not blocked. The GPU was in the art state for 111 of 118 polls, ComfyUI ran in 0 of 110 samples, and after the restart the relay logged `text batch qwen3:4b (art idle)`, which it does only after an art claim returns no job. Art jobs 82908–82923 had rendered up to 3:36 PM PT, including straight across the relay restart. Art-under-load throughput was therefore not exercised on the host. The local drill covers it: 96 art renders during the text load with no overlapping GPU lease holds, 23/23 checks. The `claim failed: HTTP 502` lines in that log fall in the windows when Unraid swapped production containers, and each claim retried.

### Rerun receipt integrity

The first receipt is superseded for acceptance, not erased. The corrected
collector replays the exact first enqueue body for the idempotency probe,
requires every requested model and every workload job to finish, verifies
zero cancelled-job attempts, rejects unknown loopback/GPU observations and
requires measurable art deliveries in both windows. A quiet art queue or
missing log is inconclusive, not a passing coexistence test. Run during normal
art activity. The optional `-TodoProject <existing project id>` wrapper
argument performs **preview only**, never creates Todos. For full acceptance
include `-RestartRelay` and `-TodoProject` and both default models; a receipt
without either optional probe is diagnostic. Check the receipt's
`full_acceptance_candidate` plus the actual workload/lease evidence before
closing t-021; passive engine samples do not independently prove exclusivity.
The host rerun is still outstanding.
