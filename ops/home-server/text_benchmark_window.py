"""One authorized exclusive GPU window for text-generation t-012 and t-015.

Runs under a one-shot PM2 app so an SSH drop cannot strand the host:

  1. host lock; pause new art claims (refuse if someone else paused it)
  2. wait for the in-flight ComfyUI job, then stop live ComfyUI (pm2 stop comfyui)
  3. start the isolated ComfyUI text backend (CPU-only process, loopback 8190);
     its comfyui-llamacpp node owns llama-server on loopback 8191
  4. for each cycle, model and engine: cold load, warm repeats of fixed synthetic
     workloads, explicit unload, verified release (engine gone, VRAM back)
  5. stop the isolated backend, restart live ComfyUI, wait until it answers,
     resume art only if our own pause note is still in place, time first art

An unverified release stops the run and leaves art paused and live ComfyUI
stopped: starting art over a resident model risks OOM. Every trial uses the
same GGUF bytes in both engines (Ollama imports the staged HF digest).

Live execution needs native Windows and --authorize-window naming the owner's
authorization. ``--simulate`` runs the same window against mock host/engines.
No production writes beyond the art queue pause it owns; no network listener.
"""
import argparse
from dataclasses import asdict, dataclass, field
import json
import os
from pathlib import Path
import re
import shutil
import socket
import statistics
import subprocess
import sys
import time
import urllib.request
import uuid

from gpu_lease import GpuLease
import text_benchmark_harness as h

ROOT = Path("D:/comfy-text-benchmark")
GGUF_ROOT = Path("D:/language-models/gguf")
OLLAMA_EXE = Path("D:/ollama/ollama.exe")
BENCH_COMFY = "http://127.0.0.1:8190"
LLAMA_PORT = 8191
RECEIPTS = Path("D:/text-generation-receipts")
DIGEST = re.compile(r"[0-9a-f]{64}\Z")


@dataclass(frozen=True)
class MatchedModel:
    """One set of GGUF bytes served by both engines."""
    label: str
    library_tag: str  # source of the Ollama chat template and stop parameters
    digest: str
    size_bytes: int

    @property
    def gguf_name(self):
        return f"{self.digest}.gguf"

    @property
    def ollama_name(self):
        return f"kr-bench-{self.label}:latest"


MODELS = (
    MatchedModel("qwen3-4b-q4km", "qwen3:4b",
                 "7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5", 2_497_280_256),
    MatchedModel("qwen3-8b-q4km", "qwen3:8b",
                 "d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785", 5_027_783_488),
)

# Greedy decoding, thinking off, identical where both engines expose the knob.
DECODING = {"num_ctx": 4096, "temperature": 0.0, "seed": 7, "num_predict": 256,
            "top_k": 40, "top_p": 0.9, "min_p": 0.0, "repeat_penalty": 1.0}

TODO_SCHEMA = {"type": "object", "properties": {"items": {
    "type": "array", "items": {"type": "string"}, "minItems": 1, "maxItems": 10}},
    "required": ["items"], "additionalProperties": False}
SENTIMENT_SCHEMA = {"type": "object", "properties": {"sentiment": {
    "type": "string", "enum": ["positive", "neutral", "negative"]}},
    "required": ["sentiment"], "additionalProperties": False}


def _check_text(text):
    return len(text.strip()) >= 40


def _check_todo(text):
    items = json.loads(text)["items"]
    joined = [str(item).lower() for item in items]
    return len(items) == 3 and all(any(key in item for item in joined) for key in ("glue", "sam", "fence"))


def _check_sentiment(text):
    return json.loads(text)["sentiment"] == "positive"


@dataclass(frozen=True)
class Workload:
    name: str
    prompt: str
    schema: dict = None
    check: object = None


WORKLOADS = (
    Workload("free-text", "Write exactly three sentences describing a friendly robot that paints "
             "murals for a neighborhood fundraiser.", None, _check_text),
    Workload("todo-json", "Extract the action items from this note as JSON: 'buy glue for the mural; "
             "email Sam about the gig on Friday; fix the back fence.'", TODO_SCHEMA, _check_todo),
    Workload("classify-json", "Classify the sentiment of this sentence: 'the robot painted a lovely "
             "sunset'.", SENTIMENT_SCHEMA, _check_sentiment),
)


def validate(workload, text):
    try:
        return bool(workload.check(text or ""))
    except (ValueError, KeyError, TypeError):
        return False


# ---------------------------------------------------------------- engines


