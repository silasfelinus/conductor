import io

from scripts.check_pr_handoff_template import (
    REQUIRED_SECTIONS,
    github_error_annotation,
    main,
    missing_sections,
)


def complete_body() -> str:
    return "\n\n".join(f"{heading}\ncontent" for heading in REQUIRED_SECTIONS)


def test_complete_handoff_has_no_missing_sections():
    assert missing_sections(complete_body()) == []


def test_missing_stakes_is_reported():
    body = complete_body().replace("### Stakes\ncontent\n\n", "")
    assert missing_sections(body) == ["### Stakes"]


def test_github_annotation_names_missing_heading():
    assert github_error_annotation("### Stakes") == (
        "::error title=Worker PR handoff incomplete::Missing required heading: ### Stakes"
    )


def test_flags_for_reviewer_is_not_required_when_empty():
    assert "### Flags for Reviewer" not in REQUIRED_SECTIONS


def test_main_non_worker_branch_skips_without_reading_stdin(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["check_pr_handoff_template.py", "--head-ref", "claude/foo"])
    monkeypatch.setattr("sys.stdin", io.StringIO(""))

    exit_code = main()

    assert exit_code == 0
    assert "SKIP" in capsys.readouterr().out


def test_main_complete_body_exits_zero(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["check_pr_handoff_template.py", "--head-ref", "worker/demo-t-001"])
    monkeypatch.setattr("sys.stdin", io.StringIO(complete_body()))

    exit_code = main()

    assert exit_code == 0
    assert "OK" in capsys.readouterr().out


def test_main_missing_stakes_exits_one_and_annotates_stderr(monkeypatch, capsys):
    body = complete_body().replace("### Stakes\ncontent\n\n", "")
    monkeypatch.setattr("sys.argv", ["check_pr_handoff_template.py", "--head-ref", "worker/demo-t-001"])
    monkeypatch.setattr("sys.stdin", io.StringIO(body))

    exit_code = main()

    assert exit_code == 1
    err = capsys.readouterr().err
    assert github_error_annotation("### Stakes") in err
    assert "### Stakes" in err


def test_repo_pull_request_template_satisfies_the_handoff_check():
    """The GitHub PR template must carry every heading the validator requires, so a
    connector Worker that starts from it (memory-dungeon/t-072) can't fail the check."""
    from pathlib import Path

    template = Path(__file__).resolve().parents[1] / ".github" / "pull_request_template.md"
    assert missing_sections(template.read_text(encoding="utf-8")) == []


def test_skeleton_keeps_existing_sections_and_fills_missing():
    from scripts.check_pr_handoff_template import (
        SKELETON_MARKER,
        build_skeleton_comment,
    )

    body = "### Task\nconductor/t-1\n\n### How I verified\npytest passed\n"
    comment = build_skeleton_comment(body)

    assert comment.startswith(SKELETON_MARKER)
    for heading in REQUIRED_SECTIONS:
        assert heading in comment
    assert "conductor/t-1" in comment
    assert "pytest passed" in comment
    assert "`### Stakes`" in comment
    assert "`### Task`" not in comment.split("````")[0]
    block = comment.split("````markdown\n")[1].split("\n````")[0]
    assert missing_sections(block) == []


def test_skeleton_moves_free_form_body_into_task():
    from scripts.check_pr_handoff_template import build_skeleton_comment

    comment = build_skeleton_comment("Fixed the thing.\n\n### Stakes\nreversible")
    block = comment.split("````markdown\n")[1]
    assert block.startswith("### Task\nFixed the thing.")
    assert "### Stakes\nreversible" in block
    assert "### Kaizen suggestion\nNone" in block


def test_main_writes_skeleton_on_failure(monkeypatch, tmp_path):
    out = tmp_path / "skeleton.md"
    monkeypatch.setattr(
        "sys.argv",
        ["check_pr_handoff_template.py", "--head-ref", "worker/demo-t-001", "--skeleton-out", str(out)],
    )
    monkeypatch.setattr("sys.stdin", io.StringIO("just a note"))

    assert main() == 1
    assert "### Notes for reviewer" in out.read_text()


def test_main_does_not_write_skeleton_on_success(monkeypatch, tmp_path):
    out = tmp_path / "skeleton.md"
    monkeypatch.setattr(
        "sys.argv",
        ["check_pr_handoff_template.py", "--head-ref", "worker/demo-t-001", "--skeleton-out", str(out)],
    )
    monkeypatch.setattr("sys.stdin", io.StringIO(complete_body()))

    assert main() == 0
    assert not out.exists()
