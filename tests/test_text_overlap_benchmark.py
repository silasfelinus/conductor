"""Offline checks; no engine requests or physical GPU assertions."""
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from text_overlap_benchmark import active, admitted, admission_reason, idle, matrix, stream_text
from cpu_text_lane import cpu_threads


def test_matrix_and_budget():
    assert len(matrix()) == 12
    assert len({tuple(cell.values()) for cell in matrix()}) == 12
    assert admitted(10000, 10000, 5000, 3000, 7000)
    assert not admitted(8000, 10000, 5000, 3000, 7000)
    assert not admitted(10000, 8000, 5000, 3000, 7000)


def test_exact_prompt_and_malformed_queue():
    assert active({"queue_running": [[0, "expected"]]}, "expected")
    assert not active({"queue_running": [[0, "other"]]}, "expected")
    assert not idle({})
    assert idle({"queue_pending": [], "queue_running": []})


def test_cpu_stream_measurement_and_no_generated_text():
    class Client:
        def open(self, req, timeout):
            options = json.loads(req.data)["options"]
            assert options["num_gpu"] == 0
            assert options["num_thread"] == cpu_threads()
            return io.BytesIO(b'{"message":{"content":"private fixture"}}\n'
                              b'{"done":true,"eval_duration":1000000000,"eval_count":12}\n')

    result = stream_text("qwen3:4b", "cpu", lambda: True, client=Client())
    assert result["overlap_observed"]
    assert result["tokens_per_s"] == 12
    assert "private fixture" not in str(result)


def test_cpu_budget_allows_measured_zero_vram_but_requires_production_ram_floor():
    assert admitted(7000, 12000, 5000, 0, 7000, "cpu", 10240)
    assert not admitted(7000, 10000, 5000, 0, 7000, "cpu", 10240)
    assert not admitted(7000, 12000, 5000, 0, 7000, "gpu")
    assert admission_reason(9518, 1938, 5000, 0, 7000, "cpu", 10240) == "insufficient RAM headroom"


def test_invalid_budgets_fail_closed():
    for bad in (None, -1, 0.5, True):
        assert not admitted(7000, 12000, 5000, bad, 7000, "cpu")
    assert not admitted(7000, 12000, 0, 0, 7000, "cpu")
    assert not admitted(7000, 12000, 5000, 0, 0, "cpu")