class OllamaWindowEngine:
    """Loopback Ollama chat API; model stays warm within a cycle, then keep_alive=0."""

    name = "ollama"

    def __init__(self, request=h._loopback_json, base=h.OLLAMA):
        self.request, self.base = request, base
        self.model = None

    def load(self, model):
        self.model = model.ollama_name
        self.request(self.base + "/api/generate", {"model": self.model, "keep_alive": "15m"}, timeout=None)

    def generate(self, model, workload):
        body = {"model": model.ollama_name, "stream": False, "think": False, "keep_alive": "15m",
                "messages": [{"role": "user", "content": workload.prompt}], "options": dict(DECODING)}
        if workload.schema:
            body["format"] = workload.schema
        row = self.request(self.base + "/api/chat", body, timeout=None)
        ns = 1e9
        prompt_s = (row.get("prompt_eval_duration") or 0) / ns
        eval_s = (row.get("eval_duration") or 0) / ns
        prompt_n, eval_n = row.get("prompt_eval_count"), row.get("eval_count")
        return {
            "ttft_s": round(((row.get("load_duration") or 0) / ns) + prompt_s, 3),
            "prompt_tokens": prompt_n,
            "prompt_tps": round(prompt_n / prompt_s, 2) if prompt_n and prompt_s else None,
            "output_tokens": eval_n,
            "output_tps": round(eval_n / eval_s, 2) if eval_n and eval_s else None,
            "finish_reason": row.get("done_reason"),
            "output": (row.get("message") or {}).get("content"),
        }

    def unload(self):
        if self.model:
            self.request(self.base + "/api/generate", {"model": self.model, "keep_alive": 0}, timeout=60)

    def loaded(self):
        return bool((self.request(self.base + "/api/ps", timeout=15) or {}).get("models"))


def port_open(port, host="127.0.0.1"):
    with socket.socket() as probe:
        probe.settimeout(1)
        return probe.connect_ex((host, port)) == 0


class ComfyHistoryError(RuntimeError):
    pass


class ComfyLlamaEngine:
    """Isolated ComfyUI 0.41 + comfyui-llamacpp 0.4.0 in owned direct mode.

    Node inputs were validated against /object_info of the pinned commits.
    The node owns llama-server; release goes through its Release Runtime node.
    """

    name = "comfy-llamacpp"

    def __init__(self, binary, request=h._loopback_json, base=BENCH_COMFY, port=LLAMA_PORT,
                 sleep=time.sleep, is_open=port_open):
        self.binary, self.request, self.base, self.port = str(binary), request, base, port
        self.sleep, self.is_open = sleep, is_open
        self.last_release = None

    def start_node(self, model):
        return {"class_type": "StartLlamaCppServer", "inputs": {
            "model": model.gguf_name, "context_size": DECODING["num_ctx"], "gpu_layers": "999",
            "main_gpu": 0, "port": self.port, "binary_path": self.binary, "host": "127.0.0.1",
            "timeout": "180", "mmproj": "(none - text only)", "flash_attention_mode": "auto",
            "fit_mode": "upstream default", "unload_comfy_models_before_start": False}}

    def generate_workflow(self, model, workload):
        flow = {"1": self.start_node(model)}
        generate = {"prompt": workload.prompt, "server_url": ["1", 0], "thinking_mode": "off",
                    "max_tokens": DECODING["num_predict"], "sampling_mode": "custom",
                    "temperature": DECODING["temperature"], "top_p": DECODING["top_p"],
                    "top_k": DECODING["top_k"], "min_p": DECODING["min_p"],
                    "repeat_penalty": DECODING["repeat_penalty"], "presence_penalty": 0.0,
                    "frequency_penalty": 0.0, "seed": DECODING["seed"], "cache_prompt": False,
                    "release_after_generation": False, "partial_output_policy": "raise_error",
                    "request_timeout": 600}
        if workload.schema:
            flow["2"] = {"class_type": "LlamaCppStructuredOutput", "inputs": {
                "mode": "json_schema", "constraint": json.dumps(workload.schema), "enable": True,
                "schema_name": workload.name.replace("-", "_"), "strict": True}}
            generate["structured_output"] = ["2", 0]
        flow["3"] = {"class_type": "LlamaCppGenerate", "inputs": generate}
        flow["4"] = {"class_type": "LlamaCppResult", "inputs": {"result": ["3", 2]}}
        flow["5"] = {"class_type": "LlamaCppPromptOutput", "inputs": {"text": ["4", 0]}}
        flow["6"] = {"class_type": "LlamaCppTokenCount", "inputs": {"text": ["3", 0], "server_url": ["1", 0]}}
        flow["7"] = {"class_type": "LlamaCppPromptOutput", "inputs": {"text": ["6", 1]}}
        return flow

    def run(self, workflow, timeout=900):
        prompt_id = self.request(self.base + "/prompt", {"prompt": workflow, "client_id": str(uuid.uuid4())},
                                 timeout=30)["prompt_id"]
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            row = (self.request(f"{self.base}/history/{prompt_id}", timeout=30) or {}).get(prompt_id)
            if row and row.get("status", {}).get("completed") is not None:
                status = row["status"]
                if status.get("status_str") != "success":
                    errors = [m[1].get("exception_message", "") for m in status.get("messages", [])
                              if m[0] == "execution_error"]
                    raise ComfyHistoryError((errors[0] if errors else "workflow failed")[:300])
                return row.get("outputs", {})
            self.sleep(0.25)
        raise ComfyHistoryError("workflow did not finish before the fail-safe")

    @staticmethod
    def text(outputs, node):
        return outputs[node]["text"][0]

    def load(self, model):
        flow = {"1": self.start_node(model),
                "9": {"class_type": "LlamaCppPromptOutput", "inputs": {"text": ["1", 0]}}}
        self.run(flow)

    def generate(self, model, workload):
        outputs = self.run(self.generate_workflow(model, workload))
        result = json.loads(self.text(outputs, "5"))
        timing = result.get("timing") or {}
        first, total = timing.get("first_chunk_seconds"), timing.get("generation_seconds")
        tokens = len(json.loads(self.text(outputs, "7")))
        decode_s = (total - first) if first is not None and total is not None else None
        return {
            "ttft_s": round(first, 3) if first is not None else None,
            "prompt_tokens": None,
            "prompt_tps": None,
            "output_tokens": tokens,
            "output_tps": round(max(tokens - 1, 0) / decode_s, 2) if decode_s and tokens > 1 else None,
            "finish_reason": result.get("finish_reason"),
            "output": result.get("response"),
        }

    def unload(self):
        flow = {"r": {"class_type": "LlamaCppReleaseRuntime", "inputs": {}},
                "o": {"class_type": "LlamaCppPromptOutput", "inputs": {"text": ["r", 2]}}}
        outputs = self.run(flow, timeout=180)
        try:
            self.last_release = json.loads(self.text(outputs, "o"))
        except (KeyError, IndexError, ValueError):
            self.last_release = None

    def loaded(self):
        return self.is_open(self.port)


