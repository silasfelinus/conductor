# Bespoke Abode Request Desk: how requests reach the roadmap

Silas, 2026-11-29 PT: "Admin and superkate should get a special screen option that lets us request
more features and items, they will get auto added to roadmap."

## Where requests come from

The Request Desk lives in the game (admins) and at `/abode-desk` (the Projects tab "Abode Requests",
shown to superkate and admins). Both post to kind_robots `POST /api/bespoke-abode/requests`, which is
gated server-side to admins and the superkate account. Each request becomes a Kind Robots `Todo`:

- `category: AGENT`, filed under the worker account (`BETA_ADMIN_USER_ID`), linked to the
  `bespoke-abode` Project row;
- title `[Bespoke Abode request] [<kind>] <title>`, where kind is `item`, `feature`, `theme` or `bug`;
- description with `Requested by: <username> (#id)`, optional `Style:`, the details, and a closing
  instruction line for Conductor.

`scripts/fetch_todos.py` returns these with every other open Todo, so the next worker sees them
before roadmap pickup.

## What a worker does with one

1. **Item request** (`[item]`): append a subject to `art/ITEM-REQUESTS.yaml` in the same shape as
   the catalog ledgers: `key` (`<theme prefix>-<slug>`), `keep_lane`, `asset: items/<key>`,
   `lane`, `entity`, `title`, `size`, `seed`, `prompt_prose` (at least 15 words of its own, a plain
   dyeable main colour) and `abode` metadata (`title`, `theme`, `category`, `mount`, `footprint`,
   `symmetric`, `glows`, `surface`). The ledger is `auto_submit: true`, so merging queues the render.
   Then append a line `Ledger: <key>` to the Todo's description.
2. **Feature, style or fix request** (`[feature]`, `[theme]`, `[bug]`): add a finite task to
   `roadmap.yaml` (next free `t-` id, the requester and their words in the note, `status: ready`
   unless it depends on unfinished work). A whole new style is one task covering its theme entry,
   textures and item round. Then append `Roadmap: <task id>` to the Todo's description.
3. Leave the Todo `OPEN` while the work is pending; the desk shows it as "on roadmap". Mark it `DONE`
   when the item ships or the task completes; the desk shows "shipped".

A request that is unsafe, out of scope or a duplicate is answered by appending a short `Note:` line
and archiving the Todo, never by deleting it.

## After renders land

`python scripts/export_bespoke_abode_art.py projects/bespoke-abode/art/*.yaml --kind-robots
../kind_robots --manifest` cuts out the new renders, writes them under kind_robots
`public/bespoke-abode/` and regenerates `utils/bespokeAbode/catalogManifest.ts`, so the piece appears
in the game's catalog in the next kind_robots PR.
