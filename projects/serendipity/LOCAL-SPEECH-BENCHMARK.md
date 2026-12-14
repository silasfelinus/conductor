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
