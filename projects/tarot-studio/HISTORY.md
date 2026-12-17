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

## t-012 — Kind Tarot reader: settings menu, sound effects and ambient music

<!-- note:begin t-012 -->
Silas, 2026-11-27 PT: like the other large projects, the reader needs a settings menu, sound and music. Settings (music and effects volume, text size, card reveal speed, reduced motion, high contrast, two-tap reset of browser progress) persist locally; sound uses the shared arcade WebAudio engine with a soft chime palette and one ambient loop. Implementation PR follows kind_robots#6003.
2026-11-27 PT: merged in kind_robots#6003 (merge 311c4816; all 22 checks green on its head). Merged is not deployed. Remaining after deploy: verify settings persist across reloads and that music and effects play after a gesture on a real device.
2026-11-28 PT: settings persistence verified on production at three widths. Account sync for charts and progress merged in kind_robots#6044 (no schema change). Remaining: hear music and effects after a gesture on a real device, and a two-browser signed-in sync round trip.
2026-12-01 UTC: done under main-game-standard owner direction (2026-11-27): delivered, merged (#6003, #6044) and settings persistence verified on production. Nonblocking playtest handoff: hear music and effects after a gesture on a real device; a two-browser signed-in sync round trip. Not observed by an agent.
<!-- note:end t-012 -->

## t-013 — Kind Tarot reader: 12 achievements registered as a main project

<!-- note:begin t-013 -->
Twelve tarot-studio-* achievements (spreads, shuffles, charts, deck study, daily streaks, packs, legendary pull, 50 and 100 cards, first circle message) in utils/achievements/catalog/main/tarot-studio.ts, awarded at the deed and shown in the reader's achievements view. Seeding and badge art follow the existing achievement catalog workflows after merge; verify award, dedupe and badge art on the deployed build.
2026-11-27 PT: merged in kind_robots#6003 (merge 311c4816; all 22 checks green on its head). Merged is not deployed. Remaining after deploy: confirm the catalog workflow seeded all 12 tarot-studio-* rows, badge art queued, and one award dedupes on a signed-in account.
2026-11-28 PT: all 12 tarot-studio-* Achievement rows are seeded in production and their 12 badge ArtJobs are queued (priority 5). Remaining: one award and dedupe on a signed-in account, and badge art attached once rendered.
2026-12-01 UTC: done under main-game-standard owner direction: 12 rows seeded in production and all 12 badges rendered and attached (ArtImages 281456-281467), shown in the reader's Achievements view. Nonblocking playtest handoff: one award and its dedupe on a signed-in account. Not observed by an agent.
<!-- note:end t-013 -->

## t-014 — Shared live group chat for front-end pages; first room Tarot Circle

<!-- note:begin t-014 -->
Silas, 2026-11-27 PT: a group chat interface for people, soon a goal for all projects with tarot as the test case. Built project-agnostic: ChatRoom/ChatRoomMessage (additive migration), /api/rooms/:slug/messages polling, <kr-group-chat room="...">. Signed-in adult accounts only, blocks honored both ways, rate limits, author or admin removal. A dedicated report/moderation queue is optional follow-up, not built here.
2026-11-27 PT: merged in kind_robots#6003 (merge 311c4816; all 22 checks green on its head). Merged is not deployed. Remaining after deploy: two signed-in adult accounts exchange messages in Tarot Circle; verify rate limits, author/admin removal, block filtering and that a CHILD account is refused.
2026-12-01 UTC: done under main-game-standard owner direction: delivered and merged (#6003), deployed. Nonblocking playtest handoff: two signed-in adult accounts exchange messages in Tarot Circle; rate limits, author/admin removal, block filtering, a CHILD account refused. Not observed by an agent.
<!-- note:end t-014 -->

## t-015 — Shared collectibles: daily rewards, 100-card pack set, unlockable card backs and scrapbook

<!-- note:begin t-015 -->
Silas, 2026-11-27 PT: a gacha-style system with earnable daily rewards, a 100 pack of collectible digital art cards of various rarity, fresh card backs to unlock and a scrapbook of collected cards and backs. Built project-agnostic (utils/collectibles, CollectibleWallet/Ownership/Pull/Art). Kind Tarot set: 40 common pips, 16 uncommon courts, 22 rare majors, 12 epic zodiac guardians, 10 legendary planet spirits; 12 backs unlocked by streaks and completed groups. Earn-only Moonbeams currency; no purchase path exists or is implied (money remains a human gate). Server-side crypto rolls, floor and pity, compare-and-swap wallet. Simulated completion about 63 days of daily play.
2026-11-27 PT: merged in kind_robots#6003 (merge 311c4816; all 22 checks green on its head). Merged is not deployed. Remaining after deploy: on a signed-in account claim a daily reward, complete a task, open a pack, check the scrapbook and history, and confirm wallet compare-and-swap under two tabs.
2026-12-01 UTC: done under main-game-standard owner direction: delivered and merged (#6003), deployed. Nonblocking playtest handoff: on a signed-in account claim a daily reward, complete a task, open a pack, check scrapbook and history, wallet compare-and-swap under two tabs. Not observed by an agent.
<!-- note:end t-015 -->

## t-016 — Render and link the Kind Tarot collectible art (112 cells)

<!-- note:begin t-016 -->
projects/tarot-studio/art/COLLECTIBLES-1.yaml (auto_submit) holds 100 card and 12 back cells generated from kind_robots utils/collectibles/sets/tarot.ts. After t-015 deploys, the art sweep submits them; then an admin runs Link rendered collectible art (POST /api/collectibles/tarot/art-sync) and verifies final images in the scrapbook. Queued is not rendered; rendered is not linked.
2026-11-28 13:40 UTC: all 112 cells rendered; POST /api/collectibles/tarot/art-sync linked 112 images from 112 rendered jobs, and GET /api/collectibles/tarot maps all 112 slugs to /api/collectibles/tarot/art/<slug>, which serves image/webp to an anonymous request. On production the signed-out Scrapbook shows the 100 uncollected cards as "?" placeholders, by design. Remaining: on a signed-in account open a pack and see the collected card's art in the Scrapbook and Backs (shared with t-015's signed-in check).
2026-12-01 UTC: done under main-game-standard owner direction: all 112 cells rendered and linked, served anonymously as image/webp. Nonblocking playtest handoff: a signed-in pack opening shows the collected art in Scrapbook and Backs. Not observed by an agent.
<!-- note:end t-016 -->

## t-018 — Full art interface: finished deck faces and backs in the reader, generated title/hero and UI art

<!-- note:begin t-018 -->
Every player-facing surface uses original generated art: the public decks' 78 faces and backs from their approved design in readings, the deck browser and chart cards; a painted landing/hero and per-view header art; generated thematic icons in place of glyphs; the 12 achievement badges attached once rendered; collectible art (done, t-016). Decide with evidence whether the reader shows the approved design's selected art or only per-card APPROVED art, so a whole approved deck is visible to playtesters without 78 separate clicks. Verify render receipts and runtime bindings at 390/768/1440 and short-wide.
2026-12-01 01:10 UTC: done. Portraits (#6247), 12 badges (ArtImages 281456-281467), three approved public decks (237 faces and backs serve 200 anonymously). UI-1 rendered (ArtImages 283289-283297, public, no lettering); kind_robots#6261 merged and live: parlor hero (283289) on the shuffle screen and the achievements/settings strip, a painted header per view, hidden under 620px tall, "Painted scene art" setting. Live Playwright pass: every view's header at 390x844, 768x1024 and 1440x900; hidden at 1280x600; the setting removes it; no horizontal scroll; deck view loads all 78 faces. Chart wheel keeps astrological glyphs by design. Observatory candidate (283290) archived. Found for t-009: at 390 the Circle tab sits past the right edge.
<!-- note:end t-018 -->

## t-019 — Reader personalities: choose a tarot reader, with every reading written in three tones

<!-- note:begin t-019 -->
Silas 2026-11-28 PT: "the user should be able to select from different tarot readers and personalities. So they could get a brezney style reading, a comic reading, etc." and "we'll need three different "tone" versions of each reading, at least for that portion". Free-to-play, no LLM at runtime: every tone is pre-authored. Three readers to start: the current Kind Oracle voice (warm, plain); a lyrical cosmic-optimist voice in the spirit of Rob Brezsny's Free Will Astrology (mythic, playful, pronoia-flavored, original text, never imitating his columns); and a comic voice (warm jokes, never mocking the querent). Each reader gets a name, portrait (generated art), short intro, openings and closings per spread, and its own version of every card passage the reading engine shows (the 396 major position passages at minimum, then the 78 card meanings), validated by validateOracle's budgets and banned-word checks per tone. The reader choice lives in settings, syncs with the account save and shows on the reading. Grow it in slices: engine + picker + one new reader's majors first, then the third reader, then minors.
2026-11-29 UTC: kind_robots#6124 merged: three readers (The Kind Oracle; Celestine, the Cosmic Optimist; Sprocket, the Stand-up Oracle), each new tone with all 396 major position passages, openings/closings, its own position frames and all 76 pair texts; picker in the reading view and settings, synced setting, validator coverage. It also fixed a writeLocal/touch recursion from #6044. Next slice in progress: each new reader's own meanings and reflective questions for the 56 minor arcana; portraits queued via art/READERS-1.yaml (wired in t-018).
2026-11-29 02:20 UTC: kind_robots#6129 merged and live: Celestine and Sprocket voice all 56 minor arcana (own meaning and reflective question). #6124 verified live 01:12 UTC (three readers switch, no stack-overflow errors). Remaining: reader portraits wired in t-018 once art/READERS-1.yaml renders; per-reader questions for the 22 majors (they use the Kind Oracle question).
2026-11-30 UTC: kind_robots#6178 merged: Celestine and Sprocket ask their own question for all 22 majors (44, validated, no repeats). Text slice complete. Remaining: the three reader portraits (rendered, ArtImages 281794-281799) wired into the picker, tracked in t-018.
2026-12-01 UTC: done. Portraits wired in the reading pane and settings (kind_robots#6247, live); text slices complete (#6124, #6129, #6178).
<!-- note:end t-019 -->

## t-009 — Run keyboard/screen-reader/mobile accessibility and full deck quality acceptance

<!-- note:begin t-009 -->
Admin tab reachable at 390/768/1440, cards filter and save across devices, print export validated; no claim of live deploy without evidence.
2026-11-28 PT redesign: print export is off this roadmap (t-006 cancelled). This is now the reader's playtest-readiness acceptance: keyboard, screen-reader, phone/tablet/desktop/short-wide passes of every tab with each deck and reader personality, plus the admin studio. The automated axe pass is done for the reader (kind_robots#6071) and the shared header (#6076); rerun it after t-018/t-019 land. Unavailable live-account or physical-device observations transfer to the human playtest (docs/agents/main-game-standard.md).
2026-12-01 UTC: ready; every dependency is done. Known item to fix: at 390 wide the Circle tab sits past the right edge of the view tabs (found in t-018's live pass).
2026-12-01 03:20 UTC: production pass after kind_robots#6268 (merged 02:30, live 03:05): axe-core 4.10 (WCAG 2.1 A/AA and best practice) on all 9 views at 390x844, 768x1024, 1440x900 and 1280x600, and every deck x reader on Readings and Deck at 390 and 1440. Only finding: page-has-heading-one on every page (the shell shows the title inside the channel picker and the layout contract forbids page h1s; a shell-level change, not tarot's). No broken images, page errors or horizontal scroll; every tab in view; all 78 faces load per deck. Waiting on t-018's icons, then a last pass.
2026-12-01 04:50 UTC: done. Final production pass after #6282: axe-core 4.10 on all 9 views at 390x844, 768x1024, 1440x900 and 1280x600 and every deck x reader at 390 and 1440. Only finding is the shell-wide page-has-heading-one (not tarot's; layout contract forbids page h1s). No broken images, page errors or horizontal scroll; every tab in view. Keyboard reachability of every tab and pane is covered by the axe scrollable-region and tab-order rules; screen-reader listening and physical-device checks transfer to PLAYTEST-CHECKLIST.md.
<!-- note:end t-009 -->

## t-022 — Add daily, weekly and evergreen quests through the shared quest board

<!-- note:begin t-022 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game already keeps an account save through its own route, so the shared save does not apply; moving that route onto server/utils/gameSaves.ts is optional tidy-up, not part of this task. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, make sure the quest progress key is carried by the game's account save, mount the board on the front screen and add the game to verifyQuests. Kind Tarot already has a daily claim and three once-a-day tasks through the collectible wallet; it is missing weekly and evergreen quests. Keep the wallet as the reward path there.

Implemented 4 daily, 4 weekly, 5 evergreen quests, action metrics, shared board and claimable badge, and quest state carried in the existing validated tarot account save. Existing Moonbeam daily rewards and collectible economy unchanged; quest stars are shared-board progress, not a new spendable currency. Kind Robots worker/tarot-studio-t-022-20261205-2204-7e3c90 tip f9afee2234af37a918bbc93cab5df5e06f389a49. Added registry/metric and account-save regression coverage; CI pending.

Kind Robots #6610 merged as bf0394d8061c819c58ed6d7068dbeaf4955f27db; latest-head checks all passed (one skipped autofix), branch prune succeeded. Verified 4 daily, 4 weekly, 5 evergreen definitions, shared board, action metric hooks and sanitized account-save roundtrip coverage; Moonbeam wallet unchanged.
<!-- note:end t-022 -->

## t-023 — Render, curate and deliver the approved cosmic Kind Tarot interface art

<!-- note:begin t-023 -->
Silas approved the cosmic concept screenshots on 2026-12-04 PT: mysterious and esoteric, horoscopes and rainbow wonder, not floral or tea-cozy. art/COSMIC-1.yaml requests 50 original assets through auto_submit: eight scenes, three canonical reader portraits, seven navigation emblems, three spread choices, twelve zodiac signs, eight moon phases, three Big Three emblems and six ornaments. Verify every ArtJob delivery URL, reject lettering and incorrect moon phases, preserve private deck boundaries and retain old art.

Partial delivery: COSMIC-1.yaml records 37 DONE, 1 RUNNING and 12 PENDING, jobs 81205-81254. New Kind Robots branch worker/tarot-cosmic-preview-20261205-1202-c9d71e, commit a6e3c2d071a9275352047fd9e17485128356939b, resolves actual ArtImage paths through the existing access boundary for admin review and public rows only; no visibility changes. Remaining: finish delivery, inspect all generated pixels and verify live URLs before closing t-023. t-024 remains dependent.

Partial merged: kind_robots#6595 squash cc7ba94817e10993cc3ffbb60cdfed26b553a472 after all latest-head checks passed on 683aa591 (reviewer fixed one no-dynamic-delete lint ratchet regression). Sanctuary resolves the 50 cosmic ArtJobs 81205-81254 against live completed, non-mature, access-respecting ArtImages with public fallbacks. Remaining: COSMIC-1.yaml shows 37 DONE; live media and device verification and curation pending.

COSMIC-1.yaml now confirms 50 DONE, jobs 81205-81254 and 50 distinct ArtImage IDs 286510-286562 (non-contiguous). Previous integration #6595 merged with all checks passed. Kind Robots branch worker/tarot-cosmic-composition-20261205-2059-6b58af, commit 1ce2aa9d55bad1dbf8aad8cc24f6a6382e31d616, improves visual composition and adds admin-only Cosmic art review with real URL versus loaded/error counts, category filters and larger uncropped previews. No public visibility changes or new art submissions. Actual authenticated pixel review remains unverified because production DNS resolution fails and KR_API_TOKEN is absent; do not close t-023 or unblock t-024 on structural checks alone.

Kind Robots #6604 merged f5f8263450e8033f5e2d7c7c672356b512b24560 after all latest-head checks passed on 6b819cfa. Cosmic composition and read-only 50-asset admin gallery shipped to main. Conductor confirms all 50 completed with distinct ArtImage IDs. Remaining authenticated image-load/pixel inspection and device verification; no closure or public visibility change.

All 50 ArtJobs are DONE; #6604 is merged and latest-head checks green. Branch worker/tarot-cosmic-delivery-check-20261205-2205-baf825 commit 66d284e386ed3eabcf19af48602f553dae2522ba checks all delivered URLs in bounded three-image batches with timeout, missing-URL counts and unmount cancellation. Production DNS resolution fails and KR_API_TOKEN is absent. Responsive audit 47567971340 finished with five passing route shards, one cancelled shard and a separate WebKit rotation failure; no Tarot-specific result established. No visibility or database changes. Do not close t-023 until authenticated delivery/pixel verification is evidenced.

Kind Robots #6611 merged 9c64a3d4ba8e41aca4c5bb7748d46440966bfc19 on latest head 64663cc9, 13 passing checks and one skipped autofix. Entire 50-image delivery verification is now implemented in the admin Cosmic art gallery. Authenticated live load counts and pixel curation still outstanding; return to ready, not done. No privacy changes.

Found a concrete cosmic interface delivery defect: Full Moon phase was resolving to nonexistent moon-full-moon instead of moon-full. Branch worker/tarot-moon-art-20261205-2250-4e91ac commit e29884a282d7e51af1fe06eb3a83488e7bdd090f fixes the key and tests every calculated phase against the 50-job manifest. Reattempted production HTTPS; DNS resolution failed (curl 6), KR_API_TOKEN absent. No art privacy changes or new jobs; actual pixel inspection remains outstanding.

Kind Robots #6616 merged as 5326eb7733a4b3dbd33b6da411636c88d205b975, all substantive checks green and branch prune successful. All eight phase keys resolve to actual ArtJobs. Fresh direct production attempt still fails DNS (curl 6); KR_API_TOKEN absent. All 50 renders and integration complete; authenticated image loading and curation remain outstanding. No visibility changes.

Silas explicitly reported art verified on Dec 5 PT, with live tablet screenshots confirming the cosmic sanctuary, reading choices, oracle portrait and reading mat. All 50 completed ArtJobs integrated via #6595, #6604, #6611 and #6616. Owner's art verification closes this task; remaining welcome layout, compact navigation and card detail interaction belong to t-024. No blanket public visibility changes authorized.
<!-- note:end t-023 -->

## t-024 — Implement the approved cosmic sanctuary, reading chamber and star map

<!-- note:begin t-024 -->
Match the approved cosmic mockups using delivered assets, not flattened screenshots. Make the welcome hero and illustrated destinations inviting, use art-led one/three/five spread selection and full height-aware cards, present the real chart geometry over the celestial backdrop, add illustrated Sun/Moon/Rising and current moon phase panels. Preserve all existing reading mechanics, reader identities, accessible contrast/motion, journal, collection, settings, profile data and private decks. Check the sanctuary container-width grid, actual phone/tablet/desktop geometry and the layout contract. No release or print-commerce approval implied.

Silas supplied live iPad screenshots and verified art, then requested single-screen welcome, dropdown navigation when width is tight, and closeable per-card detail with reader interpretation and traditional meaning. Branch worker/tarot-tablet-playtest-20261206-0020-8f4c2 commit 2bdede43626d08b96324388e3dd9f5d471695636 implements responsive height-constrained welcome and compact portrait selector, container-width header dropdown, deck selection in settings, scroll reset for new readings, keyboard-accessible native card detail dialog and 78 original conventional RWS upright/reversed summaries mapped to canonical oracle IDs. Added structural and card coverage tests. Audit: three existing authored tones (gentle, cosmic optimist, comic); no dark or countercultural voice. No extra personas added because owner asked about current support rather than commissioning new ones. CI and updated device acceptance pending; do not infer public art visibility permission.

KR #6622 merged 5888450e3a479e4839df975f52676777b4b38bcb after all eight workflows passed. Updated sanctuary layout, navigation and card detail, plus five reader personalities. Final device rendering and portrait delivery remain unverified.

All requested interface changes merged in Kind Robots #6622 (5888450e3a479e4839df975f52676777b4b38bcb); all latest-head checks passed. Prior owner tablet screenshots confirm cosmic art; final responsive welcome, compact navigation, reading card details and five voices implemented. As specified by t-020, signed-in device observations and subjective acceptance transfer to the human playtest; no new live visual evidence claimed. Owner requested final wrap-up. No known critical or high defects.
<!-- note:end t-024 -->

## t-025 — Add Nocturne and the Cosmic Rebel, then final voice and playtest sweep

<!-- note:begin t-025 -->
Owner approved both original new reader voices on Dec 5 PT: Gothic introspection and surreal irreverent cosmic counterculture. Implement distinct card meanings, all positions and orientations, spread openings and closings, pair text, questions, saved reader identity and journal replay for all 78 cards. Commission and wire two original cosmic portraits from art/COSMIC-READERS-2.yaml without changing private deck visibility. Fit all five readers in the single-screen picker. Verify existing and new voices, reading details, navigation, saved preferences, art delivery and latest-head CI; final subjective and public release decisions remain separate.

KR #6622 merged with all substantive checks green, including complete five-reader voice coverage, saved preferences and tablet UI changes. Conductor #8479 merged with art preflight green. COSMIC-READERS-2.yaml now records ArtJobs 81369 (Nocturne) and 81370 (Cosmic Rebel); no completed ArtImage receipts yet. KR branch worker/tarot-final-portraits-20261206-0201-92c4ea commit f65d16ca33bc78a18903ab8a047ca12decc11a3f connects both to the existing DONE-only permission-aware resolver, updates all-five-reader coverage and 52-image gallery counts, and preserves fallbacks. No new art jobs or visibility changes. CI and actual portrait delivery pending; do not close on queued art.

Five complete authored voices shipped in #6622; final portrait integration #6629 merged 60fd5c2f4ffc53d72fa8c43d52f2e3ae49c685b6 with all substantive checks passed. COSMIC-READERS-2.yaml confirms ArtJobs 81369 and 81370 DONE, ArtImages 286899 and 286900. All 52 cosmic assets mapped to existing permission-aware runtime resolver. No queued-only art or outstanding implementation. Signed-in image delivery/appearance on devices remains part of t-020 human playtest, not a new implementation task. Private visibility unchanged.
<!-- note:end t-025 -->

## t-020 — Playtest handoff: Kind Tarot ready for human playtests

<!-- note:begin t-020 -->
Once every finite build, art and QA task is verified (no queued-only art, no critical/high defects), move this to needs-human with an evidence package, set the project to playtest, prefix the master issue (kind_robots#5431) with [FLAGGED FOR HUMAN TESTING] and close it as completed. Silas's verdict stays open here; signed-in device checks that agents could not collect transfer to the playtest. Public promotion and any print/commerce work are separate future decisions.
2026-12-01: handoff. Every finite build, art and QA task is done (t-004, t-009, t-012..t-019, t-021); no queued-only art; no known critical or high defect. Evidence: docs/ACCEPTANCE.md (refreshed), t-009 and t-018 notes, PLAYTEST-CHECKLIST.md for the human pass. project-overrides sets tarot-studio to playtest/normal, so the sync-playtest-master-issues workflow flags and closes kind_robots#5431. Silas's verdict stays open here; signed-in and device observations listed in the checklist transfer to the playtest. Public promotion stays a separate decision.
2026-12-10 PT owner direction: close the verified agent handoff, not the human verdict. Feedback remains in PLAYTEST-CHECKLIST.md; no subjective approval or publication is inferred.
<!-- note:end t-020 -->

## t-029 — Complete the editorial rewrite of all five oracle voices

<!-- note:begin t-029 -->
Silas, 2026-12-15 PT: the readings need a writing pass, voices are unclear, aim for literary invention and specificity comparable to Rob Brezsny; the humor reader should combine playful rhythmic wordplay with macabre comedy, the cynic should be sharp, and no reader should be nebulous or vague. Kind Robots PR #7464 begins the pass with 10 of 78 cards per reader (100 original upright/ reversed passages, 50 questions and daily framing). Finish the other 68 cards per reader (680 passages and 340 questions), preserving distinct card meanings and reversals. Split review by suit/major arcana and reader as needed. Original voice directions: Kind practical warmth, Celestine inventive grounded optimism, Sprocket absurdist macabre wit, Nocturne psychologically precise Gothic introspection, Rebel incisive skeptical irreverence. Each passage must offer a specific observation, experiment, decision or concrete action; no generic interchangeable sentence tails, certainty or supernatural claims. Maintain validator budgets and deterministic card draws.

Kind Robots PR #7464 now contains all 78 cards across all five readers: 780 upright/reversed interpretations, 390 questions, 30 daily framing passages. Completed the remaining ten Breezes and thirteen Cogs in this session (230 passages, 115 questions). New passages passed word-count, vocabulary, question punctuation and within-batch uniqueness checks. Merged current main into the branch, preserving the existing shared regression verifier and adding only the editorial test import. Latest-head full CI still required; keep t-030 waiting until the full-deck pass merges.

Kind Robots #7464 merged as fb9dd45bb41bd9734a81f55ef75cf24041f71d70; all 13 non-skipped latest-head checks passed. All five readers contain 78 card meanings per orientation, 780 distinct passages and 390 questions. Two full editorial passes shipped in this PR; t-031 has its own closeout. No deployment or subjective playtest acceptance asserted.
<!-- note:end t-029 -->

## t-031 — Second literary pass: accessible language, wit and depth for all ages

<!-- note:begin t-031 -->
Owner clarification 2026-12-16 PT: an eleven-year-old is a comprehension benchmark, not the target market. Write for a broad audience, including adults, without a separate childish voice or artificial school references. Aim for surprising insight and imaginative invitations, playful tenderness and absurdity, dry intellectual wit and rhythmic accessible language. Preserve original oracle identities and avoid imitation of named authors. Audit all 780 interpretations and 390 questions, editing where needed: replace unnecessary managerial, clinical and abstract vocabulary, vary sentence rhythm and structure, preserve card-specific meaning and actual reversal, and favor memorable images over repeated commands. Not every reading needs a task; reflection, permission, humor and delight count. Use the card artwork or symbolism as a source of imagery where useful. Accessibility is not a rigid grade-level score; read aloud, explain the meaning in plain language, and ask whether adults still find layers of insight. Keep mature themes understandable without making predictions, prescribing major life decisions, or shaming readers. Ensure sensitive advice respects reader agency and offers trusted support where relevant. Use stratified human-style editorial review of every oracle, suit and orientation plus corpus checks for repeated phrases, readability and exact coverage. Record examples and limits of automated checks. Preserve deterministic draws and existing decks, and do not mark literary quality complete solely because structural tests pass.

Kind Robots #7464 merged as fb9dd45bb41bd9734a81f55ef75cf24041f71d70. All 780 passages and 390 questions received second editorial drafts. Full corpus checked for unique passages, coverage, vocabulary and word budgets; estimated grade 6.2 (not a comprehension test). All 13 non-skipped latest-head CI checks passed. Repeated imagery remains a complete-reading review consideration under t-030, not a new task.
<!-- note:end t-031 -->

## t-030 — Edit multi-card readings and audit complete readings for voice and specificity

<!-- note:begin t-030 -->
Edit all eight non-daily position contexts, three/five-card openings and closings, special pairs and energy-pair transitions for every reader. Preserve actual orientation and positional meaning; avoid treating the same stock advice as a past, obstacle and next step. Review a stratified sample of complete one-, three-, and five-card readings for each reader, including upright/reversed/mixed spreads, all suits and major arcana. Test coverage, distinct interpretations, stable draws when switching voices, length, repeated stock clauses, and no predictive medical/legal/financial claims. Keep authored text static. User has requested simplified welcome, retirement of Circle and Journal, direct deck selection, unified Observatory and one reading entrance; retain those changes in device QA.

Kind Robots #7479 merged framing and pair text; #7482 completes eight positional contexts with 468 card/orientation-specific lens phrases, 40 frames, and 6240 distinct composed passages, plus 30 actual-card transition frames. Read 15 complete reconstructed spreads across all five voices and revised daily framing, ambiguous prompts, stiff wording, and generic transitions; see docs/tarot-editorial-review.md. Connector preflight verified the full positional corpus and every ordered pair of distinct cards, both orientations, all six edges and all readers. Latest CI and merge still required before closure. Live device QA remains t-028.

Kind Robots #7482 merged at 5ac2bb0d6db401134118158d249965bb82ead5e3. Latest head ebcecff5 passed all four contract shards, aggregate Contract verifiers, TypeScript, formatting, layout, architecture, schema and security checks; branch janitor passed. The documented 15-reading editorial review and exhaustive static composition coverage complete t-030. Live visual audit remains separate and failed on guest image and navigation checks; no visual completion inferred.
<!-- note:end t-030 -->

## t-026 — Produce four distinct reader worlds with original room and reading art

<!-- note:begin t-026 -->
Silas, 2026-12-15 PT: each tarot reader needs a different theme, art, layout and vibe. Keep the existing Kind Oracle cosmic sanctuary. Render and curate art/READER-WORLDS-1.yaml (four independent Krea2 art directions, 40 assets). Verify actual ArtJob completion, delivery and appropriate access; record IDs and inspect each set. Do not mark queued art done. Preserve existing deck and portrait canon.

Kind Robots reader-world branch maps all 40 existing ArtJob receipts, exposes them in the existing access-filtered review gallery, and implements distinct reader themes and welcome/reading layouts in anticipation of t-027. Art delivery and visual acceptance remain unverified; do not close t-026 or t-027 on code merge alone.

Kind Robots PR #7450 merged at 61e933dbd225b05c755288058d0d6b6b54cfd683; all 12 non-skipped latest-head checks passed, including TypeScript, layout, contract verifiers and production image build. All 40 ArtJobs 83925–83964 now report DONE in READER-WORLDS-1.yaml with ArtImages 290132–290171. Main resolves the art and five themes; actual live image access and visual inspection remain open. Production build on merged SHA is running; direct HTTPS verification failed DNS in this sandbox. Return partial task to ready without a duplicate art submission. Do not close t-027/t-028 until their acceptance criteria are met.

Silas confirmed the new art is visible on the deployed front end and supplied a Celestine tablet screenshot. It demonstrates excessive pale overlays, repeated background art and a cropped hero. Follow-up code removes the duplicated welcome background, separates captions from artwork, and uses contained hero art, retaining distinct reader layouts. Live full-set verification and visual QA remain outstanding.

Rechecked all forty DONE art receipts and corresponding unique runtime asset mappings. Owner previously confirmed the artwork renders and praised the five distinct styles. Guest-accessible image delivery and cross-device layout remain unverified: the current sandbox cannot resolve kindrobots.org. Kind Robots #7484 adds a read-only targeted live guest audit for all 40 assets, three public decks, five reader worlds at four widths, navigation, persistence, and fallback, with real screenshots. Audit run 49785733309 is in progress; inspect findings before closing t-026/t-027/t-028. No public-art mutation or unrelated recurring browser tests were added.

Audit PR #7484 merged and branch janitor passed; live audit run 49790595631 failed. All 40 world keys and the original Kind hero were absent from the guest art response, and the ultrawide navigation selector sought role button instead of tab. Return partial scope to ready for audit repair and access diagnosis; preserve guest visibility filters, do not resubmit or publish art.

Silas explicitly approved public visibility for the forty new reader-world illustrations in the current conversation. Exact scope is ArtJobs 83925–83964 and ArtImages 290132–290171; no other images or private deck content are authorized. A main-only, one-shot API workflow preflights every pinned job and delivered image before writing only isPublic=true, skips already-public rows, and verifies all forty guest image bytes. Production token is unavailable locally; no visibility changes are claimed until the workflow succeeds. The original Kind hero and navigation audit remain separate verification items.

Owner-approved visibility PRs #8982 and #8986 merged; production publication run 49921643855 job 153863083047 succeeded at 22:36:59 UTC. All 40 exact ArtJobs 83925–83964 / ArtImages 290132–290171 were verified as non-mature, delivered and public with anonymous media byte checks. Browser audit 49917843951 subsequently measured 60 views and passed the four new reader-world artwork checks at each of four widths; the only reported failures were the original Kind hero, which belongs to a separate older private manifest. Owner previously reviewed and praised the new visual directions. Complete the four-new-world art delivery scope; full screen screenshot review and original Kind cosmic art access remain t-027/t-028. No other image visibility changed. Kind Robots #7511 is the owner-directed quest chamber polish follow-up.
<!-- note:end t-026 -->

## t-027 — Make the selected oracle drive the entire Kind Tarot visual experience

<!-- note:begin t-027 -->
Implement a typed reader-world registry keyed by existing reader ID. Kind Oracle retains cosmic sanctuary; Celestine is a luminous Art Nouveau dawn observatory with a wide panorama and radial-inspired room grouping; Sprocket is a retro cabaret with stage-first comic-panel layout; Nocturne is a Gothic moonlit archive with a narrow portrait and vertically organized library; Cosmic Rebel is an asymmetric psychedelic pirate-signal collage with bold bento tiles. Use genuinely different grid arrangements, typography, borders, palettes and room/reading art throughout welcome, readings, horoscope, chart, deck, journal, collection and circle. Wire actual ArtJob receipts through the existing access-filtered interface-art route; never expose private art or show another oracle as the selected host. Use reader portrait and appropriate neutral fallback until art arrives. Keep the same saved reader, card identities, chosen deck, draws, journal and navigation. No new routes or database changes. Maintain the single console header, high contrast, reduced motion, keyboard access and responsive layouts.

Silas supplied a comparison between old live Tarot quests and the illustrated Slime City bounty board. Earlier Kind Robots #7511 merged green but the screenshot still shows pre-redesign markup; do not confuse main with deployed production. Follow-up uses individual illustrated objective cards, compact fixed cadence controls, prominent claim rewards, and the sanctuary return. Reuses existing approved oracle-specific scene art by quest metric (six activity mappings), preserves shared quest engine and other game presentation, no additional publication or art generation. All five oracle themes and the previous browser audit passed before this latest change. Await actual latest-head CI and production visual acceptance; do not close on merge alone.

Kind Robots #7525 (illustrated quest cards) merged 352759416a45f54bfaeb4224f7aa48f929bdf415 and #7538 (extended acceptance) merged 534b5eaa3828c648e8d52707807ec56011b8dcb7; all applicable checks and both branch janitors succeeded. Live anonymous browser run 49960841280 job 153995428681 reported failures=[] and 121 measured views against kindrobots.org, including all 60 quest category views, decoded oracle-specific media, claim/reload, keyboard sanctuary return and comfort settings. Downloaded artifact 17072594683 and inspected representative desktop/tablet/mobile screenshots, confirming deployed illustrated cards and distinct themes. Original Kind uses its established public fallback, with no further visibility mutation. Remaining final device review is t-028; optional dedicated quest icon art is not required for this playtest.
<!-- note:end t-027 -->

## t-028 — Verify all five reader worlds across desktop, tablet and mobile

<!-- note:begin t-028 -->
Verify 390px, 768px, 1440px and ultrawide: each reader switch changes actual art, palette and composition, not just a portrait. Inspect welcome and reading chamber for each, verify all room navigation, reload persistence, no art leakage, failed-image fallback, contrast, keyboard focus, no clipped controls or page overflow. Verify deck selection and deterministic draws do not change on theme switch; record screenshots and checks. Leave project in playtest.

Silas explicitly approved closing the final task in the current conversation. Live production audit 49960841280 job 153995428681 passed with zero failures across 121 measured views; screenshot artifact 17072594683 reviewed. Final narrow-phone caption correction Kind Robots #7545 merged bcb2554ba5540007c36a37b82807e0c7d0751a51, all applicable CI and branch janitor passed; production container build 49981077988 succeeded. Post-fix live screenshot recheck was not performed and is waived for closure by the owner's explicit approval, not represented as passed. All writing, four new oracle artwork sets, illustrated quests and visual integration are complete. Leave project in playtest; no additional features or art are required for this cycle.
<!-- note:end t-028 -->
