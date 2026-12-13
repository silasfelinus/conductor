# text-generation — task history archive

Full `note:` prose for completed text-generation tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Map the existing text stack and write the private-server design brief

<!-- note:begin t-001 -->
Start from the code that already exists, not a greenfield provider rewrite. Inventory server/api/chats/openai/stream.post.ts, server/api/chats/anthropic/stream.post.ts, server/api/chats/ollama/stream.post.ts, server/utils/serverResolver.ts, the Prisma Server model, preferredTextServerId, server CRUD/health APIs, and the current chat/text consumers. The current runtime already accepts stored server profiles in the OpenAI and Anthropic routes and has a native Ollama stream route, but the capability routing and product surface are incomplete. Produce projects/text-generation/BRIEF.md defining: one-shot generation vs chat vs streaming contracts; provider/profile capabilities; model selection; server ownership/visibility; error and cancellation semantics; mana accounting; a compatibility/migration plan for the three existing endpoints; and what is explicitly out of scope. Treat briefs as direction, not permanent contracts.

Closed 2026-08-17: projects/text-generation/BRIEF.md merged via PR #2351, covering all six required sections (capability map, target contract, migration strategy, security boundaries, success criteria, implementation sequence) plus the required Ollama/stored-server current-vs-missing explanation. t-002/t-003 are now unblocked by resolve_deps.py.
<!-- note:end t-001 -->

## t-002 — Build a shared server-side text generation provider layer

<!-- note:begin t-002 -->
Closed 2026-08-17: shared server-side text provider service merged via kind_robots PR #1919 (squash 21bcde9). server/utils/textProviderService.ts extracts the mechanics duplicated across all three chat streaming routes (optional server resolution, provider-key precedence, per-authType auth headers, SSE/ndjson header setup, byte-relay-then-mana pump, error status extraction, refId shaping); all three routes now call the single shared estimateTextCostUsd instead of three drifted local estimators. Net -367 lines. t-003 (Ollama capability-routing fix + private-server profile UX) is the next task per BRIEF.md sequence; t-004 stays waiting on both t-002 and t-003.
<!-- note:end t-002 -->

## t-003 — Add first-class trusted private text-server profiles

<!-- note:begin t-003 -->
Reuse the existing Server model and admin server surfaces where they fit. Make text-capable private/self-hosted servers explicit and selectable, including native Ollama and OpenAI-compatible endpoints. Fix capability resolution so supported server types are actually discoverable for text generation. Include an authenticated health/test operation and user preferredTextServerId selection. Private-network access is allowed only through stored trusted profiles created by an authorized user/admin, never through arbitrary client-supplied URLs.
<!-- note:end t-003 -->

## t-005 — Harden private-server networking, secrets, and failure behavior

<!-- note:begin t-005 -->
Treat private LLM connectivity as a deliberate SSRF boundary. Trusted stored profiles may target approved LAN/private addresses, but untrusted request data may not choose destinations. Block cloud metadata/link-local destinations and unsafe redirects, constrain protocols, set connection/read timeouts and response limits, cancel upstream streams when clients disconnect, avoid secret-bearing logs, and verify ownership/visibility before every server selection. Preserve the ability to use a home/private server without weakening the rest of the app into an open proxy. This task changes a security boundary and therefore stays human-gated before merge even though the code itself is reversible.

FOR SILAS: kind_robots PR #1926 (open, not merged) implements this. Two new files -- server/utils/networkSafety.ts (destination validation: blocks cloud metadata IPs/hostnames and link-local ranges; blocks loopback UNLESS the caller explicitly opts in) and server/utils/safeFetch.ts (validates before dialing and on every redirect hop, one connect-timeout budget, correct 301/302/303 method-downgrade). Wired into generate/text.post.ts and the three legacy chat routes in place of plain fetch(). sendMeteredStream (textProviderService.ts) now caps response size, enforces a per-chunk idle timeout, and aborts the upstream request when the client disconnects.

Deliberately does NOT block RFC1918 (10/8, 172.16/12, 192.168/16) or the 100.64.0.0/10 Tailscale CGNAT range -- home-LAN and Tailscale servers are this project's actual intended use case (ServerAccessMode.TAILSCALE already exists in the schema), so blocking them would break the feature. Loopback (127.0.0.1, ::1, "localhost") IS blocked by default, since any authenticated user (not just admins) can set a Server.baseUrl -- except for ollama/stream.post.ts's config.ollamaBaseUrl fallback (nuxt.config.ts default: http://localhost:11434, an operator env var, not user input), which explicitly opts back in via a new allowLoopback flag threaded only to that one call site.

TO APPROVE: read the PR diff (10 files, ~1080 lines, mostly the two new utility modules) and confirm the blocked/allowed scope above matches your intent -- in particular whether loopback should default-block for DB-stored servers, and whether RFC1918/Tailscale staying unblocked is correct. If yes, merge kind_robots#1926, then set approved_by_human: true and status: done here (or say so and a session will do the close-out). If you want a narrower or wider blocked range, say what to change and it'll be revised on the same PR.

What unblocks when approved: t-006 (product-surface wiring + self-hosted setup docs) is already status: waiting on this task via depends_on; nothing else is gated behind it.

Closed under Silas's 2026-09-07 human-gate simplification instruction. The recommended boundary is accepted: DB-stored server profiles block loopback/cloud-metadata/link-local destinations, while explicitly trusted RFC1918 LAN and Tailscale CGNAT remain usable because private/self-hosted text servers are the feature's purpose; only the operator-configured Ollama localhost fallback opts into loopback. Kind Robots PR #1926 already merged with focused security coverage, so leaving the roadmap at needs-human was stale bookkeeping.
<!-- note:end t-005 -->

## t-006 — Wire text-provider selection into the product surfaces and document setup

<!-- note:begin t-006 -->
Update the relevant admin/chat/generation UI so private servers and cloud providers are understandable choices rather than hidden request parameters. Document a practical self-hosted setup path, starting with Ollama and an OpenAI-compatible server, including network reachability expectations for the self-hosted Kind Robots deployment. Avoid exposing API keys or raw secret values to the browser.

PROGRESS (2026-09-14): read BRIEF.md's concrete implementation sequence, which names the five confirmed chatStore.streamResponse consumers this task should wire: conductor-project-chat.vue, bot-chat.vue, character-chat.vue, character-flip-card.vue, reward-encounter.vue. conductor-project-chat.vue no longer exists in the current tree; of the remaining four, bot-chat.vue and reward-encounter.vue already showed the active text server and passed serverId explicitly (built during t-002..t-005's store-level work). character-chat.vue and character-flip-card.vue did not -- both now show a "Text Server" tile (matching the existing pattern) and pass serverId explicitly into streamResponse. Also wrote docs/text-generation-self-hosted.md (Ollama via the quick nav "Add Local" flow; an OpenAI-compatible CUSTOM endpoint via the full /servers form with an auth key; network-reachability contract for the self-hosted deployment). Confirmed via BRIEF.md's "Explicitly out of scope" section that migrating chat UI onto the new unified /api/generate/text endpoint is NOT this task's job -- the legacy per-provider routes stay as the literal client-facing endpoints, so the fix was filling the provider-visibility gap on the two under-wired consumers, not a wider migration.

