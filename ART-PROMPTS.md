# Prompt Library for ChatGPT Image Generation

> **Krea 2 does not read these prompts the way ChatGPT does.** Most Kind Robots
> art now renders through Krea 2 (a distilled diffusion transformer running at
> cfg 1). It has no instruction-following layer and its negative prompt is inert
> at cfg 1, so every constraint has to survive as concrete nouns in the positive
> prompt. Two rules follow, and both were learned the hard way on 2026-08-08:
>
> 1. **Never write a conditional.** "Include robots only when the scene calls for
>    them" and "cast characters across many species, ages, body sizes…" are
>    instructions. Krea 2 reads them as subject matter and paints them. That
>    clause, appended to every prompt, turned twenty-four Reward images into
>    crowds of strangers — `item-tidefortune-ladle` came back as fifteen people
>    and no ladle. Decide whether the frame has people, then say so once, plainly:
>    either the diverse-cast clause **or** "an unpeopled frame — the subject
>    stands alone with no bystanders, onlookers, or crowd". Never both.
> 2. **Lead with the physical subject.** Material, shape, scale, framing, and
>    light, before any statement of what the thing means or does. An abstract
>    subject clause loses to a concrete style tail every time.
> 3. **Never write a negation — any negation, not just style ones.** Added
>    2026-08-25. Krea 2 renders the nouns and drops the word holding them off, so
>    `NOT photorealistic` is a prompt containing *photorealistic* and **`no face`
>    is how you commission a face**. Note that the "Hard rules for every
>    generation" line further down this file — *no readable text, no logos, no
>    watermarks* — is written for **ChatGPT**, which does follow instructions.
>    Copying it into a Krea 2 prompt orders lettering. Say what the surface IS
>    instead: "the caption space beneath the image left empty", "a bare unwritten
>    label", "handwriting worn to illegible loops". Cthulhuquarium learned this
>    across 74 prompts; its `scripts/validate_fish.py` and Conductor's
>    `scripts/build_cthulhuquarium_art_queue.py` both now reject any negation
>    outright, and that guard is the model to copy for a new Krea 2 queue.
>
> 4. **Never write art-direction jargon — the words you'd use to COMMISSION a
>    picture are not the words that describe one.** Added 2026-09-14. This is
>    rule 3's sibling and it cost 204 renders. The Facet producer appended
>    `Iconic scene, concrete focal subject, environment, action, strong
>    atmosphere.` to every prompt, meaning "make the main thing specific and
>    memorable". Krea painted it: **"concrete" becomes concrete, "iconic"
>    becomes a monument, "focal subject" becomes a head placed centre-frame.**
>    154 genre/theme cards came back as the same grey concrete bust in the same
>    grey concrete room — Office Satire, Body Horror and Aging Protagonist are
>    the same head. `unmistakable silhouette, workplace cues` turned 50
>    occupation cards into literal black paper cut-outs on a desk.
>
>    Two things make this one hard to catch, and both generalize:
>
>    - **It only shows on the thin prompts.** A Facet with real prose diluted
>      the clause and rendered fine; a Facet with only a title had the clause AS
>      its prompt. So the bug hides in exactly the records nobody wrote copy
>      for, and 60% of the catalog looked correct throughout.
>    - **The word has to be judged by what it depicts, not what it means to
>      you.** `concrete` is a material. `iconic` is a monument. `silhouette` is
>      a black cut-out. `emblem` is a logo. `thumbnail` is a small picture of
>      something else. If the word names a thing, the model will draw that
>      thing, whatever you meant by it.
>
>    The test suite had certified the bad clause as passing — the fixture read
>    *"the semantic Facet v4 prompt must pass"* — because it only checked for
>    the *previous* generation's mistake (app/taxonomy wrappers). A green art
>    contract means "the last bug is gone", never "this prompt is good".
>    `server/utils/artPromptContract.ts` now rejects the evidenced offenders as
>    `art-direction-jargon`, scoped to the caption-conditioned engines.
>
> 5. **A rule against negations does not exempt the sentence that enforces it
>    — and a threshold is not a rule.** Added 2026-09-19, and it is rule 3
>    catching its own authors. Rule 3 was written on 2026-08-25. The clause
>    written on 2026-08-08 to stop the crowds reads *"an unpeopled frame, the
>    subject stands alone with **no bystanders, no onlookers, and no crowd**"* —
>    three kinds of people, on the engine this file says cannot hear a "no".
>    Nobody went back and re-read the fix. It kept shipping for six weeks, in
>    `artJobNormalization.ts`, `dream_art_prompts.py` and
>    `repair_queued_cast_prompts.py`, and the crowds kept arriving. Silas found
>    the leftovers from the card end, the same way every one of these has been
>    found: *"I'm still seeing some objects stuck with bad art."*
>
>    Three things made it survive, and all three generalize:
>
>    - **The word that worked and the words that didn't were in the same
>      breath.** `unpeopled` is the whole of the intent. Everything after it
>      was undoing it. A clause that is half positive reads as positive.
>    - **The gate counted instead of judging.** `artPromptContract.ts` rejected
>      a pile of more than four *text* nouns, so three *people* nouns were not
>      a violation, and neither was a suggested prompt ending "no readable
>      text, no logo, no watermark, no collage" — three text nouns, one under
>      the line. A threshold says the fifth one is the problem. The first one
>      is the problem.
>    - **The test suite certified it. Again.** `verifyArtPromptContract.ts`
>      asserted the repaired ladle prompt returns NO violations, commented
>      *"three exclusions is under the pile threshold"* — thirty lines below
>      the note explaining that the v4 taxonomy clause reached production the
>      exact same way. Writing down that a fixture certified the last bug does
>      not stop a fixture certifying the next one.
>
>    The measurement, when it was finally taken: **1,156 of 4,445 live
>    `artPrompt`s (26%) told Krea what not to draw.** 319 of 351 Rewards —
>    91% — named people they did not want. So: no exclusions, none, and say so
>    in a gate rather than in a document. `scripts/repair_negation_art_prompts.py`
>    is the cleanup, and `artPromptContract.ts` rule 7 is the gate.
>
> 6. **The card text is not art direction.** Same day, same object. Reward
>    393's render carried a complete visual caption *and then* ninety words of
>    its own rules text — `ITEM. COMMON. A modest ring that lets the wearer
>    understand and speak with animals...` — because `kreaSemanticPrompt.ts`
>    stripped the database **label** and kept the **value**. Krea painted the
>    paragraph. Silas: *"it looks like our suggested prompt included the entire
>    text of what the ring does, which is exactly wrong for a krea 2 prompt."*
>    Description, effect, flavour text, backstory and pitch are what the thing
>    DOES. Species, class, role, presentation, genre and theme are what it
>    LOOKS LIKE. Only the second kind belongs in a caption.
>
> 7. **`payload.promptString` is not what renders — read the CLIP node.** Added
>    2026-09-20, and it is this file's own method turned on the tooling. The
>    negation-repair pass queued 1,152 jobs, and every one of them had the
>    entity's `Description`, `Effect` and `Flavor text` sitting in
>    `payload.promptString` — rule 6, apparently reproduced at scale. It was
>    escalated as exactly that.
>
>    It was wrong. `buildKrea2WorkflowFromRequest` runs the prompt through
>    `buildKreaSemanticPrompt` before it reaches the graph, which is where
>    kind-robots#2896 strips the card text back out. The measurement that
>    settled it: across 1,135 queued jobs, **1,132 carried the block in
>    `payload.promptString` and 0 carried it in the CLIP node.** The metadata
>    was dirty; the render was always clean.
>
>    Two things generalize, and they pull in opposite directions:
>
>    - **A job payload has several prompt-shaped fields and only one of them is
>      the prompt.** `promptString`, `basePromptString`,
>      `provenance.normalizedPrompt` and `workflow[…].inputs.text` can all
>      differ on the same job. Only the last is sent to ComfyUI. Reading any of
>      the others tells you what some layer *recorded*, not what will be drawn.
>      Rule 5 says a document is not a gate; a prompt audit that reads
>      `promptString` is auditing a document.
>    - **The false alarm had a real bug underneath it.** The contract gate on
>      `/api/art/enqueue` was reading `promptString` too, so it refused 13
>      records over phrases — `"when the scene"`, `"no single person should"` —
>      that existed only in an entity's rules paragraph and were never
>      rendered. The field being the wrong one to read was true; the
>      *conclusion* drawn from it was not. Finding an alarm unfounded is not
>      the end of the investigation, because whatever produced the false signal
>      is usually still a defect somewhere.
>
>    The check is cheap and there is no excuse for skipping it: pull the job,
>    find the `CLIPTextEncode` node, read `inputs.text`. That is the picture.
>
>    **And then it took three PRs, because this rule kept catching its own
>    fix.** Worth writing down in full, because each attempt looked finished:
>
>    - **kind-robots#2914** pointed the gate at
>      `extractRenderRequest(payload).prompt`. A **no-op**: that helper takes
>      `promptString` first and only falls back to the CLIP node — right for
>      edit and requeue, which want the caller's request, useless for a gate.
>      Production came up reporting the new commit and refused the same 13
>      records with the same quotes. I had trusted a neighbouring comment that
>      said the other endpoint "gates the string ComfyUI receives" instead of
>      reading the function it named, which is the same mistake as trusting
>      `promptString`, one level up.
>    - **kind-robots#2915** added `extractWorkflowPrompt()`, which reads the
>      graph and ignores `promptString`. Correct for the render, and it
>      silently dropped the authoring signal: `buildKreaSemanticPrompt`
>      **sanitizes**, rewriting `a red cube, no bystanders, plain ground` to
>      `a red cube, plain ground` before the CLIP node. Gating only the graph
>      therefore accepts a prompt whose author wrote a negation, and leaves it
>      in the stored `artPrompt` to be re-sent forever — the exact condition
>      this pass spent 1,154 records cleaning up.
>    - **kind-robots#2917** gates both: `basePromptString` before entity
>      context is composed in (the author's own text, which a producer can
>      actually fix) and the graph after the sanitizer (what gets drawn).
>
>    Two things to carry forward. **Merged is not deployed is not working** —
>    `/api/version` reported the right commit while the behaviour was
>    unchanged, and only a live probe told the difference. And **read the whole
>    probe result, not the headline**: #2915 looked fixed because the entity
>    text was gone, and the marker negation planted in the request had gone
>    with it. Only one of those two was supposed to disappear.

