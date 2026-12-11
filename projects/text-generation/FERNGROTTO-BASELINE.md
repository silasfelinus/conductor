# Ferngrotto baseline and first Ollama handoff

Evidence date: 2026-12-09 Pacific. Owner-executed terminal checks; [master issue receipt](https://github.com/silasfelinus/kind_robots/issues/7009#issuecomment-7571516256). This records t-010 host evidence, not a completed comparative benchmark.

## Inventory

- Windows 11, RTX 3060 12 GiB, driver 610.88/CUDA 13.3, approximately 24 GB host RAM. Last disk free: C: 103.87 GiB, D: 187.84 GiB.
- Existing ComfyUI 0.39.0 (confirmed through /system_stats), D:/comfy/comfy-fast on loopback 8188. Observed custom nodes ComfyUI-GGUF and cg-prompt-info; neither observation proves a standalone LLM execution backend. Do not install experimental dependencies in this environment.
- Native Ollama 0.24.0, D:/ollama/ollama.exe, loopback 11434, D:/ollama/models. Qwen3-4B-Instruct-2507 GGUF Q4_K_M (Ollama short ID 1bc53942a758; full GGUF digest still to record). Model store measured 2,497,283,313 bytes including metadata.
- Ubuntu WSL Ollama disabled. Original model store copied and diff-verified before removal by owner; Windows model list still succeeds. No WSL disk compaction necessary.
- PM2 services: comfyui, hss-cms, kr-download, kr-lora-train, kr-relay, kr-ollama. Native server PID matched PM2 and TCP port owner. Process list saved; reboot persistence untested. Keep all secrets out of reports.
- Existing LoRA worker pauses the art queue, drains ComfyUI, and calls /free. Its pause is not a shared exclusive GPU lease; a training worker can resume its own pause. Do not assume queue state alone excludes races.

## Observed transitions

| Measurement | Result |
| --- | --- |
| Before Comfy unload | 5009 MiB free VRAM; 3.62 GiB free RAM |
| Immediately after unload | 10607 MiB free VRAM; approximately 175 MiB free RAM |
| After memory settled | 10607 MiB free VRAM; 10.92 GiB free RAM |
| First Ollama load | 75.53 s |
| First generation | 256 tokens, 87.68 tokens/s; 78.8 s total |
| GPU placement | 37/37 layers; weights 2.3 GiB, KV cache 576 MiB, graph 145 MiB |
| After Ollama unload | 10593 MiB free VRAM; no loaded model in ollama ps |
| Return to art | Relay and LoRA workers online; Comfy queue subsequently showed a running render |

The response reached the 256-token cap. The sample is coherent but incomplete; response versus thinking field attribution was not captured in the terminal excerpt. No quality conclusion, warm speed, peak memory, or second engine results are established. The subsequent delivery sample below supplies observed end-to-end art cadence.

## Reproducible read-only art baseline

Run the collector on Ferngrotto during ordinary art-only operation, from an updated Conductor checkout:

```powershell
python ops/home-server/text_benchmark_baseline.py --hours 1
```

This reads loopback ComfyUI history only and reports aggregate completion counts, output kinds and median execution seconds. It does not submit a render, load a model, change a queue or emit prompts/output filenames. The bounded history may be incomplete; a missing rate is not zero throughput. Pick a known continuous art-only window without LoRA training, Ollama inference, Comfy restart or history clear. Record the aggregate JSON and corroborate delivered ArtJobs with canonical completion receipts or kr-relay DONE events in the same interval. Separate image/video/audio mix, note idle intervals, and compare like-for-like workloads later. No live baseline data is claimed until that sample is collected.

## Maintenance and rollback

Choose an explicit owner-authorized window; do not interrupt an active render or training. Check ArtJob queue state, relay claims and both GPU and RAM headroom. Prevent new art and training claims before an inference test, drain existing work, verify Comfy is idle, release cached weights with /free, and wait for memory to settle. The initial manual thresholds were at least 6 GiB free VRAM and 6 GiB free RAM, not measured universal model requirements. Abort on low memory, a running job, inability to verify ownership, or timeout. Do not start text inference during normal art-only measurement.

Use a bounded keep_alive=0 request until a shared GPU lease is implemented. Verify no loaded Ollama model before restoring the prior worker/queue state; do not blindly resume a pre-existing pause. If unload or health fails, preserve the pause and diagnose instead of starting competing GPU work. Do not delete models, restart unrelated services, expose endpoints, or alter live Comfy dependencies. Verify a real delivered art completion when resuming. This manual procedure is not a substitute for t-014/t-017 automated arbitration.

## Owner-executed follow-up: actual relay delivery cadence

On 2026-12-09 PT, the owner fetched main and ran the merged collector without changing the worktree. ComfyUI reported version 0.39.0. The collector window was 17:58:26–18:58:26 PT (01:58:26–02:58:26 UTC on Dec 10). It returned 200 history entries, cap reached, older start evidence present, zero missing terminal timestamps and zero completions in that interval. It correctly returned null for throughput. This later window cannot measure the earlier active delivery burst.

The same host's kr-relay log supplied 15 successful image delivery receipts, ArtJobs 82130–82144 / ArtImages 288428–288442. The contiguous post-handoff burst was:

| Pacific time | ArtJob | ArtImage |
| --- | --- | --- |
| 17:19:17 | 82133 | 288431 |
| 17:21:27 | 82134 | 288432 |
| 17:23:09 | 82135 | 288433 |
| 17:25:22 | 82136 | 288434 |
| 17:26:48 | 82137 | 288435 |
| 17:28:45 | 82138 | 288436 |
| 17:30:20 | 82139 | 288437 |
| 17:32:29 | 82140 | 288438 |
| 17:34:36 | 82141 | 288439 |
| 17:36:44 | 82142 | 288440 |
| 17:38:20 | 82143 | 288441 |
| 17:40:21 | 82144 | 288442 |

12 delivered images, 11 inter-completion intervals over 1,264 seconds; mean 114.91 seconds, median 121 seconds, observed delivery cadence 31.33 images/hour (11 * 3600 / 1264). This is an extrapolated active-burst rate, not an observed full-hour total. The earlier 82130–82132 completed at 16:51:57, 16:53:26 and 16:55:33; do not combine the intervening gap with the active burst.

The log proves successful relay completion receipts, not uninterrupted GPU exclusivity. The same output included historical missing relay_media_agent.py and a LoRA-import Z:/ network error, without timestamps for those errors. Main contains the wrapper; a fetch alone does not update the host's worktree. Check current file and service status before attributing those errors to the current process or restarting anything.

Use an explicit historical window for engine-side comparison:

```powershell
python ops/home-server/text_benchmark_baseline.py --hours 0.4 --end 2026-12-09T17:41:00-08:00
```

This targets 17:17–17:41 PT. History retention or restart may prevent matching it, so do not claim measured execution rate from a null result.

## Remaining t-010 evidence

The host inventory, version, measured delivery cadence and successful image receipts are now available. Independent confirmation that the active burst was free of text generation/LoRA training and a same-window engine sample remain outstanding. Treat the 31.33/hour figure as a provisional delivery reference until those checks are recorded; do not label it a controlled exclusive-GPU benchmark. No live service mutation was performed.

## Same-window passive collection

Run `python ops/home-server/observe_art_baseline.py --minutes 30 --interval 15` during ordinary art operation on Ferngrotto. It reads the fixed local Comfy queue/history and Ollama `/api/ps`, and observes only newly appended bytes of the configured `kr-relay.out.log` and `kr-lora-train.out.log` under the existing home-server logs directory. No GPU workload, queue mutation, credential access or service changes occur. Output is aggregate JSON only. Rotation, truncation, incomplete boundaries or unavailable logs are reported as missing evidence; duplicate job receipts are deduplicated and conflicting receipts suppress the rate. The common observation window distinguishes delivered ArtJobs from engine completions and records sampled loaded Ollama models and training log activity. Neither an empty training log nor empty sampled Ollama state proves continuous exclusivity; corroborate with the operator's workload history and review interruptions. Capture the actual JSON receipt before closing t-010. The collector has not been run on the host.

## Owner-run same-window receipt (2026-12-11)

Owner ran `TextGen-1-ObserveBaseline.ps1` on Ferngrotto, 12:53:31–13:23:31 PT (20:53:31–21:23:31 UTC), receipt `D:\text-generation-receipts\t010-baseline-20261211T205320Z.txt`. **Owner statement:** the GPU was processing Wan animation jobs only, with no ordinary still-image art, no LoRA training and no text inference.

| Signal | Result |
| --- | --- |
| Samples | 117 at 15 s; Ollama loaded in 0 (also empty before and after); ComfyUI running in 109, unreachable in 5 (busy, not restarted) |
| Training log | available, 0 activity lines |
| Relay deliveries | 4 unique ArtJobs (2 image, 2 video), 8.0 deliveries/hour observed |
| Comfy engine completions in window | 4 successful, 0 failed, median execution 328.92 s |
| Comfy last hour | 6 successful, 0 failed, median execution 599.78 s |
| Host | 6 PM2 services online; host RAM usage 91.2 % at start; preflight shows no isolated text backend staged yet |

Valid as a **corroborated exclusive-GPU baseline for the Wan animation workload**: owner confirmation plus empty Ollama samples and zero training activity close the overlap question for this window. It is not a still-image baseline and must not be compared with image-only throughput. The earlier 31.33 images/hour burst remains the provisional still-image reference. The collector's Comfy history classified all four engine completions as image outputs, while the relay recorded two videos; treat Comfy output kind as unreliable for Wan jobs and use relay receipts for the mix.

Consequences for t-015: measure each benchmark's before/after art window on the same workload mix, recorded with relay receipts. At 91 % host RAM during Wan work, the harness's 6 GiB free-RAM gate will refuse until ComfyUI `/free` releases memory, as designed; if it still refuses, schedule the window when no animation batch is running.