# ---------------------------------------------------------------- host


LIVE_COMFY_PORT = 8188
COMFY_DIR = os.environ.get("COMFY_DIR", r"D:\comfy\comfy-fast")
COMFY_BASE_PYTHON = os.environ.get(
    "COMFY_BASE_PYTHON", r"C:\Users\silasfelinus\AppData\Local\Programs\Python\Python310\python.exe")


def wait_port_closed(port, seconds, clock=time.monotonic, sleep=time.sleep):
    deadline = clock() + seconds
    while port_open(port) and clock() < deadline:
        sleep(2)
    return not port_open(port)


def listening_pid(port, run=subprocess.run):
    """PID listening on a TCP port, from netstat -ano."""
    try:
        out = run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 5 and parts[3].upper() == "LISTENING" and parts[1].rsplit(":", 1)[-1] == str(port):
            return parts[4]
    return None


def process_command_line(pid, run=subprocess.run):
    if not str(pid).isdigit():
        return ""
    try:
        return run(["powershell", "-NoProfile", "-NonInteractive", "-Command",
                    f"(Get-CimInstance Win32_Process -Filter 'ProcessId={pid}').CommandLine"],
                   capture_output=True, text=True, timeout=60).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def is_live_comfy_engine(command_line, port=LIVE_COMFY_PORT):
    """Same test as Test-IsComfyEngine in lib/Restart-ComfySupervised.ps1."""
    line = (command_line or "").lower()
    if "main.py" not in line:
        return False
    return (COMFY_DIR.lower() in line or COMFY_BASE_PYTHON.lower() in line
            or re.search(rf"--port\s+{port}\b", line) is not None)


def reap_live_comfy(port=LIVE_COMFY_PORT, run=subprocess.run, clock=time.monotonic, sleep=time.sleep):
    """Kill the listener on the live ComfyUI port only if it is positively our ComfyUI engine."""
    pid = listening_pid(port, run=run)
    command = process_command_line(pid, run=run) if pid else ""
    if pid and is_live_comfy_engine(command, port):
        print(f"stopping leftover ComfyUI engine PID {pid} on port {port}", flush=True)
        run(["taskkill", "/F", "/T", "/PID", pid], capture_output=True, timeout=60)
        wait_port_closed(port, 30, clock, sleep)
    return pid, command