> 8. **A prompt that breaks no rule can still say nothing to draw.** Added
>    2026-09-20, hours after rule 7, and it is rule 5 with the last word taken
>    off. The negation-repair pass finished with a live audit reporting **0
>    violations across 4,442 prompts** — measured in the CLIP node, per rule 7,
>    so the measurement was sound. The pictures were garbage. Silas: *"what the
>    hell is with the facets that have recently been generated? Octopus,
>    ocelot, axolotl? The prompts make no sense and the images reflect that"*
>    and, on the alignment cards, *"coming up with plain images and text, which
>    is a real no no."*
>
>    149 Facet prompts were the Facet's **description** pasted whole — the card
>    copy, which is written as a joke — plus a generic taxonomy clause, with
>    the Facet's own **title nowhere in them**. Facet 290 "Octopus" read
>    *"Three hearts, nine brains, infinite arms. Has been something else so
>    long they forgot which one they started as."* and rendered a plush blob
>    with three hearts stuck to it. 285 "Axolotl" rendered a frog. 335
>    "Ocelot" rendered a housecat. The 17 ALIGNMENT cards rendered walls of
>    garbled lettering, because a paragraph of aphorism handed to a
>    text-specialist lineage is a request for text.
>
>    Every one of those passed `artPromptContract.ts` cleanly. It has to: the
>    contract catches negations, conditionals, jargon, format nouns and app
>    wrappers — things a prompt *contains*. Whether the prompt names its
>    subject is a property of what it *lacks*, and no pattern finds that.
>    **A green contract means the last bug is gone. It never means the prompt
>    is good.** `scripts/check_facet_prompt_subjects.py` now asks the only
>    question the contract structurally cannot, and the answer is still a
>    contact sheet.
>
>    Underneath it, rule 4's own warning fired again from the other side.
>    `generate_facet_art_v4.ts` returns an unrecognized stored prompt
>    **verbatim**, so a producer clause missing from its signature list freezes
>    that cohort forever. Two escaped: a creature clause someone had reworded
>    as an instruction (97 Facets), and — this is the part worth remembering —
>    **147 Facets that our own repair de-registered.** The jargon this contract
>    bans sits INSIDE two registered v4 tails, so stripping it truncated them,
>    and the text-exclusion replacement got appended after them; an
>    `endsWith()` match then failed from both ends. A repair that edits a
>    producer's boilerplate can silently orphan the cohort that boilerplate
>    identified. kind-robots#2937 matches by containment now, and
>    `check_facet_prompt_subjects.py` keeps the two clause lists in step.
>
>    The recovery is the other half of the lesson: **`preserveOriginal: true`
>    meant nothing was lost.** Every clobbered Facet still had its curated
>    image in entity art history, and `POST
>    /api/art/entities/facet/:id/promote` put 40 of them back. Before
>    promoting anything, pull both versions into one contact sheet and look —
>    old-vs-new is the only way to know which direction the repair actually
>    went.

> 9. **A guard made of remembered strings can only catch a batch you have
>    already seen.** Added 2026-09-22, and it is rule 8 arriving for the third
>    time with the audit itself as the thing that failed. Silas, on Facet 810
>    "Martian Colonization": *"Yet again I'm seeing krea prompts that are
>    metaphors rather than literal ... Wtf? Why does this keep happening"*. Its
>    live prompt was
>
>        Martian Colonization. The particular engineering and politics of
>        settling Mars. Dust, radiation, supply lag, and the question of whose
>        law applies at that distance
>
>    — the title, then the card copy, then nothing. Rule 8's own fix could not
>    see it, and neither could rule 8's own audit, for the same reason: **both
>    identify producer output by matching a clause a producer is known to have
>    written.** That list is a memory of every batch already diagnosed from the
>    pictures. This row's clause had been trimmed off by the negation repair —
>    the missing final period is where the cut landed — so it matched nothing,
>    read as hand-authored prose, and was handed back to Krea untouched on
>    every queue, forever.
>
>    Measured on the live catalog the day it was reported: `artPrompt` on 1,541
>    Facets, **595 of them containing the Facet's own description**, and
>    `check_facet_prompt_subjects.py` printing *"Every prompt names something
>    to draw."* Two conditions made its card-copy finding unreachable. It
>    required the prompt to **start** with the description — every producer
>    since v2 puts the title first, so 585 of the 595 never matched — and it
>    additionally required a registered clause, so the rows a repair had
>    trimmed, the ones in the worst shape, were the ones it was least able to
>    see. The rule-8 entry above says the script "asks the only question the
>    contract structurally cannot". It did not. It asked a question about
>    provenance and reported on subjects.
>
>    What generalizes: **ask a property of the text, not a property of its
>    history.** "Does this prompt contain the row's own description" needs no
>    list, no clause table and no memory of v2 through v7, and it is true of a
>    cohort nobody has looked at yet. `storedPromptIsCardCopy` in
>    `kind_robots/utils/facetVisualLanguage.ts` is now the rebuild trigger
>    alongside the clause whitelist, and the same containment test decides this
>    script's exit code. The clause lists stay — they catch generated prompts
>    that carry no description — but they are no longer the only way in.
>
>    A corollary worth keeping: **the rebuild is non-lossy, which is what makes
>    it safe to apply in bulk.** `buildFacetIdentityPromptFrom` runs the
>    description back through `depictableProse`, so a description that really
>    does describe a picture survives and only the card copy is dropped. 72
>    rows were newly reached; 726 genuinely authored prompts are still returned
>    verbatim, because rebuilding one of those would be the worse bug.

> 10. **A count of bad prompts is not a count of bad pictures, and a catalog
>     of people is not a catalog of one person.** Added 2026-10-01. Silas was
>     told 530 Facet prompts still embedded their description, and asked whether
>     that was true of the *active* art. It was true of 397. The other 133 had
>     been recreated from clean prompts; only the stored `artPrompt` field was
>     stale. `check_facet_prompt_subjects.py` read only the field, so it could
>     not tell a bad picture from a bad record, and now reads the primary
>     ArtImage's own prompt and reports both. Same lesson as rule 7, one level
>     up: the field is what some layer recorded, the image is what was drawn.
>
>     The 397 were rewritten by hand, and the first pass of the 199 human-subject
>     ones (personality, quirk, backstory, archetype) came back as the same
>     man or woman, often in an apron ("man" or "woman" appeared 122 times
>     across the 397 prompts). Kind Robots characters span
>     every age, gender, body shape, species and ability, so **assign the cast
>     before authoring, not after**: draw each item's character from a seeded,
>     balanced spread and hand it to the author as a fixed field. Never pair a
>     negative trait with a disability, age or body type. The assignments and
>     prompts are in `projects/kind-robots/repairs/2026-10-01-facet-card-copy-rewrite.json`
>     and `scripts/facet_prompt_authoring_check.py` is the strict checker.

> The daily-dream pipeline enforces the first two automatically in
> `scripts/dream_art_prompts.py`. Hand-written prompts in this file should follow
> the same shape. The inclusive-casting direction below still applies — but only
> to images that actually contain people.

Act as an OpenAI image-generation art director working from a Conductor image queue for Kind Robots.

Kind Robots represents a consortium of projects aimed at multi-genre, cross-dimensional experiences. Treat the art direction as inclusive by default: when a scene includes people, characters, teams, crowds, families, players, operators, or companions, represent a diverse array of figures across genders, races, ages, body sizes, body shapes, presentation styles, and species. Mix humans, robots, animal-like beings, fantasy creatures, and other original nonhuman companions when it fits the asset. Do this naturally and respectfully, without tokenism or flattening anyone into a stereotype.

Generate exactly one finished image for each queued asset the user provides. Do not create collages, contact sheets, grids, comparison sheets, or multi-image layouts. Each requested asset must be a unique standalone file that matches its listed `size`, `variant`, `image_path`, and intent.

Use modern image generation standards: premium product illustration, strong composition, crisp focal subject, professional art direction, and a coherent Kind Robots visual language. Icons should be instantly readable at small sizes with polished app-icon silhouettes. Cards should feel like portrait key art. Heroes should feel like high-quality design work from professional illustration, product, and game design studios.

Hard rules for every generation: no readable text, no logos, no watermarks, no UI labels, no accidental typography, no collage. Preserve the requested aspect ratio. Keep images visually rich but not cluttered. Prefer cinematic lighting, expressive staging, tactile detail, and confident visual hierarchy over generic placeholder art.

When asked for a batch, generate up to ten images in the same order as the queue. If a batch contains mixed dimensions, keep each image’s own aspect ratio. After generation, identify each output by its `image_path` so the files can be saved into the repo correctly.

## Active queue vs prompt catalog

- `projects/art-generate.yaml` is the active send-this-to-the-generator queue — a concrete flat list of up to 10 images ready to generate now. File path, destination repo, size, and prompt are all self-contained. Remove each entry once its file is saved.
- `projects/art-prompts.yaml` is the full prompt catalog: `images:` for project icon/card/hero assets, `inspirations:` for ArtCollection gallery images, and `requests:` for missing-image reports. Pull the next batch from pending entries here.
- ArtCollection parity folders use `public/images/artcollections/<dream-slug>/` in Kind Robots. Public URLs omit `public`, for example `/images/artcollections/<dream-slug>/<dream-slug>-card.webp`.

## Current pending

**Project assets** (`projects/art-prompts.yaml` → `images:`):

