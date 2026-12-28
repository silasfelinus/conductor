"""Recover a reserved mesh through the existing relay, without claiming new jobs."""
import os
import re
import time

from relay_mesh_attempt import run_mesh_candidate
from relay_mesh_delivery import deliver_validated_mesh, read_staged_candidate, _json, _folder
from pathlib import Path
from relay_mesh_colour_engine import build_colour_engine
from relay_mesh_executor import (MeshExecutor, MeshGenerationFailed, MeshNativeExit,
                                 MeshReconciliationRequired, mesh_payload)
from relay_mesh_transport import MeshTransport
from prepare_runtime_mesh import prepare as prepare_runtime_copy
from relay_mesh_validation import BlenderMeshValidator, MeshRejected

RETRY_DELAY_SECONDS = 60
# Kind Robots looks for the headset copy here, inside the delivery folder (meshRuntime.ts).
RUNTIME_VERSION = "runtime-v1"


class MeshRecovery:
    def __init__(self, executor, transport, staging_root, delivery_root=None, validator=None,
                 complete_enabled=False, admission_enabled=False, clock=time.monotonic,
                 log=None):
        self.executor = executor
        self.transport = transport
        self.staging_root = staging_root
        self.delivery_root = delivery_root
        self.validator = validator
        self.complete_enabled = complete_enabled
        self.admission_enabled = admission_enabled
        if admission_enabled and (not complete_enabled or validator is None or delivery_root is None):
            raise ValueError("Mesh admission requires validation, private delivery and completion")
        if complete_enabled and delivery_root is None:
            raise ValueError("Mesh completion requires private delivery root")
        self.delivered = None
        self.staged = None
        self._clock = clock
        self._retry_attempt = None
        self._failure_count = 0
        self._retry_at = 0.0
        self._native_circuit_open = False
        self._retry_budget_exhausted = False
        self._progress_job = None
        self._log = log if log is not None else (lambda _message: None)
        self._release_check_at = 0.0
        self._runtime_queue = None

    def _prepare_next_runtime(self):
        """Make one delivered model's headset copy (at most 10,000 triangles).

        Runs between jobs, one model a turn, each tried once per relay start, so
        deliveries from before this step catch up by themselves. The delivered
        master is only read. A copy that cannot be made is logged and left: the
        delivery stands without it, and nothing here approves or publishes.
        """
        blender = getattr(self.validator, "executable", None)
        if blender is None or self.delivery_root is None:
            return
        try:
            root = Path(self.delivery_root).resolve(strict=True)
            if self._runtime_queue is None:
                self._runtime_queue = sorted(
                    (item.parent.name for item in root.glob("artjob-*-attempt-*/delivery.json")),
                    key=lambda name: int(name.split("-")[1]))
        except (OSError, ValueError):
            return  # an offline share: look again next turn
        while self._runtime_queue:
            attempt = self._runtime_queue.pop()
            output = root / attempt / RUNTIME_VERSION
            if output.exists() or output.is_symlink():
                continue
            try:
                receipt, _ = _json(_folder(root / attempt) / "delivery.json")
                made = prepare_runtime_copy(root / attempt / "model.glb",
                                            receipt["artifact"]["sha256"], blender, output)
                self._log(f"mesh {attempt}: headset copy ready, {made['metrics']['triangles']} triangles")
            except Exception as error:  # never let an optional copy stop the queue
                self._log(f"mesh {attempt}: no headset copy ({type(error).__name__}: "
                          f"{error if isinstance(error, ValueError) else 'see host'})")
            return

    def _release_if_terminal(self, lease, attempt):
        """Drop the reservation once the server holds a failure for this attempt.

        Without this an attempt the server already ended keeps the GPU: the
        job can no longer be loaded as RUNNING, so recovery fails forever.
        """
        released = getattr(self.transport, "released", None)
        match = re.fullmatch(r"artjob-([1-9][0-9]*)-attempt-([1-9][0-9]*)", attempt or "")
        if released is None or not match:
            return False
        with lease.hold("mesh recovery", mesh_recovery=attempt) as held:
            if not held:
                return False
            try:
                if released(*map(int, match.groups())) is not True:
                    return False
            except ValueError:
                return False  # unreadable is unknown, never a release
            lease.clear_mesh_reservation(attempt, reconciled=True)
        self.staged = None
        self.delivered = None
        engine = getattr(self.executor, "colour_engine", None)
        if engine is not None:
            try:
                engine.stop()
            except Exception as error:  # the release already stands
                self._log(f"mesh colour engine did not stop cleanly ({type(error).__name__})")
        self._log(f"mesh {attempt}: server holds a terminal failure; GPU reservation released")
        return True

    def _report(self, stage):
        job = self._progress_job
        if job is None or job.get("status") != "RUNNING":
            return
        try:
            self.transport.report_stage(job, stage)
        except Exception:
            # Progress is advisory: never replace the original error or change
            # the authoritative recovery/terminal receipt rules.
            pass

    def reserve_claim(self, job, lease):
        """Persist the exact claim while holding the ordinary art GPU lease.

        Do not invoke Comfy here. The next scheduler turn goes through the
        existing recovery path, including its immutable prompt journal.
        """
        if not self.admission_enabled or not lease.held:
            raise MeshReconciliationRequired("Mesh admission not enabled or GPU lease absent")
        mesh_payload(job)
        if (job.get("claimedBy") != self.transport.agent_id
                or job.get("projectSlug") != "holodeck"
                or not str(job.get("attemptFingerprint") or "").startswith("mesh3d:")):
            raise MeshReconciliationRequired("Claimed mesh identity not confirmed")
        lease.reserve_mesh(f"artjob-{job['id']}-attempt-{job['attempts']}")

    def recover(self, lease, *, staged_only=False):
        """True means an existing reservation owns the scheduling turn.

        A staged candidate is not a terminal outcome. Retain the guard until
        the dedicated delivery/completion path can verify and reconcile it.
        Never claim new work or clear an uncertain reservation here.
        """
        reservation = lease.mesh_reservation()
        attempt = reservation["attemptId"] if reservation else None
        if staged_only:
            # Only an existing local commit marker qualifies for the pre-gate
            # path. Full identity and byte verification still happens below.
            if (not reservation or reservation["owner"] != lease.owner
                    or not re.fullmatch(r"artjob-[1-9][0-9]*-attempt-[1-9][0-9]*", attempt)):
                return False
            marker = Path(self.staging_root) / attempt / "receipt.json"
            if not marker.exists() and not marker.is_symlink():
                return False
        if attempt != self._retry_attempt:
            self._retry_attempt = attempt
            self._failure_count = 0
            self._retry_at = 0.0
            self._native_circuit_open = False
            self._retry_budget_exhausted = False
        if reservation and reservation["owner"] == lease.owner:
            if (self._native_circuit_open or self._retry_budget_exhausted
                    or self._clock() < self._retry_at):
                # Still notice an admin release while the circuit is open.
                if ((self._native_circuit_open or self._retry_budget_exhausted)
                        and self._clock() >= self._release_check_at):
                    self._release_check_at = self._clock() + 30
                    self._release_if_terminal(lease, attempt)
                return True  # reserved GPU remains unavailable to other work
        self._progress_job = None
        try:
            result = self._recover(lease, reservation, staged_only=staged_only)
        except MeshNativeExit as error:
            # A native process failure must never become an endless Windows
            # crash-dialog storm. A restart may retry the *same* reservation.
            if reservation and reservation["owner"] == lease.owner:
                self._native_circuit_open = True
                self._report("blocked")
            raise MeshReconciliationRequired(
                f"{error}; native circuit open until relay restart"
            ) from error
        except Exception as error:
            if reservation and reservation["owner"] == lease.owner:
                self._failure_count += 1
                if self._failure_count >= 3:
                    self._retry_budget_exhausted = True
                    self._report("blocked")
                    detail = str(error) if isinstance(error, MeshReconciliationRequired) else type(error).__name__
                    raise MeshReconciliationRequired(
                        f"{detail}; recovery retry budget exhausted; circuit open until relay restart"
                    ) from error
                # ComfyUI can stop answering for a minute or two right after a
                # large render (#84800, #84816 timed out reading the reference
                # three times in under two minutes). Wait long enough to outlast that.
                self._retry_at = self._clock() + RETRY_DELAY_SECONDS * 2 ** (self._failure_count - 1)
                self._report("retrying")
            raise
        self._failure_count = 0
        self._retry_at = 0.0
        return result

    def _recover(self, lease, reservation, *, staged_only=False):
        if reservation is None:
            self.staged = None
            self.delivered = None
            self._prepare_next_runtime()
            return False
        attempt = reservation["attemptId"]
        if reservation["owner"] != lease.owner or (self.staged == attempt and self.delivery_root is None):
            return True
        match = re.fullmatch(r"artjob-([1-9][0-9]*)-attempt-([1-9][0-9]*)", attempt)
        if not match:
            raise MeshReconciliationRequired("Invalid reserved mesh identity")
        job_id, number = map(int, match.groups())
        if self._release_if_terminal(lease, attempt):
            return True
        with lease.hold("mesh recovery", mesh_recovery=attempt) as held:
            if not held:
                return True
            job = (self.transport.load_job(job_id, allow_done=True) if self.complete_enabled
                   else self.transport.load_job(job_id))
            done = self.complete_enabled and job.get("status") == "DONE"
            running = {**job, "status": "RUNNING"} if done else job
            mesh_payload(running)
            if (job["id"] != job_id or job["attempts"] != number
                    or job.get("claimedBy") != self.transport.agent_id):
                raise MeshReconciliationRequired("Reserved mesh does not match server attempt")
            self._progress_job = job
            if done:
                # A lost completion response or crash must never resubmit a
                # terminal prompt. Re-read the original validated delivery,
                # then ask the server to verify the identical receipt again.
                self.delivered = deliver_validated_mesh(
                    running, staging_root=self.staging_root, delivery_root=self.delivery_root,
                )
                self._complete(job, lease, attempt)
                return True
            if self.staged != attempt:
                # Reconcile committed staging before touching the engine.
                staged = read_staged_candidate(job, staging_root=self.staging_root)
                if staged is not None:
                    self.staged = attempt
            if self.staged != attempt:
                if staged_only:
                    return True  # a vanished marker cannot authorize generation
                try:
                    result = run_mesh_candidate(
                        job, executor=self.executor, lease=lease,
                        renew=self.transport.renew, fetch_reference=self.transport.fetch_reference,
                        staging_root=self.staging_root, report_stage=self._report,
                    )
                except MeshGenerationFailed as failure:
                    # The prompt has ended and will not end better by waiting.
                    # Holding the GPU for it would stop every other job.
                    self._finish(job)
                    if self.transport.fail(job, "generation-failed") is not True:
                        raise MeshReconciliationRequired("Mesh failure not confirmed") from failure
                    lease.clear_mesh_reservation(attempt, reconciled=True)
                    self.staged = None
                    self.delivered = None
                    self._log(f"mesh job {job_id}: failed while generating ({failure}); "
                              "GPU reservation released")
                    return True
                self._finish(job)
                if result.get("status") != "staged-candidate":
                    raise MeshReconciliationRequired("Mesh staging outcome not confirmed")
                self.staged = attempt
            if self.delivery_root is not None:
                if self.transport.renew(job) is not True:
                    raise MeshReconciliationRequired("Mesh lease lost before delivery")
                if self.validator is not None:
                    self._report("validating")
                    try:
                        self.validator.validate(job, staging_root=self.staging_root)
                    except MeshRejected as rejection:
                        # The prompt has finished and the same bytes can never
                        # pass, so this is a terminal outcome: record it on
                        # the server, then give the GPU back to the queue.
                        if self.transport.fail(job, rejection.reason,
                                               detail=rejection.detail) is not True:
                            raise MeshReconciliationRequired("Mesh failure not confirmed") from rejection
                        lease.clear_mesh_reservation(attempt, reconciled=True)
                        self.staged = None
                        self.delivered = None
                        measured = ""
                        if rejection.detail is not None:
                            measured = (f", {rejection.detail['stage']} "
                                        f"{rejection.detail['triangles']} triangles in "
                                        f"{rejection.detail['meshObjects']} objects")
                        self._log(f"mesh job {job_id}: failed, Blender rejected the mesh "
                                  f"({rejection.reason}{measured}); GPU reservation released")
                        return True
                    if self.transport.renew(job) is not True:
                        raise MeshReconciliationRequired("Mesh lease lost after validation")
                self._report("delivering")
                self.delivered = deliver_validated_mesh(
                    job, staging_root=self.staging_root, delivery_root=self.delivery_root,
                )
                if self.transport.renew(job) is not True:
                    raise MeshReconciliationRequired("Mesh lease lost after delivery")
                if self.complete_enabled and self.delivered is not None:
                    self._complete(job, lease, attempt)
        return True

    def _finish(self, job):
        """Stop the private colour engine; a plain mesh never had one."""
        finish = getattr(self.executor, "finish", None)
        if finish is None:
            return
        try:
            finish(job)
        except Exception as error:  # the attempt's own outcome matters more
            self._log(f"mesh colour engine did not stop cleanly ({type(error).__name__})")

    @property
    def colour_ready(self):
        ready = getattr(self.executor, "colour_ready", None)
        return self.admission_enabled and ready is not None and ready() is True

    def _complete(self, job, lease, attempt):
        if self.delivered is None:
            raise MeshReconciliationRequired("Terminal mesh lacks validated delivery")
        folder = _folder(Path(self.delivery_root).resolve(strict=True) / attempt)
        receipt, digest = _json(folder / "delivery.json")
        if receipt != self.delivered:
            raise MeshReconciliationRequired("Mesh delivery changed before completion")
        self._report("acknowledging")
        if self.transport.complete(job, digest) is not True:
            raise MeshReconciliationRequired("Mesh completion not confirmed")
        lease.clear_mesh_reservation(attempt, reconciled=True)
        self.staged = None
        self.delivered = None
        if self._runtime_queue is not None:
            self._runtime_queue.append(attempt)


