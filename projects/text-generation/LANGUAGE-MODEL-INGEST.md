# Language model ingest, t-013

Reuse the existing Resources admin and DownloadRequest / kr-download pull queue. Do not classify language generation weights as TEXT_ENCODER, CHECKPOINT or LoRA. This first slice is an inactive, reusable host-side staging primitive; no new claim type is advertised to the server yet.

## Verified GGUF staging

`ops/home-server/language_model_download.py` accepts a public Hugging Face repository, full immutable commit SHA, single GGUF filename, full SHA-256, exact byte size, declared license identifier and quantization. The default destination is local D:/language-models/gguf, separate from the art model tree and Ollama's managed blobs. The digest is the on-disk name, so equivalent bytes converge across filenames and retries.

The helper enforces HTTPS and a closed host/redirect allowlist, avoids credentials and environment proxies, checks free space with a 10 GiB reserve, checks GGUF magic/version, hashes every byte, bounds the stream to expected size, and only publishes verified bytes using a same-volume no-overwrite hard link. A corrupt existing digest path fails rather than being replaced. Temporary files are cleaned on handled failure; crash remnants retain the .part extension and are not loadable. An unsupported CDN or filesystem fails closed; extend only after verifying support.

A valid header and matching hash do not establish architecture compatibility, license correctness, or successful inference. Keep the source metadata and digest as a receipt; validate architecture and engine import before marking a Resource installed. The trusted catalog/relay chooses the source manifest, and license claims must be corroborated. This module does not expose an endpoint, load a model, alter PM2, or download on import.

## Remaining integration

- Add a distinct LANGUAGE_MODEL Resource type and additive metadata; ensure legacy claim clients cannot receive a job they do not understand.
- Add admin-only discovery and enqueue for verified manifests and named Ollama library tags. Do not accept arbitrary registry hosts, raw URLs or executable commands.
- Wire this helper into kr-download behind explicit language-model capability; preserve existing art dispatch. Persist provenance, deduplicate requests and verify engine import before completion. Ollama library pulls must use the existing local loopback service, not manual writes to its blob store.
- Verify real download, engine listing/import and retry behavior under the approved host and disk constraints; never trigger generation during download.

No changes to the current ArtJob or download service are required to merge this slice. Do not close t-013 until its full integration and host verification are delivered.
