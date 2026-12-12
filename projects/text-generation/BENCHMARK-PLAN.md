# Ferngrotto text engine benchmark plan

Owner direction: 2026-12-09 PT. This is the first new milestone of the existing text-generation project. It is a plan, not a claim that either engine is currently installed or that measurements have been collected.

## Objective

Choose the better default by measuring Ollama and ComfyUI on the actual RTX 3060 (12 GB VRAM, 24 GB system RAM) while protecting the working art service. Keep both execution adapters possible. Reuse the Resource Gallery, DownloadRequest, kr-download, kr-relay, PM2, and existing text provider API.

## Setup and safety

- Inventory D: capacity, engine versions, existing language models and custom nodes, local GPU/host usage and current art job cadence. Save baseline and nonsecret configuration. Do not delete or move existing weights.
- Proposed Ollama root D:/ollama (bin, models, imports); set OLLAMA_MODELS to its local models directory. Keep Comfy benchmark binaries and weights on D:, stage dependencies separately from D:/comfy/comfy-fast. No network-share inference dependency.
- Extend existing Resources admin with Language Models distinct from image encoders. Use Ollama library pulls and validated GGUF downloads/imports; use the existing downloader lifecycle and catalog installed models only after engine verification. Record exact source, digest, quantization, license, disk size and capabilities. Avoid needless duplicate copies, but never modify Ollama's internal blob store directly.
- Establish a single exclusive GPU owner before running any benchmark; wait for in-flight work to finish, suspend new claims, unload models, check memory and run bounded tests. Restore the previous art service on failure or interruption. No concurrent local generation, public Ollama binding, secret changes, paid fallback, or experimental packages in the live Comfy environment.
- Measure art-only baseline before any new GPU benchmark. The measured delivery burst is a provisional reference, not proof of exclusive GPU use. Reproducible configuration, isolated dependency staging and model catalog/download implementation can proceed independently without running inference or modifying the live services. Keep t-010 and t-012 as prerequisites of actual benchmark execution (t-015), and retain their full acceptance criteria. Offline t-014 harness implementation and mock tests may proceed independently of those physical receipts; never enable live execution until baseline, isolated backend and model ingestion are verified and an exclusive maintenance window is authorized. Durable TextJobs and both adapters (t-016) may be implemented and mock-tested before the benchmark, with a configurable local default, not a benchmark-selected winner. The benchmark still owns default-engine selection. Shared scheduler implementation (t-017) may proceed offline; no new live inference or GPU owner is authorized by this change. Report actual reachability and evidence, not guessed measurements.

## Matched experiment

