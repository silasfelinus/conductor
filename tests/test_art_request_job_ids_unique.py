"""No two requests in projects/art-prompts.yaml may record the same ArtJob.

An ArtJob renders one image for one request. When a request carries another
request's ``last_art_job_id``, the pipeline treats the row as already submitted:
it is never enqueued, and recovery may adopt the other request's render as its
image. On 2026-11-29 the Save the Plumber Golden Gear row carried the water
heart's ArtJob 38620, so the prop sat ``pending`` and 404 on production with no
real job behind it.
"""
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def test_request_art_job_ids_are_unique():
    data = yaml.safe_load((ROOT / "projects" / "art-prompts.yaml").read_text())
    owners = defaultdict(list)
    for request in data.get("requests") or []:
        job_id = request.get("last_art_job_id")
        if job_id:
            owners[job_id].append(request.get("id"))
    shared = {job: ids for job, ids in owners.items() if len(ids) > 1}
    assert not shared, f"requests share an ArtJob id: {shared}"
