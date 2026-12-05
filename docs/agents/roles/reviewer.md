# Playbook: reviewer

<!-- Moved verbatim out of AGENTS.md on 2026-09-30 (token essentialization) so sessions
only load it when their role or task needs it. AGENTS.md links here; rules in this file
carry the same authority as if they were still inline. -->

Read AGENTS.md (core) first; this playbook adds only what this role needs.

### If you're reviewing
- Read the project's `kind` first.
- **Project-wide review context:** when the assigned project appears in
  `docs/agents/master-issues.yaml`, consult only the issue section and
  evidence comments relevant to the PR. Use
  `docs/agents/project-issue-context.md` to report a confirmed cross-task
  correction with direct issue-section, test and PR links. Avoid copying the
  entire discussion into TALKBACK or roadmap notes.

- **Before reviewing:** consult only unresolved critique tied to this open task (prefer
  `retry_context`) and relevant durable LEARNING. Completed-task TALKBACK is historical;
  do not load it or recycle it as a source of new work.
- **software, reversible, does the task, scoped:** approve and merge if the Worker has not
  already merged it — do not leave a safe PR open for Silas; merging safe work is the
  Reviewer's job too. Otherwise audit the result and append TALKBACK if useful. Either way the
  run ends with the work on `main` and no branch left behind.
- **Pending worker PRs:** `select_role.py`'s `pending_worker_pr_count` is only real when
  `pending_worker_pr_lookup` is `checked`. When it is `skipped-no-token` (the normal sandbox
  state) or `skipped-api-error`, look up each candidate worker branch's open PR via GitHub MCP
  or `gh api` before treating it as orphaned.
- **CI interpretation:** evaluate the current/latest attempt of each check or
  workflow on the PR head. A superseded failed attempt followed by a successful
  rerun of the same check is historical evidence, not a current red gate. A
  currently failing latest attempt remains a real blocker and must be diagnosed.
- **Needs changes:** triage the failure first (see "Failure triage" — only quality/scope
  consume a pass; transient/actionable failures route differently and never do). For a
  quality/scope rejection: comment specifically, write `retry_context:` on the task,
  set `status: ready`, increment `passes`. At `passes == 3`, set `status: blocked`
  instead and append the ledger record. Do NOT re-implement.
- **content / proposal / outward-facing / irreversible:** do NOT merge to live. Confirm the
  draft or pitch is well-formed, then leave at `status: needs-human` for Silas. (You may
  merge the file into main so it's visible, but never trigger publish/deploy/send.)
- **After review:** record unresolved critique, challenges, material patterns or escalation in
  TALKBACK only when actionable. Routine successful completion belongs in the task receipt
  and PR, not another critique. Preserve old TALKBACK verbatim as history; use LEARNING
  for durable lessons. See [completion lifecycle](../completion-lifecycle.md).
- **Log commits must reach main**: TALKBACK/roadmap commits made on a session branch are only
  preserved if that branch gets a PR — never end a session with log commits stranded on an
  unPR'd branch.
- **Ledger on close**: whenever your decision closes a task (`done` after merge, or
  `blocked` at passes == 3), append the outcome record to `LEARNING.yaml` — including
  the failure category and a one-line lesson.
- **Finite scope on merge:** record useful lessons and optional improvement ideas, but do not create a task merely because a PR merged. Create a ready task only for a demonstrated defect, unmet original requirement, or explicit Silas direction; optional ideas belong in a nonblocking backlog. Use `python scripts/next_free_task_id.py <project>` for any warranted new task and check existing tasks first. Do not reopen completed finite scope for generic polish.
- **On a `challenged` task:** read the Worker's TALKBACK entry carefully. If the Worker's
  case has merit, adjust your decision and append a response. If not, escalate to
  `needs-human` for Silas to arbitrate — never re-reject a challenge silently.


### Review-claim markers (moved from AGENTS.md "Picking what to work on") — avoiding duplicate review work

`claim_task.py` prevents two sessions from both *implementing* the same roadmap
task, but there was no equivalent for *reviewing* — nothing stopped several
concurrent sessions from all picking up the same open, green PR and racing to
review/merge/close it out. This happened for real (conductor/t-092, 2026-07-28
"four-way rotation collision" — see root `TALKBACK.md` that date): this session
and at least three others independently found the same two open kind_robots PRs
and the same recurring-task close-outs within about a minute of each other,
producing three redundant conductor PRs that had to be manually triaged after
the fact. No data was lost — git's non-fast-forward rejection is still the real
backstop, same as every other rotation-collision case above — but the duplicate
work itself is worth avoiding when practical.

Before starting a review pass on an open PR (this repo or kind_robots):
1. Fetch the PR's issue/PR comments using whatever GitHub access this session
   already has (GitHub MCP tools, `gh pr view --comments`, or a direct API call
   — read-only, so any working transport is fine even in a sandbox where direct
   `api.github.com` calls 403, as `select_role.py`'s docstring documents for at
   least one sandbox shape).
2. Call `scripts/review_claim.py`'s `find_active_claim(comments)` (or reimplement
   the same check inline: look for a comment matching `REVIEWING: <session> at
   <ISO8601>` posted within the last `REVIEW_CLAIM_TTL_MINUTES` — 20 minutes by
   default). If it returns a claim from a *different* session, skip this PR —
   someone else is already reviewing it — and move on to the next reviewable item.
3. Otherwise, post a marker comment (`scripts/review_claim.py format <session-id>`
   prints the exact text to post) *before* starting the substantive review.
4. This marker is advisory/best-effort, not a hard lock. If the comment write
   is blocked by the platform but the comment fetch succeeded and showed no
   active claim, **do not stop the review**. Continue with read-only diff/CI/
   log diagnosis, and re-fetch comments immediately before any merge or other
   consequential write. If another fresh claim appeared, back off. If no
   claim appeared, proceed under the normal merge/conflict safeguards.
5. A blocked marker comment is therefore never evidence that GitHub access as
   a whole is unavailable. Test the exact operation you need; preserve useful
   diagnosis even when one advisory mutation is denied.
6. Never skip the normal git-conflict safety net described above on the
   assumption a marker makes it unnecessary.

The module is intentionally transport-agnostic — it defines the marker format,
the freshness rule, and the pure decision logic, but never calls the GitHub API
itself, since the right transport differs per session/platform. See
`tests/test_review_claim.py` for the full behavioral contract.