Select two supported GGUF sizes, initially around 4B and 8-9B, only after checking compatibility and free disk space. Pin exact model revisions, quantization, engine/node versions, context lengths (start at 4096), prompts, output limits and decoding settings. Use the same file digest or clearly documented equivalent weights; if templates or samplers cannot match, flag that confound. Live metadata (2026-12-11, see [ingest verification](LANGUAGE-MODEL-INGEST.md#live-upstream-metadata-verification-2026-12-11)) shows the Ollama library qwen3:4b/8b blobs differ from the official Qwen Q4_K_M GGUFs, so the matched runs import the staged HF GGUF into Ollama rather than comparing a library pull. Use fixed synthetic fixtures, no private production data or actual Todo creation.

| Workload | Check |
| --- | --- |
| Extract Todos from messy notes | JSON schema validity, precision and recall against fixture |
| Summarize long notes | Fact retention, hallucinations, length |
| Creative character description | Blind rubric for coherence and adherence |
| Short classification | Accuracy and overhead |
| Art to text to art | Verified unload, transition time and successful render |

Run at least three repetitions per workload/model/engine, cold and warm when meaningful. Capture model load time, time to first token where available, prompt ingestion/output tokens per second, total wall time, peak VRAM and host RAM, schema-valid rate, retry/OOM/failure rate, actual output and art-resume latency. Record model-specific limitations and benchmark wall-clock cost. Compare normalized art-only versus mixed jobs completed per GPU hour, accounting for job mix. If comparable runs are impossible, report why and do not declare a winner from incomparable data.

## Decision rule

First require safe handoffs and reliable art recovery; then prioritize correct structured outputs and usable quality, followed by throughput, operational simplicity and maintainability. Keep both adapters viable, choose the default only after the results are recorded. An engine that cannot safely release GPU memory is not eligible for shared production use. Begin with one concurrent local GPU job and conservative context; CPU overlap is a separate measured optimization, not assumed safe.

## Subsequent roadmap

In parallel with the hardware benchmark prerequisites: durable private TextJobs with both adapters and a configurable local default; shared scheduler with deadline targets (2 minutes through 5 days), fairness, model affinity, exclusive GPU lease and controls; existing admin console extension; persistent recurring duties in Pacific time; validated and idempotent project Todo creation with explicit permissions; sustained mixed-workload QA. See roadmap.yaml for dependencies. No changes to live services, billing, publication, or production data are authorized by this planning document alone.

## Owner host steps (Ferngrotto)

Three scripts in `ops/home-server/` cover the host-only evidence. Each writes a receipt under `D:\text-generation-receipts` for the next agent:

1. `TextGen-1-ObserveBaseline.ps1` (t-010): read-only, about 35 minutes during ordinary art-only operation.
2. `TextGen-2-StageComfyText.ps1` (t-012): isolated D: staging and hash-locked offline install. Nothing is launched and the GPU is not used. Requires Python 3.13.7.
3. `TextGen-3-EnableLanguageDownloads.ps1` (t-013): after queuing the Qwen3 4B/8B Ollama tags and Q4_K_M GGUFs in Admin > Resources, opts kr-download into language downloads and records what landed.

The t-015 benchmark still needs an owner-authorized GPU maintenance window after these receipts and the t-014 harness.

## Exclusive handoff harness (t-014)

`ops/home-server/text_benchmark_harness.py` implements the handoff used by every benchmark trial. It takes a host-wide lock file (a stale lock is never stolen) and refuses if the art queue is already paused by another owner such as LoRA training. Otherwise it pauses through the canonical `/api/art/queue/control` with a `kr-text-bench <session>` note and waits for two consecutive idle ComfyUI polls. It then calls ComfyUI `/free` and requires at least 6 GiB of free VRAM and RAM with no resident Ollama model. Each trial is bounded by a wall-clock fail-safe and samples peak VRAM and minimum free RAM. Afterwards the engine is unloaded (Ollama `keep_alive: 0`) and the release is verified. Art is resumed only if our own pause is still in place. If the release cannot be verified, art stays paused for diagnosis and the series stops. Output is JSON per trial: idle wait, settle, trial and release times, load time, prompt and output token rates, memory extremes, errors and the restore state.

Default is a dry-run plan; `--simulate` runs the full handoff against mock host and engine objects. `--live` is hard-disabled (`LIVE_EXECUTION_ENABLED = False`) until t-015 has the t-010/t-012 receipts, verified t-013 models and an authorized exclusive window. A Comfy llama.cpp engine adapter is added in t-015 alongside the staged backend. Callers get the GPU only through this lease; there is no direct chat path.

## Exclusive window runner (t-012 acceptance + t-015 series)

`ops/home-server/TextGen-4-BenchmarkWindow.ps1` imports the two staged Qwen3 Q4_K_M GGUFs into Ollama as `kr-bench-qwen3-4b-q4km` and `kr-bench-qwen3-8b-q4km`. The import is disk-only, and the Ollama blob digest must equal the staged HF digest. Each import takes its chat template and stop parameters from the library `qwen3:4b`/`qwen3:8b` tags. The script then launches `text_benchmark_window.py --live` as a one-shot PM2 app (`kr-text-bench`, autorestart off), so an SSH drop cannot strand the host.

The window runs these steps:
1. Takes the host lock, then pauses art, refusing if another owner holds the pause.
2. Waits for the current ComfyUI job, then stops live ComfyUI with PM2.
3. Starts the isolated ComfyUI 0.41.0 as a CPU-only process on loopback 8190, whose comfyui-llamacpp node owns llama-server on 8191.
4. Runs `cycles × models × engines` with cold load, warm repeats of three fixed synthetic workloads (free text, schema-constrained to-do JSON, schema-constrained sentiment JSON) and a verified release each time.
5. Stops the isolated backend, restarts live ComfyUI, resumes art only under its own pause note and times the first new art completion.

An unverified release stops the run and leaves art paused and live ComfyUI stopped.

Both engines use the same decoding: greedy, seed 7, context 4096, 256 output tokens max, thinking off, repeat penalty 1.0. Structured output uses the same JSON Schema in both engines (Ollama `format`, node `json_schema` strict). Metric definitions:

| Metric | Ollama | comfy-llamacpp |
| --- | --- | --- |
| Decode rate | `eval_count / eval_duration` | response tokens re-counted by the node's tokenizer ÷ (generation − first-chunk) seconds |
| TTFT | load + prompt eval | node first-chunk time |
| End-to-end | harness wall clock per request (includes Comfy queue overhead for the Comfy route) | same |

Prompt-processing rate is only engine-reported for Ollama. The node's result carries no usage counts for streamed llama-server responses, so it is not measured for the Comfy route.

The ComfyUI API workflow was validated against `/object_info` of the pinned ComfyUI `98cc0bf` and node `f330463`, then run end to end on a CPU llama.cpp b9957 build with Qwen3-0.6B Q8_0. All three workloads validated, the release node returned terminal `complete`, and port 8191 closed after release. The sanitized fixture is `ops/home-server/fixtures/comfy-llamacpp-todo-json-api.json`. Mixed art and text throughput is out of scope for one window: art is stopped for the series and its recovery is timed instead.
