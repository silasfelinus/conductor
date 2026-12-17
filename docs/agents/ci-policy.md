# CI policy: stay lean (Silas, 2026-12-17)

On 2026-12-16 Conductor and Kind Robots ran about 6,350 workflow runs between
them. Most were source-text guards, per-project audits, delivery receipts and
a failure dispatcher that fired on every run. That was cut on 2026-12-17.

## The PR gate

- `Worker PR CI` (`ci.yml`): roadmap YAML, queued task-events YAML, Python
  lint, the pytest suite, the art-request intake preflight, and changed
  TypeScript project builds.
- `Worker PR handoff template`.
- Security: `Security Audit` and `CodeQL`.
- App builds where an app changed (`app-ci.yml`, `superkate-flutter-ci.yml`).

"Green" means these. The CI failure dispatcher fires only for them.

Delivery and art workflows run on push to `main` or by dispatch. They no longer
run a test pass on pull requests.

## Rules

- Add no workflow file or required CI job without Silas's approval.
- A fix gets a behaviour test or none. Never a check that asserts source or doc
  text, never a test of a test or of a workflow file.
- A delivery, receipt or art round is verified once, at delivery. It never
  becomes a permanent CI check.
- When a project finishes or is retired, delete its tests and workflows with it.
