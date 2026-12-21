"""No network or GPU: injected HTTP fixtures exercise the real adapter."""
import io
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_text_job import ExecutionFailed
from relay_text_executor import OllamaExecutor, UnsafeEngineState, make_worker_post, make_dream_pitch_post

JOB = {"id": 7, "attempt": 1, "provider": "ollama", "model": "qwen", "request": {
    "messages": [{"role": "user", "content": "private"}],
    "maxTokens": 20, "temperature": 0, "format": "json"}}


class Response(io.BytesIO):
    status = 200


def reply(value):
    return Response(json.dumps(value).encode())


class Client:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.requests = []

    def open(self, req, timeout):
        self.requests.append((req, timeout))
        value = next(self.responses)
        if isinstance(value, Exception):
            raise value
        return value


def stream(*rows):
    return Response(b"".join(json.dumps(row).encode() + b"\n" for row in rows))


def row(text, done=False, model="qwen:latest"):
    return {"model": model, "message": {"content": text}, "done": done,
            "done_reason": "stop", "eval_count": 3, "total_duration": 2_000_000}


def test_worker_transport():
    client = Client([reply({"success": True})])
    post = make_worker_post("https://kind-robots.vercel.app", "test-token", client)
    assert post({"operation": "claim"}) == (200, {"success": True})
    req, timeout = client.requests[0]
    assert req.full_url == "https://kind-robots.vercel.app/api/text-jobs/worker"
    assert req.get_header("Authorization") == "Bearer test-token"
    assert timeout == 15


@pytest.mark.parametrize("origin", ["http://example.com", "https://a.example/path",
                                  "https://user@a.example", "https://a.example/?x=1"])
def test_worker_refuses_untrusted_origin_shape(origin):
    with pytest.raises(ValueError):
        make_worker_post(origin, "test-token")


def test_ollama_stream_and_verified_release():
    client = Client([reply({"models": []}), reply({"done": True, "done_reason": "load"}), stream(row('{"ok":'), row("true}", True)),
                     reply({"done": True}), reply({"models": []})])
    checkpoints = []
    result = OllamaExecutor(client)(JOB, lambda: checkpoints.append(True))
    assert result["text"] == '{"ok":true}'
    assert result["usage"]["completionTokens"] == 3
    assert result["durationMs"] == 2
    assert checkpoints
    paths = [req.full_url for req, _ in client.requests]
    assert paths == ["http://127.0.0.1:11434/api/ps", "http://127.0.0.1:11434/api/generate",
                     "http://127.0.0.1:11434/api/chat",
                     "http://127.0.0.1:11434/api/generate", "http://127.0.0.1:11434/api/ps"]
    load, load_timeout = client.requests[1]
    assert json.loads(load.data) == {"model": "qwen", "keep_alive": "2m", "stream": False}
    assert load_timeout == 180
    assert client.requests[2][1] == 15
    body = json.loads(client.requests[2][0].data)
    assert body["think"] is False and body["keep_alive"] == 0 and body["format"] == "json"
    assert body["options"]["temperature"] == 0


def test_companion_snapshot_is_upstream_content_before_terminal_frame():
    job = {**JOB, "streamCompanionText": True,
           "request": {**JOB["request"], "format": "text"}}
    client = Client([reply({"models": []}), reply({"done": True}),
                     stream(row("first words"), row(" then more"), row("!", True)),
                     reply({"done": True}), reply({"models": []})])
    partials = []
    result = OllamaExecutor(client, clock=lambda: 0)(
        job, lambda **status: partials.append(status.get("preview")) if status else None)
    assert partials == ["first words"]
    assert result["text"] == "first words then more!"


def test_structured_generation_never_sends_companion_snapshot():
    job = {**JOB, "streamCompanionText": True}
    client = Client([reply({"models": []}), reply({"done": True}),
                     stream(row('{"x":'), row('true}', True)),
                     reply({"done": True}), reply({"models": []})])
    result = OllamaExecutor(client)(job, lambda: None)
    assert result["text"] == '{"x":true}'