class WindowHost(h.LiveHost):
    """LiveHost plus PM2 control of live ComfyUI and the isolated backend process."""

    def __init__(self, bench_python, bench_dir, yaml_path, log_path, **kwargs):
        super().__init__(**kwargs)
        self.bench_python, self.bench_dir = str(bench_python), str(bench_dir)
        self.yaml_path, self.log_path = str(yaml_path), Path(log_path)
        self.bench = None
        self.pm2 = pm2_executable(os.environ.get("KR_PM2_CMD"))

    def _pm2(self, *args):
        return subprocess.run([self.pm2, *args], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=120).returncode

    def preflight(self):
        """Prove this process can read the isolated backend before art is paused."""
        bench = Path(self.bench_dir)
        files = [Path(self.bench_python), bench / "main.py",
                 bench / "custom_nodes" / "comfyui-llamacpp" / "__init__.py", ROOT / "llama.cpp-b9957" / "llama-server.exe"]
        for path in files:
            try:
                with path.open("rb") as handle:
                    handle.read(1)
            except OSError as error:
                raise h.HandoffAborted(f"cannot read {path} from the window's account ({error.strerror}); "
                                       "nothing was paused") from None
        for model in MODELS:
            if not (GGUF_ROOT / model.gguf_name).is_file():
                raise h.HandoffAborted(f"staged GGUF missing: {model.gguf_name}; nothing was paused")

    def stop_live_comfy(self, clock=time.monotonic, sleep=time.sleep):
        if self._pm2("stop", "comfyui") != 0:
            raise h.HandoffAborted("pm2 could not stop live ComfyUI")
        # pm2's Windows stop can return while the engine itself lives on, still
        # holding 8188 and the GPU (ecosystem.config.js, Restart-ComfySupervised.ps1).
        if not wait_port_closed(LIVE_COMFY_PORT, 60, clock, sleep):
            pid, command = reap_live_comfy(clock=clock, sleep=sleep)
            if port_open(LIVE_COMFY_PORT):
                what = "ComfyUI" if is_live_comfy_engine(command) else "a process that is not ComfyUI"
                raise h.HandoffAborted(f"{what} still holds port {LIVE_COMFY_PORT} after pm2 stop"
                                       f"{' (PID ' + pid + ')' if pid else ''}; stop it, then rerun")

    def start_live_comfy(self, clock=time.monotonic, sleep=time.sleep):
        # We stopped PM2's copy, so a ComfyUI on 8188 now is a leftover engine;
        # starting PM2's copy on top of it only crash-loops on "port in use".
        if port_open(LIVE_COMFY_PORT):
            reap_live_comfy(clock=clock, sleep=sleep)
        return self._pm2("start", "comfyui") == 0

    def live_comfy_ready(self):
        try:
            self.request(h.COMFY + "/queue", timeout=10)
            return True
        except OSError:
            return False

    def live_history_ids(self):
        try:
            return set((self.request(h.COMFY + "/history?max_items=50", timeout=15) or {}).keys())
        except OSError:
            return None

    def start_bench(self):
        args = [self.bench_python, "main.py", "--cpu", "--listen", "127.0.0.1", "--port", "8190",
                "--extra-model-paths-config", self.yaml_path, "--disable-auto-launch"]
        log = self.log_path.open("ab")
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        self.bench = subprocess.Popen(args, cwd=self.bench_dir, stdout=log, stderr=subprocess.STDOUT,
                                      stdin=subprocess.DEVNULL, creationflags=flags)
        log.close()

    def bench_ready(self):
        try:
            info = self.request(BENCH_COMFY + "/object_info/StartLlamaCppServer", timeout=10)
        except OSError:
            return None
        return info["StartLlamaCppServer"]["input"]["required"]["model"][0]

    def stop_bench(self):
        if self.bench and self.bench.poll() is None:
            self.bench.terminate()
            try:
                self.bench.wait(60)
            except subprocess.TimeoutExpired:
                self.bench.kill()
        exited = self.bench is None or self.bench.poll() is not None
        if port_open(LLAMA_PORT):
            # Only the isolated backend runs llama-server on this host.
            subprocess.run(["taskkill", "/F", "/IM", "llama-server.exe"], capture_output=True, timeout=60)
        return exited and not port_open(8190) and not port_open(LLAMA_PORT)


