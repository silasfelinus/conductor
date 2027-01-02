"""Finished GLBs reach Holodeck's 3D assets whole, under their own name."""
import hashlib
import json
import struct
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "ops/home-server"), str(ROOT / "scripts")]

import install_model  # noqa: E402
import relay_model_install as lane  # noqa: E402

SITE = "https://site.example"


def glb(change=lambda doc: None, binary=bytes(64)):
    doc = {
        "asset": {"version": "2.0"}, "buffers": [{"byteLength": 64}],
        "bufferViews": [{"buffer": 0, "byteLength": 64}],
        "accessors": [{"bufferView": 0, "componentType": 5126, "count": 3, "type": "VEC3"}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
        "nodes": [{"mesh": 0, "skin": 0}, {}], "skins": [{"joints": [1]}],
        "animations": [{"name": "Walk", "samplers": [{"input": 0, "output": 0}],
                        "channels": [{"sampler": 0, "target": {"node": 1, "path": "scale"}}]}],
    }
    change(doc)
    text = json.dumps(doc).encode()
    text += b" " * (-len(text) % 4)
    body = struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(binary), 0x004E4942) + binary
    return b"glTF" + struct.pack("<II", 2, 12 + len(body)) + body


class Site:
    """Conductor's records, and the Kind Robots side of the handover."""

    def __init__(self, *models):
        self.files = {hashlib.sha256(data).hexdigest(): (name, data) for name, data in models}
        self.records = {sha: {"sha256": sha, "bytes": len(data)} for sha, (_, data) in self.files.items()}
        self.results = {}

    def api(self, method, url, body=None):
        if method == "GET":
            return 200, {"data": {"models": [{"sha256": sha, "name": name, "bytes": len(data)}
                                             for sha, (name, data) in self.files.items() if sha not in self.results]}}
        self.results[url.split("/")[-2]] = body
        return 200, None

    def get(self, url, limit, bearer=None):
        if url.startswith(lane.RECORDS):
            assert bearer is None
            return json.dumps(self.records.get(url[len(lane.RECORDS):-5])).encode()
        assert bearer == "relay" and url.startswith(SITE)
        return self.files[url.split("/")[-2]][1][:limit + 1]

    def lane(self, folder, lines=None):
        return lane.ModelLane(SITE, "relay", self.api, (lines if lines is not None else []).append,
                              get=self.get, folder=lambda: folder)


def test_a_model_arrives_whole_with_its_name_skeleton_and_moves(tmp_path):
    data, lines = glb(), []
    site = Site(("Midnight Cat.glb", data))
    assert site.lane(tmp_path, lines).process()
    assert [(path.name, path.read_bytes()) for path in tmp_path.iterdir()] == [("Midnight Cat.glb", data)]
    assert list(site.results.values()) == [{"status": "installed"}]
    assert "1 joints, 1 moves" in lines[0]
    assert not site.lane(tmp_path).process()


def test_a_file_already_there_is_never_replaced(tmp_path):
    (tmp_path / "Cat.glb").write_bytes(b"his own")
    assert Site(("Cat.glb", glb())).lane(tmp_path).process()
    assert (tmp_path / "Cat.glb").read_bytes() == b"his own"
    assert (tmp_path / "Cat (2).glb").read_bytes() == glb()
    assert Site(("Cat.glb", glb())).lane(tmp_path).process()
    assert len(list(tmp_path.iterdir())) == 2


@pytest.mark.parametrize("data", [
    b"<html>not a model</html>" * 4,
    glb()[:-8],
    glb(lambda doc: doc["buffers"].append({"byteLength": 4, "uri": "other.bin"})),
    glb(lambda doc: doc.pop("meshes")),
    glb(lambda doc: doc["bufferViews"][0].update(byteLength=65)),
    glb(lambda doc: doc["skins"][0].update(joints=[9])),
    glb(lambda doc: doc["animations"][0]["samplers"][0].update(output=5)),
])
def test_a_file_that_is_not_a_whole_model_is_refused(tmp_path, data):
    site = Site(("Cat.glb", data))
    assert site.lane(tmp_path).process()
    assert [row["status"] for row in site.results.values()] == ["refused"]
    assert not list(tmp_path.iterdir())


def test_without_a_matching_record_nothing_is_saved(tmp_path):
    site = Site(("Cat.glb", glb()))
    site.records = {}
    site.lane(tmp_path).process()
    assert not list(tmp_path.iterdir())


def test_trouble_that_may_pass_leaves_the_model_waiting(tmp_path):
    site, lines = Site(("Cat.glb", glb())), []
    away = site.lane(tmp_path / "away", lines)
    assert not away.process() and not away.process()
    assert not site.results and len(lines) == 1
    sha = next(iter(site.files))
    site.files[sha] = ("Cat.glb", glb()[:-1] + b"x")
    assert not site.lane(tmp_path).process()
    assert not site.results and not list(tmp_path.iterdir())


@pytest.mark.parametrize("name", ["cat.bin", "../cat.glb", "a\\b.glb", ".cat.glb", "nul.glb", "cat .glb", "a\nb.glb", ".glb", None])
def test_only_a_plain_glb_name_is_used(name):
    with pytest.raises(lane.Refused):
        lane.file_name(name)


def test_sending_waits_for_the_record_and_then_for_ferngrotto(tmp_path):
    data = glb()
    path, facts = install_model.record(data, tmp_path)
    assert json.loads(path.read_text()) == {"sha256": facts["sha256"], "bytes": len(data)}
    answers = [(200, {"data": {"status": "unknown"}}), (403, {"message": "no record"}),
               (200, {"data": {"status": "unknown"}}), (200, {"data": {"status": "waiting"}}),
               (200, {"data": {"status": "installed"}})]
    calls, said = [], []

    def request(method, url, body=None, headers=None):
        calls.append((method, (headers or {}).get("X-Model-Name")))
        return answers[len(calls) - 1]

    assert install_model.send(data, "Midnight Cat.glb", pause=0, say=said.append, request=request)
    assert calls == [("GET", None), ("PUT", "Midnight%20Cat.glb"), ("GET", None), ("PUT", "Midnight%20Cat.glb"), ("GET", None)]
    assert said[-1] == "Midnight Cat.glb is in 3D assets."