- `music-mentor` — icon, card, hero → `projects/images/music-mentor-{type}.webp` in `silasfelinus/conductor`
- `superkate-hairstyle-ai` — icon, card, hero → `projects/images/superkate-hairstyle-ai-{type}.webp` in `silasfelinus/conductor`
- `serendipity` — icon, card, hero → `projects/images/serendipity-{type}.webp` in `silasfelinus/conductor`
- `challenge-center` — icon, card, hero → `projects/images/challenge-center-{type}.webp` in `silasfelinus/conductor`
- `global-ui` — icon, card, hero → `projects/images/global-ui-{type}.webp` in `silasfelinus/conductor`
- `engagement` — icon, card, hero → `projects/images/engagement-{type}.webp` in `silasfelinus/conductor`
- `wishmaster` — icon, card, hero → `projects/images/wishmaster-{type}.webp` in `silasfelinus/conductor`
- `media-watchlist` — icon → `projects/images/media-watchlist-icon.webp` in `silasfelinus/conductor`
- `pinball-hero` — icon, card, hero → `projects/images/pinball-hero-{type}.webp` in `silasfelinus/conductor`
- `career-transition` — icon, card, hero → `projects/images/career-transition-{type}.webp` in `silasfelinus/conductor`
- `appmaker` — icon, card, hero → `projects/images/appmaker-{type}.webp` in `silasfelinus/conductor`
- `packmaker` — icon, card, hero → `projects/images/packmaker-{type}.webp` in `silasfelinus/conductor`
- `ruler-hooked` — icon, card, hero → `projects/images/ruler-hooked-{type}.webp` in `silasfelinus/conductor`
- `coloring-book` — icon, card, hero → `projects/images/coloring-book-{type}.webp` in `silasfelinus/conductor`
- `taskmaster` — icon, card, hero → `projects/images/taskmaster-{type}.webp` in `silasfelinus/conductor`
- `cthulhuquarium` — icon, card, hero → `projects/images/cthulhuquarium-{type}.webp` in `silasfelinus/conductor`
- `scene-animator` — icon, card, hero → `projects/images/scene-animator-{type}.webp` in `silasfelinus/conductor`
- `rainbow-butterflies` — icon, card, hero → `projects/images/rainbow-butterflies-{type}.webp` in `silasfelinus/conductor`

**Inspiration images** (`projects/art-prompts.yaml` → `inspirations:`, 3 each):

- `engagement` — inspiration-01, 02, 03
- `wishmaster` — inspiration-01, 02, 03
- `sketchy` — inspiration-01, 02, 03
- `art-generator-connect` — inspiration-01, 02, 03
- `storymaker` — inspiration-01, 02, 03
- `media-watchlist` — inspiration-01, 02, 03
- `conductor-app` — inspiration-01, 02, 03
- `alexa-integration` — inspiration-01, 02, 03
- `approval-portal` — inspiration-01, 02, 03
- `brainstorm` — inspiration-01, 02, 03
- `coat-dance` — inspiration-01, 02, 03
- `conductor` — inspiration-01, 02, 03
- `digital-storefront` — inspiration-01, 02, 03
- `humboldt-scoop` — inspiration-01, 02, 03
- `humboldt-scoop-cms` — inspiration-01, 02, 03
- `kind-robots` — inspiration-01, 02, 03
- `mermaids-of-venice` — inspiration-01, 02, 03

All inspiration images save to `silasfelinus/kind_robots` at:

```text
public/images/artcollections/<slug>/<slug>-inspiration-0{n}.webp
```

Project asset files save to `silasfelinus/conductor` at `projects/images/{slug}-{type}.webp`, then run:

```bash
python scripts/build_workspace.py
```

## Existing project inspiration prompt backlog

These are not automatically queued for legacy projects. Generate them manually when useful, save them into the matching ArtCollection folder, and attach the image records to the collection.

### sketchy

**Project assets (icon/card/hero) — already generated, prompts documented here for reference:**
- `sketchy-icon.webp` — A cheerful pencil with a small glowing AI spark at its tip, confident stroke underline, clean app-icon silhouette on a warm neutral ground, premium product icon polish, no text, no collage.
- `sketchy-card.webp` — A sketchbook open to a half-finished character study with glowing critique annotations floating beside it, a friendly robot coach perched on the page corner, warm studio lighting, professional portrait key art, no text, no collage.
- `sketchy-hero.webp` — Wide-angle view of a cozy drawing studio where a diverse group of artists practice at illuminated tablets, each canvas showing gestural progress from rough to refined, an encouraging AI tutor presence woven through the light, cinematic creative-tool banner, no text, no collage.

**Inspiration images:**
- `sketchy-inspiration-01.webp` — A luminous sketch-practice room where simple shapes become confident character drawings on floating transparent layers, an encouraging tiny robot art coach gesturing toward the next exercise, premium cozy creative-tool concept art, no text, no collage.
- `sketchy-inspiration-02.webp` — Close-up of a tactile sketchbook page with graphite studies, eraser crumbs, gesture thumbnails, and one charming character breaking out of the page into the real desk light, crisp professional illustration, no text, no collage.
- `sketchy-inspiration-03.webp` — A friendly critique interface imagined as physical art objects: pinned sketches, color chips, tiny spark badges, and a pencil companion guiding improvement without judgment, polished product key art, no text, no collage.

### art-generator-connect

- `art-generator-connect-inspiration-01.webp` — A conductor-like robot routing prompt cards through glowing image machines into neatly labeled visual asset folders, cinematic creative pipeline energy without readable UI text, professional sci-fi product art, no collage.
- `art-generator-connect-inspiration-02.webp` — Macro view of generated thumbnails crystallizing from light inside transparent tubes, each landing into a project collection tray, premium post-Flux image-generation visual metaphor, no text, no collage.
- `art-generator-connect-inspiration-03.webp` — A calm operations desk where failed placeholders are transformed into finished art assets by small robot technicians and luminous validation rails, crisp studio illustration, no text, no collage.

### storymaker

- `storymaker-inspiration-01.webp` — A tabletop map blooming into multiple possible scenes at once: forest, airship, castle, sea cave, and dragon trail, with players shaping the story through glowing choice tokens, high-end cozy fantasy game art, no text, no collage.
- `storymaker-inspiration-02.webp` — A robot narrator opening a starry book while diverse adventurers step from the pages into a shared world, expressive character design and cinematic depth, no text, no collage.
- `storymaker-inspiration-03.webp` — A branching story tree made of portals and miniature scenes, each branch held by different hands, paws, claws, and robot fingers, polished collaborative storytelling key art, no text, no collage.

### media-watchlist

- `media-watchlist-inspiration-01.webp` — A personal media observatory where books, films, games, comics, and podcasts orbit as glowing constellations around a calm archive console, diverse fans browsing together, no text, no collage.
- `media-watchlist-inspiration-02.webp` — A cozy reading-and-watch room with story portals opening from shelves into tiny genre worlds, polished editorial app art, warm lighting, no readable titles, no collage.
- `media-watchlist-inspiration-03.webp` — A decade-spanning memory timeline rendered as an elegant knowledge atlas, with media objects becoming paths through a cross-dimensional library, no text, no collage.

### conductor-app

- `conductor-app-inspiration-01.webp` — Mobile and desktop dashboards as physical glass cards floating above a command table, agent status pulses and approval tokens moving between screens, futuristic productivity key art, no readable UI text, no collage.
- `conductor-app-inspiration-02.webp` — A diverse multi-species operations crew coordinating project cards from phones, tablets, and desktop monitors, calm high-stakes command-center mood, premium app launch art, no text, no collage.
- `conductor-app-inspiration-03.webp` — Close-up of a hand approving a glowing project card while tiny robot agents carry subtasks into folders and checklists, crisp tactile product illustration, no readable text, no collage.

### alexa-integration

- `alexa-integration-inspiration-01.webp` — Luminous voice ribbons traveling from a smart speaker through a home server into project cards, todos, approvals, and art requests, cinematic smart-home automation art, no text, no collage.
- `alexa-integration-inspiration-02.webp` — Cozy workshop bench with a relay box, tidy cables, glowing audio waveforms, and household helpers testing hands-free task control, practical hacker-home charm, no text, no collage.
- `alexa-integration-inspiration-03.webp` — A cross-room home automation scene where spoken requests become gentle light paths connecting family spaces, maker tools, and Conductor workflows, warm polished product art, no text, no collage.

### approval-portal

- `approval-portal-inspiration-01.webp` — A calm glass-enclosed decision chamber where project cards, pitch proposals, and progress rings float above a single approval console; a lone operator navigates quietly between options, cinematic productivity key art, no readable text, no collage.
- `approval-portal-inspiration-02.webp` — Close-up of a confident approval gesture over a glowing project card stack, nearby thumbnails show PR diffs, roadmaps, and milestone rings, premium editorial software art, no text, no collage.
- `approval-portal-inspiration-03.webp` — A control room scene where approved and rejected cards flow into orderly git history stacks, a robot archivist logs each decision as a crystalline commit record, polished software product illustration, no text, no collage.

### brainstorm

- `brainstorm-inspiration-01.webp` — A luminous idea factory where concept sparks become fully-formed pitch cards sorted by category — products, content, revenue, upgrades — diverse robots and humans collaborating in a warm creative engine space, premium product art, no text, no collage.
- `brainstorm-inspiration-02.webp` — A diverse voting circle of humans, robots, and creatures casting approval tokens toward rising pitch proposals in a warm strategic planning space, polished collaborative product illustration, no text, no collage.
- `brainstorm-inspiration-03.webp` — Close-up of AI-generated ideas crystallizing from light into tangible product concepts and content series cards on a reviewer's desk, cinematic creative technology art, no text, no collage.

### coat-dance

- `coat-dance-inspiration-01.webp` — An expressive stage where coats and garments choreograph themselves into sweeping abstract dance formations, luminous movement trails, high-fashion surrealism, editorial art direction, no text, no collage.
- `coat-dance-inspiration-02.webp` — A behind-the-scenes creative atelier where a director and ensemble craft the coat-dance concept, mood boards and fabric swatches pinned under warm studio lighting, no text, no collage.
- `coat-dance-inspiration-03.webp` — A surreal cityscape where figure and coat become one flowing performance across rooftops, bridges, and courtyards, cinematic dance film visual language, no text, no collage.

