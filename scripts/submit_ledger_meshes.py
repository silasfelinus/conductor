"""The 3D half of an art ledger: once a subject's picture is DONE, ask for a model made from it.

A subject opts in with a ``mesh3d`` block:

    mesh3d: {profile: mv-turbo, seed: 4101, priority: 2}

The picture renders like any other cell. When its ArtImage id is on record, this posts one
versioned ``mesh-3d`` job to Kind Robots ``POST /api/art/queue/mesh-enqueue`` and writes the job
back under ``subjects[].mesh``. The request key names the ledger, the subject and the picture, so a
lost write-back returns the same job, and only a new picture asks for a new model. A model that is
DONE has been delivered privately; it is not approved, and nothing here approves it.

Called by sweep_art_ledgers.py in its status pass. See projects/holodeck/ASSET-PIPELINE.md.
"""

from __future__ import annotations

import sys

try:
    from scripts import consume_art_queue_core as core
    from scripts import enqueue_art_requests as enq
except ImportError:  # pragma: no cover - direct script execution
    import consume_art_queue_core as core
    import enqueue_art_requests as enq

# trellis2 is the colored one; its jobs go only to a relay that says it can make them.
PROFILES = ("mv-turbo", "v2.1", "trellis2")


def wants_mesh(subject) -> bool:
    return isinstance(subject, dict) and isinstance(subject.get("mesh3d"), dict)


def picture_id(subject):
    """The finished picture's ArtImage id, or None while there is none (or it was turned down)."""
    for art in (subject.get("art") or {}).values():
        if str((art or {}).get("status") or "").upper() == "DONE" and type(art.get("art_image_id")) is int:
            return art["art_image_id"]
    return None


def mesh_request(ledger, subject, image_id):
    spec = subject["mesh3d"]
    profile, seed, priority = spec.get("profile", "mv-turbo"), spec.get("seed"), spec.get("priority", 0)
    if profile not in PROFILES:
        raise ValueError(f"unknown mesh profile {profile!r}")
    if type(seed) is not int or seed < 0 or type(priority) is not int:
        raise ValueError("mesh3d needs a whole seed, and a whole priority if it has one")
    return {
        "requestKey": f"ledger-mesh:{ledger['round']}:{subject['key']}:{image_id}:{profile}:{seed}",
        "priority": priority,
        "payload": {
            "media": "mesh-3d",
            "mesh3d": {"schemaVersion": 1, "profile": profile, "referenceArtImageId": image_id, "seed": seed},
        },
    }


def sync_meshes(path, post=None, get=None, out=print) -> dict:
    """Ask for every model whose picture is ready, and refresh the ones under way. Returns counts."""
    post = post or (lambda body: core.http_json("POST", f"{core.KR_BASE_URL}/api/art/queue/mesh-enqueue", body))
    get = get or (lambda job_id: core.http_json("GET", f"{core.KR_BASE_URL}/api/art/queue/{job_id}"))
    header, ledger = enq.load_ledger(path)
    counts = {}
    for subject in ledger.get("subjects") or []:
        if not wants_mesh(subject):
            continue
        image_id, mesh = picture_id(subject), subject.get("mesh") or {}
        if image_id is None:
            state = "WAITING-FOR-PICTURE"
        elif mesh.get("reference_art_image_id") != image_id:
            status, resp = post(mesh_request(ledger, subject, image_id))
            data = (resp or {}).get("data") if isinstance(resp, dict) else None
            job_id = (data or {}).get("jobId")
            if status in (200, 201) and type(job_id) is int:
                state = str(data.get("status") or "PENDING")
                subject["mesh"] = {"job": job_id, "status": state, "reference_art_image_id": image_id}
                enq.save_ledger(path, header, ledger)
                out(f"  queued model job {job_id} for {subject['key']}")
            else:
                state = f"HTTP{status}"
                message = resp.get("message") if isinstance(resp, dict) else resp
                print(f"  FAILED model for {subject['key']}: HTTP {status} {message}", file=sys.stderr)
        elif str(mesh.get("status")).upper() == "DONE":
            state = "DONE"
        else:
            status, resp = get(mesh["job"])
            job = (((resp or {}).get("data") or {}).get("job") or {}) if isinstance(resp, dict) else {}
            # A failed lookup says nothing about the job: keep what is on record.
            state = str(job.get("status") or mesh.get("status"))
            if state != mesh.get("status"):
                mesh["status"] = state
                enq.save_ledger(path, header, ledger)
        counts[state] = counts.get(state, 0) + 1
    if counts:
        out("models: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    return counts
