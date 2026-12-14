"""Dream Studio agent driver: leases stay private, stale plans are refused."""
import importlib.util
import json
import stat
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "dream_studio_agent.py"
spec = importlib.util.spec_from_file_location("dream_studio_agent", SCRIPT)
agent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(agent)

LEASE = "lease-" + "a" * 40


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path))
    monkeypatch.setenv("KR_API_TOKEN", "test-token")
    monkeypatch.setenv("KR_API_URL", "http://localhost:3111")
    calls = []
    plans = {"keys": ["ddpitch:1:1:1:abc"]}

    def fake_post(path, payload):
        calls.append((path, payload))
        if path.endswith("/queue/claim"):
            return {"success": True, "data": {
                "requestId": 7, "leaseToken": LEASE, "stage": "pitch"}}
        if path.endswith("/agent-plan"):
            return {"success": True, "data": {
                "requestId": 7, "allowExternalModel": False,
                "plans": [{"key": "o1", "idempotencyKey": k, "prompt": "{}"}
                          for k in plans["keys"]]}}
        if path.endswith("/complete-pitch"):
            return {"success": True, "data": {"status": "AWAITING_SELECTION"}}
        raise AssertionError(path)

    monkeypatch.setattr(agent, "post", fake_post)
    return tmp_path, calls, plans


def test_claim_keeps_the_lease_out_of_output(env, capsys):
    tmp_path, _, _ = env
    assert agent.main(["claim", "--stage", "pitch"]) == 0
    out = capsys.readouterr().out
    assert "request 7 stage pitch" in out
    assert LEASE not in out
    state = tmp_path / "dream-studio-agent" / "7.json"
    assert json.loads(state.read_text())["leaseToken"] == LEASE
    assert stat.S_IMODE(state.stat().st_mode) == 0o600


def test_complete_submits_exact_plan_keys(env, tmp_path, capsys):
    _, calls, _ = env
    agent.main(["claim", "--stage", "pitch"])
    agent.main(["plan", "7"])
    assert LEASE not in capsys.readouterr().out
    result = tmp_path / "result.json"
    result.write_text(json.dumps({"outputs": [
        {"key": "o1", "pitches": [{"title": "T", "body": "B"}]}]}))
    assert agent.main(["complete", "7", str(result)]) == 0
    path, payload = calls[-1]
    assert path == "/api/daily-dream-studio/queue/7/complete-pitch"
    assert payload["planKeys"] == ["ddpitch:1:1:1:abc"]
    assert not (tmp_path / "dream-studio-agent" / "7.json").exists()


def test_complete_refuses_a_changed_plan(env, tmp_path, capsys):
    _, calls, plans = env
    agent.main(["claim", "--stage", "pitch"])
    agent.main(["plan", "7"])
    plans["keys"] = ["ddpitch:1:1:2:def"]
    result = tmp_path / "result.json"
    result.write_text(json.dumps({"outputs": []}))
    assert agent.main(["complete", "7", str(result)]) == 1
    assert "plan changed" in capsys.readouterr().err
    assert not any(p.endswith("/complete-pitch") for p, _ in calls)


def test_plan_requires_external_model_prohibition(env, monkeypatch, capsys):
    agent.main(["claim", "--stage", "pitch"])
    monkeypatch.setattr(agent, "post", lambda path, payload: {
        "success": True, "data": {"allowExternalModel": True, "plans": []}})
    assert agent.main(["plan", "7"]) == 1
    assert "refusing" in capsys.readouterr().err


def test_rejects_plain_http_production_url(monkeypatch):
    monkeypatch.setenv("KR_API_URL", "http://kindrobots.org")
    with pytest.raises(agent.ApiError):
        agent.base_url()