def pm2_executable(configured=None, which=shutil.which):
    """A CreateProcess-runnable pm2: npm's .ps1 and extensionless shims are not (WinError 193)."""
    candidates = [configured, which("pm2.cmd"), which("pm2")]
    for candidate in filter(None, candidates):
        path = Path(candidate)
        if path.suffix.lower() in (".cmd", ".exe", ".bat"):
            return str(path)
        sibling = path.with_suffix(".cmd")
        if sibling.is_file():
            return str(sibling)
    return "pm2.cmd"


def relay_token_from_user_env():
    if os.environ.get("KR_RELAY_TOKEN", "").strip():
        return
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
            value, _ = winreg.QueryValueEx(key, "KR_RELAY_TOKEN")
    except (ImportError, OSError):
        return
    if value:
        os.environ["KR_RELAY_TOKEN"] = value  # never logged


# ---------------------------------------------------------------- window


@dataclass
class WindowReport:
    session: str
    authorization: str
    started_utc: str = None
    finished_utc: str = None
    wait_idle_s: float = None
    settle_s: float = None
    vram_free_before_mib: int = None
    bench_models: list = None
    cycles: list = field(default_factory=list)
    trials: list = field(default_factory=list)
    stopped_early: str = None
    release_failed: bool = False
    bench_stopped: bool = None
    live_comfy_restarted: bool = None
    live_comfy_ready_s: float = None
    art_resumed: bool = False
    art_first_completion_s: float = None
    error: str = None


def _utc():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def run_window(host, engines, models, workloads, limits, session, authorization, *, cycles=3,
               repeats=2, stop_live=True, recovery_wait_s=1200, lock_path=h.LOCK_PATH,
               gpu_lease=None, clock=time.monotonic, sleep=time.sleep):
    report = WindowReport(session, authorization, started_utc=_utc())
    handoff = h.ExclusiveGpuHandoff(host, None, limits, session, clock, sleep)
    stopped_live = False
    bench_started = False
    with h.HostLock(lock_path):
        try:
            preflight = getattr(host, "preflight", None)
            if preflight:
                preflight()
            # Shared host-wide GPU lease (t-017): fences the relay's art jobs
            # and TextJob batches, and the LoRA trainer, for the whole window.
            if gpu_lease is not None and not gpu_lease.acquire(
                    f"text benchmark window {session}", limits.idle_wait_s, limits.poll_s):
                holder = (gpu_lease.holder() or {}).get("owner") or "another consumer"
                raise h.HandoffAborted(f"shared GPU lease held by {holder}")
            if stop_live:
                def take_gpu():
                    nonlocal stopped_live
                    host.stop_live_comfy()
                    stopped_live = True
                host.comfy_free = take_gpu  # acquire() calls this after the idle wait
            handoff.acquire(report)
            host.start_bench()
            bench_started = True
            handoff.wait_for(lambda: host.bench_ready() is not None, 300, "isolated ComfyUI did not start")
            report.bench_models = host.bench_ready()
            missing = [m.gguf_name for m in models if m.gguf_name not in report.bench_models]
            if missing:
                raise h.HandoffAborted(f"isolated ComfyUI cannot see {missing}")
            _run_cycles(host, engines, models, workloads, limits, report, handoff, cycles, repeats, clock)
        except h.ReleaseFailed as error:
            report.release_failed = True
            report.stopped_early = str(error)
        except h.HandoffAborted as error:
            report.stopped_early = str(error)
        except Exception as error:
            report.error = f"{type(error).__name__}: {error}"
        finally:
            if bench_started:
                report.bench_stopped = host.stop_bench()
            if report.release_failed or (bench_started and not report.bench_stopped):
                report.stopped_early = (report.stopped_early or "") + "; art left paused for diagnosis"
                # The lease is held until this process exits, fencing the GPU.
            else:
                if gpu_lease is not None and gpu_lease.held:
                    gpu_lease.release()
                _restore_art(host, report, handoff, stopped_live, recovery_wait_s, clock, sleep)
    report.finished_utc = _utc()
    return report


