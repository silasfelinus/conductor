# tarot-studio — task history archive

Full `note:` prose for completed tarot-studio tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Write architecture and printing design brief, reusing Kind Oracle

<!-- note:begin t-001 -->
Document restored engine, canonical 78-card identities, project-specific art, print provider choices, data ownership and release gates.

Architecture and supplier-neutral printing plan is implemented in worker/tarot-studio-t-001-20261120-6c4d; artwork and commerce gates remain explicit.

2026-11-20 PT Reviewer: design brief merged via #7670 (squash 9aec836); reversible docs,
CI green. Kaizen -> t-010.
<!-- note:end t-001 -->

## t-003 — Ship private admin Tarot Studio with durable multi-deck/card editing and filters

<!-- note:begin t-003 -->
Kind Robots /admin/tarot plus ADMIN nav, persistent additive data model and 78-card seed per deck, prompt/checkpoint/LoRA editing, safe admin auth and tests. Keep all private.

Kind Robots worker/tarot-studio-t-003-20261120-6c4d includes persistent 78-card multi-deck admin studio, additive migration, protected APIs and catalog tests; real ArtJob submission is next task t-004.

pr-medic 2026-11-20: fixed red CI (Prettier-split inline handler broke template
compile/build, missing prisma generate output, duplicate admin tab icon) and
kind_robots#5433 merged green. Additive-only migration audited (CREATE TABLE x2, ADD
CONSTRAINT); production deploy follows the normal migration process.
<!-- note:end t-003 -->

## t-010 — Add a contract test that every Kind Robots tarot card oracleId resolves to a canonical Kind Oracle spec identity

<!-- note:begin t-010 -->
Reviewer kaizen from t-001 (#7670): enforce the DESIGN-BRIEF data-ownership boundary so all 78 seeded cards keep canonical Kind Oracle ids (Wands->Sparks, Cups->Currents, Swords->Breezes, Pentacles->Cogs, court ranks mapped) and art records never fork reading identity.
2026-11-25 PT: verifyTarotStudio now asserts all 78 catalog oracleIds equal the canonical Kind Oracle set from projects/kind-oracle/docs/spec.md (majors by ordinal; Wands/Cups/Swords/Pentacles -> Sparks/Currents/Breezes/Cogs; Page/Knight/Queen/King -> Apprentice/Wanderer/Keeper/Elder) and every seeded deck keeps each card's id; wired into contract-tests.yml (it never ran in CI before). Merged kind_robots#5879 green.
<!-- note:end t-010 -->

## t-011 — Public Kind Tarot reader in Projects: automatic readings, horoscope tracking and natal chart analysis

<!-- note:begin t-011 -->
Silas, 2026-11-27 PT: one front-end page in Projects with an admin-visible link to the studio; a reader that does multiple automatic reads; horoscope tracking including sun, moon and ascendant from birth time; in-depth chart analysis; multiple front and back designs. Shipped in kind_robots#6003 as /play/tarot (Projects tab tarot): three daily spreads from the full 78-card Kind Oracle (authored content for all cards), browser-local birth profiles, astronomy-engine natal chart with Placidus houses, aspects, balance, wheel, daily transit horoscope, weekly Moon ingresses and birth cards. Visitors only ever see APPROVED art from decks marked public (Kind Robots by default; SuperKate stays private).
2026-11-27 PT: merged in kind_robots#6003 (merge 311c4816; all 22 checks green on its head). Merged is not deployed. Remaining after deploy: load /play/tarot on kindrobots.org at 390/768/1440, confirm the Projects tab entry and liveUrl, and that visitors see only approved art.
2026-11-28 PT verified on production: https://kindrobots.org/play/tarot returns 200 at 390/768/1440, all six tabs (Readings, Horoscope, Chart, Deck, Collection, Circle) render with no page errors or horizontal overflow, settings persist across reload, the reader serves no unapproved art (public reader API returns only APPROVED art; none approved yet), and the Project row has liveUrl /play/tarot, channel projects, tab tarot. The slug-as-title presentation fix is in kind_robots#6062.
<!-- note:end t-011 -->

## t-002 — Optional owner direction on stylistic themes and release plan

<!-- note:begin t-002 -->
FOR SILAS: Development continues. Confirm or adjust design as desired; printing, checkout and product publication are separately gated.

Gate re-triage 2026-11-20 PT (reviewer session 2026-11-20T1800Z-reviewer-q72wqt): still a genuine soft creative-approval gate. It asks for Silas's optional stylistic/release direction. No CONTROL.md note or notes_from_silas answers it, no task depends on it, and t-004/t-010 stay claimable. There is no written agent recommendation, so the 7-day adoption rule doesn't apply. Stamped gate_rechecked.

2026-11-28 PT: answered (notes_from_silas). Styles: Kind Robots in Storybook Watercolor (approved), SuperKate and
Zuzu in Gilded Art Nouveau with SuperKate's shape and Zuzu's in-world cast LoRA fixed. Release plan: a playable
digital experience ready for human playtests; print and the giftshop are off this roadmap.
<!-- note:end t-002 -->

## t-017 — Audit Kind Tarot against the main-game standard and record Met/Partial/Missing with owners

<!-- note:begin t-017 -->
One acceptance table (projects/tarot-studio/docs/ACCEPTANCE.md) auditing each docs/agents/main-game-standard.md row against main and production evidence: title/landing, settings, account-backed saves, 12 achievements, scrapbook, endings (adapt: completed readings and chart milestones), customizable characters (birth profiles), replay hooks (daily reading, packs, streaks), art-first single-screen console, original generated art AND icons (replace emoji/glyph stand-ins such as the ✦ and ☽ marks), sound and music, complete testing. Each Partial/Missing row names its owning task (t-004, t-012..t-016, t-018, t-019) or adds one finite task. Not a second task ledger.
2026-11-29 UTC: audit written at projects/tarot-studio/docs/ACCEPTANCE.md. Met: settings, characters (birth profiles + reader choice), replay hooks, sound. Adapted: endings (spreads x readers x cards; reader portraits). Partial: landing art, saves (account push blocked by a writeLocal recursion until kind_robots#6124), achievement badge receipts, scrapbook (no reading journal), console art, testing. Missing: original art and icons (placeholder faces; glyph/emoji stand-ins listed). Owners: t-004, t-018, t-019, new t-021, t-009; signed-in/device observations transfer to the t-020 playtest.
<!-- note:end t-017 -->

## t-021 — Reading journal: keep finished readings in the scrapbook

<!-- note:begin t-021 -->
From the t-017 audit (main-game standard row 5: a page for each finished run). Save each reading the player keeps (spread, cards and orientations, reader, profile, date and the full text) to a journal in the scrapbook, newest first, with a found count, browsable and removable, versioned in the account save (kind-tarot slug) with the local fallback, capped in size. Test save, reload, account round trip in unit tests, and the cap.
2026-11-29 02:20 UTC: kind_robots#6129 merged and verified on production at 1440 and 390: "Keep in journal" saves a Sprocket reading, the Journal tab shows it in Sprocket's voice after switching to the Kind Oracle, it survives a reload, and removal works; no page errors, no horizontal overflow. Unit tests cover exact replay, untrusted input, the 40-entry cap and the account save budget.
<!-- note:end t-021 -->
