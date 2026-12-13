"""text_mixed_load.py: workload plan, loopback check and a full run against a
fake API and fake collector (no network, no GPU, no real clock)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import text_mixed_load as ml


def test_plan_mixes_kinds_models_and_unique_keys():
    jobs = ml.plan(["qwen3:4b", "qwen3:8b"], 12, "S")
    kinds = [j["kind"] for j in jobs]
    assert {"urgent", "normal", "json-todos"} <= set(kinds)
    assert {j["body"]["model"] for j in jobs} == {"qwen3:4b", "qwen3:8b"}
    assert len({j["body"]["idempotencyKey"] for j in jobs}) == 12
    for job in jobs:
        body = job["body"]
        assert body["provider"] == "ollama"
        assert body["format"] == ("json" if job["kind"] == "json-todos" else "text")
        assert body["deadlineAt"].endswith("Z")


@pytest.mark.parametrize("text,expected", [
    ("  TCP    127.0.0.1:11434   0.0.0.0:0   LISTENING   4321\n", True),
    ("  TCP    0.0.0.0:11434     0.0.0.0:0   LISTENING   4321\n", False),
    ("  TCP    127.0.0.1:8188    0.0.0.0:0   LISTENING   1\n", None),
])
def test_loopback_only(monkeypatch, text, expected):
    monkeypatch.setattr(ml.os, "name", "nt")
    monkeypatch.setattr(ml.subprocess, "run",
                        lambda *a, **k: subprocess.CompletedProcess(a, 0, stdout=text))
    assert ml.loopback_only() is expected


class Clock:
    def __init__(self):
        self.t = 0.0

    def monotonic(self):
        return self.t

    def sleep(self, s):
        self.t += s


def fake_api(worker="box-text", lose=False, fail_normal=False, unknown_gpu=False, missing_model=False):
    jobs, calls = {}, []

    def api(base, token, method, path, body=None, timeout=30):
        calls.append((method, path))
        if path == "/api/text-jobs/status":
            return 200, {"data": {"lane": {"paused": False}, "workers": [
                {"workerId": worker, "live": True, "gpu": {"state": "unknown" if unknown_gpu else "text"}}]}}
        if path == "/api/text-jobs/models":
            return 200, {"data": {"models": [{"model": "qwen3:4b", "served": True},
                                             {"model": "qwen3:8b", "served": not missing_model}]}}
        if method == "POST" and path == "/api/text-jobs":
            key = body["idempotencyKey"]
            for job in jobs.values():
                if job["key"] == key:
                    assert job["body"] == body, "duplicate must replay exact payload"
                    return 200, {"data": {"job": {"id": job["id"]}, "created": False}}
            jid = len(jobs) + 1
            jobs[jid] = {"id": jid, "key": key, "body": body, "cancel": False}
            return 201, {"data": {"job": {"id": jid}, "created": True}}
        if path.endswith("/cancel"):
            jobs[int(path.split("/")[3])]["cancel"] = True
            return 200, {}
        if method == "GET" and path.startswith("/api/text-jobs/"):
            job = jobs[int(path.rsplit("/", 1)[1])]
            if job["cancel"]:
                return 200, {"data": {"job": {"id": job["id"], "status": "CANCELLED", "attempts": 0}}}
            return 200, {"data": {"job": {
                "id": job["id"], "status": "FAILED" if fail_normal and job["id"] == 2 else "DONE", "attempts": 1, "model": job["body"]["model"],
                "createdAt": "2026-12-12T10:00:00Z", "finishedAt": "2026-12-12T10:01:00Z",
                "result": {"text": "ok", "durationMs": 2000, "usage": {"completionTokens": 40}},
                "provenance": {"provider": "ollama", "workerId": "elsewhere" if lose else worker}}}}
        return 404, {}
    return api, calls


@pytest.fixture
def run(monkeypatch, tmp_path):
    clock = Clock()
    monkeypatch.setattr(ml.time, "monotonic", clock.monotonic)
    monkeypatch.setattr(ml.time, "sleep", clock.sleep)
    monkeypatch.setenv("KR_RELAY_TOKEN", "test-token")
    monkeypatch.setattr(ml, "collect", lambda minutes, interval: {
        "sample_count": 4, "relay_deliveries": {"observed_deliveries_per_hour": 30.0}})
    monkeypatch.setattr(ml, "loopback_only", lambda port=11434: True)

    class NoNet:
        @staticmethod
        def urlopen(*a, **k):
            raise ml.urllib.error.HTTPError("u", 401, "no", {}, None)
    monkeypatch.setattr(ml.urllib, "request", NoNet)

    def go(api, *extra):
        monkeypatch.setattr(ml, "api", api)
        code = ml.main(["--minutes", "10", "--baseline-minutes", "1", "--jobs", "6",
                        "--receipt-dir", str(tmp_path), *extra])
        receipt = json.loads(next(tmp_path.glob("t021-mixed-*.json")).read_text())
        return code, receipt
    return go


def test_full_run_passes_and_writes_aggregate_receipt(run):
    api, calls = fake_api()
    code, receipt = run(api)
    assert code == 0, receipt["checks"]
    checks = receipt["checks"]
    for name in ("all_jobs_terminal", "all_done_local_provider_and_worker", "urgent_deadlines_met",
                 "duplicate_key_returns_same_job", "cancelled_job_never_ran",
                 "unauthenticated_read_refused", "ollama_loopback_only", "no_gpu_quarantine_reported"):
        assert checks[name] is True, name
    assert receipt["text"]["done"] == 6
    assert receipt["checks_passed"] is True
    assert receipt["full_acceptance_candidate"] is False  # no restart or preview
    assert receipt["art_comparison"] == {"baseline_deliveries_per_hour": 30.0,
                                         "mixed_deliveries_per_hour": 30.0}
    # Aggregate only: no generated text is stored.
    assert "ok" not in json.dumps(receipt["text"]["rows"]).replace("tok_per_s", "")


def test_job_done_by_another_worker_fails_local_check(run):
    api, _ = fake_api(lose=True)
    code, receipt = run(api)
    assert code == 1
    assert receipt["checks"]["all_done_local_provider_and_worker"] is False


def test_refuses_without_live_worker(monkeypatch, tmp_path):
    monkeypatch.setenv("KR_RELAY_TOKEN", "test-token")
    monkeypatch.setattr(ml, "api", lambda *a, **k: (200, {"data": {"lane": {"paused": False}, "workers": []}}))
    assert ml.main(["--receipt-dir", str(tmp_path)]) == 2
    assert not list(tmp_path.glob("*.json"))


def test_relay_ecosystem_passes_text_flag_through():
    """kr-relay's explicit pm2 env must carry the owner's activation flag."""
    config = (Path(__file__).resolve().parents[1] / "ops" / "home-server" / "ecosystem.config.js").read_text()
    relay = config[config.index("name: 'kr-relay'"):]
    relay = relay[: relay.index("\n    },\n    {")] if "\n    },\n    {" in relay else relay
    assert "KR_TEXT_JOBS_ENABLED: process.env.KR_TEXT_JOBS_ENABLED || ''" in relay

def test_nonurgent_failed_job_cannot_pass(run):
    api, _ = fake_api(fail_normal=True)
    code, receipt = run(api)
    assert code == 1
    assert receipt["checks"]["all_jobs_terminal"] is True
    assert receipt["checks"]["all_jobs_done"] is False
    assert receipt["full_acceptance_candidate"] is False


def test_unknown_gpu_state_cannot_pass(run):
    api, _ = fake_api(unknown_gpu=True)
    code, receipt = run(api)
    assert code == 1
    assert receipt["checks"]["gpu_telemetry_observed"] is False


def test_missing_art_measurement_cannot_pass(run, monkeypatch):
    monkeypatch.setattr(ml, "collect", lambda *a: {"relay_deliveries": None})
    api, _ = fake_api()
    code, receipt = run(api)
    assert code == 1
    assert receipt["checks"]["art_rates_measured"] is False


def test_unknown_loopback_cannot_pass(run, monkeypatch):
    monkeypatch.setattr(ml, "loopback_only", lambda: None)
    api, _ = fake_api()
    code, receipt = run(api)
    assert code == 1
    assert receipt["checks"]["ollama_loopback_only"] is None


def test_missing_requested_model_refuses_before_enqueue(monkeypatch, tmp_path):
    monkeypatch.setenv("KR_RELAY_TOKEN", "test-token")
    api, calls = fake_api(missing_model=True)
    monkeypatch.setattr(ml, "api", api)
    assert ml.main(["--receipt-dir", str(tmp_path)]) == 2
    assert not any(method == "POST" for method, _ in calls)
