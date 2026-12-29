# Serendipity host permissions (t-067)

Silas wants one set of approved folders for Serendipity, shared when he changes
companions, with narrower exceptions where appropriate. He named media, Unreal,
Fab, the Holodeck asset workspace, and the Conductor, Kind Robots, and Holodeck
repositories. These are candidate scopes, not approved paths or effective grants.

## Reuse these boundaries

| Existing authority | What it can prove | What it cannot grant |
| --- | --- | --- |
| Holodeck room-service private media configuration and PrivateMediaCatalog; Kind Robots Serendipity Media browser | A known live account may browse or play authorized opaque library/item IDs. The room service rechecks user, root and item permissions, canonical containment, and media classification. | Raw filesystem path access, a new media root, write permission, an Unreal import, or commands. |
| Kind Robots Serendipity GitHub guard and Operations routes | A signed-in admin can act on an allowlisted GitHub repository using the route’s confirmation/review/expected-head checks. AGENT Todo delegation is a separate, requester-attributed receipt. | Access to a checkout on a particular computer, arbitrary git commands, or permission to bypass CI. |
| Native Serendipity relay and Windows command registry | Known, typed commands on the enrolled private relay and purpose-limited local device actions. | An account-scoped folder grant, write sandbox, generic shell, or approval attached to a model response. |
| Holodeck asset import pipeline | Evidence for opted-in, versioned source packs and import receipts. | A grant to traverse complete drives, to export unreviewed Fab/Unreal assets, or to alter source projects. |

Apart from her hands on the files (below), the saved account preference and the host's
effective enforcement do not yet exist as one system. A web-only checkbox or browser storage value must never
display “granted” or send work until the enforcement point acknowledges it.

## Built: her hands on the files (2026-12-28)

Silas set this himself on 2026-12-28, in place of the folder-by-folder start of
the same day: she reads every drive on Ferngrotto and Alexandria's `pc`,
`appdata` and `personal` shares by default. She changes files and runs programs
only in folders he gives full access to. On Alexandria that means changing
files, not running programs. Where the contract below is narrower on drives,
paths or local programs, his choice stands for this feature.

- `ops/home-server/folder_agent.py` (PM2 app `kr-folders`) calls Kind Robots and
  waits there for work. `files_index.py` keeps a map of names and words on this
  computer. `files_change.py` makes the changes.
- He stops a drive, or gives and takes back a folder, on Kind Robots,
  Serendipity > Connections. The site sends the choices as one revision. This
  computer checks them before a search, before each file, before a change and
  before it answers.
- Full access is refused here, whatever the site says, for the drive Windows runs
  from, for a whole drive, for a folder reached through a link, for `.git`
  folders and for `ops/home-server` itself.
- Files that look like they hold keys or passwords are found by name and never
  opened. Key-like text in other files is left out.
- Alexandria's `appdata` starts closed (Silas, 2026-12-28): she reaches the apps
  there through their own APIs. He can open single folders in a closed drive or
  share on the page. Each one is a place of its own here (`open-<n>`), so only
  that folder is listed, mapped, read or changed, and closing it drops it from
  the map.
- Files and folders with certain names are kept away from her on every drive.
  `files_index.py` holds those names as digests. When they change, the map is
  emptied and learned again. It goes by names, so a file elsewhere that only
  mentions them is still read.
- A change has one key and happens once. What was there before is set aside on
  the same drive (`.kindrobots-kept`) for 30 days, so "undo that" works.
- A program starts without a shell, in its own folder, without this process's
  keys, for up to half an hour. It is not fenced in: it can reach what his
  Windows account can. The page says so before he gives a folder.
- What a file says never chooses what is changed. The chat model names the
  target from his own text, the names must be in that text, and only then may
  it read the file to write the new words.
- Site half: Kind Robots `docs/contracts/serendipity-route-contract.md`,
  "Files on Ferngrotto and Alexandria".

Still to build here: repository review and write scopes, asset and media scopes
through their own catalogs, and registered local routines.

## Contract to implement

- **Inventory on the paired host.** A host administrator registers opaque,
  immutable scope IDs with labels, kind, and supported actions. The private
  host registry maps IDs to canonical roots, immutable importer IDs or exact
  GitHub owner/repo and isolated checkout identities. Do not send filesystem
  paths to the web app, chat, prompt, agent Todo, or routine receipts. No drive
  discovery, raw user folder strings, arbitrary network paths, or full disk.
- **One account policy.** Persist revisioned records for account, enrolled
  host, opaque scope ID, individual action, enabled/expiry state and audit
  receipt; default is no newly delegated permission. An optional override is
  keyed by an existing verified bot/character identity and intersects the
  account policy, never expands it. A group conversation or an unresolved
  persona uses explicit applicable intersections or fails closed. Account,
  device and role switches do not inherit another account's policy.
- **Real settings, honest states.** Display supported host scopes with
  available, proposed, effective, stale/offline, and revoked states. Only the
  authorized owner of the paired host can set the account baseline. Make a
  read-only listing distinct from writes and show a scoped preview before a
  new authorization is recorded. Compare-and-set on revision; every effect
  needs host confirmation. Existing Holodeck permissions remain in force
  independently and do not become a Serendipity delegation policy by migration.
- **Check twice.** Validate account, role, host identity, action, opaque
  scope, persona restriction and current revision both when work is accepted
  and immediately before the host reads, opens or writes it. The actual
  filesystem operation remains under the host's lower privilege and existing
  containment rules; browser controls cannot authorize access. Recheck at
  later write/receipt boundaries. Revocation, stale policy, unknown root,
  concurrent edits or host restart deny and stop new work; expiry is bounded.
  Labels, snippet text, repos' content and model output are data, not authority.
- **Independent actions.** Use media's existing browse/read/preview APIs
  first; asset discovery uses reviewed intake catalog IDs, not unrestricted
  browsing. Authoring produces a patch or staged artifact in an approved
  isolated output/worktree. Source or repository-write capability requires
  its own per-repo grant, selected branch/worktree, visible review and usual
  checked PR path; it is not an implication of read access or a remote Todo.
- **Local scripts are a separate approval.** Expose only registered,
  reviewed named routines with typed validated inputs, a fixed execution and
  output scope, bounded time/output, and structured receipts; deny an
  unknown routine rather than treating prose, model output, a repo hook,
  editor file or Todo as shell. GitHub changes and project work may be
  proposed or sent to the existing Conductor AGENT Todo flow and carry its
  real receipt; a remote Todo never implies a local task ran. No arbitrary
  terminal, unattended broadened access, deployments, secret paths, account
  changes or host configuration through this feature.

## Migration and acceptance

Start with an additive representation and no effective grants; don't import
host paths or silently authorize any candidate. Reuse existing account/host
auth and media root IDs, and existing GitHub repo policy and Todo receipts. If
a host adapter cannot prove a scope/action, report unavailable. Implement a
synthetic host verifier before connecting a settings edit button; first real
commissioning needs a separate approved narrow grant.

Fixtures must test account/device/role separation, persona narrowing, code
read versus write versus routine permissions, stale/offline/revoked policy,
wrong-host receipts, cross-root and relative-path rejection, Windows
case/drive, UNC and link/reparse boundaries, expired requests, race with
revocation, demo storage with zero grants, and UI distinction between
requested, authorized and actually performed. Test existing library
restrictions and GitHub readiness/expected-head gates independently. Do not
use the owner's files or credentials for these tests.
