import copy
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1] / "ops/home-server"
SPEC = importlib.util.spec_from_file_location(
    "comfy_text_preflight", ROOT / "comfy_text_preflight.py"
)
preflight = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(preflight)
CONFIG = json.loads((ROOT / "comfy-text-benchmark.json").read_text(encoding="utf-8"))


def test_presence_never_authorizes_launch():
    result = preflight.inventory(CONFIG, lambda _: True)
    assert result["all_paths_present"]
    assert not result["integrity_verified"]
    assert not result["launch_authorized"]


def test_paths_are_isolated_and_missing_is_reported():
    checked = []

    def exists(path):
        checked.append(str(path).lower())
        return path.name != "llama-server.exe"

    result = preflight.inventory(CONFIG, exists)
    assert not result["all_paths_present"]
    assert not result["presence"]["llama_server"]
    assert all(path.startswith("d:\\") for path in checked)
    assert not any("comfy-fast" in path or "z:\\" in path for path in checked)


@pytest.mark.parametrize("section,key,value", [
    (None, "root", "D:/comfy/comfy-fast"),
    (None, "gguf", "Z:/ai/models"),
    (None, "launch_enabled", True),
    ("comfy", "port", 8188),
    ("llama", "port", 11434),
    ("llama", "host", "0.0.0.0"),
    ("node", "commit", "master"),
    ("node", "directory", "../comfy-fast/custom_nodes"),
    ("python", "directory", "C:/Python312"),
    ("llama", "binary", "D:/ollama/ollama.exe"),
])
def test_reject_unsafe_configuration(section, key, value):
    config = copy.deepcopy(CONFIG)
    target = config if section is None else config[section]
    target[key] = value
    with pytest.raises(ValueError):
        preflight.validate_manifest(config)
