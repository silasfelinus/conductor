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

## t-004 — ArtJobs submit, retry, observe and approve card face/back with provenance

<!-- note:begin t-004 -->
Use existing queue with a stable request key and explicit queued/rendered/reviewed transitions. Need image preview, resubmission and all 78 faces + deck back.
2026-11-27 PT (direct Silas request, session claude/kind-robots-tarot-tufzz2): kind_robots#6003 adds TarotDesign/TarotArt (additive migration), five seeded designs per deck, sample generation (back + 2 majors + 2 minors), design approval, full-set generation, per-card revisions, default-art switching, approve/reject and back choice. Request key tarot-art:<id>; /api/tarot/art/sync reconciles by job id or key. Every composed prompt is tested against checkArtPromptContract. No art enqueued yet; done after merge, deploy and a verified first sample render.
2026-11-27 PT: merged in kind_robots#6003 (merge 311c4816; all 22 checks green on its head). Merged is not deployed. Remaining after deploy: in /admin/tarot generate one design sample set, confirm the ArtJobs render and link (Sync art), approve a design and verify a card variant at its final URL.
2026-11-28 PT: deployed and live (/play/tarot 200; /api/tarot/reader and /api/collectibles/tarot respond). Decks bootstrapped in production (3 decks x 78 cards, 5 seeded designs each). Checkpoint style test added on kind-robots: designs 16-19 (Z-Image, Flux 2, DreamShaper XL SDXL, Arthemy Western Illustrious). Samples queued for all 19 designs: 95 ArtJobs 77627-77721 (0 enqueue failures), each linked to its TarotArt row. Remaining: renders finish, /api/tarot/art/sync links them, Silas compares and approves a design per deck, then the full set.
2026-11-28 09:35 UTC: 75 of 95 samples rendered, 0 failed; all 15 krea2 designs (5 styles x 3 decks) are done and the checkpoint tests (designs 16-19) are still queued. Gilded Art Nouveau reads strongest in all three decks. One recurring flaw: Kind Robots and Zuzu backgrounds fill with crowds, traced to the seed recipe ending on each deck's plural style lead; kind_robots#6069 stages one named cast per face, makes SuperKate's figure explicitly adult, and upgrades untouched stored prompts via the admin bootstrap (edited prompts kept). After it deploys, run the bootstrap and re-sample one design to compare. Remaining: Silas approves a design per deck, then the full set.
2026-11-28 13:40 UTC: kind_robots#6069 deployed; the admin bootstrap moved all 234 untouched card prompts (78 per deck) to the one-cast recipe, none edited. Gilded Art Nouveau re-sampled for kind-robots and zuzu (SAMPLE art 96-105, so nothing auto-selects): the background crowds are gone on all 8 faces, and each card now shows one named character in open space. 86 of 105 sample rows rendered; checkpoint tests still mostly queued (1 of 20, a Z-Image back). Remaining: Silas approves a design per deck, then the full set.
2026-11-28 PT (Silas): Kind Robots approved in Storybook Watercolor (design 2); the Gilded set's 73 queued jobs were cancelled and the full watercolor set (78 faces + back, art 180-261) queued. SuperKate and Zuzu stay Gilded Art Nouveau with fixes (kind_robots#6111): SuperKate drawn short and zaftig (no SuperKate LoRA exists yet; one needs reference photos and an external training run), Zuzu as the koala ronin with his cast LoRA (#4593) on the Arthemy house lane. Remaining: approve a design per deck after the fixed samples, render each full set, select per-card defaults, review and approve cards.
2026-11-29 21:15 UTC: Kind Robots watercolor deck complete: all 78 faces approved and public, back chosen, live in /play/tarot (79 images serve 200 to anonymous requests; kind_robots#6136 publishes approved art, adds "Approve all art"). SuperKate retheme (Silas: "each picture should be her at a different age"): kind_robots#6159 gives every card a distinct age, 4 on the Fool to 84 on the World, suits Ace to King child to elder, body words only from 20 up; deployed, bootstrap upgraded 78 prompts, samples 282-286 approved by Silas ("Go ahead and render"), design 6 approved, full set queued (art 287-360) with the samples as defaults. Zuzu (design 20, Arthemy + LoRA #4593 + negative prompt): clothed and text-free now, but 2 of 4 faces drift to a human and one to a dog; needs a stronger koala hold before its full set. Remaining: SuperKate renders, sync and approve; Zuzu fix, set, approve.
2026-11-30 14:30 UTC: all three decks complete and approved, 78/78 each. SuperKate (design 6, ages theme): 11 suspect cards redone, 8 replaced, Tower reworded, Seven of Pentacles kept from the first redo per Silas. Zuzu (design 20, Arthemy + per-card cast LoRAs; kind_robots#6193 cast, #6203 anthro wording): full set rendered; the SDXL lane letters plates, so 46+3 faces were cleaned with a Kontext text-removal edit linked as new variants (originals kept), 3 refills chosen. Silas: "All approved"; approve-art run for superkate and zuzu. SuperKate and Zuzu decks are still private (isPublic false), so the reader does not show them to players yet.
<!-- note:end t-004 -->