def test_foreign_residency_not_unloaded():
    client = Client([reply({"models": [{"name": "other"}]})])
    with pytest.raises(UnsafeEngineState):
        OllamaExecutor(client)(JOB, lambda: None)
    assert len(client.requests) == 1


@pytest.mark.parametrize("response", [stream(row("partial")), stream(row("not json", True)),
                                     stream(row("{}", True, "wrong")), OSError("private")])
def test_failed_generation_still_releases(response):
    client = Client([reply({"models": []}), reply({"done": True, "done_reason": "load"}), response, reply({}), reply({"models": []})])
    with pytest.raises(ExecutionFailed, match="Ollama generation failed"):
        OllamaExecutor(client)(JOB, lambda: None)
    assert len(client.requests) == 5


@pytest.mark.parametrize("load", [OSError("timed out"), reply({"done": False})])
def test_failed_load_fails_the_attempt_and_releases(load):
    client = Client([reply({"models": []}), load, reply({}), reply({"models": []})])
    with pytest.raises(ExecutionFailed, match="Ollama generation failed"):
        OllamaExecutor(client)(JOB, lambda: None)
    assert [r.full_url.rsplit("/", 1)[1] for r, _ in client.requests] == ["ps", "generate", "generate", "ps"]


def test_unverified_release_is_unsafe_not_retryable():
    client = Client([reply({"models": []}), reply({"done": True, "done_reason": "load"}), stream(row("{}", True)), OSError("offline")])
    with pytest.raises(UnsafeEngineState, match="release not verified"):
        OllamaExecutor(client)(JOB, lambda: None)


# ---- warm-batch mode (t-017)

def test_warm_batch_keeps_one_model_and_releases_once():
    client = Client([
        reply({"models": []}),                                   # begin_batch
        reply({"models": []}), reply({"done": True, "done_reason": "load"}), stream(row("{}", True)),  # job 1 (cold load)
        reply({"models": [{"name": "qwen:latest"}]}), stream(row("[]", True)),  # job 2 warm
        reply({}), reply({"models": []}),                        # end_batch verified
    ])
    executor = OllamaExecutor(client)
    executor.begin_batch("qwen")
    assert executor(JOB, lambda: None)["text"] == "{}"
    assert executor(JOB, lambda: None)["text"] == "[]"
    assert executor.batch_model == "qwen"
    executor.end_batch()
    assert executor.batch_model is None
    paths = [req.full_url.rsplit("/", 1)[1] for req, _ in client.requests]
    assert paths == ["ps", "ps", "generate", "chat", "ps", "chat", "generate", "ps"]
    chat = json.loads(client.requests[3][0].data)
    assert chat["keep_alive"] == "2m"
    unload = json.loads(client.requests[6][0].data)
    assert unload == {"model": "qwen", "keep_alive": 0, "stream": False}


def test_warm_batch_refuses_other_model_and_foreign_residency():
    executor = OllamaExecutor(Client([reply({"models": []})]))
    executor.begin_batch("qwen")
    with pytest.raises(ExecutionFailed, match="outside the open batch"):
        executor({**JOB, "model": "other"}, lambda: None)
    executor.client = Client([reply({"models": [{"name": "other:latest"}]})])
    with pytest.raises(UnsafeEngineState):
        executor(JOB, lambda: None)


def test_begin_batch_requires_empty_engine():
    executor = OllamaExecutor(Client([reply({"models": [{"name": "qwen:latest"}]})]))
    with pytest.raises(UnsafeEngineState):
        executor.begin_batch("qwen")
    assert executor.batch_model is None


