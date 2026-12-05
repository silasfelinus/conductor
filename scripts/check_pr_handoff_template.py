#!/usr/bin/env python3
"""Validate the required Worker PR handoff sections.

The check is intentionally small and transport-agnostic: CI passes the pull request
body on stdin. Non-worker branches are ignored so human/close/reviewer PRs are not
forced into the Worker handoff format.
"""

from __future__ import annotations

import argparse
import sys

REQUIRED_SECTIONS = (
    "### Task",
    "### What changed / what I produced",
    "### How I verified",
    "### Stakes",
    "### Kaizen suggestion",
    "### Notes for reviewer",
)


def missing_sections(body: str) -> list[str]:
    return [heading for heading in REQUIRED_SECTIONS if heading not in body]


SKELETON_MARKER = "<!-- worker-handoff-skeleton -->"


def _split_sections(body: str) -> tuple[str, dict[str, str]]:
    """Return (preamble, {required heading: content}) for headings already present."""
    positions = sorted(
        (body.index(heading), heading) for heading in REQUIRED_SECTIONS if heading in body
    )
    if not positions:
        return body.strip(), {}
    preamble = body[: positions[0][0]].strip()
    sections: dict[str, str] = {}
    for i, (start, heading) in enumerate(positions):
        end = positions[i + 1][0] if i + 1 < len(positions) else len(body)
        sections[heading] = body[start + len(heading) : end].strip()
    return preamble, sections


def build_skeleton_comment(body: str) -> str:
    """Build a PR comment with every required heading, filled from the existing body.

    Present sections keep their text; missing ones get a placeholder. Text before
    the first recognised heading is carried into "### Task" when that heading is
    missing, so a free-form body is not lost. The PR body itself is never edited.
    """
    missing = missing_sections(body)
    preamble, sections = _split_sections(body)
    blocks = []
    for heading in REQUIRED_SECTIONS:
        if heading in sections:
            content = sections[heading]
        elif heading == "### Task" and preamble:
            content = preamble
        elif heading == "### Kaizen suggestion":
            content = "None"
        else:
            content = "TODO: fill in"
        blocks.append(f"{heading}\n{content}" if content else heading)
    missing_list = ", ".join(f"`{h}`" for h in missing)
    return (
        f"{SKELETON_MARKER}\n"
        f"The Worker PR handoff check is missing: {missing_list}. Copy the block below "
        "into the PR description (replace any TODO), then save it to rerun the check. "
        "This comment does not edit the description.\n\n"
        "````markdown\n" + "\n\n".join(blocks) + "\n````\n"
    )


def github_error_annotation(heading: str) -> str:
    """Return a GitHub Actions workflow-command annotation for a missing heading."""
    return f"::error title=Worker PR handoff incomplete::Missing required heading: {heading}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--head-ref", required=True)
    parser.add_argument(
        "--skeleton-out",
        help="On failure, write a filled handoff skeleton PR comment to this path.",
    )
    args = parser.parse_args()

    if not args.head_ref.startswith("worker/"):
        print(f"SKIP: {args.head_ref} is not a worker/* branch")
        return 0

    body = sys.stdin.read()
    missing = missing_sections(body)
    if missing:
        print(github_error_annotation(missing[0]), file=sys.stderr)
        print("ERROR: Worker PR body is missing required handoff section(s):", file=sys.stderr)
        for heading in missing:
            print(f"  - {heading}", file=sys.stderr)
        print(
            "Flags for Reviewer is optional when there is nothing to flag; all other "
            "AGENTS.md handoff headings must be present.",
            file=sys.stderr,
        )
        if args.skeleton_out:
            with open(args.skeleton_out, "w", encoding="utf-8") as handle:
                handle.write(build_skeleton_comment(body))
        return 1

    print("OK: Worker PR body contains the required handoff sections")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
