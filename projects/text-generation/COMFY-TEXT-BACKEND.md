# Isolated ComfyUI text benchmark candidate (t-012)

## Selection

The live environment is ComfyUI 0.39.0 at D:/comfy/comfy-fast. Its observed ComfyUI-GGUF and cg-prompt-info nodes do not establish a standalone text generator. Keep those nodes and all existing Python dependencies untouched.

Select [Setmaster/comfyui-llamacpp 0.4.0](https://github.com/Setmaster/comfyui-llamacpp/releases/tag/0.4.0) as the benchmark candidate, pinned to [f330463e2d077707b73082c7717dd23803ff5f58](https://github.com/Setmaster/comfyui-llamacpp/commit/f330463e2d077707b73082c7717dd23803ff5f58). Its release documents Windows text, structured JSON, cancellation, release and diffusion handoff testing with ComfyUI 0.41.0, Python 3.13.7 and llama.cpp b9957. That is upstream evidence on different hardware, not Ferngrotto verification. An externally owned server is not automatically stopped by the node; use owned direct mode and prove release.

The alternative of embedding llama-cpp-python inside the live ComfyUI process risks conflicting wheels and residency. A separate executable gives us an observable process boundary. This compares an Ollama route with a Comfy-orchestrated llama.cpp route; neither is declared faster or the default.

## Staging contract

Use the versioned `ops/home-server/comfy-text-benchmark.json` manifest.

- Dedicated D:/comfy-text-benchmark, own Python 3.13.7 venv and ComfyUI 0.41.0 checkout. The ComfyUI release commit is pinned to 98cc0bf84b7cb1383654c5b402e7612d875d6d22. Resolve the dependencies/frontend lock before installing. Do not install from a moving branch.
- Pin the custom node commit above and official llama.cpp b9957 Windows x64 CUDA build and matching runtime archive. The official CUDA 13.3 x64 executable and runtime archive byte counts and SHA-256 values are pinned from the GitHub release API. Extract only into a new dedicated directory. Do not copy isolated DLLs into the production environment.
- Use verified GGUF files under D:/language-models/gguf. Configure the isolated Comfy model root or link only within its dedicated tree; do not modify the live model configuration or Ollama blobs. Match the Ollama model weights by digest where possible.
- Keep ports 8190 (Comfy) and 8191 (owned llama-server) loopback only, separate from live 8188/11434. No PM2 autorestart or always-on benchmark service.
- No new inference before t-010 and exclusive handoff authorization. Check setup dependencies and release pins offline; do not run arbitrary package installation on the existing art environment.

The preflight reads only fixed paths and configuration; no source checkout, network request, dependency installation or runtime start:

```powershell
& 'C:\Python312\python.exe' 'D:\code\Conductor\ops\home-server\comfy_text_preflight.py'
```

It reports file presence, not actual versions or integrity, and never authorizes launch. Missing paths are expected until physical staging. After staging, use the upstream Setup Check only in the isolated runtime within an authorized window. Verify loopback binding and no competing workloads first.

## Explicit physical staging (not executed)

The manifest now pins the exact core and node commits and both [official b9957 CUDA 13.3 Windows archives](https://github.com/ggml-org/llama.cpp/releases/tag/b9957). CUDA 13.3 is the candidate matching the earlier owner-reported driver capability; runtime compatibility remains unverified. Combined compressed size is 553,249,359 bytes.

Run `stage_comfy_text.py` without arguments to inspect the plan. The explicit `--stage` option checks the isolated D: root, fetches detached pinned Git checkouts, verifies both archive sizes and SHA-256 values, safely extracts into a temporary directory, then publishes the binary directory without overwriting. It never launches an engine or installs Python packages. Existing source checkouts are accepted only at the pinned commit, expected remote and without tracked changes; an existing binary directory stops staging rather than overwriting. No automatic deletion or repair. The working production path is never a target.

After physical staging, separately resolve the isolated Python 3.13.7 dependencies using the dedicated venv interpreter and staged pinned ComfyUI/node requirements. Inspect these inputs first; choose the official PyTorch wheel index only after checking driver compatibility. The llama.cpp CUDA DLL pin is not evidence of a matching torch requirement.

Use an isolated pip dry-run with `--ignore-installed --only-binary=:all: --report` for the entire dependency set including the selected torch build. Save the report under the dedicated D: benchmark root. `lock_comfy_text_dependencies.py` converts it to sorted exact-version SHA-256 requirements, rejecting non-Windows targets, direct or yanked dependencies, source archives, unapproved hosts, mismatched wheel names, duplicate packages and missing hashes. It does not resolve or install anything.

Retain the original report, requirements inputs, selected index, pip version and lock together. The lock is a receipt of one resolution, not proof of runtime compatibility. Before an authorized isolated install, obtain the exact wheel set from the approved indexes with hash checking, then use a local wheelhouse and `--no-index --require-hashes --only-binary=:all:`; run pip check afterwards. Never change the production venv. No report has yet been captured on Ferngrotto. No inference until the exclusive GPU window.

## Acceptance run (not yet executed)

1. Record the exact model SHA, engine/node revisions, context 4096, serial mode, and actual GPU/RAM headroom. Use fixed synthetic prompts only.
2. Run the upstream Quick Text and Canonical Structured JSON workflow templates in owned direct mode. Validate text content and actual parsed JSON independently; inspect output through Comfy history. Save a sanitized API workflow fixture after validating real node IDs and sockets.
3. Release after generation; confirm terminal release status, owned process exit and port closure, no loaded Ollama model, and recovered VRAM. A Boolean acknowledgement alone is not completion.
4. Shut down only the isolated benchmark process and restore the prior art state. Verify an actual art delivery before claiming a safe handoff.
5. If a staged dependency is incompatible, stop and preserve evidence. Do not update live ComfyUI. Rollback consists of leaving the isolated installation stopped; preserve models and logs, remove only explicitly approved isolated files later.

Remaining: physical staging, exact Python dependency lock, actual text/JSON/release results and safe return to art. No host command has been executed by this implementation.

## Pinned dependency resolution inputs

The exact upstream core and node `requirements.txt` files were checked at the pinned commits. Their Git blob IDs are `942822a7aba4cc04b2c2386fa5e775712be45ecc` and `d7a9cb4f36e284e54366bc581599be98be8dbfa6`. The core pins frontend 1.55.17, workflow templates 0.11.84, embedded docs 0.5.14, comfy-kitchen 0.2.37 and comfy-aimdo 0.5.6. The node requires aiohttp, numpy, Pillow, psutil and requests with minimum versions, not a second embedded llama runtime.

`resolve_comfy_text_dependencies.py --torch <exact CUDA wheel version>` prints the isolated dry-run command without executing it. The CUDA torch build is an explicit choice after driver verification, not inferred from the llama.cpp CUDA DLLs. The explicit `--resolve` option validates the staged requirement blob IDs, checks native Windows CPython 3.13.7 and the dedicated venv, removes inherited pip/Python configuration, resolves wheels only, and stores the report, validated hash lock and resolution inputs in a new isolated directory. It never installs a package or starts a service. A dry run can still consume network/disk resources; execute only on the authorized host. The actual wheel resolution is not yet captured.

## Verified wheelhouse staging

`stage_comfy_text_wheels.py dependency-resolution-<id>` validates the original report, pinned resolution inputs and exact saved lock and prints a plan. `--stage` fetches the exact approved HTTPS wheel URLs without redirects, proxies or resolver changes, enforces a 10 GiB free-space reserve and 8 GiB per-wheel / 32 GiB total limits, and validates each SHA-256 before publishing the isolated wheelhouse. Existing wheelhouses are only reused after complete filename and hash verification. CPython 3.13 ABI checks reject incompatible native wheels. It never installs or launches anything. Retain the report, lock and wheelhouse for the eventual authorized offline `pip install --no-index --find-links ... --require-hashes --only-binary=:all:` into the dedicated venv, followed by `pip check`. No actual wheelhouse or installation receipt yet.

## Verified offline installation

`install_comfy_text_dependencies.py dependency-resolution-<id>` is read-only planning: it revalidates pinned requirement inputs, resolution report, saved lock, every wheel digest, expanded size, and isolated interpreter. Explicit `--install` requires a fresh dedicated venv, disk reserve, no earlier installation attempt, and an authorized local setup window. It uses `--no-index --no-deps --require-hashes --only-binary=:all:` and the verified wheelhouse; `pip check` and exact package inventory must pass before a receipt is written. Failed attempts retain an exclusive marker rather than silently repairing or overwriting the environment. No engine is imported, launched or GPU-tested. No actual host install receipt yet.

## Owner-run staging and install receipt (2026-12-11)

Owner ran `TextGen-2-StageComfyText.ps1` on Ferngrotto, receipt `D:\text-generation-receipts\t012-stage-20261211T220050Z.txt`. Python 3.13.7 was installed per-user from the official python.org installer first.

- Pinned ComfyUI 0.41.0 source, comfyui-llamacpp 0.4.0 node and the llama.cpp b9957 CUDA 13.3 binaries are staged under `D:\comfy-text-benchmark`. Dedicated venv at `D:\comfy-text-benchmark\venv`.
- Resolution `dependency-resolution-zm_3y5cj`, torch 2.15.0+cu132 and torchvision 0.29.2+cu132 from the official PyTorch index. The first attempt stopped safely because PyTorch now serves its wheels from `download-r2.pytorch.org`; conductor#8709 allowed that exact official host.
- Lock SHA-256 `12942fa49ddf6d88aaddc074d28573bace57a5e24bad9e8fe1e65f45cbb2388d`: 87 wheels, 2,872,359,519 verified bytes (4,427,815,008 expanded).
- Offline `--no-index --no-deps --require-hashes` install: all 87 packages, `pip check` "No broken requirements found", exact inventory verified, receipt written with `engine_launch_authorized: false` and `gpu_tested: false`.
- Preflight: ComfyUI, isolated Python, custom node and llama-server present; `D:\language-models\gguf` is not created until the t-013 downloads. No engine was launched; live ComfyUI, PM2 and the GPU were untouched.

Remaining t-012 acceptance: the [acceptance run](#acceptance-run-not-yet-executed) with a verified GGUF in an authorized exclusive window (text, structured JSON, verified release and return to art).

## Windows ACL on staged trees (2026-12-12)

`stage_comfy_text.py` builds checkouts and binaries inside `tempfile.TemporaryDirectory` and then moves them into place. Current Python versions give temp directories a restrictive Windows ACL, so the staged `ComfyUI` and `llama.cpp-b9957` trees were readable only by the staging account, not by the PM2 daemon. The first window failed safely: the isolated backend could not open `main.py`, so the run cleaned up, live ComfyUI restarted and art resumed. One-time fix: `icacls <tree> /reset /T /C /Q` on those two isolated trees only, so they inherit `D:\comfy-text-benchmark`'s permissions. The window now proves it can read the backend, node, binary and GGUFs before pausing art.
