# Verifying front-end changes (kind_robots)

<!-- Moved verbatim out of AGENTS.md on 2026-09-30 (token essentialization) so sessions
only load it when their role or task needs it. AGENTS.md links here; rules in this file
carry the same authority as if they were still inline. -->

**Visually verifying a front-end change: kind_robots production is self-hosted at
`kindrobots.org`, not Vercel.** As of 2026-08-12 kind_robots migrated off Vercel
entirely — Vercel Git deployments are disabled repo-wide (there is no `vercel.json` in
the repo anymore) and production is served from a self-hosted container on Unraid at
`https://kindrobots.org` (kind-robots/t-064, closed 2026-08-12; see the
`kindrobots-unraid` project). **A `*.vercel.app` URL returning `402 Payment Required` /
`DEPLOYMENT_PAUSED` / `DEPLOYMENT_DISABLED`, or `mcp__Vercel__get_project` showing
`live: false`, is the expected state of retired infrastructure — it is NOT a production
incident and does not need a new gate or notification.** (Re-confirmed 2026-08-15: every
`*.vercel.app` URL for the project 402s/503s while `kindrobots.org` itself serves fine —
200, real SSR markup, real image assets.)

This changes what verification is actually possible and when:

- **No PR preview exists anymore.** Vercel previews are gone for every branch prefix,
  not just the `agent/*`/`worker/*`/`conductor/*` ones that were already disabled for
  cost before the migration. A session cannot visually verify an *unmerged* branch's UI
  — verification pre-merge is limited to `vue-tsc`/`eslint`/unit tests/
  `test:layout-contract`.
- **No auto-deploy-on-merge either.** The Unraid container only picks up a merged commit
  when Silas runs a manual "Force Update" in the Unraid UI (see the `kindrobots-unraid`
  roadmap and `docs/runbooks/migration-credential-boundary.md`). A merged, CI-green PR
  can sit un-deployed for a while — check `https://kindrobots.org/api/health/database`,
  and whether the specific code path you changed actually answers as expected, before
  concluding a change "isn't showing up" means it's wrong (davinci/t-018 hit exactly
  this deploy-timing gap on 2026-08-08: a new endpoint returned the SPA shell, not JSON,
  until the next Force Update).
- **Post-deploy, direct HTTPS is the verification path.** Plain `curl` or `WebFetch`
  against `https://kindrobots.org/<route>` (or an asset path such as
  `/images/dashboard-tabs/art/<slug>.webp`) works directly in this sandbox — no MCP
  connector is required for this host, egress to it is unrestricted like any ordinary
  HTTPS host. This returns real SSR markup with the same caveats as before: it proves a
  route loads, isn't a 500, and contains the markup you expect from SSR; it does NOT
  prove anything that only appears after hydration, nor layout, spacing, or anything
  pixel-level. Say which of those you actually checked.
- **Real cross-width geometry**: `responsive-layout-audit.yml`'s `audit` check now runs
  on a schedule and via manual `workflow_dispatch` against production
  (`https://kindrobots.org` by default, overridable via its `base_url` input) — Vercel
  preview support was removed from the workflow along with the rest of the Vercel infra,
  so it no longer fires per-PR against a branch preview. It measures rendered geometry at
  phone/tablet/desktop widths, fails on elements that spill past the viewport or get
  crushed to a sliver, and uploads screenshots as artifacts every run. Trigger it
  manually after a merge + confirmed Force Update if you need fresh geometry/screenshots
  for a specific change; it will not run automatically per-PR the way the retired
  Vercel-preview flow did.
