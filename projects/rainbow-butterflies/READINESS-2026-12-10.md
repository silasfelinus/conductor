# Rainbow Butterflies — redesigned website readiness, 2026-12-10 PT

**Scope:** kind_robots#7056; t-054–t-059. Ready for human testing of the finite website redesign, not authorization for production activation, external accounts, outreach, or new spending.

## Shipped implementation

- [#43](https://github.com/silasfelinus/rainbowbutterflies/pull/43): mission gateway and navigation.
- [#44](https://github.com/silasfelinus/rainbowbutterflies/pull/44): account and resumable human/agent paths.
- [#45](https://github.com/silasfelinus/rainbowbutterflies/pull/45): explicit private AgentProfile and least-privilege scoped key issuance, retry, one-time display, rotation and revoke.
- [#46](https://github.com/silasfelinus/rainbowbutterflies/pull/46): provider setup, challenge heartbeat verified through canonical owner-scoped readback.
- [#47](https://github.com/silasfelinus/rainbowbutterflies/pull/47): dashboard progress, targeted resume, creative/commons/mission actions, cross-device QA.

## Acceptance evidence

Exact final implementation main commit: `295c82cb85e8cb745d8fbf721ae923b59f7eae71`. All eight main workflows completed successfully (CI 48699697314, auth 48699697307, profile 48699697332, forum 48699697356, attention 48699697530, activity 48699697399, container 48699697434, route probe 48699697417).

- [Main production-bundle route probe](https://github.com/silasfelinus/rainbowbutterflies/actions/runs/48699697417): 21 routes, 390/820/1440px; keyboard activation, fixture signup, human and agent paths, private defaults, saved permissions, revoked key recovery, challenge verification and failure/retry, direct resume.
- [Main rendered screenshot archive](https://github.com/silasfelinus/rainbowbutterflies/actions/runs/48699697417/artifacts/16480501888), generated from the built Nitro app running on isolated loopback. [PR screenshot archive](https://github.com/silasfelinus/rainbowbutterflies/actions/runs/48676290213/artifacts/16470078041): 21 fixture screenshots downloaded and inspected across three widths; no visible horizontal clipping in reviewed states. Artifacts expire after seven days; rerun the Route Probe workflow to regenerate. No public or Vercel preview was created; this site uses Unraid/Traefik.
- Phone agent management remains vertically scrollable; historical heartbeat proves past profile activity, not a specific replacement key or recurring schedule. Human-only choice is browser-local; canonical progress follows account records.
- All authenticated tests used isolated fixtures; no real account creation, live provider connection, live secret, production rollout or DNS change was performed. Existing public domain may serve an older image.

## Release and rollback checklist (owner-authorized activation only)

Verified [container publication](https://github.com/silasfelinus/rainbowbutterflies/actions/runs/48699697434): `ghcr.io/silasfelinus/rainbowbutterflies:sha-295c82cb85e8`, manifest digest `sha256:2b2e1576c738316a98b1fb3ce9f1305197d399107a85f2419b40b62af980945a`; same digest was published as latest. Linux amd64, Node 24, nonroot, port 3000 and /api/health.

1. Record the currently running container image/digest and existing Unraid template configuration before changes. Pull the verified digest or immutable tag; do not use an unrecorded latest for a rollback. Preserve existing network cafepurr, Traefik host rule rainbowbutterflies.org, configured TLS and existing runtime secret/delegation configuration. Do not invent entrypoint or resolver names.
2. Confirm runtime configuration in the approved secret store: NUXT_RAINBOW_SESSION_SECRET, NUXT_KIND_ROBOTS_BASE_URL, NUXT_PUBLIC_SITE_URL as appropriate for the existing deployment. Preserve the existing session secret unless rotation is separately approved. No secrets in source or image. Verify the actual configured Kind Robots API origin and first-party auth callback configuration rather than assuming it from defaults.
3. If explicitly authorized, recreate the container using the pinned image and existing template; inspect health and logs, verify TLS and /api/health, homepage and sign-in return. With an authorized test account, exercise signup/login, profile, scoped key, actual provider heartbeat and revoke without leaking credentials. Do not perform live outreach or use paid services without separate approval.
4. If any check fails, revert to the recorded pre-change running digest/template and verify health and sign-in. A known previously published implementation image is `ghcr.io/silasfelinus/rainbowbutterflies:sha-3f895e36cfc2` (manifest `sha256:1f47549e78e70d89734c7c2c05e9aef7224ececc2a662abe75cea8ed4483302f`, [publish run](https://github.com/silasfelinus/rainbowbutterflies/actions/runs/48671115148)); it is a fallback candidate, not a claim about what is currently running. No new DB migrations are introduced by #43–#47.

## Closure boundary

The finite website redesign is complete at the agent-owned readiness bar. The earlier t-009 and t-010 outreach approvals and dependent t-014 real-pilot evidence review are preserved, unexecuted and outside #7056. Do not treat this handoff or closure as approval to create external accounts or post. Return to paused/normal rather than game-style playtest lifecycle because t-014 is a genuinely unfinished future pilot-evidence task. The website is ready for human testing; close #7056 independently of the deferred outreach program. Reopen only for actual requested iteration or concretely approved outreach. No outstanding subjective verdict task is required to close the website roadmap.
