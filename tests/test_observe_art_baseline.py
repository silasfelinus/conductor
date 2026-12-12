from pathlib import Path
import sys

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import observe_art_baseline as observer  # noqa: E402


def test_new_log_bytes_only(tmp_path):
    log = tmp_path / observer.RELAY_LOG
    log.write_bytes(b"old job\n")
    before = observer.snapshot_log(log)
    with log.open("ab") as file:
        file.write(b"Dec 11 1:30:00AM relay job 42: DONE (image ArtImage 99)\n")
    assert observer.new_lines(log, before) == [
        "Dec 11 1:30:00AM relay job 42: DONE (image ArtImage 99)",
    ]


def test_truncate_or_rewrite_rejected(tmp_path):
    log = tmp_path / observer.RELAY_LOG
    log.write_bytes(b"old job\n")
    before = observer.snapshot_log(log)
    log.write_bytes(b"replaced contents\n")
    assert observer.new_lines(log, before) is None
    log.write_bytes(b"")
    assert observer.new_lines(log, before) is None


def test_partial_boundary_rejected(tmp_path):
    log = tmp_path / observer.RELAY_LOG
    log.write_bytes(b"incomplete")
    before = observer.snapshot_log(log)
    with log.open("ab") as file:
        file.write(b" remaining\n")
    assert observer.new_lines(log, before) is None


def test_delivery_count_deduplicates_and_does_not_echo_lines():
    lines = [
        "Dec 11 1:30:00AM relay job 42: DONE (image ArtImage 99)",
        "Dec 11 1:30:00AM relay job 42: DONE (image ArtImage 99)",
        "Dec 11 1:32:00AM relay job 43: DONE (video ArtImage 100)",
        "unrelated sensitive text",
    ]
    assert observer.delivery_summary(lines, 1800) == {
        "unique_delivered_jobs": 2,
        "conflicting_job_receipts": 0,
        "by_output_kind": {"image": 1, "video": 1},
        "observed_deliveries_per_hour": 4.0,
    }
    lines.append("Dec 11 1:34:00AM relay job 42: DONE (image ArtImage 101)")
    result = observer.delivery_summary(lines, 1800)
    assert result["conflicting_job_receipts"] == 1
    assert result["observed_deliveries_per_hour"] is None
    assert observer.delivery_summary(None, 1800) is None


def test_media_agent_receipts_count():
    """kr-relay runs relay_media_agent.py; its DONE line names the media path."""
    lines = [
        "Dec 12 12:30:00PM relay job 82904: DONE (image ArtImage 501; media D:\\kr\\images\\admin\\splash-a.webp)",
        "Dec 12 12:41:00PM relay job 82905: DONE (video ArtImage 502; media /srv/v.mp4)",
        "Dec 12 12:42:00PM relay job 82906: DONE (image ArtImage 503; media (x))",
        "Dec 12 12:43:00PM relay job 82907: DONE (image ArtImage 504) trailing",
    ]
    result = observer.delivery_summary(lines, 3600)
    assert result["unique_delivered_jobs"] == 2
    assert result["by_output_kind"] == {"image": 1, "video": 1}
    assert result["observed_deliveries_per_hour"] == 2.0


def test_engine_probe_is_read_only_and_missing_is_not_zero():
    def request(name):
        if name == "ollama":
            raise OSError("offline")
        assert name == "queue"
        return {"queue_running": [{}], "queue_pending": []}

    assert observer.observe_engines(request) == {
        "ollama_loaded_models": None,
        "comfy_running": 1,
        "comfy_pending": 0,
    }


def test_observed_ollama_residency():
    def request(name):
        return {"models": [{"name": "private"}]} if name == "ollama" else {}

    result = observer.observe_engines(request)
    assert result["ollama_loaded_models"] == 1
    assert result["comfy_running"] is None


def test_no_exclusivity_claim_on_empty_logs(tmp_path):
    for name in (observer.RELAY_LOG, observer.TRAIN_LOG):
        (tmp_path / name).write_bytes(b"")
    result = observer.collect(0, 15, lambda name: {
        "models": [], "queue_running": [], "queue_pending": [],
    } if name != "history" else {}, tmp_path)
    assert result["exclusive_gpu_verified"] is False
    assert result["training_log_activity_lines"] == 0
    assert result["ollama_loaded_samples"] == 0
    assert result["relay_deliveries"]["unique_delivered_jobs"] == 0


def test_redirect_rejected():
    with pytest.raises(ValueError, match="redirect"):
        observer.NoRedirect().redirect_request(None, None, 302, "", {}, "http://example.com")