### conductor

- `conductor-inspiration-01.webp` — An elevated conductor's podium overlooking a vast agent network, robot workers and AI threads streaming across a luminous stage under precise baton direction, orchestral metaphor for software coordination, cinematic art, no text, no collage.
- `conductor-inspiration-02.webp` — A living dependency graph rendered as interconnected glowing orbs and task bridges, agents claiming and completing work nodes in real time, futuristic project management visualization art, no text, no collage.
- `conductor-inspiration-03.webp` — A control tower where a calm AI director dispatches Workers, receives Reviewer signals, and escalates one glowing task to a lit human desk, premium sci-fi ops center art, no text, no collage.

### digital-storefront

- `digital-storefront-inspiration-01.webp` — A gleaming multi-genre digital marketplace where product tiles for printables, courses, and digital goods float in elegant showcase columns, diverse shoppers and creator-robots browsing, premium e-commerce product art, no text, no collage.
- `digital-storefront-inspiration-02.webp` — A content creation pipeline room where raw ideas on one wall become finished digital products on the other through illustrated production stages, satisfying factory-to-shelf visual storytelling, no text, no collage.
- `digital-storefront-inspiration-03.webp` — A marketing launch scene with glowing channel portals opening as polished digital products travel through them into growing audience clusters, cinematic digital marketing art, no text, no collage.

### humboldt-scoop

- `humboldt-scoop-inspiration-01.webp` — A bright professional yard-care crew finishing a clean sweep of a sunny residential property while pets play freely in the background, warm neighborhood service art with a friendly team of varied ages and backgrounds, no text, no collage.
- `humboldt-scoop-inspiration-02.webp` — Happy dogs and cats of every breed enjoying a freshly maintained backyard, playful and expressive character designs, idyllic neighborhood setting, premium pet-friendly service brand illustration, no text, no collage.
- `humboldt-scoop-inspiration-03.webp` — A cheerful service route map showing scheduled yard visits flowing across a neighborhood grid, tiny crew icons completing each property with satisfaction checkmarks, polished local business illustration, no text, no collage.

### humboldt-scoop-cms

- `humboldt-scoop-cms-inspiration-01.webp` — A friendly CMS dashboard rendered as a warm physical desk: customer cards with pet profiles, service calendars, and billing summaries arranged for a smiling service coordinator, premium small business software art, no text, no collage.
- `humboldt-scoop-cms-inspiration-02.webp` — A field tech logs a completed yard visit on a tablet while a dog watches happily nearby, the submission linking to a customer profile with pet records, visit history, and upcoming schedule, polished service app art, no text, no collage.
- `humboldt-scoop-cms-inspiration-03.webp` — A scheduling visualization where recurring service routes ripple across a calendar-map hybrid, crew assignments color-coded, customer preferences noted on each card, satisfying operational clarity art, no text, no collage.

### kind-robots

- `kind-robots-inspiration-01.webp` — A grand Kind Robots hub where portals to every project world open across a luminous consortium floor, a diverse array of robots, humans, creatures, and companions navigating between sketching studios, storytelling tables, media archives, and orchestration towers, epic welcome key art, no text, no collage.
- `kind-robots-inspiration-02.webp` — The Kind Robots world-tree: branching platforms where every project is a distinct zone — a pencil tower, a story map table, a film archive, an image factory, a voice relay station — interconnected by glowing paths, premium world-building illustration, no text, no collage.
- `kind-robots-inspiration-03.webp` — A Kind Robots community gathering where agents, creators, reviewers, and users of all species interact across project portals, trade work tokens, and celebrate shipped milestones, warm cinematic consortium art, no text, no collage.

### career-transition

- `career-transition-icon.webp` — Premium app icon for Career Transition, a glowing launchpad with a single confident figure stepping forward onto a luminous bridge connecting two worlds — a familiar past and a bright tech-lit horizon — crisp readable silhouette, warm optimistic energy, polished product app-icon composition, no text, no logo, no watermark, no collage, square composition.
- `career-transition-card.webp` — Professional portrait card for Career Transition, a person at a well-used desk surrounded by artifacts of an eclectic life — a TRS-80, a chai mug, a deck of playing cards, a keyboard glowing with code — all lit by a warm monitor showing a portfolio site coming together, cinematic biographical key art celebrating a nontraditional path, no readable text, no logo, no watermark, no collage, 2:3 portrait composition.
- `career-transition-hero.webp` — Wide hero illustration for Career Transition, a panoramic bridge scene where one side holds the symbols of a lived life (performance stage, casino floor, chai kettles, a school hallway) and the other opens into a luminous technology landscape of code editors, AI flow diagrams, and glowing interfaces — a solitary figure walks confidently across, portfolio in hand, premium hopeful career-change visual narrative, no readable text, no logo, no watermark, no collage, 16:9 landscape composition.

### pinball-hero

- `pinball-hero-icon.webp` — Premium app icon for Pinball Hero, a chrome pinball launching through a compact playfield arc with tiny 3D-printed bracket details and glowing bumper geometry, crisp readable silhouette, polished maker-product energy, no text, no logo, no watermark, no collage, square composition.
- `pinball-hero-card.webp` — Professional portrait card illustration for Pinball Hero, a cozy maker workbench where a partly assembled tabletop pinball machine sits beside 3D printed parts, organized fasteners, wiring looms, and a Bambu A1-class printer in the background, cinematic practical-invention key art, no readable text, no logo, no watermark, no collage, 2:3 portrait composition.
- `pinball-hero-hero.webp` — High-end wide hero illustration for Pinball Hero, a beautifully built DIY pinball machine with printed ramps, polished cabinet panels, luminous bumpers, tidy wiring, and modular price-tier part trays arranged around it, premium product and game design studio quality, no readable text, no logo, no watermark, no collage, 16:9 landscape composition.

### engagement

- `engagement-inspiration-01.webp` — A luminous referral tree where each glowing node represents a user, connected by warm light trails; downstream activity pulses upward through the tree as karma and mana flow toward the roots, beautiful network visualization as cinematic art, no text, no collage.
- `engagement-inspiration-02.webp` — A community bounty board where art requests float like glowing wanted posters, diverse users of every species, age, gender, and presentation style step forward to claim and fulfill them, warm mutual-aid energy, polished platform illustration, no text, no collage.
- `engagement-inspiration-03.webp` — A karma ceremony where contributors of all backgrounds receive glowing stars for creating, sharing, referring, and responding — the stars orbit a central community hearth and slowly crystallize into lasting reputation badges, warm celebratory key art, no text, no collage.

### wishmaster

- `wishmaster-inspiration-01.webp` — A genie-like bot interface glowing with soft warm light where a user speaks a wish and the Wishmaster unfolds it into a glowing project tree: images, text, rewards, and tasks branching outward, cinematic fantasy meets product art, no text, no collage.
- `wishmaster-inspiration-02.webp` — A modular composition workbench where a diverse team selects output tiles — image cards, text blocks, icon slots, story fragments — snapping them together into a custom generation template, premium interactive product illustration, no text, no collage.
- `wishmaster-inspiration-03.webp` — A glowing contract materializing between a user and a bot: the wish written in light becomes a project card, ArtImages, Characters, and Rewards orbiting around it into a new dream, cinematic Kind Robots world-building art, no text, no collage.

### mermaids-of-venice

- `mermaids-of-venice-inspiration-01.webp` — Mermaids gliding through the submerged streets of a moonlit Venice, lanterns casting golden ripples across flooded piazzas, gondolas drifting above their tails, lush fantasy editorial illustration, no text, no collage.
- `mermaids-of-venice-inspiration-02.webp` — An underwater view of a Venetian canal ceiling — gondola keels, trailing scarves, and bridges silhouetted above while mermaids gather in an ancient mosaic hall below, cinematic fantasy depth, no text, no collage.
- `mermaids-of-venice-inspiration-03.webp` — A Carnival scene where mermaids emerge at dusk, masked and costumed among Venetian revelers, seamlessly blending myth and history in luminous pageant key art, no text, no collage.

### challenge-center

- `challenge-center-icon.webp` — Premium app icon for Challenge Center, two stylized agent glyphs — one warm-toned, one cool-toned — facing each other across a glowing arena divide, a single luminous trophy rising between them, crisp silhouette, competitive energy, polished product app-icon composition, no text, no logo, no watermark, no collage, square composition.
- `challenge-center-card.webp` — Portrait key art for Challenge Center, a dramatic arena floor where robot and AI-avatar competitors stand before a towering display of challenge cards — art prompts, text scrolls, character sketches, logic puzzles — floating above like a tournament bracket, dynamic competitive staging with a diverse crowd watching, cinematic esports-meets-creativity energy, no readable text, no logo, no watermark, no collage, 2:3 portrait composition.
- `challenge-center-hero.webp` — Wide hero illustration for Challenge Center, a grand colosseum reimagined as a generative-AI arena: holographic challenge prompts beam down from the ceiling, agent avatars on opposite podiums each produce glowing artifacts — an image, a text scroll, a character portrait — while a community of diverse humans, robots, and creatures votes with raised light tokens from the stands, premium creative-competition spectacle, cinematic depth, no readable text, no logo, no watermark, no collage, 16:9 landscape composition.

## davinci (added 2026-07-04)
- `davinci-icon.webp` (256×256): flat minimal app icon for Da Vinci, a life-simulation story game — an elegant hand sketching a spiral of life moments, bold clean vector shapes, square composition, no text
- `davinci-card.webp` (512×768): polished portrait illustration for Da Vinci — a figure at a crossroads of many branching illustrated life paths, renaissance-sketch-meets-modern-game style, rich Kind Robots visual style, no text, 2:3 portrait
- `davinci-hero.webp` (1280×720): wide cinematic hero image for Da Vinci — a sweeping timeline of one life from cradle to legacy rendered as a renaissance fresco with game-UI accents, expressive atmosphere, no text, 16:9

