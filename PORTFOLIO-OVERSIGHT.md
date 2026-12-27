# Conductor Portfolio Oversight

Generated: `2026-12-27T05:58:42.571046+00:00`

Overall status: **action-needed**

This is a deterministic sensor. For semantic roadmap/progress intent review, follow `projects/conductor/OVERSIGHT-AGENT.md`.

## Legacy OpenAI scheduled-agent git diagnostic

- Latest visible OpenAI scheduled-Agent activity: `2026-12-06T10:01:07+00:00` (499.96h ago; overdue at 6.0h).
- Stale by legacy threshold: **true**
- Authoritative for ChatGPT scheduler health: **false**
- Note: Legacy git diagnostic only: OPENAI-SCHEDULED-HEARTBEAT.json and coordination markers do not determine ChatGPT scheduler health. Native ChatGPT task metadata is authoritative for scheduler liveness.

## Kind Robots ↔ Conductor project parity

- Forward drift (KR row claims missing roadmap): **0**
- Reverse orphans (active Conductor roadmap missing KR row): **0**

## Roadmap/CONTROL structural audit

- Errors: **1**
- Warnings: **25**
  - **WAITING_WITH_SATISFIED_DEPS** — `timeline-of-everything` / `t-003`: All dependencies are satisfied; resolver should promote this task to ready.
- Warning details remain in `ROADMAP-AUDIT.md`; errors above take precedence for this sensor.

## Semantic intent review

- Latest: `INTENT-AUDIT-2026-12-16.md` (11 day(s) ago; due at 3.0 days).
- Due: **true**
- No failed review attempt has been recorded; overdue alone does not email.

## Agent routing

When action is needed, use `projects/conductor/OVERSIGHT-AGENT.md` before falling through to ordinary Worker/Reviewer selection.
