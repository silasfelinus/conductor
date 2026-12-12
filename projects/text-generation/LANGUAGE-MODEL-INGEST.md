# Language model ingest, t-013

Reuse the existing Resources admin and DownloadRequest / kr-download pull queue. Do not classify language generation weights as TEXT_ENCODER, CHECKPOINT or LoRA. This first slice is an inactive, reusable host-side staging primitive; no new claim type is advertised to the server yet.

## Verified GGUF staging

`ops/home-server/language_model_download.py` accepts a public Hugging Face repository, full immutable commit SHA, single GGUF filename, full SHA-256, exact byte size, declared license identifier and quantization. The default destination is local D:/language-models/gguf, separate from the art model tree and Ollama's managed blobs. The digest is the on-disk name, so equivalent bytes converge across filenames and retries.

The helper enforces HTTPS and a closed host/redirect allowlist, avoids credentials and environment proxies, checks free space with a 10 GiB reserve, checks GGUF magic/version, hashes every byte, bounds the stream to expected size, and only publishes verified bytes using a same-volume no-overwrite hard link. A corrupt existing digest path fails rather than being replaced. Temporary files are cleaned on handled failure; crash remnants retain the .part extension and are not loadable. An unsupported CDN or filesystem fails closed; extend only after verifying support.

A valid header and matching hash do not establish architecture compatibility, license correctness, or successful inference. Keep the source metadata and digest as a receipt; validate architecture and engine import before marking a Resource installed. The trusted catalog/relay chooses the source manifest, and license claims must be corroborated. This module does not expose an endpoint, load a model, alter PM2, or download on import.

## Ollama library adapter

`ops/home-server/ollama_model_download.py` uses the existing loopback Ollama service's [pull](https://docs.ollama.com/api/pull) and [model listing](https://docs.ollama.com/api/tags) endpoints. It accepts only explicit unnamespaced library tags (no arbitrary registry, implicit tag or :latest), a trusted full manifest digest, expected installed size, declared license and quantization. Existing matching models are reused; a conflicting installed tag is never overwritten. A new pull requires local model store presence and a full-size disk reservation plus 10 GiB, then verifies the installed digest, bytes and reported GGUF quantization via the listing. The local HTTP client disables proxies and redirects and exposes only download/list operations.

A successful pull response is not verification. The upstream tag may change, and a post-pull mismatch leaves an unregistered model for diagnosis, not automatic deletion. The reserve is an advisory precheck, not a hard quota for an upstream tag that changes size. The trusted catalog must resolve and corroborate the upstream manifest/size/license and verify the active Ollama root, and the queue integration must serialize pulls and maintain its lease for the whole download. The helper does not write model blobs directly, activate inference, advertise worker capability or report a Resource as installed. No actual pull or GPU execution has been performed.

## Remaining integration

- Add a distinct LANGUAGE_MODEL Resource type and additive metadata; ensure legacy claim clients cannot receive a job they do not understand.
- Add admin-only discovery and enqueue for verified manifests and named Ollama library tags. Do not accept arbitrary registry hosts, raw URLs or executable commands.
- Wire this helper into kr-download behind explicit language-model capability; preserve existing art dispatch. Persist provenance, deduplicate requests and verify engine import before completion. Use the loopback library adapter above; preserve its verified receipt and add capability-aware claim/heartbeat handling.
- Verify real download, engine listing/import and retry behavior under the approved host and disk constraints; never trigger generation during download.

No changes to the current ArtJob or download service are required to merge this slice. Do not close t-013 until its full integration and host verification are delivered.

## Opt-in downloader integration

The existing kr-download loop can alternate one language download with one art-model download using the fenced `/api/lora/download/language-model` API. It is off by default. Only native Windows accepts `KR_LANGUAGE_DOWNLOAD_CAPABILITIES=gguf,ollama` (or either individually). Enable only after verifying the active local D: paths and deployed API, in an authorized maintenance window; no PM2 configuration is changed here. A Windows process lock serializes language pulls on this host. The worker renews its lease every minute, withholds completion after lease loss, and never converts an ambiguous completion response into a failure. A later lease re-verifies local bytes. A blocking pull may continue after lease loss, but cannot publish its stale receipt; the host lock remains held until it returns. The Ollama adapter additionally corroborates a live library manifest against the D: model store; empty stores fail closed. GGUF receipt confirms staged bytes, not inference or model architecture compatibility. Neither adapter loads a model or sends arbitrary URLs. Live host and API integration tests remain outstanding.

The final Ollama receipt now corroborates the **requested tag and full digest** in the D: store, not merely any installed model. The final lease fence runs after the background heartbeat thread stops, so a late failure suppresses completion. The PM2 ecosystem explicitly forwards the opt-in capability environment variable (default empty). Fixture integration tests exercise actual GGUF staging and Ollama installed-model verification through the worker's claim/receipt flow; they do not prove Windows runtime, deployed API or real registry compatibility.

## Live upstream metadata verification (2026-12-11)

Unauthenticated, read-only metadata fetches from a cloud session (no weights downloaded, no host or production contact) were run through the unmodified kind_robots main parsers (`server/utils/ollamaRegistryDiscovery.ts`, `utils/languageModelDiscovery.ts` at main `6bb34dc` or later) with `tsx`:

