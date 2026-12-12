"""text_lane_smoke.py: enqueue + poll contract with a fake API (no network)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import text_lane_smoke as smoke


def fake_api(states, final):
    calls = []
    sequence = iter(states)

    def api(base, token, method, path, body=None, timeout=30):
        calls.append((method, path, body))
        if method == "POST":
            return 201, {"success": True, "data": {"job": {"id": 41}, "created": True}}
        status = next(sequence, "DONE")
        job = {"id": 41, "status": status, "attempts": 1, "leaseOwner": "box-text"}
        if status in ("DONE", "FAILED"):
            job.update(final)
        return 200, {"success": True, "data": {"job": job}}
    return api, calls


@pytest.fixture(autouse=True)
def quiet(monkeypatch):
    monkeypatch.setattr(smoke.time, "sleep", lambda s: None)
    monkeypatch.setenv("KR_RELAY_TOKEN", "test-token")


def test_done_local_job_passes(monkeypatch, capsys):
    api, calls = fake_api(["PENDING", "CLAIMED", "DONE"], {
        "result": {"text": "ready", "durationMs": 900},
        "provenance": {"provider": "ollama", "model": "qwen3:4b", "workerId": "box-text"}})
    monkeypatch.setattr(smoke, "api", api)
    assert smoke.main(["--model", "qwen3:4b"]) == 0
    method, path, body = calls[0]
    assert (method, path) == ("POST", "/api/text-jobs")
    assert body["provider"] == "ollama" and body["model"] == "qwen3:4b"
    assert body["idempotencyKey"].startswith("smoke-") and body["deadlineAt"].endswith("Z")
    out = capsys.readouterr().out
    assert "TextJob #41" in out and '"text": "ready"' in out and "test-token" not in out


def test_failed_or_non_local_job_fails(monkeypatch):
    api, _ = fake_api(["FAILED"], {"error": "Local text generation failed"})
    monkeypatch.setattr(smoke, "api", api)
    assert smoke.main([]) == 1
    api, _ = fake_api(["DONE"], {"result": {"text": "x"}, "provenance": {"provider": "openai"}})
    monkeypatch.setattr(smoke, "api", api)
    assert smoke.main([]) == 1


def test_missing_token_and_bad_due(monkeypatch):
    monkeypatch.delenv("KR_RELAY_TOKEN")
    monkeypatch.setattr(smoke, "relay_token", lambda: "")
    assert smoke.main([]) == 2
    with pytest.raises(SystemExit):
        smoke.main(["--due-minutes", "1"])
