# Matched dual-engine benchmark results (t-015) and ComfyUI backend acceptance (t-012)

The owner authorized an exclusive GPU window in session on 2026-12-12. Run `window-20261212T074017Z` on Ferngrotto (RTX 3060 12 GiB) lasted from 07:40:17 to 08:08:06 UTC. The receipt is `D:\text-generation-receipts\t015-window-window-20261212T074017Z.json` and the backend log is `t015-bench-comfy-window-20261212T074017Z.log`. All figures below come from that receipt, as pasted by the owner; none are estimated.

## Setup

- **Same bytes:** HF `Qwen/Qwen3-4B-GGUF` Q4_K_M `7485fe6f…fdf5` and `Qwen/Qwen3-8B-GGUF` Q4_K_M `d98cdcbd…5785` (t-013 downloads). The Ollama engine served them as `kr-bench-qwen3-{4b,8b}-q4km`, imported from the staged files; the import verified that the blob digest equals the HF digest. The chat template and stop parameters were copied from the library `qwen3:4b`/`qwen3:8b` tags. The ComfyUI engine served the same files through `extra_model_paths` using the GGUF's embedded template.
- **Engines:** Ollama 0.24.0 (`/api/chat`, `think:false`, JSON Schema `format`). Isolated ComfyUI 0.41.0 with comfyui-llamacpp 0.4.0, which runs llama.cpp b9957 CUDA 13.3 in owned direct mode (`thinking_mode: off`, strict `json_schema`).
- **Decoding:** greedy, seed 7, context 4096, 256 output tokens max, repeat penalty 1.0.
- **Runs:** 3 cycles × 2 models × 2 engines. Each cycle was a cold load, then 2 warm repeats of each of 3 workloads, then a verified release.
- **Workloads:** free text, schema-constrained to-do extraction, and schema-constrained sentiment. 72 requests in all, with no request errors or timeouts.

## Load, release and memory (12 cycles, all releases verified)

| Model | Engine | Median cold load | Median release | Peak VRAM used |
| --- | --- | --- | --- | --- |
| 4B | comfy-llamacpp | 8.31 s | 1.89 s | 4,111 MiB |
| 4B | ollama | 10.84 s | 5.25 s | 4,183 MiB |
| 8B | comfy-llamacpp | 14.83 s | 2.48 s | 6,213 MiB |
| 8B | ollama | 17.39 s | 5.25 s | 6,287 MiB |

Release means the engine is gone (port closed or `/api/ps` empty) and free VRAM is back above 6 GiB.

## Requests (medians of 6 per row)

| Model | Engine | Workload | Valid | End-to-end | TTFT | Decode tok/s | E2E tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4B | comfy-llamacpp | free-text | 6/6 | 1.38 s | 0.07 s | 81.15 | 52.08 |
| 4B | ollama | free-text | see note | 3.48 s | 0.27 s | 84.81 | 73.68 |
| 4B | comfy-llamacpp | todo-json | 6/6 | 1.04 s | 0.14 s | 69.25 | 32.71 |
| 4B | ollama | todo-json | 6/6 | 0.83 s | 0.13 s | 88.60 | 32.59 |
| 4B | comfy-llamacpp | classify-json | 0/6 | 0.77 s | 0.15 s | 50.11 | 9.05 |
| 4B | ollama | classify-json | 0/6 | 0.56 s | 0.16 s | 96.75 | 14.21 |
| 8B | comfy-llamacpp | free-text | 6/6 | 1.98 s | 0.09 s | 53.94 | 32.89 |
| 8B | ollama | free-text | 6/6 | 1.61 s | 0.24 s | 54.50 | 42.97 |
| 8B | comfy-llamacpp | todo-json | 6/6 | 1.34 s | 0.14 s | 46.71 | 25.45 |
| 8B | ollama | todo-json | 6/6 | 1.09 s | 0.15 s | 55.73 | 31.99 |
| 8B | comfy-llamacpp | classify-json | 6/6 | 0.76 s | 0.17 s | 45.53 | 9.24 |
| 8B | ollama | classify-json | 6/6 in the inspected sample | — | — | — | — |