class MeshSetupMissing(FileNotFoundError):
    """A configured mesh directory is absent, e.g. a share that is offline.

    Names only the setting, never its path, so the relay log can say which one
    to check. The same configuration may succeed once the folder is back.
    """

    def __init__(self, setting, code=None):
        detail = f"{setting} directory not found" if code is None else f"{setting} directory unreachable ({code})"
        super().__init__(detail)
        self.setting = setting
        self.detail = detail


MESH_DIRECTORY_SETTINGS = ("KR_MESH_STAGING_ROOT", "KR_HOLODECK_CHECKOUT", "KR_MESH_INPUT_ROOT",
                           "KR_MESH_OUTPUT_ROOT", "KR_MESH_JOURNAL_ROOT", "KR_MESH_PRIVATE_DELIVERY_ROOT")


def _os_code(error):
    """A number for the log, never a path: WinError first, then errno."""
    winerror = getattr(error, "winerror", None)
    if isinstance(winerror, int):
        return f"WinError {winerror}"
    if isinstance(error.errno, int):
        return f"errno {error.errno}"
    return type(error).__name__


def _require_directories(env):
    for setting in MESH_DIRECTORY_SETTINGS:
        value = env.get(setting, "").strip()
        if setting == "KR_MESH_PRIVATE_DELIVERY_ROOT" and not value:
            continue  # optional: absent means no Blender delivery
        if not value:
            raise KeyError(setting)
        path = Path(value)
        if path.is_absolute():
            # An offline network share raises other OSErrors on Windows
            # (WinError 53, 64, 1231...), not only FileNotFoundError.
            try:
                path.resolve(strict=True)
                reachable = path.is_dir()
            except FileNotFoundError:
                raise MeshSetupMissing(setting) from None
            except OSError as error:
                raise MeshSetupMissing(setting, _os_code(error)) from None
            if not reachable:
                raise MeshSetupMissing(setting)


