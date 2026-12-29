# Alexandria fixed update bridge (not enrolled)

The normal Reup preflight remains unchanged. `scripts/reup.ps1
-UpdateAlexandria` requests one fixed operation, only when a dedicated
`~/.ssh/reup-alexandria.conf` already exists. Add `-AlexandriaOnly` to skip
Ferngrotto and `-Preview` to make no SSH call, requests, or changes.

This change does not create an SSH account, configure a host, or install
adapters. Never run it against an ordinary SSH account. The eventual owner
enrollment must use the existing authorized Alexandria endpoint, pin the
known host key in its dedicated config, and force the minimal dedicated
identity to run the installed dispatcher with no arguments. The dedicated
client config must select only the verified host, port, account, key, and
known-hosts file. Deny forwarding, shell, PTY, login scripts and agent sharing
on the server. The client sends no remote command or stdin. A missing or
malformed receipt is not success and must not trigger an automatic retry.

## Unraid owner-side enrollment contract

- Install the dispatcher and the non-writeable root-owned paths under
  `/etc/alexandria-reup` only after the container identities are known. Use
  the existing owner-controlled startup configuration to preserve enrollment
  across reboot; nothing here edits the startup config. The root-owned
  `hostname` file must contain the exact enrolled hostname. SSH host key
  pinning is a separate mandatory check.
- The dispatcher requires Python 3, Docker, and a local lock. Its two
  compile-time site IDs are the only accepted destinations. It independently
  checks canonical main against a successful main publisher, resolves that
  exact published tag to a validated OCI revision and immutable digest, and
  refuses to update when publishing or host identity cannot be verified.
- Install precisely two local root-owned, non-group/other-writable executables,
  `kind-robots-adapter` and `rainbow-butterflies-adapter`. Neither is supplied
  or guessed here. They are never selected via a request value. Local invocation
  contracts: `inspect` returns only a JSON object with exact `image` and
  `commit`; `apply <pinned-image> <commit>` uses the existing saved service
  template and waits for bounded health; `rollback <prior-image> <prior-commit>`
  restores only that template and image. They must not create a second
  competing updater, expose Docker/SSH secrets, or place child work outside
  the timeout process group. Root must validate the chosen implementation in
  an isolated fixture before enrollment.
- **Kind Robots:** keep the existing migration lock and isolated credential.
  Current upstream deployer may follow DockerMan's mutable template reference;
  do not treat an image environment override alone as an immutable adapter.
  An enrolled adapter must integrate the existing migration/recovery path
  with exact-image template replacement and coordinated locking. Do not
  rollback database migrations; compatibility gates still apply.
- **Rainbow Butterflies:** owner must confirm the existing saved template and
  exact scoped updater; keep its network, routing, SSO origin and session
  settings. Do not guess DockerMan name or rebuild from generic Docker args.
- Health receipts are closure evidence only after matching the exact public
  served commit. Kind Robots also checks database/schema health. Rainbow
  health is not an authenticated SSO smoke test. Recovery is attempted once
  to the captured digest; unverifiable recovery is reported, never retried
  automatically.

Local tests use mock publisher/image/adapter/health paths only. No live
installation, actual deployment, or rollback is performed by this PR.