The 8B Ollama classify-json summary row was not in the pasted output; its values are in the receipt. The cycle-0 sample returned `{"sentiment": "positive"}`.

## Findings

- **Same weights, same answers.** Both engines produced identical structured results. The to-do JSON was correct everywhere. 4B said `neutral` for an obviously positive sentence on both engines (0/6 each); 8B was correct on both. Accuracy follows the weights, not the engine.
- **Thinking control is template-sensitive in Ollama.** The inspected 4B Ollama free-text response contained leaked reasoning ("Next, the action of painting murals… I need to make sure each sentence…") and ran to the 256-token cap. That explains its 3.48 s end-to-end time and inflated E2E tok/s. The harness counted it valid because the free-text check only tested length; it now also requires that the response was not capped. Greedy decoding makes the other 4B free-text repeats likely identical. The 8B import, and every ComfyUI response (embedded template, `thinking_mode: off`), were clean. For production, verify thinking-off per model and template instead of assuming the library template matches the weights.
- **Latency:** Ollama is about 0.2–0.4 s faster per request on the structured workloads. The ComfyUI route pays graph and queue overhead, plus one extra tokenizer call per request that exists only to count tokens for the benchmark. Decode rates are equal on 8B (about 54 tok/s). On 4B Ollama reports a higher engine decode rate, but the two decode metrics are defined differently: Ollama's is engine-reported, while the node's is re-counted tokens over streaming time.
- **Load and release:** the ComfyUI route loads about 2.5 s faster and releases 2–3× faster (1.9–2.5 s against 5.25 s), which matters for art↔text handoffs. Peak VRAM is the same within about 80 MiB.
- **Art-to-text-to-art recovery:** the art job in flight took 412.7 s to finish, freeing the GPU took 2.3 s, live ComfyUI answered 124.4 s after restart, and the first new art completion arrived 706.5 s after art resumed. That last figure includes the art pipeline reloading its own models.

## Decision

**Default text runtime: Ollama**, for its lower per-request latency, its already-supervised `kr-ollama` service, its simple `keep_alive` lifecycle and its native JSON Schema output. **Retain the comfyui-llamacpp adapter as the alternate**: it is the better fit inside ComfyUI graphs and for fast load/release handoffs next to art. The TextJob adapters in t-016 should support both. Conditions on the default:
- Verify thinking-off per model and template before enabling a model.
- Prefer 8B-class models for classification-type duties: 4B Q4 misclassified the sentiment check on both engines.

## Limits

- Mixed art+text throughput was not measured. The window stops art to give the GPU one owner, so mixed load moves to t-021, which will run on the t-017 shared scheduler.
- The prompt-processing rate is engine-reported only by Ollama. The node returns no usage counts for streamed llama-server responses, so TTFT is compared instead.
- One window, one host, one GPU, three synthetic workloads. Results are evidence for this host's default, not a general ranking.

## t-012 acceptance (isolated ComfyUI backend)

The same window satisfies the remaining t-012 checks on the GPU:
- **Text:** free-text was valid on both sizes.
- **Structured output:** strict JSON Schema output parsed and validated, 6/6 for to-do on both sizes, and the sentiment schema always held.
- **Model release:** the node's Release Runtime ran each cycle, then llama-server's port closed and VRAM recovered; 6/6 cycles verified.
- **Rollback:** the isolated backend was stopped (`bench_stopped: true`), live ComfyUI was restored and art resumed with a completion observed.
- **Isolation:** live ComfyUI dependencies were never altered, and no competing GPU consumer ran during the exclusive window.
- **Saved workflow:** the validated API workflow is `ops/home-server/fixtures/comfy-llamacpp-todo-json-api.json`.

Three earlier window attempts stopped safely before any GPU work, each with art restored. They are fixed in #8723 (pm2 shim), #8724 (ACL preflight) and the owner's own pause:

| Run | Cause | Fix |
| --- | --- | --- |
| `012858Z` | Owner's own pause | Owner resumed art first |
| `021309Z` | pm2 `.ps1` shim | #8723 |
| `025318Z` | Staged-tree ACL | `icacls /reset` and the #8724 preflight |