Verified: eslint clean, prettier clean, vue-tsc --noEmit clean project-wide (ran against the full provisioned kind_robots checkout, not by inspection).

Found but out of scope: character-flip-card.vue appears to be orphaned duplicate content silently rendered inside character-chat.vue via a Nuxt auto-import filename collision -- filed as kind-robots/t-103 rather than expanding this diff.

kind_robots PR: silasfelinus/kind_robots#2731 -- merged (all 46 CI checks green, squash sha b251277).
<!-- note:end t-006 -->

## t-007 — Extend the admin server-uptime dashboard to cover text-capable servers

<!-- note:begin t-007 -->
Kaizen from t-001's research: server/api/server/uptime.get.ts currently restricts its serverType where-clause to A1111/COMFY by default (overridable via ?serverType= but not surfaced anywhere for text). Once t-003/t-004 land real text-server profiles, extend the admin uptime dashboard's default scope (or its UI) to include OPENAI/ANTHROPIC/OLLAMA/CUSTOM text servers so their health/uptime is as visible as the art/GPU servers already are.
<!-- note:end t-007 -->

## t-008 — Unify OpenAI/Anthropic header construction into one shared code path

<!-- note:begin t-008 -->
Kaizen from t-004: server/api/generate/text.post.ts's buildUpstreamAuth hand-builds OpenAI/Anthropic auth headers inline, duplicating the shape of textProviderService.ts's existing buildTextServerAuthHeaders (used for Ollama and any generic stored-server case). Fold both into one shared header-building function in textProviderService.ts so the legacy chat routes and the new unified generation endpoint share exactly one code path instead of two independently-maintained ones.
<!-- note:end t-008 -->

## t-009 — Confirm text-generation product surfaces and close the project

<!-- note:begin t-009 -->
FOR SILAS: All 8 roadmap tasks across all three milestones (provider contract/ design, unified generation + server integration, security/UX/regression hardening) are done -- nothing agent-actionable remains in the queue.

What was built: a shared server-side text provider layer (message normalization, auth, streaming, mana metering) backing the three existing chat routes (OpenAI/Anthropic/Ollama) unchanged from a caller's perspective; first-class trusted private-server profiles (any Server row with serverType OPENAI/ANTHROPIC/OLLAMA/CUSTOM, the last being a generic OpenAI-compatible endpoint); a new unified one-shot+streaming generation endpoint (server/api/generate/text.post.ts) for non-chat callers; SSRF/timeout/ redirect/cancellation hardening on private-server networking (t-005, already approved_by_human); and, closing today, visible provider/server selection in every chat surface (bot-chat.vue, character-chat.vue, character-flip-card.vue, reward-encounter.vue all show which text server is active and let a user pick a different one via the global "Server Connections" nav modal or the full /servers admin form) plus setup docs at docs/text-generation-self-hosted.md covering both Ollama and an OpenAI- compatible private endpoint.

