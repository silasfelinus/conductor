"""Timing-report behavior against synthetic receipts."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from text_latency_report import summarize


def line(job, phase, ms, residency="unknown", attempt=1):
    return f"text latency: job={job} attempt={attempt} phase={phase} ms={ms} residency={residency}\n"


def test_completed_cold_and_warm_are_separate_from_failed_and_incomplete():
    report = summarize([
        "unrelated private content\n",
        line(1, "claim", 0), line(1, "cold_load", 800, "cold"),
        line(1, "executor_first_content", 900, "cold"), line(1, "durable_done", 1000),
        line(2, "claim", 0), line(2, "executor_first_content", 50, "warm"),
        line(2, "durable_done", 100),
        line(3, "claim", 0), line(3, "failed_attempt", 500),
        line(3, "claim", 0, attempt=2),
    ])
    assert report["terminal"]["durable_done"] == 2
    assert report["terminal"]["failed_attempt"] == 1
    assert report["incomplete_attempts"] == 1
    assert report["residency"]["cold"]["executor_first_content"]["median_ms"] == 900
    assert report["residency"]["warm"]["durable_done"]["p95_ms"] == 100
    assert "private" not in str(report)


def test_duplicate_and_conflicting_receipts():
    report = summarize([
        line(1, "claim", 0), line(1, "claim", 0),
        line(1, "executor_first_content", 20, "warm"),
        line(1, "executor_first_content", 21, "warm"),
        line(1, "durable_done", 40),
    ])
    assert report["conflicting_attempts"] == 1
    assert report["terminal"]["durable_done"] == 0

def test_completed_without_first_content_is_not_a_latency_sample():
    report = summarize([line(1, "claim", 0), line(1, "durable_done", 10)])
    assert report["terminal"]["durable_done"] == 1
    assert report["unmeasured_done"] == 1
    assert report["residency"]["warm"]["durable_done"]["samples"] == 0
