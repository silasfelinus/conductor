# Mesh pilot: host readiness, not activation

Run relay_mesh_preflight.py from the existing relay service environment on
Ferngrotto before enabling mesh admission. It uses the configured roots and
actual local Blender/Comfy installation, but constructs proposed opt-in
configuration in memory only. No real token needed or printed; no claim,
prompt, API mutation, PM2 restart, GPU lease acquisition or file creation.

Required existing configuration: KR_HOLODECK_CHECKOUT, KR_MESH_INPUT_ROOT,
KR_MESH_OUTPUT_ROOT, KR_MESH_JOURNAL_ROOT, KR_MESH_STAGING_ROOT,
KR_MESH_PRIVATE_DELIVERY_ROOT, KR_MESH_BLENDER_EXECUTABLE, COMFY_URL and
KR_GPU_LEASE_FILE (same as existing relay when customized).
A successful host report checks graph schema and registered mv-turbo
checkpoint using a synthetic reference name, Blender version, configured
roots and absence of a durable reservation. It does not establish available
VRAM, actual generation, private storage write/readback, ACLs, API credentials,
server deployment or server-side mount equivalence. Check those separately.

The server needs the same logical private delivery root mounted at its own
absolute path; not the Windows path. Verify exclusive write/link/readback and
actual service identity permissions before enabling. Keep server
KR_MESH3D_QUEUE_ENABLED and KR_MESH3D_COMPLETION_ENABLED disabled until
deployment and configuration are explicitly authorized. Relay flags are
KR_MESH_RECOVERY_ENABLED=1, KR_MESH_COMPLETION_ENABLED=1 and
KR_MESH_ADMISSION_ENABLED=1; leave them off during this probe.

Pilot request after the actual gates pass: use existing authenticated
mesh-enqueue endpoint with stable requestKey holodeck:pilot:mushroom-throne:v1,
media mesh-3d, schemaVersion 1, profile mv-turbo, referenceArtImageId 290125,
seed 93723. Do not enqueue during preflight. Verify actual attempt, prompt,
staging, Blender, private delivery and server DONE receipts; catalog and room
placement are separate acceptance. No geometry or credentials in Git.


## Bounded pilot CLI

From Conductor, `python scripts/holodeck_mesh_pilot.py` prints the exact
request without networking or credentials. Once the local and server readiness
gates above pass, `python scripts/holodeck_mesh_pilot.py --submit` submits just
this one request via the existing API using the already configured KR_API_TOKEN.
A lost response is reconciled by rerunning the same command (same request key),
not inventing a new key or claim. `--status JOB_ID` inspects only this exact
pilot and checks for the expected server delivery receipt on DONE. No token,
raw server body or private path is printed. This does not enable flags, restart
services, approve the catalog or prove a physical playtest. The CLI uses the
current Kind Robots HTTPS origin; no redirect forwarding.

## Real host evidence (2026-12-17)

Ferngrotto validated all eleven mv-turbo node schemas individually after the
full registry timed out. Update Holodeck to include #130 before running this
preflight; it shares the executor's bounded targeted schema loader. The
interactive Windows session passed exclusive write, hard-link publication,
readback and cleanup twice at Alexandria's Tailscale SMB share. Canonical
storage is kindrobots/3d-assets, distinct from the mature-content directory.
The operator added a read-only /app/3d-assets bind to KindRobots and confirmed
the delivery-root variable and all twelve original kit model paths as the
container node user. This is real candidate delivery, not inference or catalog
approval. Relay service identity, actual byte readback and live pilot remain.
