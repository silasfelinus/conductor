# Character Foundry: inventory without opening artwork

This is the read-only inventory slice of Holodeck t-176. Reuse
[the existing population plan](POPULATION-EXPANSION.md) for the cast,
priority and generation proposals; this does not open a second plan.

From the Conductor checkout on the authorized host, with Python 3.12+:

```powershell
py -3.12 scripts/foundry_inventory.py --checkpoints <known-checkpoint-directory>
```

The command walks only the supplied checkpoint directory, skips linked
subtrees, and reads filename and size metadata only. Inspect its output
locally. Do not check host-specific exports into Git. Presence on disk
does not show that ComfyUI registered, licensed, or successfully loaded a model.

Optional `--ledger <local-json-file>` checks a neutral evidence ledger. Keep
the private mapping from neutral handles to real people, animals, visual
references and asset IDs in already-authorized private storage. Do not put
its mapping, names, reference links, machine paths or source files in Git.

```json
[
  {
    "id": "pet-01",
    "reference": "canonical-private",
    "model": "local-glb",
    "rig": "verified",
    "authorization": "absent",
    "runtime_evidence": "fixture",
    "rights": "owner"
  }
]
```

This is an example, not a statement about a household pet. The fields
are independent: an approved reference is not a generated model; a
GLB is not evidence of usable articulation; a rig tested in a fixture
is not a deployment or permission grant. Record an actual entry when
each proof exists; use unknown/none if it does not. A neutral ID labels
the evidence, not the actual catalog record.

## First verification (2026-12-29 Pacific)

The explicit local checkpoint subtree contained 59 weight files by
extension and filesystem metadata, including the two 3D candidates
`hunyuan_3d_v2.1.safetensors` (7,365,943,290 bytes) and
`hunyuan3d-dit-v2-mv-turbo.safetensors` (4,930,777,530 bytes).
The RTX 3060 reported 12,288 MiB total and 9,449 MiB free, and the
checkpoint drive had about 76 GiB free. These are point-in-time
measurements, not GPU reservation or performance promises.

Still open: external model paths/loaded workflows, exact private
reference-to-asset and rig receipts, license and runtime authorization
audits, current priced provider verification, and representative
asset reuse tests. Nobody loaded a checkpoint, opened an image,
submitted generation, spent credits, granted access, or deployed.
