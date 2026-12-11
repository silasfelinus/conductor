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
