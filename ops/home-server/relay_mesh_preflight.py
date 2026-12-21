"""Read-only host readiness checks for the existing Holodeck mesh relay.

Never starts a prompt, acquires a GPU lease, changes PM2, writes configuration,
calls the KR API, or enables admission. A successful result is host readiness,
not proof of server deployment, shared storage ACLs or generation.
"""
import json
import os
import re
import subprocess
from pathlib import Path

from gpu_lease import GpuLease
from relay_mesh_executor import CHILD_ENV
from relay_subprocess import background_creation_flags
from relay_mesh_recovery import build_mesh_recovery

# The same graph builder as actual submission, queried using loopback GET only.
# Use a synthetic input name solely for schema validation; do not read/upload
# a real image or disclose registered filenames. The actual image list is not
# a readiness prerequisite.
NODE_PROBE = """
import { buildHunyuanPrompt, loadHunyuanSchema } from './tools/hunyuan-workflow.mjs'
const origin = new URL(process.argv[1])
if (origin.protocol !== 'http:' || !['127.0.0.1','[::1]','localhost'].includes(origin.hostname) ||
    origin.username || origin.password || origin.pathname !== '/' || origin.search || origin.hash)
  throw Error('Invalid Comfy origin')
const info = await loadHunyuanSchema('mv-turbo', async (path, body, timeout) => {
  const r = await fetch(origin.origin + path, {redirect:'error', signal:AbortSignal.timeout(timeout)})
  if (!r.ok) throw Error('Comfy schema unavailable')
  return r.json()
})
const spec = info.LoadImage?.input?.required?.image
if (!Array.isArray(spec)) throw Error('Missing image schema')
const image = 'holodeck-preflight.png'
if (Array.isArray(spec[0])) spec[0] = [image]
else if (spec[0] === 'COMBO') spec[1] = {...spec[1], options:[image]}
else throw Error('Unsupported image schema')
const plan = buildHunyuanPrompt({profile:'mv-turbo', reference:image,
  jobId:'holodeck-preflight', seed:93723}, info)
process.stdout.write(JSON.stringify({profile:plan.profile, nodes:Object.keys(plan.prompt).length}))
"""


def preflight(env=None, *, run=subprocess.run, build=build_mesh_recovery):
    env = dict(os.environ if env is None else env)
    checks = {}
    # Exercise the full proposed configuration without changing live flags.
    proposed = {**env, "KR_MESH_RECOVERY_ENABLED": "1",
                "KR_MESH_COMPLETION_ENABLED": "1", "KR_MESH_ADMISSION_ENABLED": "1"}
    agent = env.get("KR_RELAY_AGENT_ID") or env.get("AGENT_ID") or "mesh-preflight"
    # The transport is constructed but never called. No credential required for
    # local checks; report authentication as unverified rather than reading it.
    try:
        recovery = build(base_url=env.get("KR_BASE_URL", "https://kindrobots.org"),
                         token="local-preflight-unused", agent_id=agent,
                         comfy_url=env.get("COMFY_URL", "http://127.0.0.1:8188"), env=proposed)
        if recovery is None or not recovery.admission_enabled:
            raise ValueError("Configuration incomplete")
        checks["configuration"] = {"ok": True}
    except Exception as exc:
        checks["configuration"] = {"ok": False, "errorType": type(exc).__name__,
                                   **({"setting": exc.setting} if hasattr(exc, "setting") else {})}
        return {"schemaVersion": 1, "hostReady": False, "checks": checks,
                "serverVerified": False, "storageAclVerified": False, "admissionChanged": False}
    child_env = {k: v for k, v in env.items() if k.upper() in CHILD_ENV}
    try:
        result = run([str(recovery.validator.executable), "--version"],
                     cwd=recovery.executor.checkout, env=child_env, timeout=20, check=False,
                     shell=False, capture_output=True, text=True, encoding="utf-8", errors="replace",
                     creationflags=background_creation_flags())
        match = re.search(r"(?m)^Blender ([0-9.]+)\b", result.stdout)
        if result.returncode != 0 or not match:
            raise ValueError("Blender version unavailable")
        checks["blender"] = {"ok": True, "version": match.group(1)}
    except Exception as exc:
        checks["blender"] = {"ok": False, "errorType": type(exc).__name__}
    try:
        result = run([recovery.executor.node, "--input-type=module", "-e", NODE_PROBE,
                      recovery.executor.config["comfyUrl"]],
                     cwd=recovery.executor.checkout, env=child_env, timeout=65, check=False,
                     shell=False, capture_output=True, text=True, encoding="utf-8", errors="replace",
                     creationflags=background_creation_flags())
        if result.returncode != 0:
            raise ValueError("Comfy schema check failed")
        report = json.loads(result.stdout)
        if report.get("profile") != "mv-turbo" or type(report.get("nodes")) is not int or report["nodes"] < 1:
            raise ValueError("Invalid graph result")
        checks["comfySchema"] = {"ok": True, **report}
    except Exception as exc:
        checks["comfySchema"] = {"ok": False, "errorType": type(exc).__name__}
    try:
        # Do not acquire or clear the OS lock. This only detects a durable guard.
        lease = GpuLease("mesh-preflight", path=env.get("KR_GPU_LEASE_FILE") or None)
        reserved = lease.mesh_reservation() is not None
        checks["reservation"] = {"ok": not reserved, "present": reserved}
    except Exception as exc:
        checks["reservation"] = {"ok": False, "errorType": type(exc).__name__}
    return {"schemaVersion": 1, "hostReady": all(row["ok"] for row in checks.values()),
            "checks": checks, "serverVerified": False, "storageAclVerified": False,
            "admissionChanged": False}


if __name__ == "__main__":
    report = preflight()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["hostReady"] else 1)
