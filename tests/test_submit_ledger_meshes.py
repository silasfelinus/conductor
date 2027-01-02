import pytest
import yaml

import scripts.submit_ledger_meshes as meshes


def ledger_file(tmp_path, **subject):
    path = tmp_path / "LEDGER.yaml"
    path.write_text("# kept\n" + yaml.safe_dump({
        "round": "r1", "lanes": [{"key": "krea2", "engine": "krea2", "prompt": "prose"}],
        "subjects": [{"key": "whale", "mesh3d": {"profile": "mv-turbo", "seed": 7, "priority": 2}, **subject}, {"key": "picture-only"}],
    }, sort_keys=False))
    return path


def subject_of(path):
    return yaml.safe_load(path.read_text())["subjects"][0]


def never(*_):
    raise AssertionError("not asked for")


def test_a_model_waits_for_its_picture_and_is_asked_for_once(tmp_path):
    path = ledger_file(tmp_path, art={"krea2": {"status": "RUNNING", "art_image_id": None}})
    assert meshes.sync_meshes(path, post=never, get=never) == {"WAITING-FOR-PICTURE": 1}

    path, sent = ledger_file(tmp_path, art={"krea2": {"status": "DONE", "art_image_id": 501}}), []

    def post(body):
        sent.append(body)
        return 201, {"data": {"jobId": 90, "status": "PENDING"}}

    assert meshes.sync_meshes(path, post=post, get=never) == {"PENDING": 1}
    assert sent == [{
        "requestKey": "ledger-mesh:r1:whale:501:mv-turbo:7", "priority": 2,
        "payload": {"media": "mesh-3d", "mesh3d": {"schemaVersion": 1, "profile": "mv-turbo", "referenceArtImageId": 501, "seed": 7}},
    }]
    assert subject_of(path)["mesh"] == {"job": 90, "status": "PENDING", "reference_art_image_id": 501}
    assert path.read_text().startswith("# kept\n")

    # Under way: only looked up. A lookup that fails changes nothing, and a finished one is left alone.
    assert meshes.sync_meshes(path, post=never, get=lambda job: (502, None)) == {"PENDING": 1}
    assert meshes.sync_meshes(path, post=never, get=lambda job: (200, {"data": {"job": {"id": job, "status": "DONE"}}})) == {"DONE": 1}
    assert meshes.sync_meshes(path, post=never, get=never) == {"DONE": 1}


def test_a_refused_request_is_not_recorded_so_the_next_sweep_tries_again(tmp_path):
    path = ledger_file(tmp_path, art={"krea2": {"status": "DONE", "art_image_id": 501}})
    assert meshes.sync_meshes(path, post=lambda body: (503, {"message": "Mesh job admission is not enabled."}), get=never) == {"HTTP503": 1}
    assert "mesh" not in subject_of(path)


@pytest.mark.parametrize("spec", [{"profile": "other", "seed": 1}, {"seed": -1}, {"seed": "1"}, {}])
def test_a_bad_request_is_refused_here(spec):
    with pytest.raises(ValueError):
        meshes.mesh_request({"round": "r"}, {"key": "k", "mesh3d": spec}, 1)


def test_a_colored_model_can_be_asked_for(tmp_path):
    path = ledger_file(tmp_path, mesh3d={"profile": "trellis2", "seed": 5}, art={"krea2": {"status": "DONE", "art_image_id": 9}})
    sent = []
    meshes.sync_meshes(path, post=lambda body: (sent.append(body), (201, {"data": {"jobId": 1, "status": "PENDING"}}))[1], get=never)
    assert sent[0]["payload"]["mesh3d"]["profile"] == "trellis2"
