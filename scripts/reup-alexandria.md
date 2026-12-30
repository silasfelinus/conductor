# Reup: Ferngrotto plus Alexandria version checks

`scripts/reup.ps1` still refreshes Ferngrotto checkouts and starts Holodeck
through its regular launcher. It leaves the running relay alone unless the
existing idle-restart switch is explicitly supplied. Before those operations,
it now checks Kind Robots and Rainbow Butterflies independently. A stale,
unpublished, or unverified site is reported by name and makes the run
incomplete without preventing Ferngrotto maintenance.

On Ferngrotto, read-only verification uses anonymous public GitHub metadata,
the sites' fixed public version/health endpoints, and successful **main**
image publishing workflows. It does not require GitHub CLI or login. If
publishing metadata is unavailable or rate-limited, the health result still
prints and the site is marked unverified. It ignores no-push PR runs. It verifies
the full served commit against the main publisher and Git main; it does not
use a mutable tag as evidence of a completed rollout. These are public service
checks, not Docker digest or a live login check.

`./scripts/reup.ps1 -Preview -AlexandriaOnly` is offline and lists both checks.
`./scripts/reup.ps1 -AlexandriaOnly` checks the two sites without touching local
checkouts or PM2. `./scripts/reup.ps1 -SkipAlexandria` explicitly requests the
old Ferngrotto-only scope.

## What is not wired

No approved Ferngrotto-to-Alexandria deployment entry point is recorded in the
checked-in configuration. Reup does not send a deployment request, provision
credentials, or run SSH, Docker, database migrations, or remote shell code.
It cannot make a stale site update.

- **Kind Robots:** Alexandria's installed Unraid User Scripts schedule remains
  the single update owner. Run the existing
  `/bin/bash /mnt/user/appdata/kind_robots/scripts/unraid-user-script.sh` from
  the Alexandria host when an immediate guarded check is needed. See Kind
  Robots' `docs/runbooks/unraid-auto-deploy.md` for the isolated migration,
  DockerMan health/recovery, and locking details. Do not use Force Update.
- **Rainbow Butterflies:** trusted docs describe its saved Unraid/Traefik
  template and the main GHCR publisher, but do not identify the exact installed
  template/updater or an approved remote trigger. Confirm that template and
  enroll a narrowly scoped host-owned action before automating it. The owner
  procedure is in `projects/rainbow-butterflies/READINESS-2026-12-10.md`;
  preserve the current template, sessions, and origin, and retain the previous
  immutable image for rollback.

No automatic trigger should be added until the owner can approve a narrowly
scoped mechanism that reuses those update paths and returns independently
verifiable receipts for both sites.
