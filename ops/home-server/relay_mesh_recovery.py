"""Recover a reserved mesh through the existing relay, without claiming new jobs."""
import os
import re

from relay_mesh_attempt import run_mesh_candidate
from relay_mesh_executor import MeshExecutor, MeshReconciliationRequired, mesh_payload
from relay_mesh_transport import MeshTransport


class MeshRecovery:
    def __init__(self, executor, transport, staging_root):
        self.executor = executor
        self.transport = transport
        self.staging_root = staging_root
        self.staged = None

    def recover(self, lease):
        """True means an existing reservation owns the scheduling turn.

        A staged candidate is not a terminal outcome. Retain the guard until
        the dedicated delivery/completion path can verify and reconcile it.
        Never claim new work or clear an uncertain reservation here.
        """
        reservation = lease.mesh_reservation()
        if reservation is None:
            self.staged = None
            return False
        attempt = reservation["attemptId"]
        if reservation["owner"] != lease.owner or self.staged == attempt:
            return True
        match = re.fullmatch(r"artjob-([1-9][0-9]*)-attempt-([1-9][0-9]*)", attempt)
        if not match:
            raise MeshReconciliationRequired("Invalid reserved mesh identity")
        job_id, number = map(int, match.groups())
        with lease.hold("mesh recovery", mesh_recovery=attempt) as held:
            if not held:
                return True
            job = self.transport.load_job(job_id)
            mesh_payload(job)
            if (job["id"] != job_id or job["attempts"] != number
                    or job.get("claimedBy") != self.transport.agent_id):
                raise MeshReconciliationRequired("Reserved mesh does not match server attempt")
            result = run_mesh_candidate(
                job, executor=self.executor, lease=lease,
                renew=self.transport.renew, fetch_reference=self.transport.fetch_reference,
                staging_root=self.staging_root,
            )
            if result.get("status") != "staged-candidate":
                raise MeshReconciliationRequired("Mesh staging outcome not confirmed")
            self.staged = attempt
        return True


def build_mesh_recovery(*, base_url, token, agent_id, comfy_url, env=None):
    """Opt-in recovery only; do not advertise mesh admission capability."""
    env = os.environ if env is None else env
    if env.get("KR_MESH_RECOVERY_ENABLED", "").strip() != "1":
        return None
    from relay_mesh_executor import _local_directory
    staging = _local_directory(env["KR_MESH_STAGING_ROOT"])
    executor = MeshExecutor(
        checkout=env["KR_HOLODECK_CHECKOUT"],
        input_root=env["KR_MESH_INPUT_ROOT"],
        output_root=env["KR_MESH_OUTPUT_ROOT"],
        journal_root=env["KR_MESH_JOURNAL_ROOT"],
        comfy_url=comfy_url,
    )
    for root in (executor.input_root, _local_directory(executor.config["outputRoot"])):
        if staging == root or staging in root.parents or root in staging.parents:
            raise ValueError("Mesh staging root must be disjoint from Comfy roots")
    return MeshRecovery(executor, MeshTransport(base_url, token, agent_id), staging)
