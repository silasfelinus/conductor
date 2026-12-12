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

The mixed phase takes about 3 minutes. The fault phase takes about 12, because it waits out the real 5-minute lease with no clock tricks. The report is written to `$DRILL_OUT/report-<run>.json`.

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

Host receipt: pending the owner's Ferngrotto run.
