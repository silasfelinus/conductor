"""No network or GPU: injected HTTP fixtures exercise the real adapter."""
import io
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_text_job import ExecutionFailed
from relay_text_executor import OllamaExecutor, UnsafeEngineState, make_worker_post

JOB = {"provider": "ollama", "model": "qwen", "request": {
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
    client = Client([reply({"models": []}), stream(row('{"ok":'), row("true}", True)),
                     reply({"done": True}), reply({"models": []})])
    checkpoints = []
    result = OllamaExecutor(client)(JOB, lambda: checkpoints.append(True))
    assert result["text"] == '{"ok":true}'
    assert result["usage"]["completionTokens"] == 3
    assert result["durationMs"] == 2
    assert checkpoints
    paths = [req.full_url for req, _ in client.requests]
    assert paths == ["http://127.0.0.1:11434/api/ps", "http://127.0.0.1:11434/api/chat",
                     "http://127.0.0.1:11434/api/generate", "http://127.0.0.1:11434/api/ps"]
    body = json.loads(client.requests[1][0].data)
    assert body["think"] is False and body["keep_alive"] == 0 and body["format"] == "json"
    assert body["options"]["temperature"] == 0


def test_foreign_residency_not_unloaded():
    client = Client([reply({"models": [{"name": "other"}]})])
    with pytest.raises(UnsafeEngineState):
        OllamaExecutor(client)(JOB, lambda: None)
    assert len(client.requests) == 1


@pytest.mark.parametrize("response", [stream(row("partial")), stream(row("not json", True)),
                                     stream(row("{}", True, "wrong")), OSError("private")])
def test_failed_generation_still_releases(response):
    client = Client([reply({"models": []}), response, reply({}), reply({"models": []})])
    with pytest.raises(ExecutionFailed, match="Ollama generation failed"):
        OllamaExecutor(client)(JOB, lambda: None)
    assert len(client.requests) == 4


def test_unverified_release_is_unsafe_not_retryable():
    client = Client([reply({"models": []}), stream(row("{}", True)), OSError("offline")])
    with pytest.raises(UnsafeEngineState, match="release not verified"):
        OllamaExecutor(client)(JOB, lambda: None)
