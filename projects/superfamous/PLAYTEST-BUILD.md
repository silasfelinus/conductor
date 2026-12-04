# Superfamous: full build to human playtests

Owner direction, 2026-12-04 PT: build the game, not a sequence of design approvals. Reversible writing, numbers and artwork are editable; choose working defaults and refine from automated tests and subsequent playtest notes. This replaces the prototype-only production restriction. The full main-game standard remains the acceptance contract. No public release, deployment, spend or destructive changes are authorized here.

## Evidence baseline

- Kind Robots #6522: fixed seven-location v2 round engine, sealed allocation, capacity-two rewards, threat lifecycle, training, Last Call, deferred alignment. Green CI, merged; not yet used by Versus.
- #6527: 12 Unknown, 24 Patrol, 12 gadget draws and redemption, private previews. Green CI, merged; gadget active abilities, recruitment, signatures and villain resolution still incomplete.
- #6530: single-image title launcher, Versus/settings/achievement links, shared seven-stage tutorial, admin-only profile previews. Green CI, merged; achievements are still a preview.
- #6477 / #6498: old local CPU/pass-and-play engine and tabletop. Preserve version-one saves; do not call the new rules playable until v2 is the actual game.
- #6517: 13 existing front art bindings, private loader. Prototype kit ledger and art repair remain t-034; check actual job receipts, not submission counts.
- Catalogue has 48 draft identities and three signature tiers with two moral faces, not 288 implemented effects. Preserve owner-authored Zuzu, Agnes and Assembly pitches; other editable text follows the current character-first direction.

## Acceptance matrix

| Requirement | Current evidence/status | Existing owner tasks and finite next action |
|---|---|---|
| Title, Continue, settings, tutorial | Partial: launcher merged, achievement preview | t-022, t-027, t-019: real Continue/scrapbook/settings during play, accessible tutorial and actual navigation |
| Complete Standard match, all choices | Partial: v2 engine and three reward decks merged, legacy UI | t-003, t-004, t-005, t-008, t-011–015, t-033: resolve all reward grants, full signature/role effects, independent henchmen, villain finale, local CPU and pass-and-play using v2 |
| Character identity/evolution | Partial: catalogue and previews, generic v2 stats | t-011–012, t-032: 48 starting profiles and stat goals, 144 unique powers / 288 faces, 3/6 Rizz tiers, substantive evolving biographies, consent/eligibility |
| Legacy and async multiplayer | Missing from v2 | t-017–018: server-authoritative sealed commands, timers, reconnect, rematch/forfeit, independent longer run and multiple endings |
| Account save/resume and accessibility settings | Partial: v1 local saves, settings | t-019: versioned v2/Legacy saves, account-backed restore and reset confirmation, no predecessor mutation |
| Achievements, quests, scrapbook, replay | Partial: plan only | t-016, t-023: real 12+ awards, daily/weekly/evergreen, completed-run dossiers, multiple endings with art, replay hooks (seeded matches, alternate identities, collectibles) |
| Original art and icons | Partial: reused portraits and title receipts; new kit delivery incomplete | t-020–022, t-027, t-032, t-034: coherent editable visual style, delivered cards, board, roles, tokens, badge/icon and ending art with runtime bindings; no SVG/stock |
| Music and sound | Partial: settings/plan | t-022: actual rights-safe tracks, sound cues, gesture unlock, volume, mute, persistence |
| Full adversarial and device QA | Missing for v2 | t-006, t-007, t-009, t-010, t-024: seed replay, full rounds, all player counts, all endings, threats/powers, security, save/resume, phone/tablet/desktop, fix high defects |
| Graduation | Not ready | t-025: only after all required tasks complete, set playtest/normal, flag and close #6475; human playtest next |

## Build order

1. Integrate remaining v2 mechanics and playable reward handlers (t-003/004/033), with full roster and power content (t-011/012), villain/encounter/gadget effects (t-013/014) in parallel as safe. Keep mechanics typed and content editable. Seven locations; no separate Media Spotlight. Sign-based alignment, Rizz 3/6, no generic extra powers. For unresolved Legacy slot count use the three team slots and omit rival's partner initially; document this reversible default.
2. Wire v2 CPU/local table, finish psychic read, simulation, finale and full Standard game. Use t-010 as a non-human baseline check, not approval. 
3. Build server-authoritative asynchronous Versus, Legacy, versioned shared save, real settings, independent match/run state. 
4. Produce original artwork in scoped batches as content/layout settle; integrate receipt assets, never wait for subjective art acceptance. Finish audio, achievements/quests/scrapbook and cosmetic rewards.
5. Run full QA, repair, verify final acceptance matrix and graduate. No human gate for reversible development; do not prematurely close scope or relabel progress.

All unfinished milestones stay active. Historical directives remain in the roadmap/design archive, but this latest direction supersedes incompatible prototype-only/approval language. All existing task IDs retained.
