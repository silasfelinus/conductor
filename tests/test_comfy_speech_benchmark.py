"""Offline contract for the isolated speech benchmark plan."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import comfy_speech_benchmark as speech


def test_fixed_workloads_and_no_launch():
    plan = speech.plan()
    assert plan["launch_authorized"] is False
    assert plan["production_modified"] is False
    assert len(plan["workloads"]) == 8
    for item in plan["workloads"]:
        inputs = item["graph"]["1"]["inputs"]
        assert inputs["unload_models"] is True
        assert inputs["device"] == "cuda"
        assert inputs["instruct"] == ""
        assert item["graph"]["2"]["inputs"]["audio"] == ["1", 0]
    assert all(len(model["revision"]) == 40 for model in speech.MODELS.values())


def test_reject_unknown_inputs_and_untrusted_weights(tmp_path):
    with pytest.raises(ValueError):
        speech.workflow("unknown", "reply", "Ryan")
    with pytest.raises(ValueError):
        speech.workflow("0.6B", "reply", "../private")
    path = tmp_path / "model.safetensors"
    path.write_bytes(b"synthetic")
    assert not speech.weight_verified("0.6B", path)


def test_schema_validation():
    graph = speech.workflow("0.6B", "reply", "Ryan")
    schema = {
        speech.NODE: {"input": {"required": {
            key: ["STRING"] for key in graph["1"]["inputs"]
        }}, "output": ["AUDIO"]},
        "SaveAudio": {"input": {"required": {
            "audio": ["AUDIO"], "filename_prefix": ["STRING"],
        }}},
    }
    assert speech.validate_graph(graph, schema)
    schema[speech.NODE]["input"]["required"]["device"] = [["cpu"]]
    with pytest.raises(ValueError, match="unsupported option"):
        speech.validate_graph(graph, schema)
    schema[speech.NODE]["input"]["required"]["device"] = ["STRING"]
    assert speech.validate_graph(graph, schema)
    del schema["SaveAudio"]
    with pytest.raises(ValueError, match="required node unavailable"):
        speech.validate_graph(graph, schema)
