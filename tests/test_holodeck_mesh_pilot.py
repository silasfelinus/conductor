import json
import sys
from email.message import Message
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import holodeck_mesh_pilot as pilot


class Response:
    status = 200

    def __init__(self, data):
        self.raw = json.dumps({"success": True, "data": data}).encode()
        self.headers = Message()
        self.headers["Content-Type"] = "application/json"

    def read(self, limit):
        return self.raw[:limit]

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class Opener:
    def __init__(self, data):
        self.data = data
        self.requests = []

    def open(self, req, timeout):
        self.requests.append(req)
        return Response(self.data)


def test_plan_no_network_and_stable_submission(capsys, monkeypatch):
    monkeypatch.delenv("KR_API_TOKEN", raising=False)
    assert pilot.main([]) == 0
    assert json.loads(capsys.readouterr().out)["submitted"] is False
    opener = Opener({"jobId": 42, "status": "QUEUED", "deduplicated": False})
    assert pilot.submit("fixture-token", opener=opener)["jobId"] == 42
    opener.data["deduplicated"] = True
    assert pilot.submit("fixture-token", opener=opener)["deduplicated"]
    assert opener.requests[0].data == opener.requests[1].data
    assert json.loads(opener.requests[0].data) == pilot.plan()


def test_exact_pilot_done_receipt_required():
    job = {"id": 42, "engine": "COMFY", "projectSlug": "holodeck", "status": "DONE", "attempts": 1,
           "payload": {**pilot.plan()["payload"], "meshRequestKey": pilot.REQUEST_KEY}}
    opener = Opener({"job": job})
    with pytest.raises(ValueError, match="DONE without"):
        pilot.status(42, "fixture-token", opener=opener)
    # Flat identity (not the server's stored shape) must not confirm delivery.
    job["payload"]["meshDelivery"] = {"jobId": 42, "attempt": 1, "referenceArtImageId": 290125,
                                      "catalogApproved": False, "deliveryReceiptSha256": "a" * 64}
    with pytest.raises(ValueError, match="DONE without"):
        pilot.status(42, "fixture-token", opener=opener)
    # Shape stored by Kind Robots server/api/art/queue/[id]/mesh-complete.post.ts.
    job["payload"]["meshDelivery"] = {
        "receipt": {"schemaVersion": 1, "status": "private-delivery", "approval": "not-catalogued",
                    "jobId": 42, "attempt": 1, "referenceArtImageId": 290125},
        "deliveryReceiptSha256": "a" * 64, "catalogApproved": False}
    assert pilot.status(42, "fixture-token", opener=opener)["deliveryConfirmed"]
    job["payload"]["meshDelivery"]["receipt"]["attempt"] = 2
    with pytest.raises(ValueError, match="DONE without"):
        pilot.status(42, "fixture-token", opener=opener)
    job["payload"]["meshDelivery"]["receipt"]["attempt"] = 1
    assert opener.requests[-1].get_method() == "GET"
    job["payload"]["mesh3d"]["seed"] = 1
    with pytest.raises(ValueError, match="not the Mushroom"):
        pilot.status(42, "fixture-token", opener=opener)
