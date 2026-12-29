"""Authorized, single-cell live overlap benchmark, not a production scheduler.

Default prints the test matrix without contacting engines. Each live cell uses
an owner-vetted synthetic Comfy API workflow and the existing host-wide lease.
No durable ArtJob/TextJob is claimed, modified or interrupted.
"""
import argparse
import json
import time
import uuid
from pathlib import Path

from cpu_text_lane import cpu_threads, min_free_ram_from_env
from gpu_lease import GpuLease
from relay_text_executor import OllamaExecutor, _opener, _request
from text_benchmark_harness import COMFY, OLLAMA, LiveHost, PeakSampler

MODELS = ("qwen3:4b", "qwen3:8b")
KINDS = ("image", "video", "mesh")
ROUTES = ("gpu", "cpu")
PROMPT = "Describe a fictional garden robot in five short sentences."


def matrix():
    return [{"kind": kind, "model": model, "route": route}
            for kind in KINDS for model in MODELS for route in ROUTES]


def active(queue, prompt_id):
    return any(isinstance(row, list) and len(row) > 1 and row[1] == prompt_id
               for row in queue.get("queue_running", []))


def idle(queue):
    return (isinstance(queue.get("queue_running"), list)
            and isinstance(queue.get("queue_pending"), list)
            and not queue["queue_running"] and not queue["queue_pending"])


def admission_reason(free_vram, free_ram, art_peak, text_peak, ram_peak,
                     route="gpu", cpu_ram_floor=None):
    """Use measured additional solo peaks, not model file sizes or guesses."""
    if (route not in ROUTES or any(type(v) is not int or v < 0 for v in
                                  (free_vram, free_ram, art_peak, text_peak, ram_peak))
            or art_peak == 0 or ram_peak == 0 or (route == "gpu" and text_peak == 0)):
        return "invalid measured budgets"
    if free_vram < art_peak + text_peak + 1024:
        return "insufficient VRAM headroom"
    if free_ram < ram_peak + 2048:
        return "insufficient RAM headroom"
    if route == "cpu" and free_ram < (cpu_ram_floor if cpu_ram_floor is not None
                                      else min_free_ram_from_env()):
        return "below production CPU lane RAM floor"
    return None


def admitted(free_vram, free_ram, art_peak, text_peak, ram_peak, route="gpu",
             cpu_ram_floor=None):
    return admission_reason(free_vram, free_ram, art_peak, text_peak, ram_peak,
                            route, cpu_ram_floor) is None


def stream_text(model, route, sample_active, clock=time.monotonic, client=None):
    client = client or _opener()
    options = {"num_ctx": 2048, "num_predict": 128, "temperature": 0}
    if route == "cpu":
        options.update(num_gpu=0, num_thread=cpu_threads())
    body = {"model": model, "messages": [{"role": "user", "content": PROMPT}],
            "think": False, "stream": True, "keep_alive": 0, "options": options}
    start = clock()
    first, overlap_chunks, total, terminal = None, 0, 0, None
    next_sample = start
    with client.open(_request(OLLAMA + "/api/chat", body), timeout=180) as response:
        while clock() - start < 600:
            raw = response.readline(1024 * 1024 + 1)
            if not raw or len(raw) > 1024 * 1024:
                break
            total += len(raw)
            if total > 4 * 1024 * 1024:
                raise RuntimeError("benchmark response exceeded bound")
            row = json.loads(raw)
            if row.get("error"):
                raise RuntimeError("benchmark engine error")
            if (row.get("message") or {}).get("content"):
                if first is None:
                    first = clock() - start
                if clock() >= next_sample:
                    next_sample = clock() + 1
                    if sample_active():
                        overlap_chunks += 1
            if row.get("done") is True:
                terminal = row
                break
    if terminal is None or first is None:
        raise RuntimeError("unconfirmed benchmark text completion")
    duration = terminal.get("eval_duration", 0)
    count = terminal.get("eval_count", 0)
    return {"first_token_s": round(first, 3), "total_s": round(clock() - start, 3),
            "tokens": count, "tokens_per_s": round(count * 1e9 / duration, 2) if duration else None,
            "chunks_while_comfy_running": overlap_chunks,
            "overlap_observed": overlap_chunks > 0}


def wait_until(predicate, timeout, clock=time.monotonic, sleep=time.sleep):
    deadline = clock() + timeout
    while clock() < deadline:
        value = predicate()
        if value:
            return value
        sleep(0.5)
    raise TimeoutError("benchmark wait expired")


