"""Bounded, private TextJob transport and default Ollama executor.

The scheduler must own exclusive GPU admission before invoking the executor.
This module does not register a worker, run a loop, or start an engine.
"""

import json
import time
import urllib.error
import urllib.parse
import urllib.request

from relay_text_job import Cancelled, DeadlineExpired, ExecutionFailed, LeaseLost, emit_text_latency

OLLAMA = "http://127.0.0.1:11434"
MAX_BODY = 4 * 1024 * 1024
MAX_TEXT = 400_000
IO_TIMEOUT = 15
GENERATION_TIMEOUT = 600
# Ollama streams no bytes until a cold load finishes, so the load gets its own
# budget: the median cold 8B load on Ferngrotto is 17.4 s, past IO_TIMEOUT, and
# a load from disk instead of the file cache runs longer (t-021 receipt).
LOAD_TIMEOUT = 180
# Without the GPU, reading a long prompt can pass a minute before the first word.
CPU_FIRST_WORD_TIMEOUT = 180
# Warm-batch residency (t-017): long enough to bridge two claims of the same
# model inside one bounded batch, short enough that a crashed scheduler's
# model leaves on its own. end_batch() still unloads explicitly and verifies.
BATCH_KEEP_ALIVE = "2m"


class UnsafeEngineState(RuntimeError):
    """The scheduler must quarantine ownership, not resume art."""


