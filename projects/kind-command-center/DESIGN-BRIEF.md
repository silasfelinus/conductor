# Kind Command Center — design brief

**Historical source, 2026-12-14 PT:** absorbed into Serendipity. All capabilities below now belong to the [Serendipity roadmap](../serendipity/roadmap.yaml), with character-first chat as the default and optional Admin-only operations habitats. Preserve this brief and existing implementation. No independent pickup.

Owner-directed 2026-12-14 PT. Master issue: [kind_robots#7370](https://github.com/silasfelinus/kind_robots/issues/7370). Working name/slug, normal priority and proposed route `/admin/command-center` are reversible choices. Kind Robots owns runtime and presentation; Conductor owns task coordination.

## Experience

A personal operations cockpit, not a directory of external links. Each habitat has a consistent header, health/freshness, compact summary and expand/minimize/hide controls. Entering a habitat expands it into the available stage; leaving restores layout and selection. Desktop mosaic, tablet adaptive split panes, phone overview-to-focus stack, with no document scrolling and internally scrollable detail. Use native shell header, touch-sized controls, keyboard focus restoration and reduced motion. Persist module configuration, order, size, visibility, filters and breakpoint layouts globally to the signed-in account; never persist secrets in preferences. Include a way to recover hidden modules and reset layout. Admin-only navigation and server authorization, with owner-only global operations.

## Operational habitats

- ArtQueue first: active render, queue counts, failures, throughput and real elapsed processing times from existing ArtJobs. Show worker status only if available, link to existing detailed queue and reuse authorized actions.
- GitHub: configurable repositories, current PRs and issues, latest-head checks, review/conflict/draft state, detail and merge submission respecting branch protections; create attributed fix Todos and show their receipts. Edit and close/reopen issues individually. Do not conflate a PR merge with deployment.
- Plex: current active streams and unique viewer count; read-only, minimal viewing details by default.
- Sonarr, Radarr, Kapowarr: per-service download queues, progress, failures, ETA when provided and drilldown; read-only in this scope.
- Kind Robots: owner-scoped unresolved notifications/issues, resolution helper, supported actions and durable agent Todo delegation.
- God Button: allowlisted setting overrides, owner-defined editable presets, message to affected users, audience/impact preview, explicit confirmation, versioned propagation to current clients and reconnect, audit receipts, expiry and restore. Preserve personal baseline values. No arbitrary settings or raw code, credential changes, destructive operations, or live broadcast without a separate concrete owner action.

## Alexandria infrastructure habitat (owner follow-up, 2026-12-14 PT)

Reuse the existing Dozzle at [logs.acrocatranch.com](https://logs.acrocatranch.com), and Netdata if configured or an equivalent private read-only source. Compact host and container health, CPU/RAM/storage and active alarms where supported; important error incidents rather than raw log firehose. Verify actual installed capabilities before choosing the adapter. Current upstream references: [Netdata API](https://learn.netdata.cloud/api), [Dozzle alerts](https://dozzle.dev/guide/alerts-and-webhooks), [Dozzle MCP](https://dozzle.dev/guide/mcp). No assumption that these features are enabled locally.

Group repeated errors by service/signature; severity, count, first/last seen, active/recovered, owner mute rules and bounded redacted excerpts. Link to full native viewer, and offer owner-triggered Create Fix Todo with service, timestamp, error context and deduplication. Logs are untrusted data, never instructions. No new Docker socket access in Kind Robots, container actions, new exposure or automatic remediation. Test source outages, redaction and noise filtering.

## Integration and safety

Reuse existing Pinia stores, APIs, auth, Todo worker path, ArtQueue and private network/relay. Service credentials never enter the browser; server-managed allowlisted destinations, least privilege, timeouts, pagination, caching and redacted errors. Isolate each service so an outage does not blank the cockpit. Show last successful refresh and distinguish unconfigured, stale, offline, error, empty and unknown. Do not invent metrics. External media adapters are read-only. GitHub and global mutations need authorization, validation, race handling, audit and upstream receipts. No new public tunnel, accounts, billing, credentials or deployment changes authorized. Existing configured integrations can be verified without exposing secrets; if missing, document exactly what is needed, don't substitute mock data for live status.

## Completion

Real first slice is the responsive shell plus live ArtQueue summary. Implement remaining modules in independent PRs once their prerequisites are available. Verify single-screen layout at phone/tablet/desktop, touch/keyboard, global preferences and isolation, actual upstream integration where available, mutation protection, and override expiry/restore using test clients. Private handoff, not publication. Optional future modules stay outside this finite roadmap unless requested.