def run_cell(args, workflow, host=None):
    host = host or LiveHost()
    executor = OllamaExecutor()
    lease = GpuLease("text overlap benchmark")
    note = "kr-text-overlap-" + uuid.uuid4().hex
    report = {"kind": args.kind, "model": args.model, "route": args.route,
              "simulated": False, "admitted": False, "released": False}
    # This lease is the same one used by art, text, mesh recovery and training.
    with lease.hold(note, timeout_s=1800) as held:
        if not held:
            return dict(report, error="shared GPU lease unavailable")
        queue = lambda: host.request(COMFY + "/queue", timeout=15)
        if host.queue_state().get("paused") or not idle(queue()) or executor.resident_names():
            return dict(report, error="engines not idle or queue already paused")
        if args.model not in executor.installed():
            return dict(report, error="model not installed")
        host.set_paused(True, note)
        sampler = None
        free = None
        submission_unconfirmed = False
        try:
            state = host.queue_state()
            if not state.get("paused") or state.get("note") != note:
                raise RuntimeError("queue pause ownership unconfirmed")
            host.comfy_free()
            free, used = host.gpu_memory()
            free_ram = host.ram_free_mib()
            report.update(free_vram_mib=free, free_ram_mib=free_ram,
                          cpu_ram_floor_mib=min_free_ram_from_env() if args.route == "cpu" else None)
            reason = admission_reason(free, free_ram, args.art_peak_mib,
                                      args.text_peak_mib, args.ram_peak_mib, args.route)
            if reason:
                report["error"] = reason
            else:
                sampler = PeakSampler(host, 0.5)
                sampler.start()
                report["admitted"] = True
                started = time.monotonic()
                submission_unconfirmed = True
                prompt_id = host.request(COMFY + "/prompt", {
                    "prompt": workflow, "client_id": note}, timeout=30)["prompt_id"]
                wait_until(lambda: active(queue(), prompt_id), 180)
                def confirmed_overlap():
                    if not active(queue(), prompt_id):
                        return False
                    models = host.request(OLLAMA + "/api/ps", timeout=15).get("models", [])
                    for model in models:
                        if (model.get("name") or model.get("model")) != args.model:
                            continue
                        vram = model.get("size_vram")
                        if type(vram) is int and (vram == 0 if args.route == "cpu" else vram > 0):
                            return True
                    return False
                report.update(stream_text(args.model, args.route, confirmed_overlap))
                def completion():
                    return (host.request(COMFY + "/history/" + prompt_id,
                                         timeout=15) or {}).get(prompt_id)
                history = wait_until(completion, 1800)
                submission_unconfirmed = False
                report["comfy_success"] = history.get("status", {}).get("status_str") == "success"
                report["pair_wall_s"] = round(time.monotonic() - started, 3)
        except Exception as error:
            report["error"] = type(error).__name__  # no workflow or generated content
        finally:
            if sampler:
                sampler.finish()
                report["peak_vram_mib"] = sampler.peak_vram_used
                report["min_free_ram_mib"] = sampler.min_ram_free
            # Never interrupt a prompt, unload Comfy while it runs, or resume
            # somebody else's queue pause. Uncertainty leaves our pause intact.
            try:
                if free is not None and not submission_unconfirmed and idle(queue()):
                    executor.unload_all()
                    host.comfy_free()
                    wait_until(lambda: host.gpu_memory()[0] >= free - 768, 120)
                    state = host.queue_state()
                    if state.get("paused") and state.get("note") == note:
                        host.set_paused(False, None)
                        report["released"] = not host.queue_state().get("paused")
            except Exception:
                pass
        return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--authorize-window", action="store_true")
    parser.add_argument("--kind", choices=KINDS)
    parser.add_argument("--model", choices=MODELS)
    parser.add_argument("--route", choices=ROUTES)
    parser.add_argument("--workflow", type=Path)
    parser.add_argument("--art-peak-mib", type=int)
    parser.add_argument("--text-peak-mib", type=int)
    parser.add_argument("--ram-peak-mib", type=int)
    parser.add_argument("--free-vram-mib", type=int, help="offline measured free VRAM")
    parser.add_argument("--free-ram-mib", type=int, help="offline measured free RAM")
    args = parser.parse_args()
    if not args.live:
        if args.free_vram_mib is not None or args.free_ram_mib is not None:
            if not args.route or any(v is None for v in
                                    (args.free_vram_mib, args.free_ram_mib,
                                     args.art_peak_mib, args.text_peak_mib, args.ram_peak_mib)):
                parser.error("offline admission needs route, both free-memory readings and all solo peaks")
            reason = admission_reason(args.free_vram_mib, args.free_ram_mib,
                                      args.art_peak_mib, args.text_peak_mib,
                                      args.ram_peak_mib, args.route)
            print(json.dumps({"executed": False, "route": args.route,
                              "admitted": reason is None, "reason": reason}, indent=2))
            return 0
        print(json.dumps({"executed": False, "cells": matrix()}, indent=2))
        return 0
    if (not args.authorize_window or not all((args.kind, args.model, args.route, args.workflow))
            or admission_reason(10**12, 10**12, args.art_peak_mib,
                                args.text_peak_mib, args.ram_peak_mib, args.route)):
        parser.error("live requires an authorized window, vetted fixture, and measured solo peak budgets")
    workflow = json.loads(args.workflow.read_text(encoding="utf-8"))
    if not isinstance(workflow, dict) or not workflow:
        parser.error("nonempty Comfy API workflow required")
    report = run_cell(args, workflow)
    print(json.dumps(report, indent=2))
    return 0 if report.get("released") and report.get("comfy_success") and report.get("overlap_observed") else 1


if __name__ == "__main__":
    raise SystemExit(main())

