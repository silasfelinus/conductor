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
replace. It is a draft with `auto_submit` set to false; nothing is queued until
Silas chooses which characters to repaint. Likely first picks are the paintings
that already drift from their character between levels.

## For the World explorer backfill

These dossiers are the write-ups to use when Slime City characters become Kind
Robots Character resources. Names match the level one card titles, and `look`
is ready to seed a Character's art prompt.