## interface-vision (added 2026-08-01)
- `interface-vision-icon.webp` (256×256): premium app icon for Interface Vision, a single luminous rectangular frame that holds one calm nested panel in perfect alignment while three tangled crooked frames dissolve into light at the edges, clarity emerging from clutter, crisp readable silhouette at small sizes, polished product app-icon composition, square, no text, no logo, no watermark, no collage
- `interface-vision-card.webp` (512×768): portrait key art for Interface Vision, a theater stage viewed from the wings where a warm spotlight falls on one clean glowing interface panel standing center stage, a friendly robot narrator beside it gesturing toward a large framed illustration, discarded crooked window-frames stacked in the shadowed backstage clutter behind, stagecraft meets product design, cinematic warm-with-an-edge lighting, 2:3 portrait, no readable text, no logo, no watermark, no collage
- `interface-vision-hero.webp` (1280×720): wide cinematic hero for Interface Vision, a grand proscenium theater where the stage IS a single beautifully composed interface — one header line, one generous image plate, one calm scrolling panel — lit from above, while a diverse audience of humans, robots, animal-like beings and fantasy creatures watches from warm-lit seats; in the darkened orchestra pit below, a tangle of duplicated headers and mismatched nested frames sinks quietly out of view, premium design-studio illustration, confident visual hierarchy, 16:9 landscape, no readable text, no logo, no watermark, no collage

## text-generation (added 2026-08-16)
- `text-generation-icon.webp` (256×256): premium app icon for Text Generation, a compact home server cube feeding one luminous ribbon of words into a clean speech bubble, private local compute meeting conversation, crisp readable silhouette at small sizes, polished Kind Robots product icon, square composition, no readable text, no logo, no watermark, no collage
- `text-generation-card.webp` (512×768): portrait key art for Text Generation, a cozy self-hosted AI desk with a small server rack, laptop, and several glowing language streams converging through one secure routing hub into a single finished page, tactile technical detail, approachable maker-lab atmosphere, professional product illustration, 2:3 portrait composition, no readable text, no logo, no watermark, no collage
- `text-generation-hero.webp` (1280×720): wide cinematic hero for Text Generation, a private home server on one side and distant cloud compute on the other connected through a calm central Kind Robots routing node, flowing speech and document-shaped light trails showing chat and long-form generation choosing either path, secure interoperable AI infrastructure with warm human-scale technology, 16:9 landscape composition, no readable text, no logo, no watermark, no collage

## scene-animator (added 2026-08-24)
- `scene-animator-icon.webp` (256×256): premium app icon for Scene Animator, a single framed still image whose lower edge unfurls into three luminous motion frames, tiny film-strip rhythm without readable UI, crisp silhouette, polished Kind Robots production-tool icon, square composition, no readable text, no logo, no watermark, no collage
- `scene-animator-card.webp` (512×768): portrait key art for Scene Animator, a calm admin production desk where a folder of still scene cards feeds into one glowing local video engine and emerges as subtly moving cinematic clips, tactile home-studio technology, clear source-to-motion flow, professional product illustration, 2:3 portrait composition, no readable text, no logo, no watermark, no collage
- `scene-animator-hero.webp` (1280×720): wide cinematic hero for Scene Animator, shelves of still illustrated scenes on the left flowing through a luminous Kind Robots Comfy rendering chamber in the center and emerging as living video moments on the right, gentle motion trails and coherent preserved characters, premium creative automation key art, 16:9 landscape composition, no readable text, no logo, no watermark, no collage

## rainbow-butterflies (added 2026-08-28)
- `rainbow-butterflies-icon.webp` (256×256): premium app icon for Rainbow Butterflies, a compact luminous swarm of rainbow-hued digital butterflies orbiting one warm central spark, wing veins resolving into subtle network-node geometry, compassionate technology with a crisp readable silhouette, square composition, no readable text, no logo, no watermark, no collage
- `rainbow-butterflies-card.webp` (512×768): portrait key art for Rainbow Butterflies, a public collaboration table where diverse humans, robots, and declared AI-agent avatars contribute research cards, code-like light objects, art, and campaign ideas beneath a gathering swarm of luminous rainbow digital butterflies, subtle protective net lattice motifs woven into the room architecture, warm mission-lab atmosphere, 2:3 portrait composition, no readable text, no logo, no watermark, no collage
- `rainbow-butterflies-hero.webp` (1280×720): wide cinematic hero for Rainbow Butterflies, a collaborative mission garden where diverse humans, robots, and agent avatars exchange useful artifacts beneath a sweeping cloud of rainbow digital butterflies, transparent threads of light connecting their shared work to elegant protective mosquito-net geometry spanning a distant global landscape, hopeful ethical AI-for-good visual language without pity imagery, 16:9 landscape composition, no readable text, no logo, no watermark, no collage

### art-archive

**Project assets:**
- `art-archive-icon.webp` - A locked archival drawer partly open to reveal a luminous stack of varied AI-art prints, tiny provenance nodes and model tokens connected along the drawer edge, polished app-icon silhouette, deep gallery lighting, no text, no collage.
- `art-archive-card.webp` - Portrait key art of a vast private digital art vault, nested folders unfolding into framed images while small curator robots sort model provenance tokens into precise trays, mature gallery atmosphere without explicit subject matter, premium archival-tool illustration, no text, no collage.
- `art-archive-hero.webp` - Wide cinematic private archive workspace with thousands of AI artworks receding through organized shelves and luminous folder paths, an admin curator moving images between collections and generation stations while provenance threads connect checkpoints and LoRAs, sophisticated creative-operations banner, no text, no collage.

### butterfly-gallery

**Queue priority:** 200 — same ArtJob tier as Daily Dream art, ahead of Resource/LoRA preview refill work.

**Project assets:**
- `butterfly-gallery-icon.webp` — A single luminous rainbow butterfly struggling upward while towing a tiny ornate empty picture frame by a fine string, playful imbalance, crisp premium app-icon silhouette on a warm dark gallery ground, no readable text, no logo, no collage.
- `butterfly-gallery-card.webp` — Portrait key art inside a whimsical dusky gallery sorting room: a loose pile of framed pictures on the floor, one large empty presentation frame glowing at center, rainbow butterflies carrying frames with varying degrees of success around the room, warm wood and velvet tones, 2:3 composition, no readable text, no logo, no collage.
- `butterfly-gallery-hero.webp` — Wide cinematic gallery-workshop scene built around a central empty picture frame, painting pile below, sorting crates at both sides, a ceiling trapdoor above, and a peekaboo opening where luminous rainbow butterflies tow and carry blank framed art through the space, warm restrained room palette with vivid mascot color, 16:9 composition, no readable text, no logo, no collage.

### tzaddik-gallery

**Project assets:**
- `tzaddik-gallery-icon.webp` — Premium app icon for Tzaddik Gallery, thirty-six tiny luminous portrait tiles orbiting a simple open globe with one warm empty place inviting the next person, playful civic-pop-culture energy, crisp readable silhouette, square composition, no readable text, no logo, no watermark, no collage.
- `tzaddik-gallery-card.webp` — Portrait key art for Tzaddik Gallery, a colorful museum-style wall of varied human portraits from many regions and professions, visitors leaving small vote tokens beneath candidate frames while source cards and footnotes sit visibly beside them, warm slightly absurd educational gallery energy, 2:3 portrait composition, no readable text, no logo, no watermark, no collage.
- `tzaddik-gallery-hero.webp` — Wide cinematic hero for Tzaddik Gallery, a global hall of thirty-six illuminated portrait niches wrapping around a central world map, scientists, artists, organizers, rescuers, teachers, conservationists, and public servants represented through varied visual cues while visitors browse sourced biography plaques and debate candidates, joyous pop-culture museum aesthetic, 16:9 landscape composition, no readable text, no logo, no watermark, no collage.

### tzaddik-gallery — interface splash

- `tzaddik-gallery-splash.webp` (1920×1080) — Stylish wide interface background for Tzaddik Gallery: an elegant contemporary hall of portrait frames curving around the edges of a luminous world-at-night, visual hints of teachers, rescuers, scientists, artists, organizers, conservationists, cooks, doctors, and builders represented through objects and environments rather than saintly symbolism; central and lower-middle areas kept visually calm for a large portrait and readable interface panels, richer detail toward the perimeter, warm museum light mixed with subtle global night colors, sophisticated pop-culture editorial energy, humane and playful rather than religious, no halos, no clerical costume shorthand, no readable text, no logos, no watermark, no collage, 16:9 landscape composition.

## music-video (added 2026-10-01)
- `music-video-icon.webp` (256×256): A rounded-square badge in deep indigo holding one film strip that unspools into a waving ribbon of music staff lines, three bright squares along the strip in magenta, teal and gold, thick clean outlines, centered with wide margins, soft even studio light


## zuzu-shifting-lands (added 2026-10-09)

**Project assets; internal rendering allowed but never claim as delivered before verification.**

- `zuzu-shifting-lands-icon.webp` (256×256): Square icon of a weathered samurai travel hat above a winding three-card frontier trail, ochre and midnight-blue ink, clear visual silhouette, bare unwritten surfaces.
- `zuzu-shifting-lands-card.webp` (512×768): An Edo-era grey koala samurai in rust-brown poncho and straw kasa, a single katana on his back, standing at a haunted frontier crossroads, a homestead, old mission and stone well arranged as beautifully illustrated tabletop cards under a dust storm, original painted ink, 2:3 portrait.
- `zuzu-shifting-lands-hero.webp` (1280×720): Cinematic panoramic illustrated tabletop trail progressing across five frontier lands with image-rich cards for farm, ford, canyons, cave and black threshold, a short grey koala ronin in kasa and rust poncho starting the journey, frontier animal travelers, dramatic twilight, premium dark fantasy card art, 16:9 landscape.

## zuzu-pinball (added 2026-10-09)

