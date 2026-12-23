# Local speech candidate and benchmark (t-027)

Status: owner-run staging and GPU window ready (SpeechGen-1 to 3); not yet run on Ferngrotto.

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

## Owner-run sequence (2026-12-19)

Reuses the verified text stack instead of a second Python and torch install.
The speech process runs `D:\comfy-text-benchmark\venv` and its ComfyUI 0.41.0
source unchanged, with `--base-directory D:\comfy-speech-benchmark` (own
custom_nodes, models, output) and `PYTHONPATH` set to
`D:\comfy-speech-benchmark\site-overlay`. The overlay holds only what the
pinned node adds; torch, torchvision and numpy are always the text venv's own
and are never shadowed. The text backend never sees the overlay. Every speech
child runs with `HF_HUB_OFFLINE=1`, so the node cannot auto-download.

`openai-whisper` is left out of the overlay: only the node's transcription
helper imports it, inside try/except, and PyPI ships it as source only.

1. `SpeechGen-1-CheckDependencies.ps1` (read-only, no install, no GPU).
   Lists speech snapshots already in the known roots, then runs a pip dry-run
   inside the text venv with every installed version as a constraint.
   torchaudio no longer shares torch's version number (2.9 and later build on
   the stable libtorch ABI and declare `torch>=`), so the check asks for
   `torchaudio>=2.9.1` and the lock refuses any wheel without the shared CUDA
   tag. First owner run (2026-12-22) found no `torchaudio==2.15.0+cu132`;
   the newest CUDA 13.2 build is 2.11.1+cu132. A compatible result writes a
   `speech-resolution-*` folder with the report, hash lock and summary under
   `D:\speech-receipts`. A conflict names the package; rerun with
   `-AllowUpgrade <name>` to let only the overlay carry a newer copy.
2. `SpeechGen-2-Stage.ps1 -Resolution speech-resolution-*` (downloads,
   owner-authorized). Models: reuse a verified snapshot or download the pinned
   revisions (about 7 GB) and verify every file. Node: pinned checkout into
   `custom_nodes\ComfyUI-QwenTTS`, requirements blob checked. Overlay:
   `--no-deps --require-hashes --only-binary` into a temp folder, published
   only after success, then an import check that torchaudio has torch's CUDA tag,
   transformers is at least 4.57.0 and CUDA was not initialised. ACLs are
   reset so the PM2 account can read the new trees.
3. `SpeechGen-3-BenchmarkWindow.ps1` (exclusive GPU window, about 20 minutes).
   One-shot PM2 app `kr-speech-bench`. Native SAPI is timed on the same lines
   first. Then the shared GPU lease, art pause, live ComfyUI stop, and per
   cycle and model size: start the isolated speech process (loopback 8192),
   one cold render, warm renders of both lines and both stock speakers with
   distinct seeds, a final render with `unload_models=True`, a check that the
   node itself returned the VRAM, process stop and a second VRAM check. Art
   resumes only when every release verified. Receipt:
   `D:\speech-receipts\t027-window-<session>.json`.

Measured per render: submission to complete FLAC, audio duration from the
FLAC header, real-time factor, peak VRAM, minimum free RAM. First playable
audio stays null: SaveAudio writes complete files only.

Not covered by this slice: routing production `qwen-tts` ArtJobs. Kind Robots
already holds them back from any relay that does not advertise the exact
model revision (`qwenSpeechRevisions`). The relay should advertise it only
after a passing window receipt and an owner decision on where the node runs
(live ComfyUI or the isolated process under the GPU lease). Companion reply
speech stays on browser speech until the warm reply numbers are known.

## First window result and transformers pin (2026-12-22)

The first owner window (session speech-20261222T100908Z) produced no Qwen
audio. The 0.6B process started in 43.6 s, then the first render failed: the
node's bundled `qwen_tts` 12 Hz tokenizer does not import under the text
venv's transformers 5.27.1 (`check_model_inputs()` changed signature). The
node swallows that error and reports a missing `Qwen3TTSTokenizerV1Config`.
The window then could not confirm the speech process stopped (fixed by
killing the launcher's process tree, Conductor #9237) and left art paused
until the owner lifted it. Native SAPI on the same run: 0.16 s median for the
reply line, real-time factor 0.007.

The overlay now pins transformers 4.57.3 for the speech process only, with
the `tokenizers` and `huggingface-hub` versions it accepts; the text venv keeps
5.27.1. The import check after staging also imports the node's 12 Hz
tokenizer module, so this failure is caught before any GPU window. Restaging
keeps the earlier overlay beside the new one as
`site-overlay.previous-<resolution>` instead of deleting it.

## First rendered Qwen audio, rough numbers (2026-12-22)

The owner window that started about 21:25Z was the first to render Qwen
audio on Ferngrotto: no early stop, no error, live ComfyUI restarted and art
resumed. The numbers are rough. A cleanup of stray processes restarted live
ComfyUI partway through the window, so live ComfyUI may have shared the GPU
with the speech process. The owner chose to record them as rough rather than
rerun ("Record as rough", 2026-12-22 22:29Z).

| Engine | Warm reply median | Warm real-time factor | Process ready | Peak VRAM |
|---|---|---|---|---|
| Qwen3-TTS 1.7B CustomVoice | 22.312 s | 5.17 | 14.563 s, 14.594 s | 7147 MiB |
| Qwen3-TTS 0.6B CustomVoice | 29.539 s | 5.101 | 56.938 s, 14.625 s | 11939 MiB |
| Native Windows SAPI | 0.113 s | 0.009 | n/a | n/a |

Node and process releases were verified for every cycle of both sizes. The
0.6B row was read back from the receipt on 2026-12-23: 12 renders, none
failed, cold first renders 241.937 s and 56.625 s. The 0.6B cycles ran first,
which is when the cleanup restarted live ComfyUI, so its near-full peak VRAM
(11939 of 12288 MiB) and slow cold render most likely include live ComfyUI's
share (inferred). Even so, the smaller voice was no faster than the larger
one when warm. First audio is not measured, because SaveAudio writes complete
files only.

Reading: at about five times slower than real time, neither Qwen voice
fits live companion replies. A cleaner run would not plausibly close a gap
against 0.11 s for Windows speech. Site speech stays on the browser voice.
`qwenSpeechRevisions` stays unadvertised by the relay. Whether production
qwen-tts ArtJobs run at all, and where, stays the owner's decision.

Cause of the stray processes, recorded for later windows: pm2's Windows stop
can return while the ComfyUI engine keeps running, unsupervised, on 8188.
Since Conductor #9265, both GPU windows reap a positively identified ComfyUI
engine on 8188 after `pm2 stop` and before `pm2 start`, and stop early naming
the PID for anything else holding the port.