class GpuUsed(UnsafeEngineState):
    """A CPU-only answer was about to use the GPU without holding its lease."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _opener():
    return urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def _request(url, body=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None if body is None else json.dumps(body).encode("utf-8")
    return urllib.request.Request(url, data=data, headers=headers)


def _read_json(response):
    raw = response.read(MAX_BODY + 1)
    if len(raw) > MAX_BODY:
        raise ValueError("Text response exceeded bound")
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("Invalid text response")
    return value


def _make_api_post(base_url, token, path, opener=None, timeout=IO_TIMEOUT):
    """Use the configured Kind Robots HTTPS origin, never a job-supplied URL."""
    parsed = urllib.parse.urlsplit(base_url)
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username
            or parsed.password or parsed.query or parsed.fragment
            or parsed.path not in ("", "/")):
        raise ValueError("Trusted HTTPS API origin required")
    if not isinstance(token, str) or not token.strip() or any(c.isspace() for c in token):
        raise ValueError("Worker credential required")
    endpoint = base_url.rstrip("/") + path
    client = opener or _opener()

    def post(body):
        try:
            with client.open(_request(endpoint, body, token), timeout=timeout) as response:
                return response.status, _read_json(response)
        except urllib.error.HTTPError as error:
            # Do not reflect server payloads (may contain private request data).
            error.close()
            return error.code, {}
    return post


def make_worker_post(base_url, token, opener=None):
    return _make_api_post(base_url, token, "/api/text-jobs/worker", opener)


def make_dream_pitch_post(base_url, token, opener=None):
    # Fixed API path, same no-redirect authenticated transport. Keep optional
    # Dream reconciliation from delaying the ordinary scheduler unnecessarily.
    return _make_api_post(
        base_url, token, "/api/daily-dream-studio/queue/local-pitch-tick",
        opener, timeout=5,
    )


def _model_matches(requested, actual):
    return actual == requested or (":" not in requested and actual == requested + ":latest")


def _count(value):
    return value if type(value) is int and value >= 0 else None


class OllamaExecutor:
    """Execute a claimed job with no cloud fallback and verified model unload.

    A socket timeout is a failed attempt, not permission to resume the GPU.
    Failure to verify an empty Ollama model list raises UnsafeEngineState.
    The scheduler must additionally verify VRAM recovery before admitting art.

    Default mode unloads after every job. Warm-batch mode (begin_batch/
    end_batch, t-017) keeps exactly one model resident between same-model
    jobs of one bounded batch and unloads once, verified, at end_batch. Any
    exception inside a batch ends it with an immediate verified release.
    """

    def __init__(self, opener=None, clock=time.monotonic, sleep=time.sleep, log=None,
                 cpu_threads=None):
        # cpu_threads set: this executor never touches the GPU, and proves it.
        self.cpu_threads = cpu_threads
        self.client = opener or _opener()
        self.clock = clock
        self.sleep = sleep
        self.batch_model = None
        self.log = log
        self.batch_keep_alive = BATCH_KEEP_ALIVE

    def begin_batch(self, model):
        """Start a same-model batch. Ollama must be empty first."""
        if self.batch_model is not None:
            raise UnsafeEngineState("Ollama batch already open")
        if not isinstance(model, str) or not model:
            raise ValueError("Batch model required")
        try:
            resident = self._models()
        except Exception:
            raise UnsafeEngineState("Ollama residency unavailable") from None
        if resident:
            raise UnsafeEngineState("Ollama was not empty before admission")
        self.batch_model = model
        self.batch_keep_alive = BATCH_KEEP_ALIVE

    def prewarm(self, keep_alive_s=120):
        """Load only the scheduler-admitted model before the first job claim."""
        if self.batch_model is None:
            raise UnsafeEngineState("Prewarm requires an admitted batch")
        if type(keep_alive_s) is not int or not 15 <= keep_alive_s <= 900:
            raise ValueError("Invalid conversation residency window")
        self.batch_keep_alive = f"{keep_alive_s}s"
        self._load(self.batch_model)

    def end_batch(self):
        """Close the batch with a verified unload (no-op if none is open)."""
        model, self.batch_model = self.batch_model, None
        if model is not None:
            self._release(model)

    def installed(self):
        """Exact local Ollama inventory (tag names) for claim capability."""
        models = self._json("/api/tags").get("models")
        if not isinstance(models, list):
            raise ValueError("Invalid Ollama inventory")
        return [m["name"] for m in models if isinstance(m, dict) and isinstance(m.get("name"), str)]

    def unload_all(self):
        """Recovery: ask every resident model to leave, then verify empty.
        Raises UnsafeEngineState when emptiness cannot be verified."""
        self.batch_model = None
        try:
            for name in self.resident_names():
                if isinstance(name, str) and name:
                    self._json("/api/generate", {"model": name, "keep_alive": 0, "stream": False})
            until = self.clock() + 45
            while self.clock() < until:
                if self._models() == []:
                    return
                self.sleep(1)
        except Exception:
            pass
        raise UnsafeEngineState("Ollama release not verified") from None

    def resident_names(self):
        """Names of resident Ollama models (raises on an invalid receipt)."""
        return [m.get("name") or m.get("model") for m in self._models() if isinstance(m, dict)]

    def _json(self, path, body=None):
        with self.client.open(_request(OLLAMA + path, body), timeout=IO_TIMEOUT) as response:
            return _read_json(response)

    def _models(self):
        models = self._json("/api/ps").get("models")
        if not isinstance(models, list):
            raise ValueError("Invalid Ollama residency receipt")
        return models

    def _engine_options(self):
        if self.cpu_threads is None:
            return {}
        return {"num_gpu": 0, "num_thread": self.cpu_threads}

    def _refuse_gpu_use(self, model):
        """A CPU load that took any GPU memory is unloaded before it answers."""
        if self.cpu_threads is None:
            return
        rows = [m for m in self._models() if isinstance(m, dict)
                and _model_matches(model, m.get("name") or m.get("model"))]
        if not rows or any(m.get("size_vram") != 0 for m in rows):
            raise GpuUsed("CPU answer would use the GPU")

    def _load(self, model):
        """Load the model with an explicit budget before streaming.

        A prompt-less /api/generate loads and returns once resident. Without it
        the first chat request of a batch waited out the load inside the 15 s
        stream timeout, failing every cold 8B attempt (t-021 Ferngrotto run).
        """
        body = {"model": model, "keep_alive": self.batch_keep_alive, "stream": False}
        if self.cpu_threads is not None:
            body["options"] = {"num_ctx": 4096, **self._engine_options()}
        with self.client.open(_request(OLLAMA + "/api/generate", body), timeout=LOAD_TIMEOUT) as response:
            receipt = _read_json(response)
        if receipt.get("done") is not True:
            raise ValueError("Ollama load not confirmed")

    def _release(self, model):
        try:
            self._json("/api/generate", {"model": model, "keep_alive": 0, "stream": False})
            until = self.clock() + 45
            while self.clock() < until:
                if self._models() == []:
                    return
                self.sleep(1)
        except Exception:
            pass
        raise UnsafeEngineState("Ollama release not verified") from None

    def __call__(self, job, checkpoint):
        execution_started = self.clock()
        request = job["request"]
        model = job["model"]
        if job.get("provider") != "ollama" or not isinstance(model, str) or not model:
            raise ExecutionFailed("Not an Ollama claim")
        messages = request.get("messages")
        max_tokens = request.get("maxTokens")
        temperature = request.get("temperature")
        fmt = request.get("format")
        if (not isinstance(messages, list) or not messages or len(messages) > 64
                or any(not isinstance(m, dict) or m.get("role") not in ("system", "user", "assistant")
                       or not isinstance(m.get("content"), str) for m in messages)
                or sum(len(m["content"]) for m in messages) > 200_000
                or type(max_tokens) is not int or not 1 <= max_tokens < 4096
                or fmt not in ("text", "json")
                or (temperature is not None and
                    (type(temperature) not in (int, float) or not 0 <= temperature <= 2))):
            raise ExecutionFailed("Invalid Ollama request")
        batch = self.batch_model
        if batch is not None and model != batch:
            raise ExecutionFailed("Claim outside the open batch model")
        try:
            resident = self._models()
        except Exception:
            raise UnsafeEngineState("Ollama residency unavailable") from None
        if resident and (batch is None or any(
                not isinstance(m, dict) or not _model_matches(batch, m.get("name") or m.get("model"))
                for m in resident)):
            raise UnsafeEngineState("Ollama was not empty before admission")

        residency = "warm" if resident else "cold"
        checkpoint()
        options = {"num_ctx": 4096, "num_predict": max_tokens, **self._engine_options()}
        if temperature is not None:
            options["temperature"] = temperature
        body = {"model": model, "messages": messages, "stream": True, "think": False,
                "keep_alive": self.batch_keep_alive if batch is not None else 0,
                "options": options}
        if fmt == "json":
            body["format"] = "json"
        ok = False
        try:
            if not resident:
                load_started = self.clock()
                self._load(model)
                self._refuse_gpu_use(model)
                emit_text_latency(self.log, job, "cold_load", self.clock() - load_started, residency)
                checkpoint()
            result = self._generate(model, body, checkpoint, job, execution_started, residency)
            emit_text_latency(self.log, job, "generation_complete", self.clock() - execution_started, residency)
            ok = True
        except (Cancelled, DeadlineExpired, LeaseLost, GpuUsed):
            raise
        except Exception:
            raise ExecutionFailed("Ollama generation failed") from None
        finally:
            if batch is None:
                self._release(model)
            elif not ok:
                # Unknown engine state mid-batch: end the batch now, verified.
                self.batch_model = None
                self._release(model)
        return result

    def _generate(self, model, body, checkpoint, job, execution_started, residency):
        started = self.clock()
        last_heartbeat = started
        last_progress = None
        preview_size = 0
        stream_companion = job.get("streamCompanionText") is True and body.get("format") != "json"
        chunks = []
        count = 0
        total_bytes = 0
        terminal = None
        wait = IO_TIMEOUT if self.cpu_threads is None else CPU_FIRST_WORD_TIMEOUT
        with self.client.open(_request(OLLAMA + "/api/chat", body), timeout=wait) as response:
            while True:
                now = self.clock()
                if now - started >= GENERATION_TIMEOUT:
                    raise ValueError("Generation deadline")
                if now - last_heartbeat >= 10:
                    checkpoint()
                    last_heartbeat = self.clock()
                raw = response.readline(MAX_BODY + 1)
                if not raw:
                    break
                total_bytes += len(raw)
                if total_bytes > MAX_BODY:
                    raise ValueError("Text response exceeded bound")
                row = json.loads(raw)
                if not isinstance(row, dict) or row.get("error") or not _model_matches(model, row.get("model")):
                    raise ValueError("Invalid Ollama response")
                msg = row.get("message")
                if not isinstance(msg, dict) or not isinstance(msg.get("content"), str):
                    raise ValueError("Invalid Ollama message")
                text = msg["content"]
                if text and count == 0:
                    first = self.clock()
                    emit_text_latency(self.log, job, "stream_first_content", first - started, residency)
                    emit_text_latency(self.log, job, "executor_first_content", first - execution_started, residency)
                count += len(text)
                if count > MAX_TEXT:
                    raise ValueError("Text exceeded bound")
                chunks.append(text)
                if (stream_companion and text.strip() and preview_size < 4096
                        and row.get("done") is not True
                        and (last_progress is None or now - last_progress >= 0.75)):
                    preview = "".join(chunks)[:4096]
                    checkpoint(preview=preview)
                    preview_size = len(preview)
                    last_progress = last_heartbeat = self.clock()
                if row.get("done") is True:
                    terminal = row
                    break
        if terminal is None:
            raise ValueError("No terminal Ollama receipt")
        text = "".join(chunks)
        if not text.strip():
            raise ValueError("Empty generation")
        if body.get("format") == "json":
            json.loads(text)
        # Generation time only: a batch starts from an empty Ollama, so its
        # first job also pays the cold load (about 15 s for 8B on Ferngrotto).
        # That is arbitration cost, visible in queue latency; counting it here
        # made tokens/s read 6 for a model that decodes at 54 (t-021 receipt).
        duration = _count(terminal.get("total_duration"))
        load = _count(terminal.get("load_duration"))
        if duration is not None and load is not None and load <= duration:
            duration -= load
        reason = terminal.get("done_reason")
        return {"provider": "ollama", "model": model, "text": text,
                "finishReason": reason[:40] if isinstance(reason, str) else None,
                "usage": {"promptTokens": _count(terminal.get("prompt_eval_count")),
                          "completionTokens": _count(terminal.get("eval_count"))},
                "durationMs": round(duration / 1_000_000) if duration is not None else None}