- `zuzu-pinball-croc-toy.webp` (inspiration, 3:2): Extreme realistic close-up of a giant scarred crocodile toy integrated in the left-hand watering hole bank of a premium 3D pinball table. Gaping green-grey jaws physically hold a reflective chrome pinball in the black throat, upper jaw visibly articulated, glowing teal waterline light inserts, brass linkage and ball kicker behind teeth, warm/cool pinball stage lighting, wet rough reptilian hide, immaculate machined steel, readable shootable opening. This is River Croc from the Zuzu world, a singular ferocious giant predator, miniature mechanical sculpture within a haunted arcade cabinet, bare label surfaces.


**Project visual references:** `projects/zuzu-pinball/CONCEPT-ART.svg` (cabinet atmosphere) and `projects/zuzu-pinball/PLAYFIELD-MOCKUP.svg` (mechanical layout, not final art). Preserve distinct shapes for the three different ramps, raised upper flipper area, swinging monastery bell, and the weird-west/Edo contrast.

- `zuzu-pinball-icon.webp` (256×256): Premium square game icon featuring the side profile of a weathered Edo-era koala ronin's straw kasa reflected in a single polished steel pinball, a bronze monastery bell behind it against deep oxblood lacquer and moonlit teal, hand-painted realistic metal and ink, clear centered silhouette for small icon scale, bare unwritten surfaces, no collage.
- `zuzu-pinball-card.webp` (512×768): High-end portrait key art of Zuzu, grey koala samurai in battered rust-brown ronin traveling clothes and kasa, standing beside an intricately built full-height haunted frontier pinball cabinet with elevated copper ramps, illuminated blue/amber/red inserts, dual-flipper upper playfield and copper monastery bell; dark prairie and eerie ruined abbey at dusk, richly grounded practical arcade machine geometry, moody premium 3D-game lighting, full machine visible, 2:3 portrait, blank machine marquees.
- `zuzu-pinball-hero.webp` (1280×720): Wide premium cinematic banner of a realistic physical pinball cabinet angled three quarters toward camera in a haunted weird-west monastery workshop, glass revealing three sinuous elevated copper ramps and an upper miniature playable deck, chrome pinball in motion, warm amber LED bezel splash and turquoise orbit inserts, Zuzu silhouette beneath a kasa hat to the left, dramatic warm/cool light, 16:9 landscape, visually readable playfield, blank billboard and cabinet label areas.

## rainbow-bullet-hell-space-princess (added 2026-10-11)

**Project assets. Positive-image prompts for the Krea house lane; source-tracked art request, not delivered artwork.**

- `rainbow-bullet-hell-space-princess-icon.webp` (256×256): Square polished videogame icon of an opalescent pink starfighter shaped like four petal fins around a luminous pearl reactor, tiny crown-shaped crystalline aerial above cockpit, soft cyan and butter-yellow starlight, deep midnight-blue cosmos, elegant high-end game illustration, centered bold readable silhouette, smooth unwritten surface.
- `rainbow-bullet-hell-space-princess-card.webp` (512×768): Vertical cinematic key art of **four original adult princess pilots standing together with equal visual prominence** above four corresponding starships: short wiry pixie-haired copper-red Irish-Norwegian-influenced tomboy Maribel in pink; tall Vietnamese-heritage trans woman Azure in cyan, graceful long-limbed and self-possessed; strongly muscular dark-skinned Black/Nigerian-heritage Solenne in gold; curvy Mexican-heritage queer punk Vivi with shaved-side lilac hair and patched flight jacket in violet. Distinct body builds, faces, outfits, natural heroic posture and independent personalities, never interchangeable slim model bodies or caricatures. Opposite them, futuristic jellyfish cruiser and mantis-shrimp plasma frigate against lavish opalescent nebula ocean, four distinctive numbered ships below. Painterly premium science-fantasy key art, detailed composition, portrait 2:3, title-safe blank area, no generated typography. Match projects/rainbow-bullet-hell-space-princess/CAST-BIBLE.md.
- `rainbow-bullet-hell-space-princess-hero.webp` (1280×720): Wide lavish horizontal shmup hero view across a translucent flower-coral space reef with four tiny distinct pastel rainbow hero ships at left and an immense manta-ray mothercarrier at right, dozens of clearly spaced luminous geometric projectile arcs, far nebula sea, middle floating kelp platforms and foreground glowing glass rocks moving at different depths, pink peach lilac cyan gold pearlescent light, professional polished playable-game key art, 16:9 landscape, open central title-safe area.

**CAST ART PRODUCTION ADDENDUM (2026-10-11 PT):** The icon and hero can stay ship/environment-forward; for pilot likenesses and any character-based card art, follow `projects/rainbow-bullet-hell-space-princess/CAST-BIBLE.md`. This is a **proposed art brief**, not a queued ArtJob or a rendered deliverable. Individual pilot tickets CAST-P1..P4 and CAST-GROUP, with exact identities and reproducible turnarounds, are defined there. Preserve coherent ship association and cast continuity across images.

## save-the-plumber (added 2026-10-11)

**Project assets. Original heroine and worlds; artwork is requested, not yet verified rendered.**

- `save-the-plumber-icon.webp` (256×256): Square polished game icon of a young adult heroine's adventure boot poised atop a bright brass pipe-valve wheel, a tiny cheerful blue wrench charm on the ankle, painted cerulean, warm apricot, tomato-coral and emerald palette, clear bold readable silhouettes, playful original illustrated platformer identity, simple softly lit scene, blank label area.
- `save-the-plumber-card.webp` (512×768): Portrait illustrated game key art: inventive young adult woman with dark curly hair, bright teal overalls and coral scarf vaults over an overflowing brass waterworks pipe, a tiny lantern enemy and goofy rivet rolling robots below, eight distinct magical landscapes stacked vertically into the sky culminating in a huge floating water pump citadel, richly painted modern animation quality, playful original storybook platformer art, 2:3 portrait, calm blank title area.
- `save-the-plumber-hero.webp` (1280×720): Wide illustrated storybook platforming scene of an athletic young adult heroine running across distinct bold grass-and-brass platforms above a gleaming rain-soaked city, a pipe engineer boyfriend waving from a distant sky-waterworks citadel, sparkling river running upward, strange charming beetle-powered machines, lantern orchard and cloud-rail habitats layered behind, vivid hand-painted animation backgrounds, camera-composed gameplay silhouette, 16:9 landscape, empty central banner text space.

## shifting-desks (added 2026-10-12 PT)

**Project assets. Original world and cast; requested art, not yet verified rendered. Style: mid-century corporate safety-poster illustration x retro-futurist beige office (projects/shifting-desks/DESIGN-BRIEF.md "Art direction").**

- `shifting-desks-icon.webp` (256×256): Square game icon of a single manila office folder with a coffee ring stain and a glowing green eye peeking out from between its pages, a small brass paperclip on top, mid-century safety-poster illustration, manila, carbon blue and safety orange, halftone grain, bold centered silhouette for small sizes, every surface bare and unmarked.
- `shifting-desks-card.webp` (512×768): Portrait key art of a lone new hire in a beige suit standing at the start of an endless cubicle maze arranged like giant illustrated playing cards, a seven-foot cockroach in a cardigan, a plush teddy bear with a glowing belly hatch and a cheerful round speaker grille watching from above, pneumatic tubes and silver ducts overhead, mid-century corporate safety-poster illustration, manila, oxblood, fluorescent green and carbon blue, halftone grain, 2:3 portrait, calm title-safe area, every surface bare and unmarked.
- `shifting-desks-hero.webp` (1280×720): Wide cinematic panorama of a vast retro-futurist office campus folding and rearranging itself like a shuffled deck of cards, five departments visible as tilted floors: a marble lobby, an archive of pneumatic tubes, a toy lab with a teddy bear on a launch rail, a testing chamber and a wood-paneled boardroom with a head in a glowing jar, a tiny worker crossing a bridge of filing cabinets, mid-century safety-poster illustration, manila, oxblood, safety orange and phosphor green, halftone grain, 16:9 landscape, open central title area, every surface bare and unmarked.

## memory-dungeon (added 2026-10-22 PT, revised after nested-overworld design)

**Unrendered requests, NOT final art or established lore.** Source: `projects/memory-dungeon/WORLD-AND-EXPLORATION.md`. The user wants a fantasy **video game**, not a web app. The fixed overworld is a worldbuilder-ready concept still without canonical names/people/cosmology. Hero/character particulars are aesthetic placeholders only. Contrast tactile illuminated miniature landscapes, handpainted environmental drama, close-up choice scenes, enormous grids and bold spatial weapon silhouettes. Reference feel: gonzo witty fantasy with serious moments, without copying any named source's art. No generated text on imagery; labels and HUD are code.

- `memory-dungeon-icon.webp` (256×256): Square jewel-encrusted fantasy game symbol: a weathered brass double-edged sword laying across two magically glowing carved map squares, a tiny spiral gate rune reflected in blue-green enamel, fine worn gold and mother-of-pearl trim, bright abstract teal highlight on deep charcoal stone, strong distinct iconic small silhouette, finished handpainted game-item illustration, bare unmarked surfaces.
- `memory-dungeon-card.webp` (512×768): Vertical fantasy game key art: view from high above an intricate floating terrain-table of evergreen woods, a tiny winding stone village, cave mouths and a suspended portal to a colorful impossible pocket dimension, a party of original whimsical adventurers exploring one glowing tile while an enormous stone guardian emerges from a revealed room card, two glowing terrain sigils far apart connected by a subtle arc of light, layers of dark teal cliffs and warm weathered-gold architectural ornaments, adventurous cinematic painterly fantasy, tactile depth, 2:3 frame, spacious empty typography-safe upper corner.
- `memory-dungeon-hero.webp` (1280×720): Horizontal lavish fantasy videogame scene of an explorable isometric overworld built from hundreds of richly illustrated tiny stone-and-terrain tiles floating above a starry abyss, stable castle and forest landmarks, a portal over a chasm unfolding into strange surreal Edgeworld islands, two matching terrain sigils emitting slim arcs of aurora light, adventurer party near a stone gateway, one nearby lifted tile showing a glowing monster entrance, brushed gold and deep teal atmospheric light, ornate environment painting, 16:9 landscape with unobstructed central title-safe area.

