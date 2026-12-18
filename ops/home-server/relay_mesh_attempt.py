"""Mesh candidate dispatch inside the existing KR Relay GPU lease.

No new worker, scheduler, queue, or catalog. The caller supplies the existing
authenticated API transport and must own the real GpuLease. The candidate is
not a delivered asset. Keep its durable reservation until validated delivery
and server completion have both been reconciled.
"""
import hashlib
import re
import time
from pathlib import Path

from gpu_lease import GpuLease
from relay_mesh_staging import stage_mesh_candidate
from relay_mesh_executor import (
    MAX_REFERENCE_BYTES,
    MeshReconciliationRequired,
    _attempt_id,
    mesh_payload,
    stage_reference,
)


def run_mesh_candidate(job, *, executor, lease, renew, fetch_reference,
                       poll_seconds=5.0, poll_limit=720, sleep=time.sleep,
                       staging_root=None, report_stage=lambda _stage: None):
    """Generate/resume one claimed attempt; return an inspected candidate only.

    renew(job) must confirm the same server claim, or raise. fetch_reference
    returns authorized bytes for that claim. An unresolved outcome raises and
    retains the durable GPU reservation; never call the generic image failure
    or requeue endpoint on it.
    """
    spec = mesh_payload(job)
    if not isinstance(lease, GpuLease) or not lease.held:
        raise ValueError("Mesh dispatch requires the existing held GPU lease")
    if not isinstance(poll_limit, int) or isinstance(poll_limit, bool) or poll_limit < 1:
        raise ValueError("Invalid mesh poll limit")
    attempt_id = _attempt_id(job)
    lease.reserve_mesh(attempt_id)

    def confirm():
        if not lease.held or lease.mesh_reservation() != {
            "version": 1, "owner": lease.owner, "attemptId": attempt_id,
        }:
            raise MeshReconciliationRequired("Mesh GPU reservation lost")
        if renew(job) is not True:
            raise MeshReconciliationRequired("Mesh server lease not confirmed")

    try:
        confirm()
        # Never stage changed source bytes for the same attempt. The immutable
        # filename also ties the executor journal to the exact original input.
        report_stage("reference")
        raw = fetch_reference(job)
        if not isinstance(raw, bytes) or not 0 < len(raw) <= MAX_REFERENCE_BYTES:
            raise ValueError("Invalid mesh reference response")
        folder = Path(executor.input_root) / "kr-mesh" / attempt_id
        for directory in (folder.parent, folder):
            if directory.is_symlink() or directory.resolve() != directory:
                raise ValueError("Mesh reference directory redirected")
        if folder.exists():
            expected = hashlib.sha256(raw).hexdigest()
            existing = [p for p in folder.iterdir()
                        if re.fullmatch(r"reference-[0-9a-f]{64}\.(png|jpg|webp)", p.name)]
            if existing and (len(existing) != 1 or
                             existing[0].stem != "reference-" + expected):
                raise ValueError("Mesh reference changed during the same attempt")
        reference = stage_reference(
            job, art_image_id=spec["referenceArtImageId"], raw=raw,
            input_root=executor.input_root,
        )
        confirm()
        # The Node journal returns the original prompt receipt on a restart.
        # An exclusive intent with no receipt refuses a second POST.
        report_stage("generating")
        submitted = executor.invoke("submit", job, reference, lease_held=lease.held)
        prompt_id = submitted["promptId"]
        for _ in range(poll_limit):
            confirm()
            result = executor.invoke("poll", job, reference, lease_held=lease.held)
            if result.get("promptId") != prompt_id:
                raise MeshReconciliationRequired("Mesh prompt identity changed")
            if result.get("status") == "candidate":
                confirm()
                if staging_root is not None:
                    report_stage("staging")
                    result = stage_mesh_candidate(
                        job, result, input_root=executor.input_root,
                        output_root=executor.config["outputRoot"], staging_root=staging_root,
                    )
                    confirm()
                return result
            if result.get("status") != "pending":
                raise MeshReconciliationRequired("Unexpected mesh poll status")
            sleep(poll_seconds)
        raise MeshReconciliationRequired("Mesh polling window elapsed; resume same attempt")
    except MeshReconciliationRequired:
        raise
    except Exception as error:
        raise MeshReconciliationRequired(
            f"Mesh attempt {attempt_id} requires reconciliation"
        ) from error