What I could NOT verify from this sandbox: actual rendered layout/spacing of the new "Text Server" tiles, or a live end-to-end generation call against a real private server (no reachable browser or dev-server-plus- browser path in this sandbox; see AGENTS.md's kind_robots verification section). vue-tsc/eslint/prettier and all 46 CI checks on kind_robots#2731 passed clean, which confirms the code compiles/lints/type-checks and every existing automated contract still holds -- it does not confirm the tiles look right or that a real Ollama/CUSTOM server round-trips a real reply.

TO APPROVE: open the chat surfaces (Characters, Bots, Reward encounters) on kindrobots.org, confirm the "Text Server" indicator looks right and that picking a different server via Server Connections actually changes who answers. If you have a real Ollama or OpenAI-compatible box handy, following docs/text-generation-self-hosted.md end-to-end would be the strongest confirmation. If it looks and works right, set approved_by_human: true and status: done, and flip project-overrides.yaml's text-generation entry to status: finished. If something needs fixing first, note what and I'll file it as a fresh ready task.

What unblocks when you do: nothing else is waiting on this -- it's the project's own closing step, and it also clears a currently-failing CI assertion (test_current_project_lifecycle.py) that flags any active project sitting with zero open tasks.
GATE TRIAGE 2026-09-30 (session 20260930T0600Z-gate-triage, requested by Silas in session): Legitimate: a look/feel or play verdict that only Silas can give.
APPROVED by silasfelinus in session (session 20260930T0600Z-gate-triage, Claude Code, 2026-09-30; recorded under CONTROL.md's human gate clearance rule): The text-generation product surfaces are accepted. Project flipped to finished in project-overrides.yaml.
<!-- note:end t-009 -->

## t-011 — Prepare isolated Ollama setup on local D:

<!-- note:begin t-011 -->
Full setup scope delivered by conductor#8617 (merge d3686a11a709eb4ddd01ea19f3eed6fbb0c5410c, all 24 exact-head checks passed, branch removed). Native D:/ollama service and local models were owner-verified: PID 56828 matched port and PM2, explicit serve args, private loopback, serial model/request config, 4096 context, keep-alive 0, model list, first GPU inference and successful unload; PM2 save succeeded and the same PID remained online three hours later. Standalone reference config, idempotent restore procedure, read-only smoke checker and regression test are on main. New smoke script not separately run on host; equivalent checks already supplied by owner. Reboot persistence remains for mixed-load QA. No new inference or service changes.
<!-- note:end t-011 -->

## t-014 — Implement offline safe benchmark GPU handoff harness

<!-- note:begin t-014 -->
Offline harness ops/home-server/text_benchmark_harness.py: host lock, refusal of foreign art pause, canonical queue pause with owned note, two idle Comfy polls, /free, VRAM/RAM/Ollama headroom gate, bounded trial with wall-clock fail-safe and peak sampler, verified unload, art resumed only from our own pause, art left paused and series stopped on unverified release. Ollama loopback adapter (keep_alive 0) and LiveHost (queue control, loopback Comfy/Ollama, nvidia-smi, Windows RAM) present but unreachable: LIVE_EXECUTION_ENABLED False until t-015 gates. Dry-run plan and --simulate; 16 mock regression tests. No host execution or production writes.

conductor#8698 merged fe1731f477fc0e42f17ed4dec3e687278e12a56e after all 21 completed checks on 8969f2ab30c625eeab2e7459c51720ae4aecec8e succeeded (handoff validator skipped). Offline exclusive-GPU handoff harness, Ollama and live host adapters (disabled), dry-run, simulation and 16 mock regression tests delivered: full offline t-014 acceptance. Live execution and real handoff verification belong to t-015.
<!-- note:end t-014 -->

## t-010 — Audit Ferngrotto and capture an art-only baseline

<!-- note:begin t-010 -->
Host inventory and measured handoff receipt plus read-only ComfyUI history collector and regression tests on worker/text-generation-t010-7c3e. Partial scope; actual host throughput sample and delivery corroboration still required after merge. Return to ready, not done, unless that evidence is supplied.

PR conductor#8610 merged as e2c41a875936d93d7f5f0de554b34c8025446804; verified all 21 latest-head checks succeeded, both deliverable files on main, worker branch removed. Partial only: run the read-only baseline collector on Ferngrotto, record Comfy version and corroborate deliveries before closing. No host mutation required.

Owner terminal receipt records Comfy 0.39.0 and 15 successful image deliveries. Active 82133–82144 burst: 11 intervals over 1264 seconds, 31.33 deliveries/hour cadence; later capped history window has no measured rate. Branch worker/text-generation-t010-b4f7 records evidence and supports explicit historical windows. Do not claim exclusive art-only benchmark without corroboration.

Conductor#8614 merged 08dea9fe3f9e98f892acd2e85435b62f78362730 after all 21 exact-head checks passed. Historical collector is on main and worker branch removed. Owner confirms local relay wrapper exists and six PM2 services online; SSH session Z: unavailable, not necessarily daemon context. Remaining evidence: same-window art-only comparison/overlap confirmation. No live mutations.

Branch worker/text-generation-t010-6bbf2a31 commit f08f5e2d62eb93b546f27af0d6b58079c29866d2 adds passive common-window Comfy history/queue and Ollama residency observation with newly appended relay delivery receipts and training log activity. Deduplicates receipts, rejects ambiguous log boundaries, reports missing evidence, no secrets or raw logs, no GPU or queue mutation. Regression tests and runbook added. Partial t-010: actual Ferngrotto receipt and workload overlap corroboration remain; return to ready after merge.

conductor#8685 merged 9e52caaff672dc1acc6dac16259891edc47a9f57. Latest handoff rerun and all other checks succeeded on f08f5e2d62eb93b546f27af0d6b58079c29866d2 after PR body repair. Passive same-window collector delivered; actual host receipt and workload overlap corroboration remain. Return to ready.

Owner-run receipt 2026-12-11 20:53-21:23 UTC (TextGen-1-ObserveBaseline.ps1): owner confirms Wan animation only, no LoRA or text inference; 117 samples, Ollama never loaded, training log 0 lines, 4 relay deliveries (2 image, 2 video, 8.0/h), 4 Comfy completions median 328.92 s, RAM 91.2 %. Corroborated exclusive baseline for the animation workload; earlier 31.33/h image burst stays provisional still-image reference. Recorded in FERNGROTTO-BASELINE.md with like-for-like guidance for t-015. Inventory, baseline, stop conditions, maintenance window and rollback complete: full t-010 scope.

conductor#8708 merged aaaa9797d3b36f22cea867c5a2e255d0528fcc26 after all 23 completed checks on 76ffcb3e43ee92b10360649215532334b5d00554 succeeded (handoff validator skipped). Owner-run receipt with owner confirmation of no LoRA training or text inference gives a corroborated exclusive baseline for the Wan animation workload; still-image burst stays provisional. Inventory, baseline, stop conditions, maintenance window and rollback complete.
<!-- note:end t-010 -->

## t-013 — Add language models to Resources and existing download relay

<!-- note:begin t-013 -->
Implemented verified local GGUF staging primitive with immutable source manifest, closed HTTPS redirects, 10 GiB disk reserve, size/header/SHA checks, digest deduplication and no-overwrite atomic publication. Tests cover success, corruption, size, disk, redirects and concurrency. Partial scope: no new claims, admin UI, catalog schema, Ollama library pulls or live activation yet. Return to ready after merge.

conductor#8620 merged db65210b97328f557184880cfd39917c131e28b6 after all 21 latest-head checks passed. Verified GGUF staging on main; partial scope, remaining Resource taxonomy, claim compatibility, admin and Ollama pull/import.

Kind Robots implementation slice on worker/text-generation-t013-f4d2: additive LANGUAGE_MODEL enum migration for Resource and DownloadRequest, existing art claim allowlist on stale reaper, selection and CAS, generic Resource create and patch rejection until verified import, taxonomy regression checks. No language-model enqueue or new claim path enabled. Return to ready after merge; admin discovery, validated manifest persistence, worker capability and engine import remain.

kind_robots#7064 merged 3b7c57dedff9ced064129e00335bb3db75049308; 23 latest-head successful checks including TypeScript, migration replay and contracts, conditional Prettier autofix skipped, no failures. LANGUAGE_MODEL taxonomy and art-only claim guards on main. Partial scope; return to ready for validated enqueue, capability-aware worker, Ollama pulls and import verification. No live migration or deployment initiated.

Added download-only Ollama adapter using loopback pull and tags APIs, explicit library tags, trusted full manifest digest/size/license/quantization, disk reserve, duplicate reuse and mismatch rejection, no inference/delete or registry overrides. Tests added. Partial scope; admin discovery/enqueue, verified catalog receipt, queue lease/capability dispatch and live verification remain. No host pull or activation.

conductor#8629 merged 644afa98a88d51bffa32e2031cc4555a48d0d63e after all 21 latest-head checks passed. Ollama download helper verified on main. Partial t-013; authenticated queue, receipt persistence, discovery/UI and actual host verification remain.

Kind Robots authenticated language model enqueue on worker/text-generation-t013-3d7c: strict Ollama/GGUF manifest validation, admin-only existing download request route, nullable metadata and unique identity migration, concurrent enqueue deduplication, conflicting manifest rejection, legacy completion isolation and regression checks. Requests remain pending until the capable worker and verified completion/lease flow are implemented. Partial t-013; no live queue or production mutation.

kind_robots#7078 merged d7dad2a02b276509b3a531ab7ece933130db05b6; exact head 0465abf7a8989f9032a0c60b94a133e8b48afb0f had 23 successful checks and one conditional autofix skip, no failures; worker branch absent. Authenticated manifest enqueue and duplicate prevention delivered. Partial scope: capability-aware claim/heartbeat, verified Resource completion, trusted discovery/UI, installed-model deduplication and host verification remain. Return to ready, not done.

Kind Robots branch worker/text-generation-t013-5b2e71cf commit b08098e111f4ece50cf86b95314f46028c519966 adds separate opt-in language-model claim, heartbeat, failure and completion route with expiring unique lease tokens; validates exact manifest receipt and atomically registers a private Resource and marks completion. Existing art endpoints and schema unchanged. Receipt and lease-filter regressions added. Partial scope; existing kr-download capability dispatch/heartbeats, discovery UI, installed-model enqueue deduplication and live verification remain. Return to ready after merge, not done.

kind_robots#7114 merged 2151ed5fcee04fdfdd937d340048562eacc83342; latest head 25e042eded879791170dcce85a59365f4c6cb928 had 16 successful checks and one conditional autofix skip. Lease and verified receipt API delivered. Partial scope; continue opt-in kr-download dispatch, heartbeat, local root verification, discovery UI and host verification.

Branch worker/text-generation-t013-9f73b1a6 commit 72355716626e52e202509201834e3f71723ff003 wires existing kr-download to the fenced language model API with explicit Windows-only capabilities, host locking, alternating art/language download dispatch, periodic lease renewals, local verified receipts and ambiguous completion recovery. Ollama store corroboration checks a live manifest against D:. Mock tests added. Default disabled; no PM2 or host operations. Partial t-013: trusted discovery/UI, installed-model enqueue deduplication and live host/API verification remain. Return to ready after merge.

conductor#8667 merged 62c468d9472d65e37ab9fd996913d820b7a22c3a; all 21 latest-head checks succeeded on 72355716626e52e202509201834e3f71723ff003. Worker integration delivered, default disabled. Partial scope: installed-model enqueue deduplication, trusted discovery/admin UI and real host/API verification remain.

Kind Robots branch worker/text-generation-t013-fb8d39c2 commit 1b94698f012c6e66d5e9144f75dc8253d27a6232 makes verified Resources authoritative for language model deduplication even after history deletion, adds serializable enqueue with bounded conflict retries, shared manifest identity and receipt checks, retry guard, and explicit alreadyOwned response without returning lease tokens. Regression coverage added. Partial t-013: trusted upstream discovery/admin UI and host/API integration verification remain. Return to ready after merge.

kind_robots#7132 merged fd1048f238798ba1a397f85e913d373ebb9f4425 after 16 successful latest-head checks and one conditional autofix skip on 6d57110f105e294674122b0ae99fdb196584d665. Verified Resource identity deduplication delivered. Partial scope: trusted discovery/admin UI and real host/API verification remain; return to ready.

Kind Robots branch worker/text-generation-t013-a28d715e commit b8b5b1e5e134137e3e38622dfd32457612c0cb05 adds admin-only Resources language models tab, fixed-source publisher GGUF discovery for Qwen3 4B and 8B with immutable revision/LFS metadata and license validation, installed and queued status, and reviewed explicit Ollama manifest entry. Regression coverage and safe network bounds added. Partial t-013: automated Ollama registry discovery, live UI and Ferngrotto end-to-end verification remain. Return to ready after merge.

kind_robots#7139 merged b58054e386a8e9c929065245b6090041a3cf7c84 after 17 successful latest-head checks and one conditional autofix skip on fc24a40c44f84b06146ef1848157320a02b22cc9. Admin Resources discovery and reviewed Ollama manifest UI delivered. Partial scope: automatic Ollama registry metadata lookup, visual and live host/API verification remain.

Kind Robots branch worker/text-generation-t013-c7ea42bd commit eb697b4d9ec2f4f0f26a99afe58ee426f9c8a905 adds reviewed Qwen3 4B/8B Ollama registry discovery, raw manifest SHA-256 and config-plus-layer byte counts, reviewed revision/model/license prefix guards, fixed HTTPS registry fetch with bounded response and no redirects, integrated Resources selection, manual fallback and regression tests. Official public model pages and v0.24.0 size semantics verified; raw live registry response and host/UI validation remain unverified. Partial t-013, return to ready after merge for live acceptance.

kind_robots#7146 merged 6bb34dca0592e0bce1dc803fb68d6774c241ca23; 16 checks successful and conditional autofix skipped on b1ae4ca31aa6ac6e5a5d9c106411411b1af4c761. Automatic Ollama discovery delivered; visual and live registry/host acceptance remain.

Branch worker/text-generation-t013-afe7c20b commit 3a5ef11e60adca458465222c29d890f72ac20597 corroborates the exact requested Ollama manifest under D: before completion, joins the heartbeat thread before the final lease fence, forwards explicit disabled-by-default PM2 capability, and adds fixture integration tests for actual GGUF staging and Ollama installed-model verification through claim/receipt lifecycle. Partial scope: actual Ferngrotto and deployed API verification remain; return to ready after merge.

conductor#8688 merged f4034c668bd5661fd4f665545917f79436567366; all 21 latest-head checks succeeded on 3a5ef11e60adca458465222c29d890f72ac20597. Exact Ollama model verification, final lease fence and fixture integration delivered. Actual host and deployed API acceptance remain; return to ready.

Live upstream metadata verification: public registry.ollama.ai qwen3:4b/8b manifests and Hugging Face Qwen3-4B/8B-GGUF metadata accepted by unmodified kind_robots main parsers (reviewed prefixes still match; no Docker-Content-Digest header, parser handles null). Finding: Ollama library blobs differ from official Qwen Q4_K_M GGUF bytes (4B by 224 bytes, 8B by ~198 MB), so t-015 matched runs must import the staged HF GGUF into Ollama. Recorded in LANGUAGE-MODEL-INGEST.md and BENCHMARK-PLAN.md. Partial t-013: Resources UI visual check, deployed API and real Ferngrotto pull/import remain. Return to ready after merge.

Reviewer merged conductor#8694 (squash b728de0) after all latest-head checks completed green: live upstream metadata for registry.ollama.ai qwen3:4b/8b and HF Qwen3-4B/8B-GGUF accepted by the unmodified kind_robots parsers; recorded that Ollama library blobs differ from the official Q4_K_M GGUFs so t-015 matched runs import the staged HF GGUF. Partial t-013 scope: Resources UI visual check, deployed API acceptance and a real Ferngrotto pull/import remain.

conductor#8694 merged b728de0a57e5538451e73800e1e200180d7a84d9; all completed checks on 6479b783b99942c41bd941a6c7cadc6e76270968 succeeded (handoff validator skipped for non-worker branch). Live upstream metadata verified against main parsers; Ollama library blobs differ from official GGUF bytes (shared finding kind_robots#7009 comment 7619229727). Partial scope: Resources UI visual check, deployed API and real Ferngrotto pull/import remain; return to ready.

conductor#8716 merged after all 16 completed checks succeeded (handoff validator skipped); builds on #8714 (HF regional CDN host, hf.co store corroboration, safe failure reasons). Real Ferngrotto receipt: owner queued Ollama qwen3:4b/qwen3:8b and HF Qwen3 4B/8B Q4_K_M GGUF via Admin > Resources; kr-download claimed, retried and completed #112-#115 through the deployed API; ollama list shows 359d7dd4bcda and 500a1f067a9f; D:\language-models\gguf holds the digest-named GGUFs at the exact pinned sizes. Taxonomy, safe sources, provenance, disk/digest/install verification, retry, D: destination and the existing admin surface are all exercised; art downloads unaffected.
<!-- note:end t-013 -->

## t-012 — Prepare isolated ComfyUI LLM benchmark backend on local D:

<!-- note:begin t-012 -->
Candidate ComfyUI llama.cpp Suite 0.4.0 pinned to f330463e2d077707b73082c7717dd23803ff5f58, upstream Windows reference Comfy 0.41.0/Python 3.13.7/llama.cpp b9957. Added isolated D: manifest, read-only presence preflight, guard tests and acceptance/rollback runbook. Partial scope: exact core/artifact hashes, dependency lock, physical staging and actual text/JSON/release verification remain; no live host changes.

conductor#8624 merged 40151bc79595eab306ae032558e4e6437c4f9ef2; all 21 exact-head checks passed. Isolated candidate configuration and offline preflight are delivered; physical staging, dependency locks, text/JSON and GPU release verification remain. No host activation.

Exact ComfyUI v0.41.0 commit and llama.cpp b9957 official CUDA 13.3 Windows binary/runtime sizes and SHA-256 pinned from upstream release API. Added plan-only-by-default staging CLI for detached source checkouts and verified archive extraction to isolated D:, disk reserve, no-overwrite guards and regression tests. Partial scope: host staging, isolated Python/frontend dependency lock and real GPU acceptance remain. No host commands executed.

conductor#8628 merged 846477757289a73c63b107e513c3ac91e47a4588 after all 21 latest-head checks passed. Pinned source and binary staging script delivered; physical staging, Python lock and actual text/JSON/GPU release tests remain. No host changes.

Branch worker/text-generation-t012-1f6e98ba commit b2117a6b0d61b6ee42b1c94dbe3abbe7112f8aa0 adds offline Windows CPython 3.13.7 pip dry-run report validation and deterministic exact-version SHA-256 wheel lock output, with malformed/source/target/duplicate regressions and isolated installation runbook. Partial scope: real host report, exact resolved lock, physical staging, text/JSON and GPU release verification remain. No dependency installation or host execution. Return to ready after merge, not done.

conductor#8665 merged fd581472b0892e11d8a10081e295b8f1b7728008; all 21 checks on b2117a6b0d61b6ee42b1c94dbe3abbe7112f8aa0 succeeded. Offline dependency report lock tool delivered; real Windows resolution, physical staging and text/JSON/GPU release acceptance remain. Partial scope, return to ready.

Branch worker/text-generation-t012-6ca3e517 commit 99c77af78d4b2a2c5204b0e644646ca342b88066 pins actual upstream core/node requirement Git blobs, checks frontend and other core pins, requires an explicit CUDA torch version from the official wheel host, and adds a plan-only by default guarded isolated Windows dry-run resolution runner plus tests. No physical resolution, installation or host changes. Partial t-012; actual resolved host wheel lock, physical staging and GPU acceptance remain. Return to ready after merge.

conductor#8672 merged afba63759556998a5c9acdd92a84f67ab7ad4671 after all 21 exact-head checks passed on 99c77af78d4b2a2c5204b0e644646ca342b88066. Pinned requirements and isolated resolution runner delivered. Actual host resolution, staging and GPU acceptance remain; partial scope, return to ready.

Branch worker/text-generation-t012-837d2fa1 commit 5072eb47c7d9110b458a472f8dc8c56330b7bd3b adds plan-only by default isolated wheelhouse staging from the validated report and exact lock, bounded downloads from approved hosts without redirects, disk reserve, hash verification and verified reuse; strengthens CPython 3.13 ABI validation. Regression tests and runbook updated. No Windows execution, installation or GPU activity. Partial scope, return to ready after merge; physical staging and text/JSON/GPU acceptance remain.

conductor#8681 merged f9677d5863c430710a9e81ad54b2403a269e13eb; all 21 latest-head checks succeeded on 5072eb47c7d9110b458a472f8dc8c56330b7bd3b. Wheelhouse staging delivered. Actual isolated host installation and text/JSON/GPU acceptance remain.

Branch worker/text-generation-t012-33b6d8a9 commit 4f5a20bd98d6958cefa6988ed398dbe198fd867d adds read-only installation planning, explicit isolated offline wheelhouse install, fresh-venv and failed-attempt guards, disk budget, pip check and exact package receipt with tests. Clarifies t-014 offline-only mock harness eligibility independently of physical t-010/t-012 receipts; t-015 retains all live dependencies and authorized GPU window, t-016 still waits for benchmark decision. No host or production changes; actual installation and hardware tests remain. Partial t-012, return to ready after merge.

Reviewer merged conductor#8693 (squash 43b6bde) after all latest-head checks completed green: guarded read-only plan plus explicit hash-locked offline install into a fresh isolated D: venv with attempt marker, pip check and inventory receipt, with regression fixtures; t-014 re-scoped to offline mock harness (ready) and t-015 now carries the t-010/t-012 prerequisites. Partial t-012 scope: physical staging on the host, actual text/JSON/model-release/rollback verification and exclusive-window GPU checks remain; no live host changes were made.

conductor#8693 merged 43b6bded8fa0df68b841b593758efbab34ae7f97 after all 21 checks on d865f7f3c35e7932f5cd7015f9479f096b7c25ed succeeded. Offline isolated install planning/receipt delivered and t-014 separated as mock-only. Partial scope: actual Ferngrotto staging, install receipt and text/JSON/GPU release acceptance remain; return to ready.

Owner-run receipt 2026-12-11 (t012-stage-20261211T220050Z): pinned sources and llama.cpp b9957 staged on D:, Python 3.13.7 venv, resolution dependency-resolution-zm_3y5cj with torch 2.15.0+cu132, lock 12942fa4...388d, 87 wheels 2,872,359,519 bytes, offline hash-locked install, pip check clean, install receipt gpu_tested false. Fix conductor#8709 allowed official download-r2.pytorch.org. Recorded in COMFY-TEXT-BACKEND.md. Partial: text/JSON/release acceptance needs a verified GGUF (t-013) and an authorized exclusive window; return to ready after merge.

conductor#8710 merged after all 23 completed checks on 3fcf271a3b647e1f5332bbf0b9ddd2ac541eae10 succeeded (handoff validator skipped). Owner-run physical staging, lock and offline install receipt recorded. Partial scope: text/JSON/release acceptance needs a verified GGUF from t-013 and an authorized exclusive window; return to ready.

conductor#8736 merged after all 20 completed checks succeeded (handoff validator skipped); runner in #8719/#8723/#8724. Owner-authorized exclusive window 2026-12-12 07:40-08:08 UTC on Ferngrotto: isolated ComfyUI 0.41.0 + comfyui-llamacpp 0.4.0 + llama.cpp b9957 CUDA served the verified Qwen3 4B/8B Q4_K_M GGUFs; text and strict JSON-schema output validated, 6/6 node releases verified (port closed, VRAM recovered), isolated backend stopped, live ComfyUI restored and art resumed with a completion observed. Live ComfyUI dependencies untouched.
<!-- note:end t-012 -->

## t-015 — Run matched dual-engine benchmarks and record default decision

<!-- note:begin t-015 -->
conductor#8736 merged after all 20 completed checks succeeded (handoff validator skipped). Dependencies t-010, t-012, t-013, t-014 are done. Owner-authorized exclusive window 2026-12-12 07:40-08:08 UTC, receipt t015-window-window-20261212T074017Z.json: same HF GGUF bytes in both engines (Ollama import digest-verified), Qwen3 4B and 8B Q4_K_M, context 4096, greedy seed 7, thinking off, 3 cycles x 2 repeats x 3 workloads = 72 requests with 0 errors and 12/12 verified releases. Compared cold load, TTFT, decode and end-to-end rates, structured accuracy, peak VRAM, release and art-to-text-to-art recovery. Decision from evidence: default Ollama, comfyui-llamacpp retained as alternate adapter. Limits recorded: mixed art+text throughput deferred to t-021, prompt rate engine-reported for Ollama only, 4B Ollama free-text leaked reasoning (validator tightened).
<!-- note:end t-015 -->

## t-016 — Add durable TextJob contract and provider adapters

<!-- note:begin t-016 -->
Owner direction 2026-12-11 PT: implement the private contract and both adapters offline with a configurable local default, independently of the hardware benchmark. Do not select a benchmark winner, activate a GPU consumer, bypass shared arbitration or enable paid fallback. t-015 retains default-engine selection and all live benchmark prerequisites; t-017 retains shared GPU ownership and safety acceptance.
kind_robots#7178 merged ba1e18db82b2d04ff3166742e1cf2187a151b013 after all 21 latest-head checks succeeded on 2a31fef1 (TypeScript, MariaDB migration replay, contract shards, production image). Delivered additive TextJob table with priority, deadline, not-before, provider/model, attempts, expiring lease token, heartbeat, cancellation, retry backoff, result and provenance; admin enqueue/list, owner-or-admin read/cancel, admin/server-key worker claim/heartbeat/complete/fail with compare-and-set leases; local-only providers with configurable TEXT_JOB_DEFAULT_* (cloud refused); pure Ollama adapter reusing textGenerationDispatch. No worker enabled, no consumer or deployment. Partial t-016: Comfy adapter (needs validated t-012 workflow fixture) and opt-in relay worker integration remain. Stays ready.

Kind Robots branch worker/text-generation-t016-comfy-8f4c29 commit d7e65923bcce16aa391c7a00f3a3a3f8e25d24e7 adds pure fixed Comfy graph builder and strict prompt/history parsing against pinned upstream node source, with contract regressions. No live submit or GPU use. Candidate graph requires host fixture and scheduler validation; relay integration remains. Partial t-016, return to ready after green merge.

silasfelinus/kind_robots#7190 merged as 76e147537d29684a8ca0680b0c161f5eb773c704. The pinned offline Comfy adapter passed all nine workflows after the TypeScript test repair. Host fixture validation and relay integration remain.

Branch worker/text-generation-t016-relay-7dbe21 commit 912c1df154987f49982fbaa09dacadbe637b08e3 adds offline scheduler-owned TextJob relay lifecycle seam with explicit single-provider inventory, admission-before-claim, heartbeats, cancellation/deadline checks, sanitized failure and uncertain lease handling. Eight fake-transport tests; no live consumer, transport wiring or GPU activation. Partial t-016; actual engine execution integration and validated fixture remain.

Conductor #8726 merged as 399a4b90a28f07d54d28a7c40ed30bff00b1e17b after all four workflows passed. The scheduler-owned relay lifecycle is in main. Real executor and transport wiring, host fixture validation and scheduler recovery remain.

Branch worker/text-generation-t016-exec-e5b2c9 commit 0e5f2bf3764df58c3b0a5b9b633ff9031ded2587 delivers authenticated bounded HTTPS worker transport and loopback Ollama streaming executor with local-only requests, reasoning disabled, bounded output, model identity checks, explicit unload and empty residency verification. Fake HTTP regression tests. The benchmark (t-015 done) selects Ollama; actual Comfy executor and scheduler admission/VRAM recovery remain. No live consumer activation; return ready after green merge.

Conductor #8738 merged as 216e9fe178b2970d20d0cee752fad57173527f37; all 19 latest-head jobs succeeded (four workflows). Verified relay_text_executor.py on main. Partial scope; Comfy executor and integration remain.

Branch worker/text-generation-t016-comfy-68cdaf commit 96fdab0aa6e5b1bf76872031e6295c304b5c5408 adds isolated Comfy executor using pinned node inputs, benchmark start/release settings, explicit local model inventory, prompt-ID correlation, terminal history, JSON validation, queue/port release checks and quarantine on ambiguous submission or interruption. Eight fake-engine tests. No live activation. Partial t-016; runtime integration and shared scheduler recovery remain.

Conductor #8741 merged as 39e3ed8c52600fa5e311d3dc015abad52585dcf3; all 19 latest-head jobs passed on 66af24010038021947d3c4667536f76fdd75a5b4. Durable TextJob API, local-only Ollama and Comfy adapters, bounded worker transport and relay executor lifecycle are delivered. t-015 host benchmark selected Ollama and verified both engines; the exact queued Comfy workflow remains to be exercised. Runtime activation, shared GPU admission, recovery and mixed workload verification belong to t-017/t-021. No live consumer activated.
<!-- note:end t-016 -->

## t-017 — Integrate shared scheduler with existing ArtJob relay

<!-- note:begin t-017 -->
Shared GPU scheduler delivered offline. Conductor #8746 merged as 2c0705d (22/22 latest-head checks green; full local suite 5731 passed). kind_robots #7208 merged as 24fc47e (16/16 green): text-lane pause (QueueControl id 2), read-only worker `summary`, paused-claim gate. Acceptance: one host-wide OS-lock GPU lease taken by art jobs (when enabled), text batches, the LoRA trainer and the benchmark window; direct local chat only via interactive TextJobs (user servers block loopback; kr-ollama loopback-only); safe handoff (lease, ComfyUI idle + /free, VRAM headroom) and bounded same-model warm batches (model affinity); deadline escalation, art-idle and starvation-after-art-quantum fairness; verified unload + VRAM recovery else quarantine marker blocking art and text; restart recovery; lane/art queue controls. Art-only regression drives the real relay main loop; rollback is unsetting KR_TEXT_JOBS_ENABLED (default off). Documented in projects/text-generation/GPU-SCHEDULER.md. Not activated: activation and mixed-load verification are owner/t-021 steps.
<!-- note:end t-017 -->

## t-018 — Extend ArtJob admin console with text queue and result retrieval

<!-- note:begin t-018 -->
Admin text lane delivered. kind_robots #7211 merged as 0a8c432 (18/18 latest-head checks green, incl. a source-shape test updated for the Art/Text lane gate); Conductor #8747 merged as f4f966c (GPU status on summary polls + owner smoke script). Acceptance: existing /artjob admin surface gains Art/Text lanes (?lane=text); model choices only from active private verified LANGUAGE_MODEL Resources (served flag); priority and due presets 2 minutes to 5 days; pause/resume (QueueControl id 2); errors, results and live worker GPU status. Verified on a throwaway local MariaDB + nuxt dev: layout at 390/820/1280 px with no horizontal overflow or page errors; a job enqueued from the console form (201, ollama/qwen3:4b, explicit deadline) was claimed and completed by the real Conductor TextScheduler + OllamaExecutor over the worker API against a loopback Ollama stand-in (no GPU in the sandbox), shown DONE with result and GPU state in the UI. Real-GPU activation on Ferngrotto and mixed load stay with t-021.
<!-- note:end t-018 -->

## t-019 — Implement persistent scheduled text duties and templates

<!-- note:begin t-019 -->
Scheduled text duties delivered. kind_robots #7212 merged as 8f76693 (21/21 latest-head checks green, incl. migration replay on MariaDB). Acceptance: daily/weekly America/Los_Angeles wall-time recurrence; DST gap runs an hour later, fall-back overlap runs once (first, PDT); skip (10-minute grace) and latest (one catch-up, never a burst) missed-run policies; schedule disable/enable/edit (recurrence change or re-enable restarts at the next occurrence, never backfills); deduplicated occurrences (compare-and-set cursor + receipt unique per occurrence + TextJob idempotency key schedule:<id>:<epochMinutes>); explicit target deadline 2 minutes to 5 days; durable TextScheduleRun receipts (ENQUEUED/SKIPPED_MISSED/SKIPPED_BACKLOG/FAILED, bounded skip receipts); resource-safe backlog (previous job unfinished, or 50 pending scheduled jobs). Contract tests pin DST, policies, input and wiring; live on a throwaway local MariaDB + nuxt dev a weekday 08:00 schedule created in the admin panel stored nextRunAt 2026-12-14T16:00Z and, made due, materialized one ENQUEUED occurrence that the real Conductor worker completed.
<!-- note:end t-019 -->

## t-020 — Implement validated project Todo result handler

<!-- note:begin t-020 -->
Validated project Todo result handler delivered. kind_robots #7213 merged as e88df7e (22/22 latest-head checks green, incl. migration replay on MariaDB). Acceptance: strict {"todos":[...]} schema (1-10 items; unknown keys rejected whole; bounded text, real dates); explicit destination projectId with the one shared canonical permission (admin or Project owner; POST /api/todos now uses the same helper); duplicate checks against open project Todos and within the output; idempotency + audit via TextTodoReceipt unique per job (repeat replays, other project 409, Log line); preview by default, create only on explicit request; optional explicitly configured auto-create on JSON schedules through the same handler as the schedule owner, re-checking permission, FAILED receipt instead of retry loops. Creates only private OPEN AGENT Todos; no tool, network or credential access. Verified live on a throwaway local MariaDB + nuxt dev with jobs completed by the real Conductor worker: preview/create/replay/409/422/400/403 paths, auto path (schedule -> occurrence -> DONE -> AUTO receipt skipping duplicates), and the console UI.
<!-- note:end t-020 -->

## t-022 — Admin Text Manager front end

<!-- note:begin t-022 -->
Silas, 2026-12-12 PT: "We should have a text manager front end. In admin. Needs an art splash, should be able to queue requests, choose checkpoint, etc." Splash and nav-card renders: projects/text-generation/text-manager-art.yaml (ArtJobs 82904-82907).

Admin Text Manager merged b4668aaee0fbf1e324051eccd4610409f99ed72d (PR 7224, all 19 latest-head checks success, 1 skipped). /admin/text-manager: art splash with worker/GPU state, checkpoint cards (served models only, unserved disabled), composer (system prompt, Text/JSON, priority, start window, due, max tokens, temperature), latest-job card with polling, result copy and Todo handoff, managed queue browser with Reuse, scheduled duties, admin gate. Local verification against MariaDB with the real Conductor worker: job 118 queued from the UI on qwen3:8b with a system prompt and temperature 0.9 ran DONE; job 119 went PENDING to DONE live in the Latest card; Reuse refilled the composer; no overflow and no page errors at 1440/768/390. Art ArtJobs 82904-82907 all delivered (splash-a/b/c, channel card). Production after deploy: route serves behind sign-in, title art and splash 200, /api/text-jobs refuses unauthenticated reads (401), no page errors. Admin-only flows were not exercised on production from the cloud session.
<!-- note:end t-022 -->

## t-021 — Verify mixed-load reliability and complete operational handoff

<!-- note:begin t-021 -->
Agent-owned scope is verified. Local mixed drill (real routes, scheduler, executor and GpuLease): 24/24 DONE, 0 lease overlaps, urgent 4/4 met. Fault drill: 15/15 after kind_robots#7214 (paused-lane reaper fix). Owner gate: activating live inference is the owner's call. On Ferngrotto, set KR_TEXT_JOBS_ENABLED=1, restart kr-relay (projects/text-generation/GPU-SCHEDULER.md, Activation), then run ops/home-server/TextGen-5-MixedLoad.ps1 -RestartRelay. Done when the t021-mixed receipt passes; it carries the art-baseline comparison and the latency/throughput that only the real GPU can measure (projects/text-generation/MIXED-LOAD.md). Gate rechecked 2026-12-12: genuine physical-access gate; the activation is an owner-run host change on Ferngrotto (GPU-SCHEDULER.md Activation, owner step) with no agent-reachable path.

Ferngrotto owner run 20261212T233235Z (TextGen-5-MixedLoad.ps1 -RestartRelay) after conductor#8761 (cold-load budget, art-receipt collector, duration metric, drill cases) and kind_robots#7231 (a worker poll releases its own abandoned lease; production e0389350 includes it). All 9 checks true: ollama loopback only, unauthenticated read refused, duplicate key returns same job, cancelled job never ran, all jobs terminal, all DONE on a local provider and worker, urgent deadlines met, relay restart recovered, no GPU quarantine. Text: 12/12 DONE; every 8B job on attempt 1; the 4B job interrupted by the relay restart recovered on attempt 2 within deadline; tokens/s median qwen3:4b 84.6, qwen3:8b 42.2 (was 6.3). Art: baseline 8.0 deliveries/h (2 relay deliveries, 3 engine completions in 15 min); mixed window 0.0 because the art queue was empty, not blocked: GPU in the art state 111 of 118 polls, ComfyUI 0 running samples, relay logged "text batch (art idle)" at 3:50:20 PM after the restart, and art jobs 82908-82923 rendered across the earlier relay restart. Art-under-load throughput was therefore not exercised on the host; the local drill covers it (96 art renders during text load, no overlapping GPU lease holds; 23/23 checks). First receipt 20261212T200734Z failed (urgent 8B FAILED after the restart, 8B cold-load timeouts, art counted 0); all three causes fixed and recorded in MIXED-LOAD.md. Admin UI (t-018/t-022) and local-only policy verified; no publication.
<!-- note:end t-021 -->