def test_failure_inside_batch_ends_it_with_verified_release():
    client = Client([reply({"models": []}), reply({"models": []}), reply({"done": True, "done_reason": "load"}), stream(row("partial")),
                     reply({}), reply({"models": []})])
    executor = OllamaExecutor(client)
    executor.begin_batch("qwen")
    with pytest.raises(ExecutionFailed):
        executor(JOB, lambda: None)
    assert executor.batch_model is None
    assert [r.full_url.rsplit("/", 1)[1] for r, _ in client.requests][-2:] == ["generate", "ps"]


def test_unload_all_and_inventory():
    client = Client([reply({"models": [{"name": "a:1"}]}), reply({}), reply({"models": []}),
                     reply({"models": [{"name": "qwen3:4b"}, {"name": 7}, "bad"]})])
    executor = OllamaExecutor(client, sleep=lambda s: None)
    executor.unload_all()
    assert executor.installed() == ["qwen3:4b"]
    stuck = OllamaExecutor(Client([reply({"models": [{"name": "a"}]}), reply({})]
                                  + [reply({"models": [{"name": "a"}]})] * 100),
                           clock=iter(range(0, 1000, 10)).__next__, sleep=lambda s: None)
    with pytest.raises(UnsafeEngineState):
        stuck.unload_all()


def test_dream_pitch_transport_uses_fixed_authenticated_path():
    client = Client([reply({"success": True, "data": {"status": "idle"}})])
    post = make_dream_pitch_post("https://kindrobots.org", "test-token", client)
    payload = {"workerId": "relay-text", "models": ["qwen:4b"]}
    assert post(payload)[0] == 200
    req, timeout = client.requests[0]
    assert req.full_url == "https://kindrobots.org/api/daily-dream-studio/queue/local-pitch-tick"
    assert req.get_header("Authorization") == "Bearer test-token"
    assert json.loads(req.data) == payload
    assert timeout == 5
    with pytest.raises(ValueError):
        make_dream_pitch_post("https://example.com/path", "test-token")


def test_ollama_duration_excludes_cold_load():
    terminal = {"done": True, "done_reason": "stop", "eval_count": 64,
                "total_duration": 16_000_000_000, "load_duration": 15_000_000_000}
    client = Client([reply({"models": []}), reply({"done": True, "done_reason": "load"}), stream(row('{"ok":'), {**row("true}", True), **terminal}),
                     reply({"done": True}), reply({"models": []})])
    result = OllamaExecutor(client)(JOB, lambda: None)
    assert result["durationMs"] == 1000

def test_predictive_load_requires_batch_and_records_no_prompt():
    client = Client([reply({"models": []}), reply({"done": True}),
                     reply({"models": [{"name": "qwen:latest"}]}),
                     stream(row("{}", True)), reply({}), reply({"models": []})])
    logs = []
    executor = OllamaExecutor(client, log=logs.append)
    with pytest.raises(UnsafeEngineState):
        executor.prewarm()
    executor.begin_batch("qwen")
    executor.prewarm()
    assert executor(JOB, lambda: None)["text"] == "{}"
    executor.end_batch()
    assert len(logs) == 3
    assert all("job=7 attempt=1" in line and "residency=warm" in line for line in logs)
    assert "phase=stream_first_content" in logs[0]
    assert "phase=executor_first_content" in logs[1]
    assert "phase=generation_complete" in logs[2]
    assert "private" not in logs[0]

def test_cold_job_records_load_and_real_first_content_only():
    client = Client([reply({"models": []}), reply({"done": True}),
                     stream(row(""), row("{}", True)), reply({}), reply({"models": []})])
    logs = []
    result = OllamaExecutor(client, log=logs.append)(JOB, lambda: None)
    assert result["text"] == "{}"
    assert len(logs) == 4
    assert [line.split("phase=")[1].split()[0] for line in logs] == [
        "cold_load", "stream_first_content", "executor_first_content", "generation_complete"]
    assert all("residency=cold" in line and "job=7 attempt=1" in line for line in logs)
