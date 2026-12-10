from datetime import datetime, timedelta, timezone
import importlib.util
from pathlib import Path

import pytest


path = Path(__file__).resolve().parents[1] / "ops/home-server/text_benchmark_baseline.py"
spec = importlib.util.spec_from_file_location("text_benchmark_baseline", path)
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)


START = datetime(2026, 12, 9, 20, tzinfo=timezone.utc)
END = START + timedelta(hours=1)


def entry(start, finish, kind="images", success=True):
    return {
        "status": {
            "completed": success,
            "status_str": "success" if success else "error",
            "messages": [
                ["execution_start", {"timestamp": start.timestamp() * 1000}],
                [
                    "execution_success" if success else "execution_error",
                    {"timestamp": finish.timestamp() * 1000},
                ],
            ],
        },
        "outputs": {"7": {kind: [{"filename": "private-output"}]}},
        "prompt": ["private-prompt"],
    }


def test_window_counts_success_and_failure_without_leaking_content():
    history = {
        "old": entry(START - timedelta(minutes=2), START - timedelta(minutes=1)),
        "image": entry(START, START + timedelta(seconds=30)),
        "video": entry(START + timedelta(minutes=1), START + timedelta(minutes=3), "gifs"),
        "error": entry(START + timedelta(minutes=4), START + timedelta(minutes=5), success=False),
        "future": entry(END, END + timedelta(seconds=1)),
    }
    result = baseline.summarize_history(history, START, END)
    assert result["successful_engine_completions"] == 2
    assert result["failed_engine_completions"] == 1
    assert result["successful_by_output_kind"] == {"image": 1, "video": 1}
    assert result["median_execution_seconds"] == 75
    assert result["observed_completions_per_hour"] == 2
    assert "private" not in str(result)


def test_incomplete_or_capped_history_does_not_claim_throughput():
    recent = {"new": entry(START + timedelta(seconds=1), END)}
    assert baseline.summarize_history(recent, START, END)["observed_completions_per_hour"] is None
    old = {"old": entry(START - timedelta(seconds=1), END)}
    assert baseline.summarize_history(old, START, END, limit=1)["observed_completions_per_hour"] is None
    old["unknown"] = {"status": {}}
    result = baseline.summarize_history(old, START, END)
    assert result["entries_without_terminal_timestamp"] == 1
    assert result["observed_completions_per_hour"] is None


def test_empty_and_invalid_windows():
    assert baseline.summarize_history({}, START, END)["successful_engine_completions"] == 0
    with pytest.raises(ValueError):
        baseline.summarize_history({}, END, START)
    with pytest.raises(ValueError):
        baseline.summarize_history([], START, END)



def test_explicit_end_requires_offset_and_normalizes_to_utc():
    assert baseline.parse_end("2026-12-09T17:41:00-08:00") == datetime(
        2026, 12, 10, 1, 41, tzinfo=timezone.utc
    )
    for value in ("2026-12-09T17:41:00", "not-a-date"):
        with pytest.raises(baseline.argparse.ArgumentTypeError):
            baseline.parse_end(value)
