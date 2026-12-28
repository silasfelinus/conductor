"""Setup downloads resume, keep only whole files and never claim readiness early."""
import hashlib
import io
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import mesh_colour_setup as setup
import relay_mesh_colour_engine as colour

DATA = bytes(range(256)) * 40
SHA = hashlib.sha256(DATA).hexdigest()


class Reply(io.BytesIO):
    def __init__(self, data, status):
        super().__init__(data)
        self.status = status


def server(cuts, ranges=True):
    """Each call sends at most the next cut's bytes, then drops the line."""
    asked = []

    def opener(request, timeout):
        start = int((request.get_header("Range") or "bytes=0-").split("=")[1].rstrip("-"))
        asked.append(start)
        first = start if ranges else 0
        cut = cuts.pop(0) if cuts else len(DATA)
        if cut == 0:
            raise OSError("reset")
        return Reply(DATA[first:first + cut], 206 if start and ranges else 200)
    return opener, asked


def test_download_resumes_and_checks(tmp_path):
    target = tmp_path / "models" / "a.safetensors"
    opener, asked = server([3000, 0, 2000])
    setup.download("https://example.test/a", target, len(DATA), SHA, opener=opener, sleep=lambda _s: None)
    assert target.read_bytes() == DATA and asked == [0, 3000, 3000, 5000]
    setup.download("https://example.test/a", target, len(DATA), SHA, opener=None)


def test_download_restarts_when_the_server_ignores_the_range(tmp_path):
    target = tmp_path / "a"
    opener, _ = server([3000], ranges=False)
    setup.download("https://example.test/a", target, len(DATA), SHA, opener=opener, sleep=lambda _s: None)
    assert target.read_bytes() == DATA


def test_damaged_file_is_dropped(tmp_path):
    target = tmp_path / "a"
    opener, _ = server([])
    with pytest.raises(setup.SetupStopped, match="damaged"):
        setup.download("https://example.test/a", target, len(DATA), "0" * 64, opener=opener)
    assert not list(tmp_path.iterdir())


def test_nothing_is_downloaded_without_a_suitable_comfyui(tmp_path, capsys):
    home, python = tmp_path / "comfy", tmp_path / "python"
    args = ["--root", str(tmp_path / "root"), "--comfy", str(home), "--python", str(python),
            "--holodeck", str(tmp_path / "holodeck")]
    assert setup.main(args) == 1
    home.mkdir()
    (home / "main.py").write_text("")
    (home / "comfyui_version.py").write_text('__version__ = "0.28.0"')
    python.write_text("")
    assert setup.main(args) == 1
    assert "0.28.0" in capsys.readouterr().out
    assert not (tmp_path / "root").exists()


def test_proof_needs_every_file_listed_and_always_stops_the_engine(tmp_path):
    names = [name for _, name, _, _ in colour.MODEL_FILES]
    ended = []

    def popen(*_args, **_kwargs):
        return SimpleNamespace(pid=1, poll=lambda: 0 if ended else None, terminate=lambda: ended.append(1),
                               wait=lambda _s: 0)

    def listing(files):
        return lambda url: {url.rsplit("/", 1)[1]: files}
    setup.prove_engine(tmp_path, tmp_path, "python", popen=popen, request=listing(names),
                       run=lambda *_a, **_k: ended.append(1))
    assert ended
    assert (tmp_path / "custom_nodes" / "holodeck_outer_shell.py").read_bytes() == colour.SHELL_NODE_FILE.read_bytes()

    def without_node(url):
        return {} if url.endswith("/HolodeckOuterShell") else listing(names)(url)
    for request, gap in ((listing(names[:-1]), "birefnet"), (without_node, "HolodeckOuterShell")):
        ended.clear()
        with pytest.raises(setup.SetupStopped, match=gap):
            setup.prove_engine(tmp_path, tmp_path, "python", popen=popen, request=request,
                               run=lambda *_a, **_k: ended.append(1))
        assert ended


def test_relay_restarts_only_while_no_picture_is_drawn(tmp_path):
    lease = setup.GpuLease("mesh colour setup", tmp_path / "gpu.lease")
    seen = []

    def run(args, **_kwargs):
        seen.append((args[1:], lease.held))
        return SimpleNamespace(returncode=0)
    setup.restart_relay(run=run, lease=lease)
    assert seen == [(["restart", "kr-relay"], True)] and not lease.held


def test_file_list_matches_the_holodeck_graph():
    assert json.dumps(sorted(setup.SOURCES)) == json.dumps(sorted(n for _, n, _, _ in colour.MODEL_FILES))
    assert all(url.startswith("https://huggingface.co/Comfy-Org/") for url in setup.SOURCES.values())