def _run_cycles(host, engines, models, workloads, limits, report, handoff, cycles, repeats, clock):
    for cycle in range(cycles):
        for model in models:
            for engine in engines:
                handoff.wait_for(handoff.headroom, limits.settle_wait_s,
                                 "insufficient headroom before a cold load")
                if engine.loaded():
                    raise h.HandoffAborted(f"{engine.name} already loaded before a cold load")
                row = {"cycle": cycle, "engine": engine.name, "model": model.label,
                       "vram_free_before_mib": host.gpu_memory()[0]}
                sampler = h.PeakSampler(host, min(limits.poll_s, 0.5))
                sampler.start()
                try:
                    start = clock()
                    _, timed_out = h.run_bounded(_Call(engine.load, model), None, limits.trial_timeout_s)
                    if timed_out:
                        raise TimeoutError("cold load exceeded the fail-safe")
                    row["load_s"] = round(clock() - start, 3)
                    for repeat in range(repeats):
                        for workload in workloads:
                            report.trials.append(_trial(engine, model, workload, cycle, repeat, limits, clock))
                except Exception as error:
                    row["error"] = f"{type(error).__name__}: {error}"[:300]
                finally:
                    sampler.finish()
                    row["peak_vram_used_mib"] = sampler.peak_vram_used
                    row["min_ram_free_mib"] = sampler.min_ram_free
                    report.cycles.append(row)
                    _release(engine, host, limits, row, handoff, clock)
                    print(f"[{_utc()}] cycle {cycle} {model.label} {engine.name}: load {row.get('load_s')}s, "
                          f"release {row.get('release_s')}s{', ' + row['error'] if row.get('error') else ''}",
                          flush=True)


class _Call:
    """Adapter so run_bounded's engine.generate(trial) calls fn(arg)."""

    def __init__(self, fn, arg):
        self.fn, self.arg = fn, arg

    def generate(self, _):
        return self.fn(self.arg)


def _trial(engine, model, workload, cycle, repeat, limits, clock):
    row = {"cycle": cycle, "repeat": repeat, "engine": engine.name, "model": model.label,
           "workload": workload.name, "ok": False}
    start = clock()
    try:
        metrics, timed_out = h.run_bounded(_Call(lambda w: engine.generate(model, w), workload), None,
                                           limits.trial_timeout_s)
        row["e2e_s"] = round(clock() - start, 3)
        if timed_out:
            row["error"] = "trial exceeded the fail-safe"
            return row
        row.update(metrics)
        # A capped response (e.g. leaked reasoning) is not a valid answer, whatever its length.
        row["valid"] = validate(workload, metrics.get("output")) and metrics.get("finish_reason") != "length"
        tokens = metrics.get("output_tokens")
        row["e2e_output_tps"] = round(tokens / row["e2e_s"], 2) if tokens and row["e2e_s"] else None
        row["ok"] = True
    except Exception as error:
        row["e2e_s"] = round(clock() - start, 3)
        row["error"] = f"{type(error).__name__}: {error}"[:300]
    if row.get("output") and len(row["output"]) > 600:
        row["output"] = row["output"][:600] + "…"
    return row


def _release(engine, host, limits, row, handoff, clock):
    start = clock()
    try:
        engine.unload()
    except Exception as error:
        row["unload_error"] = f"{type(error).__name__}: {error}"[:300]

    def released():
        return not engine.loaded() and host.gpu_memory()[0] >= limits.min_free_vram_mib
    try:
        handoff.wait_for(released, limits.release_wait_s, f"{engine.name} did not release the GPU")
    except h.HandoffAborted as error:
        row["release_verified"] = False
        raise h.ReleaseFailed(str(error)) from None
    row["release_s"] = round(clock() - start, 3)
    row["release_verified"] = True
    row["vram_free_after_mib"] = host.gpu_memory()[0]
    if getattr(engine, "last_release", None) is not None:
        release = engine.last_release
        row["node_release"] = {k: release.get(k) for k in ("success", "status", "terminal", "message")
                               if isinstance(release, dict) and k in release}


def _restore_art(host, report, handoff, stopped_live, recovery_wait_s, clock, sleep):
    if stopped_live:
        start = clock()
        report.live_comfy_restarted = host.start_live_comfy()
        deadline = clock() + 600
        while clock() < deadline and not host.live_comfy_ready():
            sleep(5)
        if not host.live_comfy_ready():
            report.stopped_early = (report.stopped_early or "") + "; live ComfyUI did not come back; art left paused"
            return
        report.live_comfy_ready_s = round(clock() - start, 3)
    before = host.live_history_ids()
    handoff.resume_art(report)
    if not report.art_resumed or before is None or recovery_wait_s <= 0:
        return
    start = clock()
    deadline = start + recovery_wait_s
    while clock() < deadline:
        now = host.live_history_ids()
        if now and now - before:
            report.art_first_completion_s = round(clock() - start, 3)
            return
        sleep(15)


# ---------------------------------------------------------------- Ollama import


def matched_modelfile(library_modelfile, gguf_path):
    """Library template/parameters with FROM pointed at the staged GGUF bytes."""
    lines = library_modelfile.splitlines()
    froms = [i for i, line in enumerate(lines) if line.startswith("FROM ")]
    if len(froms) != 1:
        raise ValueError("expected exactly one FROM line in the library Modelfile")
    lines[froms[0]] = f"FROM {gguf_path}"
    return "\n".join(lines) + "\n"


