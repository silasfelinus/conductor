#!/usr/bin/env python3
"""Fail PR CI on new art requests that the actual intake prompt gate rejects.

Read-only. Uses enqueue_art_requests' composed prompts, engine settings,
canon/negation checks and ledger authoring checks, and the same authoritative
Kind Robots TypeScript contract. An unavailable validator is a failure, not
a successful negation-only fallback. Check changed ledgers' pending cells,
not the unrelated historical art backlog.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import yaml

try:
    from scripts import art_resubmission as resub
    from scripts import enqueue_art_requests as enq
    from scripts import check_art_prompts_live_contract as contract
except ImportError:
    import art_resubmission as resub
    import enqueue_art_requests as enq
    import check_art_prompts_live_contract as contract

ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def strict_live(rows, runner=None):
    runner = runner or contract.run_contract
    results = runner(rows)
    if results is None:
        raise RuntimeError("Authoritative Kind Robots art prompt contract unavailable")
    if len(results) != len(rows) or {r["id"] for r in results} != {r["id"] for r in rows}:
        raise RuntimeError("Authoritative art prompt contract returned incomplete results")
    return results


def ledger_failures(ledger, live=strict_live):
    cells = [(s, lane) for s, lane in enq.iter_cells(ledger)
             if not enq.job_id_of(s, lane["key"])]
    if not cells:
        return [], 0
    rules = enq.contract_rules(cells, live=live)
    authoring = {}
    for key, rule, _ in enq.ledger_problems(ledger, only_unsubmitted=False):
        authoring.setdefault(key, []).append(rule)
    failures = []
    for (subject, lane), cell_rules in zip(cells, rules):
        rejected = cell_rules + authoring.get(subject.get("key"), [])
        if rejected:
            failures.append(f"{subject['key']} [{lane['key']}]: {rejected}")
    return failures, len(cells)


def row_key(row):
    return (row["id"], row["prompt"], row.get("engine"), row.get("steps"), row.get("cfg"))


def changed_direct_rows(base):
    path = "projects/art-prompts.yaml"
    try:
        before = yaml.safe_load(git("show", f"{base}:{path}").decode()) or {}
    except subprocess.CalledProcessError:
        # A missing baseline is unexpected for this established queue.
        raise RuntimeError("Cannot read baseline art-prompts.yaml")
    old = {row_key(row) for row in contract.rows(None, data=before)}
    return [row for row in contract.rows(None) if row_key(row) not in old]


def check_live_regression():
    # Reproduce the exact suffix that slipped through prior PR tests.
    lane = {"key": "scene", "engine": "krea2", "prompt": "prose",
            "suffix": "Sculpted enamel or richly textured brushwork as appropriate."}
    subject = {"key": "board", "prompt_prose":
               "An empty charcoal felt tabletop bordered by engraved brass city buildings."}
    cells = [(subject, lane)]
    bad = enq.contract_rules(cells, live=strict_live)
    if "conditional-instruction" not in bad[0]:
        raise RuntimeError("Live validator did not reject known conditional suffix")
    lane["suffix"] = "Richly textured brushwork, warm rim lighting."
    if enq.contract_rules(cells, live=strict_live)[0]:
        raise RuntimeError("Live validator rejected corrected regression fixture")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="PR base ref")
    args = parser.parse_args(argv)
    base = git("merge-base", args.base, "HEAD").decode().strip()
    paths = git("diff", "--name-only", "--diff-filter=ACMR", "-z", base, "HEAD").decode().split("\0")
    failures = []
    checked = 0
    ran_regression = False
    rendered_index = None

    def ensure_regression():
        nonlocal ran_regression
        if not ran_regression:
            check_live_regression()
            ran_regression = True

    for name in paths:
        if not name.startswith("projects/") or not name.endswith(".yaml"):
            continue
        if name == "projects/art-prompts.yaml":
            rows = changed_direct_rows(base)
            if rows:
                ensure_regression()
                indexed = [{**row, "id": i} for i, row in enumerate(rows)]
                for result in strict_live(indexed):
                    for violation in result["violations"]:
                        failures.append(f"{name}:{rows[result['id']]['id']}: {violation['rule']}")
                checked += len(rows)
            continue
        # Also covers manually submitted nested ledgers, not just auto-submit.
        if "/art/" not in name:
            continue
        ledger = yaml.safe_load((ROOT / name).read_text()) or {}
        if not isinstance(ledger, dict) or not ledger.get("lanes") or not ledger.get("subjects"):
            continue
        pending = any(not enq.job_id_of(s, lane["key"]) for s, lane in enq.iter_cells(ledger))
        if pending:
            ensure_regression()
        errors, count = ledger_failures(ledger)
        checked += count
        failures.extend(f"{name}: {error}" for error in errors)
        # conductor/t-215: an unmarked re-render of an already-DONE asset is a duplicate
        # submission; a deliberate new direction says so with supersedes_round.
        if pending:
            if rendered_index is None:
                rendered_index = resub.rendered_index()
            failures.extend(f"{name}: {problem}" for problem in
                            resub.resubmission_problems(ledger, ROOT / name, *rendered_index))

    # Exercise the real validator when the guard itself is introduced/changed.
    if any(p in paths for p in ("scripts/check_changed_art_contract.py",
                                "scripts/check_art_prompts_live_contract.py",
                                "scripts/enqueue_art_requests.py")):
        ensure_regression()
    for failure in failures:
        print(f"ERROR: {failure}")
    print(f"Live art preflight: {checked} pending changed requests checked; {len(failures)} rejection(s).")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
