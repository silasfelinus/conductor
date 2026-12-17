# Slime City character dossiers

Silas, 2026-12-12 PT: "I want all slime city characters to be doctored up so
they are given really unique personalities and backstories, and perhaps we'll
be able to use that to upgrade the art".

## Where they live

The source of truth is kind_robots `utils/slimeCity/dossiers/` (one file per
crew, two mercenary files and `story.ts`). `slimeCityDossier(id)` looks one up
by card id. Story-only speakers use `story:<slug>` ids.

- 201 card characters: every card that is a creature or has a design-pass
  character name (`CLASH_EVOLUTIONS[id].base`).
- 22 story-only speakers from the campaign (Forewoman Rivet, the Drain Oracle,
  Calico Nine, Saint Kaboom, Auditor Prime Gilt and others).

Each dossier has a role, a personality, one voice line, three quirks, what
they want, a backstory, a stable `look` and three `scenes`, one per card
level. Card rules and flavor text are unchanged. The card inspector's WHO THEY
ARE view shows the dossier. `verifySlimeCityDossiers.test.ts` keeps coverage,
names and adult-only art wording honest.

## Art

`art/CHARACTER-DOSSIERS-ROUND-1.yaml` turns each card character into three
prompts (`look` + `scenes[level]`), 603 subjects with the live image each would
replace. Silas chose to repaint all 201 on 2026-12-12, so it is queued
with `auto_submit: true`. Keepers still need wiring into kind_robots
`utils/slimeCity/artManifest.ts`.

## Round 2: the 32 redo cells

Silas, 2026-12-17 PT: "Re-render the 32". Round 1 review judged 32 repaints
redo (childlike faces, lettered props, or the wrong concept). Their dossier
looks and scenes in kind_robots were rewritten so faces read adult and props
carry no lettering, and `art/CHARACTER-DOSSIERS-ROUND-2.yaml` re-renders those
32 cells with new seeds. The review sheets read both ledgers and skip renders
by asset and ArtImage id, so the round 2 images show up even though round 1
already judged the same slots.

## For the World explorer backfill

These dossiers are the write-ups to use when Slime City characters become Kind
Robots Character resources. Names match the level one card titles, and `look`
is ready to seed a Character's art prompt.
