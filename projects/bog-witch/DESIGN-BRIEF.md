# Bog Witch: Design Brief

*The bog provides. The bog takes away. The bog has favorites.*

Silas's pitch of 2026-12-28 PT, saved whole: his own words, the production art direction and the design he sent with
them. Only the layout is changed (tables and lists instead of pasted text). Everything an agent added is in section 13.
The rules as they are actually played, with the reason for each choice, are in [RULES.md](RULES.md).

- **Where it runs:** Kind Robots at `/play/bog-witch` on phone and desktop, and Holodeck in VR, in one match.
- **Governing principle:** mechanical simplicity, artistic extravagance.

Sections: [his words](#0-in-silass-words), [production art](#production-art-direction), [core](#1-the-core-gameplay),
[the bog](#2-tempting-the-bog), [cards](#3-the-cards), [screen](#4-the-actual-game-screen), [art](#5-art-direction),
[front page](#6-front-page-and-tutorial), [Holodeck](#7-holodeck-vr-environment), [CPU](#8-cpu-personalities),
[achievements](#9-achievements), [sound](#10-sound-design), [roadmap](#11-development-roadmap),
[what not to build](#12-what-not-to-build), [agent notes](#13-agent-notes).

## 0. In Silas's words

> New game pitch. Not as elaborate as some of my other designs, so I want us to focus on elegance , art, playtest, etc. I
> want a press your luck + drafting style game system, like the eponymous game, or Yahtzee, or that game where you play
> strippers? Or others where you can decide how much you want to risk . Same as our other games, we should have versus cpu
> or humans, vr environment play, card based interactions. The game will be called "Bog Witch" and the purpose will be to
> fight each to be the best bog witch. Beyond that, give me a design. 20 minute games, light strategy, easy to learn. Front
> end should be a splash screen, one screen, a three step tutorial screen on main page along with the larger tutorial
> instructions in the tutorial sidebar. Achievements. Custom art.
>
> Those game screens are ok for mockups but absolutely no svg in the final product in terms of "art". We want designs
> images, frames, backgrounds, animations, icons, etc

## Production art direction

Absolutely. The wireframes are layout references only, not production assets. Bog Witch should look like a
professionally illustrated tabletop game brought to life, not a web application wearing a witch hat.

Every visible artistic element should receive intentional design treatment.

| Asset | Production requirement |
| --- | --- |
| Splash screen | Full-bleed custom illustration with bespoke title lettering |
| Game background | Layered, richly illustrated bog environment |
| Card illustrations | Unique artwork for every card |
| Card frames | Ornate, illustrated transparent assets for each card category |
| Card backs | Intricate occult botanical designs |
| Ingredients | Individually illustrated transparent icons |
| Buttons | Themed textures, borders and interaction states |
| Witches | Distinct character portraits and expressions |
| Achievements | Custom illustrated medallions |
| Tutorial | Three bespoke instructional illustrations |
| Effects | Animated smoke, spores, bubbles, curses and magical flourishes |
| VR environment | Textured 3D scenery, props, familiars and animated cauldrons |

### Make the bog breathe

The environment should respond to gameplay:

- **Foraging:** reeds part, water ripples, ingredients emerge from the murk.
- **Curses:** eyes open beneath the water, colors shift, shadows grow.
- **Drafting:** cards emerge from curling tendrils of magical smoke.
- **Banking:** ingredients tumble into the cauldron.
- **Bogburst:** an extravagant eruption of animated swamp magic.
- **Victory:** mushrooms bloom, familiars celebrate and the bog crowns its champion.

Ambient animations should continue between turns, with reduced-motion settings available.

### Production standards

- No SVG-generated artwork.
- No emoji substitutes for illustrated icons.
- No procedural geometric scenery masquerading as finished art.
- No generic gradients standing in for illustrated backgrounds.
- No baked-in card statistics or rules text that would prevent balance changes.
- Consistent artistic style across all generated assets.
- Optimized WebP backgrounds, transparent PNG/WebP elements, animation spritesheets and textured GLB models for VR.
- Responsive composition without sacrificing readability or artwork.

### Art approval and polish

I would establish a visual style bible before batch-generating assets: three candidate art styles, sample cards, a splash
screen, ingredient icons and a witch portrait. Once a style is selected, everything else follows that visual language.

The roadmap should include dedicated art direction, animation, sound, visual consistency and human playtesting passes,
rather than treating them as optional finishing touches.

The advantage of Bog Witch's deliberately modest mechanical scope is that we can lavish attention on presentation. I'd
rather have 36 exquisitely illustrated cards than 300 adequate ones.

**Mechanical simplicity. Artistic extravagance.** That's the governing principle for this project.

## The premise

Every hundred years, the Great Bog holds a competition to determine its supreme witch. Its inhabitants gather
ingredients, brew questionable concoctions, recruit familiars and tempt the ancient things lurking beneath the duckweed.

The winner earns the title of **Her Most Moist Majesty**.

I would make this a spiritual cousin of *Quacks of Quedlinburg*, *Can't Stop*, *Push* and *Yahtzee*, with a little
competitive card drafting. The central mechanic should be sufficiently entertaining that we don't need dozens of
additional systems.

| Game length | Players | Complexity | Platforms |
| --- | --- | --- | --- |
| 15–20 min | 2–4 | Light strategy | Desktop · Mobile · VR |

## 1. The core gameplay

Each game lasts six rounds, representing six nights leading up to the Great Bog Sabbath. Every round consists of three
phases.

1. **Forage.** Draw ingredients from the bog, one card at a time. Keep drawing to improve your haul, but accumulate three
   curses and your entire haul for the night is lost.
2. **Draft.** Spend your gathered ingredients to claim cards from a shared market of spells, familiars and potions.
   Witches who stopped foraging earliest get first choice.
3. **Bewitch.** Brew potions, activate abilities, interfere with rival witches and accumulate Renown. Permanent familiars
   remain with you for subsequent nights.

The important tension is that stopping early gives you safety **and** drafting priority. Greedy witches may have more
resources but fewer desirable cards to choose from.

## 2. Tempting the bog

The initial shared foraging deck contains 60 cards.

| Ingredient | Cards | Purpose |
| --- | --- | --- |
| Mushrooms | 12 | Common brewing ingredient |
| Toads | 10 | Transformation magic |
| Bogweed | 10 | Protective magic |
| Bones | 8 | Hexes and necromancy |
| Will-o'-wisps | 5 | Wild ingredients |
| Curses | 15 | Dangerous discoveries |

Curses have no inherent resource value. Your third curse causes a **Bogburst**, destroying your unbanked haul.

The discard pile is public, allowing observant players to estimate the remaining danger.

The pitch included a small playable prototype of this mechanic: a harvest count, a three-step curse meter, the line
"Something stirs beneath the water.", the chance of busting on the next draw, and the buttons Forage again, Keep harvest
and New night.

## 3. The cards

I'd launch with 36 distinct draftable cards, divided into three categories. Each deserves bespoke artwork. No filler
cards.

| Card | Category | Cost | Effect |
| --- | --- | --- | --- |
| **His Royal Toadness** | Familiar · Permanent | 2 toads | The first toad you gather each night counts as two. |
| **Moonshine of the Damned** | Potion · Scoring | 2 mushrooms, 1 wisp | Gain 5 Renown. Gain 2 additional Renown if you stopped foraging with two curses. |
| **The Inconvenient Boot** | Hex · Competitive | 1 bone, 1 bogweed | A rival's first ingredient next night must be discarded. |
| **The Dramatic Opossum** | Familiar · Permanent | 2 bogweed, 1 bone | Once per game, survive a Bogburst and retain half your ingredients. |
| **Extremely Questionable Tea** | Potion · Scoring | Any 3 different ingredients | Gain 4 Renown. No questions asked. |
| **The Hat That Knows Too Much** | Familiar · Permanent | 2 bones, 1 wisp | Once each night, peek at the next foraging card before deciding whether to draw. |

Familiars provide light engine building. Potions provide victory points. Hexes provide interaction.

I would cap each witch at three active familiars and one hex played per round. We want interesting combinations, not an
accounting exercise or a game where someone spends fifteen minutes being bullied by three other witches.

## 4. The actual game screen

The wireframe, top to bottom: a bar with the title, "Night 3 / 6" and a menu; one plate per witch with portrait and
Renown; the Bog Market, five cards in a row labelled by category; your harvest beside the curse meter; two large buttons,
Forage again and Keep harvest; and a line of small links, Familiars, Spellbook, Discard pile and Help. It is a layout
reference only.

*Functional layout concept. The production version should replace the schematic background with richly illustrated
scenery.*

One screen. No scrolling during gameplay. No sprawling dashboard.

The cards, cauldron, opponents, harvest, curse meter and available actions should all be immediately visible. Secondary
information belongs in popovers and drawers.

Card text must be readable before selection, with enlarged previews available on hover, tap or VR inspection.

## 5. Art direction

**Gothic botanical maximalism meets affectionate grotesquerie.**

I want witches who look like they've lived in the bog for centuries and consider personal hygiene a suspicious foreign
practice.

- Ornate botanical card borders, hand-lettered titles and expressive illustrations.
- Moss green, bruised purple, amber, peat black and luminous turquoise.
- Strange familiars with memorable personalities.
- Animated bubbling cauldrons, drifting spores, fireflies and rippling water.
- Witches from different folklore traditions, with varied ages, shapes and appearances.
- Humorous flavor text on every card.

The art should be collectible in its own right. An illustrated spellbook allows players to browse the entire collection
outside matches.

## 6. Front page and tutorial

The splash page should be a single beautifully composed illustration with the main menu integrated into the scene. The
three-step tutorial is always visible on the main page.

1. **Forage.** Gather ingredients. Stop before your third curse.
2. **Draft.** Spend ingredients. Claim the best available cards.
3. **Bewitch.** Brew, hex and earn Renown. Highest score wins.

The tutorial sidebar contains the complete rules, illustrated examples, card explanations and an optional guided first
round. Nobody should be forced through a lengthy tutorial before playing.

## 7. Holodeck VR environment

The VR version takes place around a circular table beneath an enormous hollow tree in the middle of the bog.

Players physically reach into the bog to draw cards, place ingredients into their cauldrons and select draft cards
floating above the communal table.

Each witch has a personal workstation. Familiars inhabit the surrounding space rather than merely appearing as static
cards. An acquired toad might hop onto your table and occasionally croak indignantly.

A Bogburst should be a theatrical event: purple smoke, a belch from the cauldron and something enormous laughing beneath
the water.

VR and non-VR players share the same rules, multiplayer sessions and timing. Physical dexterity confers no competitive
advantage.

## 8. CPU personalities

Rather than simply making harder opponents luckier, give them distinct risk tolerances and drafting preferences.

| Witch | Personality |
| --- | --- |
| **Granny Rot** | Cautious, prioritizes reliable scoring |
| **Mad Mabel** | Reckless, frequently risks a third curse |
| **Auntie Newt** | Builds familiar combinations |
| **Petunia the Petty** | Favors competitive hexes |
| **Mother Mire** | Adaptive, tracks remaining cards and opponents |

Difficulty changes decision quality, not draw probabilities. Every CPU player obeys the same rules as human players.

## 9. Achievements

| Achievement | How it is earned |
| --- | --- |
| **Her Most Moist Majesty** | Win your first game. |
| **Two Eyes Too Many** | Bank a harvest with two curses on three consecutive nights. |
| **The Toad Agenda** | Win with three toad-themed familiars. |
| **Swamp Happens** | Suffer three Bogbursts in one game. |
| **Organic Witchcraft** | Win without playing a hex. |
| **Petty in Perpetuity** | Successfully play a hex every night. |
| **A Fungus Among Us** | Bank ten ingredients in a single harvest. |
| **Against All Odds** | Win after entering the final night in last place. |

Achievements unlock cosmetic cauldrons, card backs, witch hats, familiars' alternate appearances and decorative
workstation items. No competitive advantages or grinding requirements.

## 10. Sound design

The bog should feel alive even when nobody is taking a turn.

A musical bed of bassoon, plucked strings, wooden percussion, distant frogs and dripping water. The ambient sounds
gradually become part of the music.

Each curse introduces a dissonant musical layer. Banking a harvest resolves the tension. Drawing a third curse produces a
ridiculous orchestral collapse.

Each ingredient has its own recognizable sound. Players should eventually recognize a toad draw without looking at the
screen.

## 11. Development roadmap

I would deliberately keep this project smaller than Slime City or WizBattle. The extra development time should go into
refinement rather than feature accumulation.

| Phase | Deliverable |
| --- | --- |
| 1. Rules | Deterministic game engine, seeded randomness, complete turn lifecycle |
| 2. Prototype | Functional single-screen game with CPU opponents |
| 3. Balance | Automated simulations, card tuning, risk analysis |
| 4. Multiplayer | Human lobbies, reconnection, private rooms, authoritative game state |
| 5. Art | Custom card illustrations, splash screen, witches, animated effects |
| 6. Presentation | Responsive layout, tutorials, accessibility, sound design |
| 7. Holodeck | Dedicated bog environment and physical card interactions |
| 8. Playtesting | Human feedback, balance revisions, polish passes |
| 9. Release | Achievements, statistics, spellbook, public launch |

### Playtesting requirements

Before considering Bog Witch finished, I'd want at least 10,000 automated matches and several rounds of human
playtesting.

| Metric | Initial target |
| --- | --- |
| Time to learn | Under 2 minutes |
| Average match | 15–20 minutes |
| First-player advantage | Minimal |
| Bogburst frequency | 15–25% of player rounds |
| Dominant strategy | None |
| Player elimination | None |
| Waiting between decisions | Under 15 seconds in typical play |

These are proposed balance targets, not measured results. The card counts, six-round structure and scoring economy should
all remain tunable until testing demonstrates that they work.

## 12. What not to build

**These are scope limits for every agent.** No campaign. No booster packs. No sprawling skill trees. No crafting economy.
No hundreds of cards. No mandatory account progression.

Bog Witch should be the sort of game someone discovers in Kind Arcade or Holodeck, plays with their family, and
immediately asks for another round.

A small game with an extravagant personality. Thirty-six excellent cards, one excellent mechanic, one gorgeous
environment and enough polish that every draw feels consequential.

That's the scope I'd protect throughout development.

## 13. Agent notes

Added while registering the project on 2026-12-28 PT. None of this is Silas's wording.

- **Where the rules live.** `utils/bogWitch/` in kind_robots, plain TypeScript that imports nothing from Vue, Nuxt or a
  renderer. State is plain JSON. Alien Midwife keeps its core in Holodeck because Holodeck is its first home; Bog Witch
  is the other way round, because the server that will referee matches between people is Kind Robots. Holodeck takes a
  copy, or plays through the same server, so a headset and a phone can sit in one match.
- **Card words and numbers are data.** Pictures never contain a name, cost, number or rule.
- **Art slots.** The game asks one manifest for every picture and shows a plainly unillustrated stand-in when there is
  none, so each finished picture can be dropped in alone.
- **Against the main-game standard.** The brief wins where they differ. It rules out a campaign, so story endings,
  branching paths and a campaign save don't apply, and it lists eight achievements where the standard asks for twelve.
  Settings, account saves, art, sound, quests, accessibility and complete-game QA follow the standard.
- **Human playtesting is on the roadmap** because Silas asked for it there by name; for other games it is a handoff note.