def imported_digest(modelfile):
    match = re.search(r"^FROM .*sha256-([0-9a-f]{64})\s*$", modelfile, re.M)
    return match.group(1) if match else None


def prepare_ollama(models, exe=OLLAMA_EXE, gguf_root=GGUF_ROOT, run=subprocess.run, work=None):
    """Import each staged GGUF into Ollama once and prove the blob digest matches."""
    work = Path(work or (ROOT / "ollama-import"))
    work.mkdir(parents=True, exist_ok=True)

    def ollama(*args, timeout=3600):
        done = run([str(exe), *args], capture_output=True, text=True, timeout=timeout,
                   encoding="utf-8", errors="replace")
        if done.returncode != 0:
            raise RuntimeError(f"ollama {args[0]} failed: {(done.stderr or done.stdout).strip()[:300]}")
        return done.stdout

    results = []
    for model in models:
        if not DIGEST.fullmatch(model.digest):
            raise ValueError("model digest must be a full SHA-256")
        gguf = gguf_root / model.gguf_name
        if not gguf.is_file() or gguf.stat().st_size != model.size_bytes:
            raise RuntimeError(f"staged GGUF missing or wrong size: {gguf}")
        existing = None
        try:
            existing = imported_digest(ollama("show", model.ollama_name, "--modelfile", timeout=120))
        except RuntimeError:
            pass
        if existing != model.digest:
            if existing is not None:
                raise RuntimeError(f"{model.ollama_name} exists with other bytes; remove it first")
            if shutil.disk_usage(gguf_root).free < model.size_bytes + 10 * 1024**3:
                raise RuntimeError("insufficient disk space for the Ollama import plus reserve")
            text = matched_modelfile(ollama("show", model.library_tag, "--modelfile", timeout=120), gguf)
            path = work / f"{model.label}.Modelfile"
            path.write_text(text, encoding="utf-8")
            ollama("create", model.ollama_name, "-f", str(path))
            existing = imported_digest(ollama("show", model.ollama_name, "--modelfile", timeout=120))
            if existing != model.digest:
                raise RuntimeError(f"{model.ollama_name} blob does not match the staged GGUF digest")
        results.append({"model": model.ollama_name, "digest": existing, "template_from": model.library_tag})
    return results


# ---------------------------------------------------------------- summary


def summarize(report):
    groups = {}
    for row in report.trials:
        groups.setdefault((row["model"], row["engine"], row["workload"]), []).append(row)
    lines = []
    for (model, engine, workload), rows in sorted(groups.items()):
        ok = [r for r in rows if r.get("ok")]

        def med(key, source=ok):
            values = [r[key] for r in source if r.get(key) is not None]
            return round(statistics.median(values), 2) if values else None
        lines.append({"model": model, "engine": engine, "workload": workload, "n": len(rows),
                      "ok": len(ok), "valid": sum(1 for r in ok if r.get("valid")),
                      "median_e2e_s": med("e2e_s"), "median_ttft_s": med("ttft_s"),
                      "median_output_tps": med("output_tps"), "median_e2e_output_tps": med("e2e_output_tps")})
    loads = {}
    for row in report.cycles:
        loads.setdefault((row["model"], row["engine"]), []).append(row)
    load_lines = []
    for (model, engine), rows in sorted(loads.items()):
        def med(key):
            values = [r[key] for r in rows if r.get(key) is not None]
            return round(statistics.median(values), 2) if values else None
        load_lines.append({"model": model, "engine": engine, "cycles": len(rows),
                           "median_cold_load_s": med("load_s"), "median_release_s": med("release_s"),
                           "max_peak_vram_used_mib": max((r["peak_vram_used_mib"] for r in rows
                                                          if r.get("peak_vram_used_mib") is not None),
                                                         default=None),
                           "errors": [r["error"] for r in rows if r.get("error")]})
    return {"workloads": lines, "loads": load_lines}


# ---------------------------------------------------------------- CLI


class _SimHost(h.MockHost):
    def __init__(self):
        super().__init__(busy_polls=1)
        self.bench_up = False
        self.live_up = True
        self.history = {"a"}

    def stop_live_comfy(self):
        self.live_up = False
        self.comfy_vram = 0
        self.events.append(("live_comfy_stopped", None))

    def start_live_comfy(self):
        self.live_up = True
        self.events.append(("live_comfy_started", None))
        return True

    def live_comfy_ready(self):
        return self.live_up

    def live_history_ids(self):
        self.history.add(f"job{len(self.history)}")
        return set(self.history)

    def start_bench(self):
        self.bench_up = True

    def bench_ready(self):
        return [m.gguf_name for m in MODELS] if self.bench_up else None

    def stop_bench(self):
        self.bench_up = False
        return True


