import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_ollama_config_is_isolated_local_and_conservative():
    path = ROOT / "ops/home-server/ollama.ecosystem.config.json"
    apps = json.loads(path.read_text(encoding="utf-8"))["apps"]
    assert len(apps) == 1
    app = apps[0]
    assert app["name"] == "kr-ollama"
    assert app["script"] == "D:/ollama/ollama.exe"
    assert app["cwd"] == "D:/ollama"
    assert app["args"] == ["serve"]
    assert app["interpreter"] == "none"
    assert app["windowsHide"] is True
    assert app["min_uptime"] >= 30000
    assert app["restart_delay"] >= 5000
    assert 0 < app["max_restarts"] <= 5
    assert app["env"] == {
        "OLLAMA_HOST": "127.0.0.1:11434",
        "OLLAMA_MODELS": "D:/ollama/models",
        "OLLAMA_NUM_PARALLEL": "1",
        "OLLAMA_MAX_LOADED_MODELS": "1",
        "OLLAMA_CONTEXT_LENGTH": "4096",
        "OLLAMA_KEEP_ALIVE": "0",
    }
