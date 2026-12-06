# CLAUDE.md

Use [AGENTS.md](AGENTS.md) as the shared agent contract. Read it once; do not duplicate it here.

For a direct task, proceed with that task and its role-specific context. Otherwise use the SessionStart hook's current signals and `scripts/select_role.py`; load only the named playbook. For the assigned project, use the [master issue index](docs/agents/master-issues.yaml) and [targeted issue context](docs/agents/project-issue-context.md). Use `scripts/session_sweep.py --max-lines 3` when diagnosing maintenance signals, not as a mandatory full sweep before every assignment. Scheduled deterministic checks own routine detection; inspect failures and stale results as needed.

Daily Dream Journal is a separate read-only morning report: news, trivia, animal collective and rolling 24-hour roadmap progress. No creative or daily upgrade assignments for the journal. See [current journal contract](docs/agents/daily-creative-direction.md); never revive stopped rituals.

Open PRs, verify completed green checks, merge safe work and reconcile the actual task state per AGENTS.md. Genuine gates remain gated. Do not ask Silas to select routine work. Report the result concisely.

kindrobots.org visual audits also apply the design-fidelity lens in [frontend-verification.md](docs/agents/frontend-verification.md#scheduled-kindrobotsorg-visual-audit--design-fidelity-lens-silas-2026-12-06).

Full prior startup/closeout details are preserved in [the reference](docs/agents/claude-reference-2026-11-26.md); read only the relevant section if needed.
