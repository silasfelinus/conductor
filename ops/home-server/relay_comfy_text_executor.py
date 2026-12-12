"""Private Comfy TextJob executor, for the isolated benchmark backend only.

No startup, scheduler, global interrupt, or independent worker. The caller
must hold exclusive admission and have started the isolated runtime. A lost
submission, lease, or uncertain cleanup quarantines ownership.
"""
import json
import re
import socket
import time
import uuid

from relay_text_executor import (
    MAX_TEXT, IO_TIMEOUT, UnsafeEngineState, _opener, _request, _read_json,
)
from relay_text_job import Cancelled, DeadlineExpired, LeaseLost, ExecutionFailed

COMFY = "http://127.0.0.1:8190"
BINARY = "D:/comfy-text-benchmark/llama.cpp-b9957/llama-server.exe"
MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,194}\.gguf", re.I)


def node(kind, **inputs):
    return {"class_type": kind, "inputs": inputs}


def build_workflow(job, installed):
    """Fixed graph: no job-supplied URLs, paths, or graph fragments.

    Start settings and explicit release graph follow the Ferngrotto t-015
    receipt. Conversation history and generic JSON mode follow the pinned
    upstream node contract and the Kind Robots pure adapter (#7190).
    """
    model = job.get("model")
    request = job.get("request")
    if (job.get("provider") != "comfy" or not isinstance(model, str)
            or not MODEL.fullmatch(model) or model not in installed
            or not isinstance(request, dict)):
        raise ExecutionFailed("Invalid Comfy capability")
    messages = request.get("messages")
    tokens, temp, fmt = (request.get(k) for k in ("maxTokens", "temperature", "format"))
    if (not isinstance(messages, list) or not 1 <= len(messages) <= 64
            or any(not isinstance(m, dict) or m.get("role") not in ("system", "user", "assistant")
                   or not isinstance(m.get("content"), str) for m in messages)
            or sum(len(m["content"]) for m in messages) > 200_000
            or messages[-1]["role"] != "user" or not messages[-1]["content"].strip()
            or type(tokens) is not int or not 1 <= tokens < 4096
            or (temp is not None and (type(temp) not in (int, float) or not 0 <= temp <= 2))
            or fmt not in ("text", "json")):
        raise ExecutionFailed("Invalid Comfy request")
    inputs = dict(prompt=messages[-1]["content"], server_url=["1", 0],
                  model="(use running model)", thinking_mode="off",
                  max_tokens=tokens, sampling_mode="default" if temp is None else "custom",
                  budget_policy="enforce", cache_prompt=False, image_amount=0,
                  release_after_generation=False, partial_output_policy="raise_error",
                  request_timeout=600)
    graph = {
        "1": node("StartLlamaCppServer", model=model, context_size=4096,
                  gpu_layers="999", main_gpu=0, port=8191, binary_path=BINARY,
                  host="127.0.0.1", timeout="180", mmproj="(none - text only)",
                  flash_attention_mode="auto", fit_mode="upstream default",
                  unload_comfy_models_before_start=False),
        "5": node("LlamaCppPromptOutput", text=["3", 0], plaintext=False),
    }
    if len(messages) > 1:
        graph["2"] = node("LlamaCppMessages", messages_json=json.dumps({
            "schema_version": 1, "messages": messages[:-1]}))
        inputs["messages"] = ["2", 0]
    if temp is not None:
        inputs["temperature"] = temp
    if fmt == "json":
        graph["4"] = node("LlamaCppStructuredOutput", mode="json_object",
                          constraint="", enable=True)
        inputs["structured_output"] = ["4", 0]
    graph["3"] = node("LlamaCppGenerate", **inputs)
    return graph


def release_workflow():
    return {"r": node("LlamaCppReleaseRuntime"),
            "o": node("LlamaCppPromptOutput", text=["r", 2])}


def port_open():
    with socket.socket() as probe:
        probe.settimeout(1)
        return probe.connect_ex(("127.0.0.1", 8191)) == 0


def output_text(outputs, key):
    value = outputs[key]["text"]
    if (not isinstance(value, list) or len(value) != 1 or not isinstance(value[0], str)
            or not value[0].strip() or len(value[0]) > MAX_TEXT):
        raise ValueError("Invalid Comfy output")
    return value[0]


class ComfyExecutor:
    def __init__(self, installed, opener=None, clock=time.monotonic,
                 sleep=time.sleep, is_open=port_open):
        self.installed = tuple(installed)
        self.client = opener or _opener()
        self.clock, self.sleep, self.is_open = clock, sleep, is_open

    def _json(self, path, body=None):
        with self.client.open(_request(COMFY + path, body), timeout=IO_TIMEOUT) as response:
            return _read_json(response)

    def _idle(self):
        queue = self._json("/queue")
        for key in ("queue_running", "queue_pending"):
            if not isinstance(queue.get(key), list) or queue[key]:
                raise UnsafeEngineState("Isolated Comfy queue is not verified idle")

    def _run(self, graph, checkpoint, timeout):
        receipt = self._json("/prompt", {"prompt": graph, "client_id": str(uuid.uuid4())})
        prompt_id = receipt.get("prompt_id")
        if (not isinstance(prompt_id, str) or str(uuid.UUID(prompt_id)) != prompt_id
                or receipt.get("node_errors")):
            raise UnsafeEngineState("Uncertain Comfy submission")
        end = self.clock() + timeout
        while self.clock() < end:
            checkpoint()
            history = self._json("/history/" + prompt_id)
            entry = history.get(prompt_id)
            if isinstance(entry, dict):
                status = entry.get("status")
                if isinstance(status, dict):
                    if status.get("status_str") == "error":
                        return None
                    if status.get("completed") is True and status.get("status_str") == "success":
                        return entry.get("outputs")
            self.sleep(1)
        raise UnsafeEngineState("Comfy execution not terminal")

    def _release(self):
        # The benchmark proved this node's release contract. Never infer
        # safe release from the HTTP acknowledgement alone.
        self._idle()
        outputs = self._run(release_workflow(), lambda: None, 180)
        receipt = json.loads(output_text(outputs, "o"))
        if (receipt.get("success") is not True or receipt.get("terminal") is not True
                or receipt.get("status") != "complete"):
            raise UnsafeEngineState("Comfy release receipt not terminal")
        self._idle()
        if self.is_open():
            raise UnsafeEngineState("llama-server still listening after release")

    def __call__(self, job, checkpoint):
        graph = build_workflow(job, self.installed)
        try:
            self._idle()
            if self.is_open():
                raise UnsafeEngineState("Foreign llama-server already listening")
        except Exception:
            raise UnsafeEngineState("Comfy preflight not safe") from None
        checkpoint()
        # If a submission or polling fails, we cannot prove no work is running.
        # Do not interrupt the whole engine or report a safe retry.
        try:
            outputs = self._run(graph, checkpoint, 900)
        except (Cancelled, DeadlineExpired, LeaseLost):
            raise UnsafeEngineState("Comfy execution interrupted; recovery required") from None
        except Exception:
            raise UnsafeEngineState("Comfy execution state uncertain") from None
        try:
            self._release()
        except Exception:
            raise UnsafeEngineState("Comfy release not verified") from None
        checkpoint()
        try:
            text = output_text(outputs, "5")
            if job["request"]["format"] == "json":
                json.loads(text)
        except (KeyError, TypeError, ValueError):
            raise ExecutionFailed("Comfy returned invalid output") from None
        return {"provider": "comfy", "model": job["model"], "text": text,
                "finishReason": None, "usage": {"promptTokens": None, "completionTokens": None},
                "durationMs": None}
