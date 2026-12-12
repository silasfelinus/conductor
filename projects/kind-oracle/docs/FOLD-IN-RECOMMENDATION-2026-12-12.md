# Kind Oracle → Kind Tarot fold-in recommendation (kind-oracle/t-012)

Written 2026-12-12 (PT) against kind_robots `main` @ `0092c729`. Recommendation only: no task was
retired, no project status changed and no `/play/oracle` route was built. Folding is Silas's call
(t-006 note).

## What Kind Tarot already ships

- **Engine and content are this project's own.** `pages/play/tarot.vue` and
  `stores/tarotReaderStore.ts` / `components/tarot/tarot-spread-stage.vue` import
  `utils/oracle/*` (t-004 engine; t-005's 78 authored cards in `utils/oracle/content.ts`, with
  one/three/five spreads in `utils/oracle/spreads.ts` and pair texts in `reading.ts`).
- **Art.** Public decks served by `GET /api/tarot/reader` (approved art only); tarot-studio
  t-018 records full 78-card faces and backs for every public deck (kind_robots#6003, #6282).
- **Reader page.** `/play/tarot` has a spread picker, a CSS 3D flip reveal
  (`.tarot-flip`, `rotateY`), a reduced-motion setting (`tarot-calm`), keyboard-focusable
  panes, settings, audio, achievements, quests, journal and account saves.
- **Admin.** `/admin/tarot` is the Tarot Studio (tarot-studio t-003/t-004).
- **Tests.** `utils/scripts/verifyOracleEngine.test.ts`, `verifyTarotReader.test.ts` and
  `verifyTarotStudio.test.ts` run in `contract-tests.yml` (`test:tarot-reader`,
  `test:tarot-studio`); tarot-studio t-010 asserts every card's `oracleId` resolves to a Kind
  Oracle spec.
- **Acceptance.** tarot-studio t-009 (keyboard/screen-reader/mobile acceptance) and t-020
  (playtest handoff) are done; Kind Tarot is in playtest.

## Open Kind Oracle tasks vs. Kind Tarot

| Task | Status | Already satisfied by Kind Tarot? | Adds anything? |
| --- | --- | --- | --- |
| t-006 Generate 78 faces and a back | blocked | **Yes.** Unblock condition (a studio design approved) is met; every public deck has 78 faces and a back. | No. A parallel set would duplicate spend. |
| t-007 `/play/oracle` page with flip and spread picker | waiting | **Yes.** `/play/tarot` meets the note (store, flip, reduced motion, spreads, static art). | Only a second URL for the same reader. |
| t-008 Polish, a11y, acceptance with Silas | waiting | **Yes**, via tarot-studio t-009 and the t-020 playtest handoff. | No. |
| t-009 Admin-only interactive preview | ready | **Yes**, `/admin/tarot` studio plus the public reader. | No. |
| t-010 First playable content slice and art | ready | **Yes.** The full 78-card reader is far beyond a first slice. | No. |
| t-011 Polish, verify, request Play promotion | waiting | **Yes**, Kind Tarot is in playtest. | No. |

Nothing left on the Kind Oracle roadmap adds user-facing value that Kind Tarot does not already
provide. Building t-007/t-009/t-010 would make a second reader beside `/play/tarot`, which the
2026-12-02 site audit flagged.

## Recommendation

Fold Kind Oracle into Kind Tarot: treat Kind Oracle as the engine-and-content library behind
`/play/tarot` and close its remaining tasks as satisfied by tarot-studio (t-006 by t-018; t-007 by
t-011/t-024; t-008 and t-011 by t-009/t-020; t-009 by t-003; t-010 by t-011/t-018), preserving
their history, then mark the project finished or a member of tarot-studio per
[lifecycle rules](../../../docs/agents/picking-work.md). Optionally add a `/play/oracle` redirect to
`/play/tarot` if old links exist; none are known.

Until Silas decides, agents should not start t-009 or t-010: they would build a duplicate reader.
