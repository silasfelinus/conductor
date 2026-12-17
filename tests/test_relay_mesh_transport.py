"""Synthetic transport contract checks; never contact Kind Robots."""
import json
import sys
import urllib.error
from email.message import Message
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from relay_mesh_transport import MeshTransport, NoRedirect

JOB = {"id": 12, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
       "claimedBy": "relay-a", "payload": {"media": "mesh-3d", "mesh3d": {
           "schemaVersion": 1, "profile": "mv-turbo", "referenceArtImageId": 5, "seed": 42}}}
PNG = b"\x89PNG\r\n\x1a\nfixture"


class Response:
    status = 200

    def __init__(self, raw, mime):
        self.raw = raw
        self.headers = Message()
        self.headers["Content-Type"] = mime
        self.limit = None

    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass

    def read(self, limit):
        self.limit = limit
        return self.raw[:limit]


class Opener:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def open(self, request, timeout):
        self.calls.append((request, timeout))
        if isinstance(self.response, Exception):
            raise self.response
        return self.response


def lease_receipt(**changes):
    return Response(json.dumps({"success": True, "data": {
        "jobId": 12, "attempt": 2, "claimedAt": "2026-12-16T04:00:00Z", **changes}}).encode(),
        "application/json")


def client(response):
    opener = Opener(response)
    return MeshTransport("https://example.test", "fixture-only", "relay-a", opener=opener), opener


def test_exact_attempt_and_bounded_reference():
    transport, opener = client(lease_receipt())
    assert transport.renew(JOB) is True
    request, timeout = opener.calls[0]
    assert request.full_url == "https://example.test/api/art/queue/12/mesh-lease"
    assert request.method == "POST" and timeout == 60
    assert request.get_header("Authorization") == "Bearer fixture-only"
    assert json.loads(request.data) == {"agentId": "relay-a", "attempt": 2}
    response = Response(PNG, "image/png")
    opener.response = response
    assert transport.fetch_reference(JOB) == PNG
    assert opener.calls[-1][0].full_url.endswith("/12/mesh-reference")
    assert response.limit == 32 * 1024 * 1024 + 1


def test_reject_wrong_owner_receipt_and_response():
    transport, opener = client(lease_receipt(attempt=3))
    with pytest.raises(ValueError, match="another relay"):
        transport.renew({**JOB, "claimedBy": "other"})
    assert not opener.calls
    with pytest.raises(ValueError, match="does not match"):
        transport.renew(JOB)
    opener.response = Response(b"x" * (64 * 1024 + 1), "application/json")
    with pytest.raises(ValueError, match="outside bounds"):
        transport.renew(JOB)
    opener.response = Response(b"{}", "application/json")
    with pytest.raises(ValueError, match="reference type"):
        transport.fetch_reference(JOB)
    opener.response = urllib.error.URLError("unreachable")
    with pytest.raises(ValueError, match="request failed"):
        transport.fetch_reference(JOB)


def test_origin_and_redirect_guards():
    for origin in ["http://example.test", "https://user@example.test", "https://example.test/path"]:
        with pytest.raises(ValueError, match="HTTPS API origin"):
            MeshTransport(origin, "fixture-only", "relay-a")
    assert NoRedirect().redirect_request(None, None, 302, "", {}, "https://other.test") is None



def test_load_exact_reserved_job_without_claim():
    response = Response(json.dumps({"success": True, "data": {"job": JOB}}).encode(),
                        "application/json")
    transport, opener = client(response)
    assert transport.load_job(12) == JOB
    req, _ = opener.calls[0]
    assert req.method == "GET" and req.full_url.endswith("/api/art/queue/12")
    assert req.data is None
    with pytest.raises(ValueError, match="does not match"):
        transport.load_job(13)


def test_completion_exact_receipt_and_done_replay():
    digest = "a" * 64
    data = {"jobId": 12, "attempt": 2, "status": "DONE",
            "deliveryReceiptSha256": digest, "catalogApproved": False}
    transport, opener = client(Response(json.dumps({"success": True, "data": data}).encode(),
                                        "application/json"))
    assert transport.complete(JOB, digest) is True
    assert json.loads(opener.calls[-1][0].data) == {
        "agentId": "relay-a", "attempt": 2, "deliveryReceiptSha256": digest}
    assert transport.complete({**JOB, "status": "DONE"}, digest) is True
    opener.response = Response(json.dumps({"success": True, "data": {**data, "attempt": 3}}).encode(),
                               "application/json")
    with pytest.raises(ValueError, match="does not match"):
        transport.complete(JOB, digest)