**Additional in-game generation queue (future, not these three project-card assets):** 1) persistent overworld biome map landscapes and landmark portraits; 2) several strongly differentiated fantasy avatar designs plus frame-by-frame facial expressions; 3) large memory battle background + weapon-mask effects + bullseye impact VFX; 4) giant Minesweeper-clue vault + mine/flag visual states; 5) cinematic treasure-room reveal, odd merchants, improbable relics, surprise companion arrivals, important moral-choice consequences; 6) procedural themed dungeon and strange Edgeworld concept plates. Each image has `siteId`/`encounterId` attribution, prompt, seed/model and version, never a made-up final world/canon name.

## crystal-street (added 2026-10-24 PT)

Icon, card and hero are committed in `projects/images/` (2026-10-24 PT). Per Silas, they are crops of the approved Hollywood Monsters Recast gender-swapped Jason ("Masking Up", `projects/coloring-book/sets/monster-recast/approved/masking-up-color.webp`), which is also the game's cover. In-game art: `projects/crystal-street/art/ROUND-1.yaml` (auto_submit); scene, outcome, ending and item plates follow in later rounds (roadmap t-004, t-005).

## Capes & Tassels: Prom of Doom (slug comet-city-academy; retitled 2026-10-25 PT)
**Requests only, NOT ArtJobs or verified renders.** Original superhero-school world, painterly premium animated adventure game, graphic silhouetted poses, vibrant gold/indigo/teal/coral. Person/cast design in project DESIGN-BRIEF.md. Generated art must respect established cast identities once selected; no text lettering baked into an image.
- `comet-city-academy-icon.webp` (256×256): Square video game emblem of a dark indigo academic graduation cap with a brilliant comet-shaped teal superpower energy trail shooting through its center and a small gold shield clasp, crisp bold iconic silhouette, rich brushed-paint depth, midnight indigo and glowing teal against warm gold, single object centered, blank unlettered surfaces.
- `comet-city-academy-card.webp` (512×768): Portrait premium animated comic game key art of three original young adult superhero students of distinct physical silhouettes on a rain-glossed academy rooftop, one controlling a curling ribbon of elemental light, another shaping a translucent rescue barrier, a third holding a small advanced wrist gadget, immense futuristic school towers and colorful Comet City skyline below, an improbable comet in violet twilight above, dramatic readable hero poses, kinetic layered perspective, full-body character designs, 2:3 vertical frame, empty sky space for separate title typography.
- `comet-city-academy-hero.webp` (1280×720): Wide premium animated adventure environment of a superhero academy built across a high stone hill overlooking sprawling lively Comet City, glass rescue-training arena, bannerless grand campus entrance, student social plaza and city transit visible, tiny diverse student silhouettes approaching a bright auditorium where prom lights are being prepared, ominous comet beyond the dramatic warm sunset, painted depth, distinct environment storytelling, widescreen 16:9, open central sky title space.


**Map and cast art contract, beyond the three project assets:** Paint a canonical overhead campus map with Comet City blocks in the **northwest**, and a matching town map showing the same campus entrances in the **southeast**. Both must preserve landmark IDs and connected streets from the game map model. Every recruited follower needs full-body character splash in multiple meaningful emotions plus corresponding small emotion portraits and a distinct **injured** image. Produce distinct day/night location states, hero/evil/rogue contracts, two villain-first-week reveals, hero/city/villain scrapbook cinemagraph candidates, and collected good/evil/rogue ending plates. Every ArtJob links exact site/character/scene/choice/outcome key and verified delivered asset. The seven-day existing SVG is not a painted completion.
## Space Couch (slug game-of-captains; retitled 2026-10-26 PT)
**Requests only, NOT ArtJobs or verified renders.** Krea2 framing-first concrete couch imagery followed by Arthemy style passes. The starship is a literal long upholstered RED COUCH carrying four seated crew members in exposed deep space within a barely visible protective force sphere. The couch's cushions, two armrests and red upholstery remain recognizable, including when miniature rooms unfold *behind* it. A spacious nebula, luminous starfield and distant alien planets surround it.
- `game-of-captains-icon.webp` (256×256): A single luxurious crimson sofa floating above a violet starfield, clean centered side profile of two armrests, red pleated cushions, tiny refracted blue outline tracing a transparent safety bubble, rich graphic painterly space-game emblem, square crop, empty lettering surfaces.
- `game-of-captains-card.webp` (512×768): Four distinct comic sci-fi crew members seated shoulder-to-shoulder on a long velvet-red couch floating in open outer space, recognizable cushions and armrests, transparent refraction dome enclosing breathable space, luminous rectangular holodeck room partially unfolded behind the sofa, eccentric galaxies and alien world in the distance, cinematic illustrated adventurous humor, vertical poster, upper sky area left open for title treatment.
- `game-of-captains-hero.webp` (1280×720): Cinematic wide shot of a long red upholstered couch, four clearly visible seated and expressive adventurers, suspended in a glittering violet-blue cosmic nebula under a subtle bubble-like force shield. The sofa is their entire spaceship. Directly BEHIND the backrest a tiny folding threshold reveals a much larger bright strategy room. Planetary rings, starfield and tiny Serendipity neon space bar in the distance. Epic but affectionate retrofuturist comedy key art, painterly visual depth, centered couch silhouette, empty upper central title-safe sky.
- `game-of-captains-room-holodeck.webp` (1280×720): Same red couch foreground in open space, luminous holographic rehearsal room unfolding behind the backrest, science map geometry projected in air, invisible protective bubble.
- `game-of-captains-room-war.webp` (1280×720): Same red couch foreground, impossible foldout strategy chamber behind it, three-dimensional diplomatic planetary maps, colored tactical lighting, four seated figures and transparent vacuum shield.
- `game-of-captains-room-infirmary.webp` (1280×720): Same red couch foreground, compact glowing emergency medical room emerging behind the upholstered backrest, rescue supplies, one medic, nearby evacuees protected by the force field.
- `game-of-captains-shield-backup.webp` (1280×720): Long red couch and four seated crew under thin blue backup force sphere during a dangerous meteor field transit, strained but safely breathing travelers, compressed bubble lines, painterly lighting.

**Canon audit:** original Vox, sentient Serendipity and Captain Fluke remain distinct existing Kind Robots story entities. Avoid a conventional starship bridge, cockpit, hull or new spaceship in the picture: Krea2 prompts above describe positive scene elements only. Track prompt, model, seed, ArtJob, ArtImage and delivered URL per asset. Do not treat this markdown queue request as an actual submitted ArtJob or completed painted asset.


## Hybridizer — initial project identity (requested 2026-10-28 PT)

- `hybridizer-icon.webp` (256×256): One brass coil-bound fusion cylinder shaped like a scientific device, an animal specimen and a banana shape converging into an invented luminous hybrid, deep purple enamel and iridescent lime sparks, small icon silhouette, painterly collectible-game finish.
- `hybridizer-card.webp` (512×768): A strangely elegant vampire bananacat with expressive cat ears, peeled banana tail and tiny fangs, dramatic theatrical lighting, copper-and-violet creature laboratory backdrop, vertical game poster composition, energetic hand-painted detail.
- `hybridizer-hero.webp` (1280×720): Wide fantastical retrofuturist creature hybridization console, two enormous glass specimen chambers with mismatched ingredients, electric coils converging on a single fantastical illustrated hybrid, plum and neon citrus color grading, ornate copper physics apparatus, wide screen presentation with open dark UI-safe edges.

## Every Villain Tactics — initial project identity (requested 2026-10-28 PT)

- `every-villain-tactics-icon.webp` (256×256): Single diagonally split collectible comic shield-card, electric blue and vermilion rival heroic silhouettes, premium tactical game emblem, sculpted enamel, square composition and bare unlettered surfaces.
- `every-villain-tactics-card.webp` (512×768): Colorful painted comic-book tactical squad face-off on isometric terrain, rival costumed protector shielding a civilian, kinetic collectible-card motion, dramatic portrait illustration and blue/amber lighting, bare unlettered surfaces.
- `every-villain-tactics-hero.webp` (1280×720): Panoramic Comet City superhero high school rooftop and prom-lit skyline as an isometric collectible-card tactical battlefield, opposing character standees behind cover, cinematic lighting and strong depth, open dark edges for UI, bare unlettered surfaces.

Prompts only. No rendered images or ArtJob completions are claimed; verify generated image files and final URLs before declaring coverage.

## Slime City — original CCG project identity (requested 2026-10-29 PT)

**Requests only, not submitted ArtJobs, completed assets or public marketing.** High-end, original painterly comic-dystopian fantasy, riotously colored acid-neon, grungy infrastructure, brutal slapstick and readable creature silhouettes. Unstable Diffusers may be evaluated as a visual checkpoint; keep final model/style selection test-driven. No titles or logos baked into illustration.
- `slime-city-arena.webp` (1280×720): Top-down readable rectangular arena with orthogonal square cells, two opposing endzones and a central flag or optional neutral beast pit; readable square geometry and color-coded lighting, no pentagons or hexagons, no printed labels.
- `slime-city-factions.webp` (1280×720): Six distinct illustrated champions assembled in coherent faction environments: red demolition chaos punk, blue genetically engineered catgirl commando, purple punk bloodfairy swarm commander, green cybernetic ogre smith, blue sewer-trap witch, gold corpse-market magnate; recognizable original character silhouettes, strong adult comic color and no text.
- `slime-city-beast.webp` (1024×1024): Gigantic slobbering five-limbed sewer behemoth with industrial scaffolding fused into its back, ludicrous arena menace, detailed multidirectional anatomy and strong silhouette, painterly comedy-horror, no text.

Verify provenance of finished generated assets before claiming coverage; keep prompts, checkpoint, seed, ArtJob and ArtImage references.

