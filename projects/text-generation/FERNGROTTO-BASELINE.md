# Ferngrotto baseline and first Ollama handoff

Evidence date: 2026-12-09 Pacific. Owner-executed terminal checks; [master issue receipt](https://github.com/silasfelinus/kind_robots/issues/7009#issuecomment-7571516256). This is partial t-010 evidence, not a completed comparative benchmark.

## Inventory

- Windows 11, RTX 3060 12 GiB, driver 610.88/CUDA 13.3, approximately 24 GB host RAM. Last disk free: C: 103.87 GiB, D: 187.84 GiB.
- Existing ComfyUI D:/comfy/comfy-fast on loopback 8188. Observed custom nodes ComfyUI-GGUF and cg-prompt-info; neither observation proves a standalone LLM execution backend. Do not install experimental dependencies in this environment.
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

The response reached the 256-token cap. The sample is coherent but incomplete; response versus thinking field attribution was not captured in the terminal excerpt. No quality conclusion, warm speed, peak memory, end-to-end completed ArtJob throughput, or second engine results are established.

## Reproducible read-only art baseline

Run the collector on Ferngrotto during ordinary art-only operation, from an updated Conductor checkout:

```powershell
python ops/home-server/text_benchmark_baseline.py --hours 1
```

This reads loopback ComfyUI history only and reports aggregate completion counts, output kinds and median execution seconds. It does not submit a render, load a model, change a queue or emit prompts/output filenames. The bounded history may be incomplete; a missing rate is not zero throughput. Pick a known continuous art-only window without LoRA training, Ollama inference, Comfy restart or history clear. Record the aggregate JSON and corroborate delivered ArtJobs with canonical completion receipts or kr-relay DONE events in the same interval. Separate image/video/audio mix, note idle intervals, and compare like-for-like workloads later. No live baseline data is claimed until that sample is collected.

## Maintenance and rollback

Choose an explicit owner-authorized window; do not interrupt an active render or training. Check ArtJob queue state, relay claims and both GPU and RAM headroom. Prevent new art and training claims before an inference test, drain existing work, verify Comfy is idle, release cached weights with /free, and wait for memory to settle. The initial manual thresholds were at least 6 GiB free VRAM and 6 GiB free RAM, not measured universal model requirements. Abort on low memory, a running job, inability to verify ownership, or timeout. Do not start text inference during normal art-only measurement.

Use a bounded keep_alive=0 request until a shared GPU lease is implemented. Verify no loaded Ollama model before restoring the prior worker/queue state; do not blindly resume a pre-existing pause. If unload or health fails, preserve the pause and diagnose instead of starting competing GPU work. Do not delete models, restart unrelated services, expose endpoints, or alter live Comfy dependencies. Verify a real delivered art completion when resuming. This manual procedure is not a substitute for t-014/t-017 automated arbitration.

## Remaining t-010 acceptance evidence

Actual timed art-only throughput and delivery corroboration, exact installed Comfy version and verified observation-window coverage. The host inventory and first manual transition are recorded; keep the task open until those missing checks are satisfied.