- **Chromium-through-the-sandbox-proxy still fails on every HTTPS host, not just
  Vercel's** (interface-vision/t-091, measured 2026-08-04): a headless-Chromium fallback
  in this sandbox gets `net::ERR_CONNECTION_RESET`/`ERR_TUNNEL_CONNECTION_FAILED`
  regardless of target host (confirmed byte-identical against `example.com`),
  independent of proxy flags (`proxy:`, `--proxy-server`, `--disable-http2`,
  `--disable-quic`, `--ignore-certificate-errors`, `ignoreHTTPSErrors` all changed
  nothing). This is a Chromium-through-the-proxy limitation, not anything about the
  target being Vercel or kindrobots.org — don't reach for a local headless-browser
  fallback in a non-interactive session; use `curl`/`WebFetch` for markup and let CI's
  `audit` check carry real pixels.
  **UPDATE (rainbow-butterflies/t-053 cycle, measured 2026-09-16): this failure does
  NOT reproduce in a Claude Code web/cloud remote-execution environment** (the kind
  with a pre-installed `/opt/pw-browsers/chromium` and `PLAYWRIGHT_BROWSERS_PATH` set
  for it, distinct from whatever sandbox interface-vision/t-091 ran in). There, the
  earlier failure mode was a cert error (`net::ERR_CERT_AUTHORITY_INVALID`), not a
  connection reset — a different symptom than what t-091 saw, and one `ignoreHTTPSErrors`
  alone did not fix (it changed the error to a timeout instead). The combination that
  worked, verified against `https://example.com`, `https://kindrobots.org`, and
  `https://kindrobots.org/model-builder` (200, real hydrated title, zero horizontal
  overflow at a 390px viewport): launch with explicit
  `proxy: { server: 'http://127.0.0.1:38425' }` (read the actual port from `$HTTPS_PROXY`
  rather than hardcoding it) plus `args: ['--ignore-certificate-errors', '--disable-http2']`,
  and a browser context with `ignoreHTTPSErrors: true`. Use Node's global Playwright at
  `/opt/node22/lib/node_modules/playwright` via `require()`/CJS (a bare `import
  'playwright'` fails with `ERR_MODULE_NOT_FOUND` unless the project's own
  `node_modules` has it). Do not assume this generalizes to every session type — verify
  with the `example.com` + target-host pair above before relying on it for a specific
  task, since t-091's environment and this one clearly differ in ways not fully
  understood. If it works, this reopens live UI-driven verification (clicking through
  an authenticated flow, screenshotting hydrated state, running a task like
  model-builder/t-031's live smoke test) for sessions that previously treated it as
  categorically impossible.

  **UPDATE (model-builder/t-031 cycle, 2026-09-17): the authenticated-flow gap above is
  closed** — a working test-login path already exists, it just hadn't been wired to
  browser-based verification before. kind_robots' own CI (`cleanup-test-users.yml`,
  Cypress's `createFreshLoggedInTestUser`) already registers and logs in disposable
  `cypress-*` users against production `kindrobots.org` as its normal test methodology.
  The same pattern works from a plain script, no Cypress required: `POST
  /api/users/register` with `x-api-key: $KR_API_TOKEN` (this is the beta-admin token,
  read via `x-api-key`/`x-admin-token`/`Authorization`, per
  `server/utils/validateKey.ts`) creates a `cypress-`-prefixed user; `POST
  /api/auth/login` with that user's username/password returns a real session JWT;
  `page.evaluate(() => localStorage.setItem('token', <jwt>))` before navigating logs the
  Playwright browser context in exactly the way the SPA's own `userStore.ts` expects
  (`getFromLocalStorage('token')`, validated via `/api/auth/validate/token`) — confirmed
  live, including a full `/model-builder` source-pick → recipe → run flow rendering
  correctly with a real username in the header. `KR_API_TOKEN` itself is NOT a valid
  session token and must not be dropped into `localStorage` directly — it authenticates
  server-to-server admin calls (`x-api-key` etc.), not a browser session; the app's own
  client-side validation silently strips it back out if you try. Clean up afterward via
  `POST /api/users/cypress-cleanup` with `{"username": "cypress-..."}` and the same
  admin header — restricted server-side to `cypress-*` usernames, so it can't be used to
  delete real accounts. This whole round trip is the established, sanctioned pattern
  already running in kind_robots CI, not a new bypass. One live gap remains, not an
  auth one: a fresh test user owns nothing, so exercising a source-owned flow (model
  builder, or anything gated by `assertSourceOwnership`-style checks) needs a same-session
  API call to create an owned record first (e.g. `POST /api/characters` with
  `Authorization: Bearer <jwt>`) — the UI's source picker itself does not filter to
  owned-only records and will happily let you pick something you can't actually build on,
  which surfaces as a 403 from the write endpoint rather than a clear UI-level warning
  (worth a small UX task on its own).

So a UI change on a `claude/*` branch is NOT merging on structural CI alone. The honest
summary of what a non-interactive session can claim: SSR markup via `curl`/`WebFetch`
against `kindrobots.org` post-deploy (itself), real cross-width geometry plus
screenshots via the `audit` check (CI, scheduled/manual against production), structural
invariants via the layout contract (CI), and nothing about aesthetics pre-deploy or
pre-Force-Update. The old Vercel MCP connector flow
(`list_teams`/`list_projects`/`list_deployments`/`web_fetch_vercel_url` against the
kind-robots Vercel project) is retired for kind_robots verification purposes — its data
now describes decommissioned infrastructure, not anything a merge or preview affects.


## Scheduled kindrobots.org visual audit — design-fidelity lens (Silas, 2026-12-06)

The recurring kindrobots.org visual audit covers **design fidelity** as well as
visual errors (status, console, failed requests, broken images, overflow).
Silas flagged design drift as a recurring problem. Every run must check each
page it screenshots against these rules and report any departure as a finding,
with the page, what drifted and the fix:

1. **Front-page splash for projects.** Each project/game opens on its own
   splash or title screen with key art, not a form, settings panel or text intro.
2. **Minimal explanatory text.** Don't put how-to paragraphs, rules, caveats or
   policy text on the main screen. Move them to the tutorial sidebar.
3. **Use the bespoke tutorial sidebar.** Use the shared help/tutorial sidebar.
   No inline instruction blocks and no one-off help modals.
4. **Menu built into the header.** Navigation lives in the shared header.
   No second persistent nav bar, separate tab strip or page-level menu row,
   unless it is part of the game's own art.
5. **Art first.** Illustrated art leads every choice. Character/game/entity art
   is the main element, not a thumbnail beside a text row.
6. **No SVG/icon stand-ins where illustrated art should be.** Flag generic line
   icons (heart, cart, gift, rocket, gear, star, clock) and emoji or glyphs
   standing in for art, wherever a generated illustration or a bespoke
   Kind Robots item belongs.
7. **No webpage scrolling in game experiences.** Games and new projects
   are one composed screen at 390/768/1440 widths. Only bounded internal panes
   may scroll. Any page that reads like a long scrolling document is a finding,
   above all for new projects.
8. **Game-console menus, not mouse-and-keyboard forms.** Menus should feel like
   a smart, elegant video-game interface: big illustrated choice tiles, decks,
   carousels and focusable console-style options. Flag native `<select>`
   dropdowns, stacked form fields, small text buttons and settings-panel layouts.
9. **Consistency.** Fonts, button styles, card radii and colours should match the
   shared Kind Robots components. Flag one-off styles, mixed heading
   treatments, and pages that skip shared bespoke components the site already has.

**File findings as Conductor tasks, not just in the report** (Silas, 2026-12-06:
"things that you report here may get lost in the void"). For each real error or
design-fidelity finding, check that the owning project's `roadmap.yaml` doesn't
already have a matching open task, then add a `ready`, `stakes: reversible` task with
the page, the problem and the fix. Use the game's own project when there is one,
otherwise `global-ui`. Use the next unused `t-###`. Cite the audit date and this
section in the note. Push on the session branch, and list the new task ids in the
notification. If a finding already has a task, add the new evidence to that task's
note.

Utility screens (privacy, admin, diagnostics, account settings) are exempt
from rules 1, 5 and 8, but not from 4 or 9. Report design-fidelity findings in their
own section, separate from hard errors. Notify Silas about **new or worsened**
drift, not the same standing list every run. The full standard is in
kind_robots `docs/ui-surface-standards.md` and `docs/agents/main-game-standard.md` §9.