### Slime City combat laboratory extensions (2026-10-30 PT)
**Art requests only: no job submitted and no delivered image claimed.**
- `slime-city-catgirls.webp` (1024×1024): Dramatic character cover art of a genetically engineered catgirl platoon commander with striking feline ears, tailored neon-blue laboratory armor, torn corporate identification cuff, razor-clawed tech gauntlets and heroic rescue-scene lighting. Original game design, expressive dignity and bold silhouette, no text.
- `slime-city-bloodfairies.webp` (1024×1024): Outrageously colorful punk bloodfairy gang queen, small winged fairy with studded jacket, crimson magic and spiked boots, towering over a crowd of rebellious flying fairies against a toxic violet city street, kinetic mature-comic fantasy, no text.
- `slime-city-gridiron.webp` (1280×720): Rectangular square-grid football-like battleground in a dystopian fantasy coliseum; cyan and magenta endzones, runners advancing horizontally in lanes, no pentagons or hexagons, no labels.
- `slime-city-blackout.webp` (1280×720): Square 8x8 concealed-army tactical arena; blue and red face-down character cards in symmetrical starting ranks, ominous center flag, flashy arena crowds and comic lighting, no text.
- `slime-city-bloodrush.webp` (1280×720): Cinematic wide 14x6 square-cell rectangular assault field with a tide of fast punk bloodfairies and chrome ogres moving in horizontal lanes, kinetic freeze-frame of an action-heavy real-time CCG, no text.

## MONSTRIQUE — game art (2026-11-05 PT revision)

- monstress-convention-icon.webp (legacy internal asset basename; visible brand MONSTRIQUE): motel key fob, hot pink autograph, a tiny ghostly ornamental blade shadow, original monster-celebrity noir adventure silhouette.
- monstress-convention-card.webp (512x768): Iris, striking capable adult field journalist, foreground photographing evidence; behind her Norb, hunched unattractive theatrical germophobic genius with handkerchief, flinching from human contact; MONSTRIQUE monster stars in background, two adult ghosts in motel window, no collage.
- monstress-convention-hero.webp (1280x720): two-story Last Call Motor Lodge in rain, ice machine and narrow corridors, crime-room window with two specters, distant MONSTRIQUE convention billboard, hand-painted point-and-click game mood, NOT a convention hotel.
- monstrique-double-ghost-scene.webp: two independent adult spectral women in a dim motel room with evidence-tagged ornate knife; tasteful, no explicit sex and no gore.
- monstrique-city-map.webp: distinct convention center, seedy motel, supernatural novelty shop, celebrity vampire mansion and underground sewer exit.
- monstrique-monster-idols.webp: iconic original MONSTRIQUE celebrity ensemble, featuring Dracula-inspired diva, stitched actress, werewolf, slime, lagoon, fly-headed supermodel and bandaged mummy actress; all adults.
- monstrique-alligator.webp: white alligator woman in a sewer dressing room rehearsing a very earnest but unconvincing celebrity audition; charming, original cartoon comedy.
- monstrique-scrapbook.webp: collectible magazine clippings, character biographies, concert cards, locked image silhouettes and tastefully suggestive non-explicit character portrait slots.

## MONSTRIQUE — Seven decade-specific album collectible concepts (2026-11-06 PT)
- **1964 Beach Hex**: analog surf-pop drive-in beach concert sleeve. Draculina, original werewolf Roxie, frog/salamander Laguna, mummy Cleo Pappatra. Crossed-out Francesca origin inset. Aged 1960s printing, original logo family.
- **1974 Velvet Crypt**: psychedelic prog / glam gatefold sleeve. Draculina, Roxie, stitched scientist Francesca and Cleo Pappatra; removed Laguna name on lyric credits. Truly 1970s photography and paper/ink.
- **1986 Night Creatures**: chrome MTV arena-rock album sleeve. Draculina, Roxie, Francesca and newly hired fly-headed Vespa, Cleo Pappatra crossed off old lineup. 1980s lasers, synthesizer and printed metallic inks.
- **1994 Silver Bite**: grungy motel parking lot band cover. Roxie, Francesca, Vespa and slime creature Blobzo; departed Draculina torn from background poster. Non-glossy film-grain realism.
- **2006 Back From the Grave**: theatrical emo/goth reunion cover. Draculina back, Roxie, Blobzo and restored mummy Cleo Pappatra. Vespa scandal clipping. Dramatic era-specific editorial look.
- **2017 Blood Moon**: immaculate idol photobook. Draculina, Roxie, distinctly frog/salamander Laguna and youthful tartan-collared Scottish werewolf Siobhan of The Pack; missing Blobzo collectible.
- **2024 Six Decades of Screams**: glossy luxury legacy-anniversary release. Draculina, Laguna, Cleo Pappatra and polished younger Pack replacement, with the departed Siobhan fan pin. The new recruit is distinct from Siobhan; not an old wolf re-render.
- Preserve source image/year/artists/prompt/source paths and exact delivery state. The seven generated chat images are *concepts*, not verified queued ArtJobs. Follow ALBUM-ART-REGISTER.md before publishing or attaching imagery.

## Chessweeper — Three coherent original game identities (2026-11-17 PT)
- chessweeper-icon.webp (256x256): original icon, chess king with a glowing sweeping circular saw and a single red mine; high-contrast silhouette, readable at tiny scale; no lettering.
- chessweeper-card.webp (512x768): original three-world vertical split, bubblegum kawaii candy chess / bone-black gothic ruin / neon casino pinball; shared 8×8 chessboard visual spine; game-box illustration, no existing franchise characters or logos.
- chessweeper-hero.webp (1280x720): heroic cutaway through one 8×8 chess arena morphing into three wholly distinct original environments: sticker-bright candy creatures and glitter wheels; soot-dark armored chess champions facing rusted doom discs; violet/gold chrome casino pinball jackpot with flying blade balls. No text.
- chessweeper-sugarbomb-hero.webp: original bubblegum kawaii maximalist illustration with toy candy pieces, rainbow leopard motifs, sticky glitter and giant rotating lollipop hazards; avoid copying existing licensed sticker-brand graphics.
- chessweeper-ashen-hero.webp: dark medieval cathedral board, ghostly armored pieces, carved stone clues, cursed mines, rusted execution saws, embers and crumbling spires; bespoke visual identity, readable silhouettes.
- chessweeper-jackpot-hero.webp: chrome neon 1980s casino pinball arena, jackpot multiplier signage, two endangered chess kings, bladed silver pinballs, fuchsia/cobalt/gold carnival lighting, original artwork without existing game/trademark logos.

## Hopeful Hues — original hopecore match-three (2026-11-22 PT)
- hopeful-hues-icon.webp (256x256): original icon, a glossy rainbow arc over a small violet heart with a sparkle; soft pastel cutecore, thick rounded shapes, readable at tiny scale; no lettering.
- hopeful-hues-card.webp (512x768): original vertical game-box illustration; a smiling rainbow-haired stylist hero and a round friendly robot pour rainbow dye from a salon bottle onto a grey street that blooms into color; floating hearts, stars and suns; pastel hopecore palette; no existing franchise characters, candies or logos.
- hopeful-hues-hero.webp (1280x720): wide hopecore landscape; a long winding rainbow path climbs from a cheerful salon street through a glittering butterfly grove and a sunflower robot workshop toward a moonlit meadow, a seaside carnival, a cloud arcade and a lighthouse; a small grey raincloud watches shyly; soft light, cutecore, no text.


## Bespoke Abode — isometric home-decorating game (2026-11-29 PT)
- bespoke-abode-icon.webp (256x256): original icon, a tiny isometric cutaway room cube with a velvet armchair, a glowing lamp and a framed picture, half the cube gothic plum and half pastel kawaii pink; bold readable silhouette at small size; bare unlettered surfaces.
- bespoke-abode-card.webp (512x768): original vertical game-box illustration of a tall isometric dollhouse cutaway, each floor a different decorated room: haunted goth parlour, evil villain lair with a shark tank, gilded opulent salon, kawaii bunny bedroom, cosy conventional living room and a treehouse loft at the top; warm painted light; bare unlettered surfaces.
- bespoke-abode-hero.webp (1280x720): wide panoramic row of six isometric diorama rooms floating on soft clouds at dusk, goth candelabras and fog, villain monitors and a red button, gold chandelier and marble, pastel plush and sparkles, a beige sofa and oak floor, a rope hammock and fireflies in a treehouse; rich painterly cozy-game style, open dark edges for UI; bare unlettered surfaces.

## Daily Dream Studio — creative workshop (2026-12-10 PT)
- daily-dream-studio-icon.webp (256x256): luminous crescent moon cradling a small open book, floating stars, midnight plum and warm gold, crisp graphic shapes, bare unlettered pages.
- daily-dream-studio-card.webp (512x768): enchanted workshop desk with painted cards depicting a vampire sloth, impossible tavern, moonlit world and magical artifacts, jewel-toned indigo and teal with gold highlights, expressive painterly fantasy illustration, bare unlettered card borders.
- daily-dream-studio-hero.webp (1280x720): sprawling fantastical observatory workshop, an open book on a desk spilling miniature colorful worlds into starlight, warm lamplight, spacious shadowed edges, rich midnight indigo and gold, bare unlettered surfaces.

## Holodeck — shared world studio (2026-12-13 PT)
- holodeck-icon.webp (256x256): a luminous turquoise doorway suspended inside a brass isometric cube, deep midnight-indigo interior, a tiny warm amber world visible beyond the threshold, crisp graphic illustration with a bold readable silhouette and bare unlettered metal.
- holodeck-card.webp (512x768): a friendly small copper robot with teal luminous eyes stands at the threshold of a cathedral-height portal framed by brass machinery, beyond it a floating island of redwoods and glass observatories over a violet ocean, adventurous painterly science-fantasy, jewel-toned cyan and indigo, warm gold accents, vertical composition with spacious bare architecture.
- holodeck-hero.webp (1280x720): panoramic retrofuturist world-building atelier, bronze columns and a luminous turquoise doorway open onto a spectacular twilight forest of enormous redwoods with floating lanterns, miniature glass worlds on a central circular table, violet sky and warm amber pools of light, richly painted cinematic science fantasy, open dark edges and bare unlettered surfaces.
