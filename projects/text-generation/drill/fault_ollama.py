"""Loopback Ollama stand-in with prompt-directed faults, for the t-021 drill.

Directives inside the user prompt:
  [slow:N]      sleep N seconds before each of the two stream chunks
  [malformed]   json-format job gets non-JSON text
  [wrongmodel]  stream rows name a different model
  TODOS         json-format job gets a valid {"todos": [...]} payload
Serves /api/tags, /api/ps, /api/generate (prompt-less load, or keep_alive 0
unload), /api/chat.
Cold load: like Ollama, a request for a model that is not resident sends no
bytes until the load finishes. COLD_LOAD_S mirrors Ferngrotto's measured median
cold 8B load (17.4 s); FAULT_COLD_LOAD="model=seconds,..." overrides it, and an
empty value disables it.
Every request is appended to requests.log (path, model, prompt tag) so the
drill can count generations per job.
"""
import json
import os
import re
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

LOG = Path(sys.argv[1] if len(sys.argv) > 1 else "requests.log")
resident = set()
lock = threading.Lock()
COLD_LOAD_S = {"qwen3:8b": 18.0}
if "FAULT_COLD_LOAD" in os.environ:
    COLD_LOAD_S = {}
    for item in filter(None, os.environ["FAULT_COLD_LOAD"].split(",")):
        name, _, seconds = item.partition("=")
        COLD_LOAD_S[name.strip()] = float(seconds)


def ensure_loaded(model):
    """Block like a cold Ollama load when the model is not resident."""
    with lock:
        warm = model in resident
    if not warm:
        time.sleep(COLD_LOAD_S.get(model, 0.0))
    with lock:
        resident.add(model)


def note(**row):
    with lock, LOG.open("a") as fh:
        fh.write(json.dumps({"t": time.time(), **row}) + "\n")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, payload, status=200):
        raw = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/api/tags":
            return self._send({"models": [{"name": m} for m in ("qwen3:4b", "qwen3:8b")]})
        if self.path == "/api/ps":
            with lock:
                return self._send({"models": [{"name": n} for n in sorted(resident)]})
        self._send({"error": "not found"}, 404)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        model = body.get("model")
        if self.path == "/api/generate":
            if body.get("keep_alive") == 0:
                with lock:
                    resident.discard(model)
                return self._send({"model": model, "done": True, "done_reason": "unload"})
            note(path="/api/generate", model=model, job=None)
            ensure_loaded(model)
            return self._send({"model": model, "done": True, "done_reason": "load"})
        if self.path != "/api/chat":
            return self._send({"error": "not found"}, 404)
        prompt = str(body.get("messages", [{}])[-1].get("content", ""))[:4096]
        tag = re.search(r"\[job:([A-Za-z0-9._-]{1,64})\]", prompt)
        note(path="/api/chat", model=model, job=tag.group(1) if tag else None)
        ensure_loaded(model)
        slow = re.search(r"\[slow:(\d{1,4}(?:\.\d{1,3})?)\]", prompt)
        delay = float(slow.group(1)) if slow else 0.0
        fmt = body.get("format")
        if fmt == "json" and "[malformed]" in prompt:
            text = "{not json at all"
        elif fmt == "json" and "TODOS" in prompt:
            text = json.dumps({"todos": [{"title": "Drill todo"}]})
        elif fmt == "json":
            text = json.dumps({"ok": True})
        else:
            text = "drill reply"
        row_model = "other:model" if "[wrongmodel]" in prompt else model
        try:
            self.send_response(200)
            self.send_header("Content-Type", "application/x-ndjson")
            self.end_headers()
            half = max(1, len(text) // 2)
            for i, part in enumerate((text[:half], text[half:])):
                time.sleep(delay)
                row = {"model": row_model, "message": {"role": "assistant", "content": part}, "done": i == 1}
                if i == 1:
                    row.update(done_reason="stop", total_duration=int(delay * 2e9) + 10_000_000,
                               prompt_eval_count=10, eval_count=20)
                self.wfile.write((json.dumps(row) + "\n").encode())
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            pass
        if body.get("keep_alive") == 0:
            with lock:
                resident.discard(model)


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 11434), Handler).serve_forever()