| Source | Revision / manifest SHA-256 | Model blob | Bytes | Result |
| --- | --- | --- | --- | --- |
| registry.ollama.ai `qwen3:4b` | `359d7dd4bcda…74fae7` | `3e4cb1417446…` | 2,497,293,931 total (model 2,497,280,480) | accepted, Q4_K_M, Apache-2.0 |
| registry.ollama.ai `qwen3:8b` | `500a1f067a9f…5b8b41` | `a3de86cd1c13…` | 5,225,388,164 total (model 5,225,374,496) | accepted, Q4_K_M, Apache-2.0 |
| HF `Qwen/Qwen3-4B-GGUF` | `bc640142c66e1fdd12af0bd68f40445458f3869b` | Q4_K_M `7485fe6f11af…` | 2,497,280,256 | accepted with Q5_0/Q5_K_M/Q6_K/Q8_0 |
| HF `Qwen/Qwen3-8B-GGUF` | `7c41481f57cb95916b40956ab2f0b139b296d974` | Q4_K_M `d98cdcbd03e1…` | 5,027,783,488 | accepted with Q5_0/Q5_K_M/Q6_K/Q8_0 |

The reviewed manifest, model and license prefixes still match the live registry. The registry returned no `Docker-Content-Digest` header, so only the locally computed raw-manifest hash binds the revision; the parser already accepts a null header. This verifies discovery against the real upstream responses, not the Resources UI, deployed API, Windows runtime or a real pull.

**Benchmark consequence (t-015):** Ollama library blobs are *not* the Qwen GGUF bytes. The 4B Q4_K_M files differ by 224 bytes and have different hashes (metadata only); the 8B Q4_K_M files differ by about 198 MB (different tensor quantization mix). Comparing a library pull with the Hugging Face GGUF in Comfy would confound engine and weights. For the matched run, stage the verified HF GGUF once and import those same bytes into Ollama (`ollama create` from a Modelfile `FROM` the staged digest path, with the template and parameters recorded), or document the library build as a separate, non-matched data point.

## First real Ferngrotto queue attempt (2026-12-11)

The owner queued Ollama `qwen3:4b`/`qwen3:8b` and HF `Qwen3-4B-Q4_K_M.gguf`/`Qwen3-8B-Q4_K_M.gguf` from Admin > Resources and enabled `KR_LANGUAGE_DOWNLOAD_CAPABILITIES=gguf,ollama` via `TextGen-3-EnableLanguageDownloads.ps1`. kr-download claimed requests 112–115 and reported each as failed to the API within one second (`download or verification failed`); nothing was written to `D:\language-models\gguf` and no tag was pulled. That proves claim → fail reporting end to end on the real host, but not a download.

Two fail-closed causes, both reproduced from a cloud session:

- **GGUF:** Hugging Face now answers `resolve/<rev>/<file>` for both Qwen3 GGUF repos with a 302 to `us.aws.cdn.hf.co/xet-bridge-us/…`, which was not in `DOWNLOAD_HOSTS`, so the restricted redirect refused it. The exact host is now allowed; other regional hosts stay refused until observed.
- **Ollama:** the pre-pull D:-store corroboration only read `registry.ollama.ai/library` manifests. The only installed model was `hf.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF:Q4_K_M`, so the check could not corroborate the store. Pre-pull corroboration now also reads `manifests/hf.co/<owner>/<repo>/<tag>`; the post-pull check still requires the exact library tag and catalog digest.

Failure lines now carry a safe reason: a fixed message raised by the lane or its helpers, else only the exception class name (never URLs, tokens or manifest values). Requeue the four Resources after the fix reaches Ferngrotto (`git pull`, then `pm2 restart kr-download` — no config change, so a restart is enough).

## Real Ferngrotto download receipt (2026-12-11, after #8714)

After `git pull` and `pm2 restart kr-download` on Ferngrotto, the same four requests were retried through Admin > Resources and completed one at a time under the host lock. The owner's Downloads-tab screenshot (16:17 PT) shows all four as `Completed`, with no queued or claimed rows:

| Request | Resource | Completed (PT) | Host evidence |
| --- | --- | --- | --- |
| #112 | Ollama `qwen3:4b` | 15:40:09 | `ollama list`: `qwen3:4b  359d7dd4bcda  2.5 GB` |
| #113 | Ollama `qwen3:8b` | 15:57:11 | `ollama list`: `qwen3:8b  500a1f067a9f  5.2 GB` |
| #114 | HF `Qwen3-8B-Q4_K_M.gguf` | 16:05:23 | `D:\language-models\gguf\d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785.gguf`, 5,027,783,488 bytes |
| #115 | HF `Qwen3-4B-Q4_K_M.gguf` | 16:09:42 | `D:\language-models\gguf\7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5.gguf`, 2,497,280,256 bytes |

The installed Ollama IDs match the reviewed registry manifest prefixes, and the GGUF names and sizes match the pinned Hugging Face digests and sizes in the table above. Each was SHA-256 and size verified by the lane before `complete`. The kr-download log shows `verified Resource completion` for each request. No `.part` file remains. The existing `hf.co/...` Ollama model and the art download queue were untouched; art downloads kept completing (110 done). This closes the real-host gap: the deployed API (claim, heartbeat, fail, retry, complete), the existing admin surface, the D: destinations and the install verification were all exercised on Ferngrotto. No model was loaded into GPU memory.
