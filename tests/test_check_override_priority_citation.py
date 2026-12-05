from pathlib import Path

import yaml

from scripts.check_override_priority_citation import (
    ROOT,
    main,
    priority_changes,
    uncited,
)

BASE = """\
overrides:
  - slug: chessweeper
    status: active # direction 2026-11-17 PT
    priority: normal
    kind: software

  - slug: kr-arcade
    status: active
    priority: high
"""


def head(priority: str = "high", comment: str = "") -> str:
    extra = f"    # {comment}\n" if comment else ""
    return BASE.replace(
        "    priority: normal\n", f"    priority: {priority}\n{extra}", 1
    )


def test_unchanged_priority_passes():
    assert priority_changes(BASE, BASE) == []
    assert uncited(BASE, BASE, "") == []


def test_uncited_change_is_flagged():
    missing = uncited(BASE, head(), "Silas's explicit high-priority full art direction for chessweeper.")
    assert [(c.slug, c.before, c.after) for c in missing] == [("chessweeper", "normal", "high")]


def test_stale_stanza_comment_does_not_count():
    # The base already carries a dated comment; it must not vouch for a new change.
    stale = BASE.replace("# direction 2026-11-17 PT", '# "keep it normal" 2026-11-17 PT')
    changed = stale.replace("priority: normal", "priority: high", 1)
    assert [c.slug for c in uncited(stale, changed, "")] == ["chessweeper"]


def test_new_stanza_quote_with_date_passes():
    assert uncited(BASE, head(comment='Silas 2026-11-19 PT: "make chessweeper high"'), "") == []


def test_quote_without_date_fails():
    assert uncited(BASE, head(comment='Silas: "make chessweeper high"'), "") != []


def test_stanza_link_passes():
    link = "https://github.com/silasfelinus/conductor/issues/12#issuecomment-345"
    assert uncited(BASE, head(comment=link), "") == []


def test_body_paragraph_naming_slug_passes():
    body = 'Unrelated intro.\n\nChessweeper to high: Silas said "full art direction now" on 2026-11-19 PT.'
    assert uncited(BASE, head(), body) == []


def test_body_citation_for_another_slug_does_not_count():
    body = 'kr-arcade: "keep going" 2026-11-19 PT.\n\nAlso bumped chessweeper.'
    assert [c.slug for c in uncited(BASE, head(), body)] == ["chessweeper"]


def test_body_short_repo_link_passes():
    assert uncited(BASE, head(), "chessweeper raised per silasfelinus/conductor#7598") == []


def test_new_slug_is_not_a_change():
    added = BASE + "\n  - slug: brand-new\n    status: active\n    priority: urgent\n"
    assert priority_changes(BASE, added) == []


def test_cli_exit_codes(tmp_path: Path):
    base = tmp_path / "base.yaml"
    new = tmp_path / "head.yaml"
    base.write_text(BASE)
    new.write_text(head())
    args = ["--base-file", str(base), "--head-file", str(new)]
    assert main(args + ["--body", ""]) == 1
    assert main(args + ["--body", 'chessweeper: "go high" 2026-11-19']) == 0


def test_live_overrides_parse():
    text = (ROOT / "project-overrides.yaml").read_text()
    assert yaml.safe_load(text)["overrides"]
    assert priority_changes(text, text) == []