class _SimEngine:
    def __init__(self, name, host, vram):
        self.name, self.host, self.vram = name, host, vram

    def load(self, model):
        self.host.engine_vram = self.vram

    def generate(self, model, workload):
        output = {"free-text": "A friendly robot paints murals. It raises funds. Everyone smiles a lot.",
                  "todo-json": '{"items": ["buy glue", "email Sam", "fix fence"]}',
                  "classify-json": '{"sentiment": "positive"}'}[workload.name]
        return {"ttft_s": 0.1, "output_tokens": 20, "output_tps": 50.0, "output": output}

    def unload(self):
        self.host.engine_vram = 0

    def loaded(self):
        return self.host.engine_vram > 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--simulate", action="store_true")
    mode.add_argument("--prepare-ollama", action="store_true", help="import staged GGUFs into Ollama (no GPU)")
    mode.add_argument("--live", action="store_true", help="run the exclusive window")
    parser.add_argument("--authorize-window", default="", help="who authorized this window, and when")
    parser.add_argument("--cycles", type=int, default=3)
    parser.add_argument("--repeats", type=int, default=2)
    parser.add_argument("--receipt-dir", default=str(RECEIPTS))
    parser.add_argument("--keep-live-comfy", action="store_true", help="use Comfy /free instead of pm2 stop")
    args = parser.parse_args(argv)
    session = f"window-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}"

    if args.simulate:
        host = _SimHost()
        engines = [_SimEngine("ollama", host, 3000), _SimEngine("comfy-llamacpp", host, 3200)]
        fast = h.Limits(poll_s=0.01, idle_wait_s=1, settle_wait_s=1, release_wait_s=1, trial_timeout_s=5)
        lock = Path(os.environ.get("TEMP", "/tmp")) / f"kr-text-window-sim-{os.getpid()}.lock"
        report = run_window(host, engines, MODELS, WORKLOADS, fast, session, "simulation", cycles=1,
                            repeats=1, lock_path=lock, recovery_wait_s=1, sleep=lambda _: None)
        print(json.dumps({"simulated": True, "summary": summarize(report), "art_events": host.events,
                          "art_resumed": report.art_resumed}, indent=2))
        return 0

    if sys.platform != "win32":
        print("Host modes require native Windows on Ferngrotto.", file=sys.stderr)
        return 2
    if args.prepare_ollama:
        print(json.dumps(prepare_ollama(MODELS), indent=2))
        return 0
    if not args.authorize_window.strip():
        print("Refusing: --authorize-window must name the owner's authorization for this window.",
              file=sys.stderr)
        return 2
    relay_token_from_user_env()
    receipts = Path(args.receipt_dir)
    receipts.mkdir(parents=True, exist_ok=True)
    yaml_path = ROOT / "extra_model_paths_textbench.yaml"
    yaml_path.write_text(f"textbench:\n  base_path: {GGUF_ROOT.parent.as_posix()}\n  llamacpp: gguf\n",
                         encoding="utf-8")
    host = WindowHost(ROOT / "venv/Scripts/python.exe", ROOT / "ComfyUI", yaml_path,
                      receipts / f"t015-bench-comfy-{session}.log")
    engines = [OllamaWindowEngine(), ComfyLlamaEngine(ROOT / "llama.cpp-b9957/llama-server.exe")]
    print(f"[{_utc()}] window {session} starting: pausing art, waiting for the current ComfyUI job",
          flush=True)
    report = run_window(host, engines, MODELS, WORKLOADS, h.Limits(), session, args.authorize_window,
                        cycles=args.cycles, repeats=args.repeats, stop_live=not args.keep_live_comfy,
                        gpu_lease=GpuLease(f"text benchmark window {session}"))
    out = {"report": asdict(report), "summary": summarize(report), "decoding": DECODING,
           "models": [asdict(m) for m in MODELS],
           "workloads": [{"name": w.name, "prompt": w.prompt, "schema": w.schema} for w in WORKLOADS]}
    path = receipts / f"t015-window-{session}.json"
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({"receipt": str(path), "stopped_early": report.stopped_early, "error": report.error,
                      "art_resumed": report.art_resumed, "summary": out["summary"]}, indent=2), flush=True)
    print(f"[{_utc()}] window {session} finished", flush=True)
    return 0 if not (report.stopped_early or report.error) else 1


if __name__ == "__main__":
    raise SystemExit(main())