def build_mesh_recovery(*, base_url, token, agent_id, comfy_url, env=None, log=None):
    """Opt-in recovery; fresh admission requires the complete configured path."""
    env = os.environ if env is None else env
    if env.get("KR_MESH_RECOVERY_ENABLED", "").strip() != "1":
        return None
    from relay_mesh_executor import _local_directory
    _require_directories(env)
    staging = _local_directory(env["KR_MESH_STAGING_ROOT"])
    executor = MeshExecutor(
        checkout=env["KR_HOLODECK_CHECKOUT"],
        input_root=env["KR_MESH_INPUT_ROOT"],
        output_root=env["KR_MESH_OUTPUT_ROOT"],
        journal_root=env["KR_MESH_JOURNAL_ROOT"],
        comfy_url=comfy_url,
    )
    executor.colour_engine = build_colour_engine(
        env, input_root=executor.input_root, output_root=executor.config["outputRoot"],
        art_url=comfy_url)
    for root in (executor.input_root, _local_directory(executor.config["outputRoot"])):
        if staging == root or staging in root.parents or root in staging.parents:
            raise ValueError("Mesh staging root must be disjoint from Comfy roots")
    delivery = env.get("KR_MESH_PRIVATE_DELIVERY_ROOT", "").strip() or None
    # Explicit private root only; operators must preflight the storage and ACL.
    if delivery is not None:
        from pathlib import Path
        configured = Path(delivery)
        if not configured.is_absolute():
            raise ValueError("Expected absolute private delivery root")
        delivery = configured.resolve(strict=True)
        for root in (staging, executor.input_root, _local_directory(executor.config["outputRoot"]),
                     _local_directory(env["KR_MESH_JOURNAL_ROOT"])):
            if delivery == root or delivery in root.parents or root in delivery.parents:
                raise ValueError("Private delivery root must be disjoint from mesh working roots")
        if not delivery.is_dir():
            raise ValueError("Private delivery root must exist")
    blender = env.get("KR_MESH_BLENDER_EXECUTABLE", "").strip()
    if blender and delivery is None:
        raise ValueError("Blender validation requires private delivery configuration")
    validator = BlenderMeshValidator(blender) if blender else None
    complete = env.get("KR_MESH_COMPLETION_ENABLED", "").strip() == "1"
    admission = env.get("KR_MESH_ADMISSION_ENABLED", "").strip() == "1"
    return MeshRecovery(executor, MeshTransport(base_url, token, agent_id), staging,
                        delivery, validator, complete_enabled=complete, admission_enabled=admission,
                        log=log)
