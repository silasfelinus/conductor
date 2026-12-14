# Local speech candidate and benchmark (t-027)

Status: offline fixture and candidate selection, not installed or benchmarked.

## Candidate

1038lab/ComfyUI-QwenTTS at commit
`d8122a8ba835b65fd65c113d2b273b1ad1579293` (GPL-3.0 source).
The pinned AILab_QwenTTS.py exposes CustomVoice Advanced with both model
sizes, explicit CUDA/bf16, SDPA and model unload. The Qwen checkpoints are
Apache-2.0. The node requires torch >=2.9.1 and transformers >=4.57.0,
among other dependencies; do not install into production ComfyUI.
Review GPL obligations before distributing any bundled node code.

Sources:
- https://github.com/1038lab/ComfyUI-QwenTTS/tree/d8122a8ba835b65fd65c113d2b273b1ad1579293
- https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice/tree/85e237c12c027371202489a0ec509ded67b5e4b5
- https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe

## Safe staging and comparison

Use D:/comfy-speech-benchmark, separate Python environment and separate loopback
ComfyUI. First lock dependencies and verify full model snapshot, tokenizer
and weights against upstream hashes. The node can auto-download; keep the
isolated inference process offline, with complete local snapshots.
The new offline fixture builder emits eight fixed API graphs, comparing both
model sizes, two synthetic workloads and two stock speakers. Compare the same
words with the existing native SAPI voice for latency, not speaker identity.

`python ops/home-server/comfy_speech_benchmark.py` prints the plan only.
`--object-info <saved-json>` validates against an isolated engine schema receipt.
`--verify-weight <0.6B-or-1.7B> <local-model.safetensors>` hashes the main weight.
Neither starts an engine, downloads dependencies, claims a job or uses the GPU.

For the future authorized live window: acquire the existing OS GPU lease,
confirm ComfyUI idle, Ollama unloaded, and memory headroom; use isolated
processes only. Cold/warm repeats need distinct seeds to avoid graph-cache
hits; explicitly unload after warm trials and verify VRAM recovery before
returning the lease. Record actual first playable audio separately from
complete-file render time; SaveAudio provides only the latter. Record peak
RAM/VRAM, audio duration, real-time factor and release receipt. Never infer
latency from model size.

## Integration boundary

For bulk Kind Radio audio, reuse the durable ArtJob and media delivery path,
not a second GPU worker. Confirm actual audio artifact types, ownership and
delivery before registering any workflow. For Serendipity keep local SAPI
as the immediate fallback; streamed neural speech needs independent
latency and feedback-loop testing. No paid fallback.

Use Base for reference-derived identity and 1.7B VoiceDesign for original
voice creation in the next phase; neither is in this initial benchmark.
A reference voice is not an audio LoRA. Training compatibility, rights,
dependency lock, full hashes and physical trial remain unverified.

## Isolated pinned snapshot staging

The model node's local lookup accepts any nonempty model directory. Do not
use directory existence as a readiness check. The explicit model staging tool
`ops/home-server/stage_comfy_speech_models.py` uses the two pinned upstream
tree revisions. It checks the complete 13-file inventory (including four
speech-tokenizer files), matches the committed main weight SHA256, validates
both weight SHA256 digests and all regular Git blob hashes, and publishes a
model directory only after verifying every file. It refuses unexpected files,
redirected paths, insufficient free space or a corrupt existing snapshot.
Public metadata is fetched fresh from the exact revision; the API response
is not a substitute for a cryptographically signed manifest.

Default invocation is plan-only. On Ferngrotto, after explicit authorization
for the isolated download, `--stage --authorize-staging "<owner receipt>"`
stages both snapshots (approximately 7 GB together, plus 10 GiB free reserve).
`--verify` fetches public metadata and hashes existing files without downloading
weights. Both accept `--size 0.6B` or `--size 1.7B`. Models are staged under
D:/comfy-speech-benchmark/models/TTS/Qwen3-TTS/<model-name>.
Configure only the isolated ComfyUI instance's tts path to
D:/comfy-speech-benchmark/models/TTS before running it. Do not point production
ComfyUI at this directory or load the node until isolated dependencies are
locked and the GPU window authorized. No runtime capability is advertised by
this tool, even after successful staging. No model downloads or actual inference
have been performed by the connector agent.

Pinned source inventories:
- https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice/tree/85e237c12c027371202489a0ec509ded67b5e4b5
- https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe


## Cross-project reuse (2026-12-14, owner feedback)

Do not reinstall the text-generation stack. Its owner-run receipts in
[COMFY-TEXT-BACKEND.md](../text-generation/COMFY-TEXT-BACKEND.md),
[BENCHMARK-RESULTS-2026-12-12.md](../text-generation/BENCHMARK-RESULTS-2026-12-12.md)
and [MIXED-LOAD.md](../text-generation/MIXED-LOAD.md) establish the existing
D:/comfy-text-benchmark ComfyUI 0.41.0 checkout, Python 3.13.7, hash-locked
87-wheel environment (torch 2.15.0+cu132), digest-verified Qwen3 4B/8B GGUFs,
Ollama default, 72 benchmark requests with no errors and 12 verified releases.
Reuse the shared GPU lease, benchmark harness, verified dependency tooling
and ArtJob media path. Check speech-node compatibility against the existing
isolated environment before deciding on any additional dependency installation;
do not modify the working art or text installation. A separate speech process
does not imply a duplicate checkpoint or Python installation.

The GGUF language models are not Qwen3-TTS CustomVoice snapshots. The current
receipts do not establish whether speech weights already exist on Ferngrotto.
The speech staging utility now provides `--inventory`, a local, read-only,
network-free inspection of the three known engine roots. `--verify` and
`--stage` check for existing complete snapshots at those roots first. A
verified existing snapshot is reused by path; no copy or redownload. A present
but invalid snapshot blocks duplicate downloads for review. Missing in known
roots is not proof of absence elsewhere (including a custom tts path or HF
cache). Check any additional owner-confirmed model location before authorizing
downloads. Point the isolated speech process at the verified existing TTS
root only after confirming compatible dependencies and exclusive GPU ownership.
No actual host discovery was run by the connector agent.
