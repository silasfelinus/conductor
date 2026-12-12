"""Comfy executor regression fixtures; no host calls."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_comfy_text_executor import ComfyExecutor, build_workflow
from relay_text_executor import UnsafeEngineState
from relay_text_job import Cancelled, ExecutionFailed

MODEL = "qwen.gguf"
JOB = {"provider": "comfy", "model": MODEL, "request": {
    "messages": [{"role": "system", "content": "private"}, {"role": "user", "content": "Hi"}],
    "maxTokens": 64, "temperature": 0, "format": "json"}}
ID = "01234567-89ab-4cde-8f01-23456789abcd"
IDLE = {"queue_running": [], "queue_pending": []}


def history(outputs, status="success"):
    return {ID: {"status": {"completed": status == "success", "status_str": status},
                 "outputs": outputs}}


class Rig(ComfyExecutor):
    def __init__(self, replies, port=False):
        super().__init__([MODEL], is_open=lambda: port, sleep=lambda _: None)
        self.replies = iter(replies)
        self.calls = []

    def _json(self, path, body=None):
        self.calls.append((path, body))
        item = next(self.replies)
        if isinstance(item, Exception):
            raise item
        return item


def successful(text='{"ok":true}', release=True):
    return [IDLE, {"prompt_id": ID}, history({"5": {"text": [text]}}),
            IDLE, {"prompt_id": ID}, history({"o": {"text": [json.dumps({
                "success": release, "status": "complete", "terminal": True})]}}), IDLE]


def test_graph_matches_pinned_local_contract():
    graph = build_workflow(JOB, [MODEL])
    assert graph["1"]["inputs"]["port"] == 8191
    assert graph["1"]["inputs"]["mmproj"] == "(none - text only)"
    assert graph["3"]["inputs"]["messages"] == ["2", 0]
    assert graph["3"]["inputs"]["temperature"] == 0
    assert graph["4"]["inputs"]["mode"] == "json_object"
    assert json.loads(graph["2"]["inputs"]["messages_json"])["messages"] == JOB["request"]["messages"][:-1]


def test_model_path_and_unknown_model_refused():
    for model in ("../bad.gguf", "other.gguf"):
        with pytest.raises(ExecutionFailed):
            build_workflow({**JOB, "model": model}, [MODEL])


def test_valid_completion_requires_release():
    rig = Rig(successful())
    result = rig(JOB, lambda: None)
    assert result["text"] == '{"ok":true}'
    assert [path for path, _ in rig.calls] == [
        "/queue", "/prompt", "/history/" + ID, "/queue", "/prompt",
        "/history/" + ID, "/queue"]
    assert rig.calls[4][1]["prompt"]["r"]["class_type"] == "LlamaCppReleaseRuntime"


def test_foreign_queue_or_port_refused():
    for rig in (Rig([{"queue_running": [1], "queue_pending": []}]), Rig([IDLE], port=True)):
        with pytest.raises(UnsafeEngineState):
            rig(JOB, lambda: None)
        assert len(rig.calls) == 1


def test_ambiguous_submit_never_interrupts_or_retries():
    rig = Rig([IDLE, OSError("private")])
    with pytest.raises(UnsafeEngineState, match="uncertain"):
        rig(JOB, lambda: None)
    assert len(rig.calls) == 2


def test_cancel_after_submission_quarantines():
    rig = Rig([IDLE, {"prompt_id": ID}])
    calls = []

    def checkpoint():
        calls.append(True)
        if len(calls) > 1:
            raise Cancelled("cancelled")

    with pytest.raises(UnsafeEngineState, match="recovery required"):
        rig(JOB, checkpoint)
    assert len(rig.calls) == 2


def test_invalid_json_only_fails_after_safe_release():
    rig = Rig(successful("not json"))
    with pytest.raises(ExecutionFailed):
        rig(JOB, lambda: None)
    assert len(rig.calls) == 7


def test_release_failure_quarantines():
    rig = Rig(successful(release=False))
    with pytest.raises(UnsafeEngineState, match="release not verified"):
        rig(JOB, lambda: None)
