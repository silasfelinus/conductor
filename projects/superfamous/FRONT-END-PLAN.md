# Superfamous front-end plan

Written 2026-12-03 PT for roadmap task t-029, at Silas's direction the same day:
"I want the full front end design ... with placeholders where appropriate. Plan for
sound, music, achievements, daily quests, legacy mode, and the npc draw deck."

This is the plan for everything around the match. The match rules live in
[DESIGN-BRIEF.md](DESIGN-BRIEF.md) and stay behind the paper-proof experiment and
the owner gate (t-010). Nothing here needs that gate, because none of it commits to
a rule: the front end, the deck console and the art can all be kept if the rules
change.

## What exists now

Built in Kind Robots pull request 6477 (open, not merged, not deployed):

| Screen | Route or entry | State |
| --- | --- | --- |
| Title | `/play/superfamous` | Working. A profile page with a Top Friends list. Placeholder splash until the art round is curated. |
| Standard Game | title menu | Placeholder showing the plan. |
| Versus | title menu | Playable on one device (t-033): two to four seats, each a person or a CPU, a full eight rounds with the quest and event decks. Rebuilt as a card table after owner feedback (kind_robots pull request 6498, open): painted cards on a playmat, placed pieces, medallions, a Doom track and a tabloid. Online play is still planned. |
| Legacy | title menu | Placeholder showing the plan. |
| NPC Deck | title menu | Working preview: 48 NPC profiles, six roles each, draw three, add to Top Friends. |
| Daily Quests | title menu | Placeholder showing the first quest list. |
| Achievements | title menu | Placeholder showing the first twelve. |
| Scrapbook | title menu | Placeholder showing the plan. |
| Settings | title menu | Working: music, effects, text size, reduced motion, high contrast. |
| Admin deck console | `/admin/superfamous` | Working, admin only. Linked from the title screen for admins. |

Navigation: Superfamous is in the Play menu and the home highlights. The Prom of
Doom and Villain Tactics tabs are hidden from menus. Their routes, pages, assets
and saves are untouched.

## Layout: the profile page

Silas, 2026-12-03 PT: "Inspiration for the layout! I want it to be inspired by the old MySpace websites. The game is about reputation, we should lean into it: the MySpace friends list should be the model for the role assignments"

The front end is laid out as an old social profile page. Inspiration only: no MySpace name, logo or copied assets ship, and colors come from the site theme.

The Versus match is the exception since 2026-12-03 PT evening. Silas, on the first build: "I definitely have issues with the artistry of the layout, this looks very much like a web app, not a video game digital board game" The match is a card table under its own night theme. The profile page shows on it only as the Top Friends role slots and the tabloid news (agent interpretation).

| Part of the page | What it holds |
| --- | --- |
| Banner | The splash art, title and tagline. |
| Link strip | Every screen, as a row of text links. |
| Profile block | "A Nobody": default picture, headline, last headline. In a match, the player's hero. |
| Start a career | The menu again as a two-column link list with small icons. |
| Your Details | Status, here for, Renown as fans, players, game length. |
| Blurbs | "About me" and "Who I'd like to meet". |
| Top Friends | The role slots. Top 4 for Standard, Top 8 for Legacy. |
| Friend Comments | A comment from each Top Friend. Headlines and table chat post here in a match. |

Top Friends is the model for role assignment. Top 4 is Sidekick, Love Interest, Nemesis and the Grand Villain, who is in everyone's list and cannot be removed. Top 8 adds the Nemesis's Partner and three Super Team members. The list is a look, not a ranking: a role is a role, a person holds one role, and nobody is moved or replaced once placed. The preview has a single reset link instead. A filled role can be reinforced once (draft cost two tokens) and then shows a Reinforced badge; the Grand Villain slot cannot. Each NPC has a profile of their own with a contact box: pick a role, read what they do in it and what they do once reinforced, add them. The list is saved on the device.

**Starter pick and three forms** (Silas, 2026-12-03 PT, afternoon). The profile block starts as "A Nobody". A "Who are you?" box deals three powers and two affinities; picking one of each makes the player that one of the 48 characters, and the profile takes their name, portrait, signature power and draft starting attributes. Each seat's two affinities are held by no other seat, so everyone can pick at once. Every character has a level 1, 2 and 3 power, listed on their profile; a character nobody plays leaves them open to grab. The admin overview shows the power pool plan (48 of 300 written). After the pick the box becomes "Your Three Forms", each naming its level of power: Nobody, Rising Star and Superfamous, with a hero or villain preview. Second-form portraits are shown as "Art needed". A character cannot be added to their own Top Friends.

The match screen (t-007) follows the same page: the player's tableau is their profile, rivals are collapsed profiles, and the opportunity board is the bulletin space.

Not built yet: profile themes as cosmetic rewards, a profile song tied to the music setting, and live comments.

## Art

Round ledger: [art/FRONT-END-ROUND-1.yaml](art/FRONT-END-ROUND-1.yaml), thirteen
subjects on the Krea 2 lane, submitted automatically once it reaches `main`.

| Asset | Used for |
| --- | --- |
| `splash` | Title splash with the SUPERFAMOUS hillside sign. |
| `splash-plain` | Same scene with open sky and no lettering, in case the sign renders badly. |
| `avatar` | The default profile picture: a nobody's mirror self-portrait. |
| `highlight` | Play menu, navigation and home highlights card. |
| `tutorial` | Tutorial card: a nobody discovering a first power. |
| `menu-standard`, `menu-versus`, `menu-legacy`, `menu-deck`, `menu-quests`, `menu-achievements`, `menu-scrapbook`, `menu-settings` | One plate per title menu entry. |

The menu plates appear as small thumbnails beside the links and as headers on
their screens. Until curated images are bound in `utils/superfamous/art.ts`, the title shows four
existing cast portraits with a "Placeholder art" badge, menu entries show icons, and
the menu card uses an existing Prom of Doom image of the same cast. NPC portraits
are the existing 48-character identity art and need no new work.

Evolution pilot: [art/EVOLUTION-PILOT-ROUND-1.yaml](art/EVOLUTION-PILOT-ROUND-1.yaml), four portraits of one
character (Backdraft) through the three forms, to judge the look before the rest are drawn.

Event deck round: [art/EVENT-DECK-ROUND-1.yaml](art/EVENT-DECK-ROUND-1.yaml), sixteen plates, one per kind of
event card (three role draws, six trainings, two media, two market) plus the Day Job, the scheme and the
Final Confrontation. Until they are curated and bound in `utils/superfamous/events.ts`, event cards show
existing Prom of Doom plates. The thirty quest cards already use existing Prom of Doom art, one image each.

Later art, all behind t-010: second-form portraits for the other 47 characters, any redraw of the existing forms, power cards, opportunity cards, scheme cards, comic
covers for the dossier, achievement badges.

## Sound and music

Nothing is recorded yet. The settings menu already saves music and effects levels,
so the audio layer can read them the day it lands.

Direction: big-band brass and vibraphone with a newsreel edge. Bright and a little
self-important, never grim.

| Cue | Kind | Moment |
| --- | --- | --- |
| `title-theme` | music | Title screen. A sixty to ninety second loop. |
| `table-loop` | music | Planning a bid. Low and unhurried, loops cleanly. |
| `finale-theme` | music | Final confrontation. The title theme, darker and faster. |
| `token-place` | effect | Placing a token. |
| `bid-seal` | effect | Sealing a bid: envelope and wax stamp. |
| `reveal` | effect | Bids revealed: a camera flash pop. |
| `showdown-hit` | effect | Each showdown beat. |
| `plot-armor` | effect | Plot Armor spent or refunded. |
| `power-discovered` | effect | A power discovered. |
| `npc-recruited` | effect | An NPC drafted. |
| `headline` | effect | A headline printed: press roll and bell. |
| `doom` | effect | Doom advances. |

Rules for the audio work (roadmap t-022):

- Rights-safe only: original, or licensed with the license recorded beside the file.
- Music never autoplays before the first player action on the page.
- Reduced motion does not mute sound. The two settings stay independent.
- Every sound has a visual twin, so the game is fully playable muted.
- One shared audio store owns playback. Components only ask it for a cue by id.

## Daily, weekly and evergreen quests

Rewards are scrapbook entries and cosmetics only. No quest ever changes a starting
hand, an attribute or a match. Every game starts even.

| Cadence | Quest | Goal |
| --- | --- | --- |
| Daily | Front Page | Earn three headlines in one game. |
| Daily | Insurance | Get a Plot Armor hedge refunded. |
| Daily | Meet the Cast | Draft an NPC you have never drafted. |
| Weekly | Both Sides | Finish one game as a hero and one as a villain. |
| Weekly | Three Villains | Face three different grand villain schemes. |
| Evergreen | Full Roster | Draft all 48 NPCs across your games. |
| Evergreen | Every Attribute | Win a game led by each of the six attributes. |
| Evergreen | Every Scheme | Stop all six grand villain schemes. |

Three dailies are drawn each day from a pool that grows to about twelve. The save
key is already registered with the shared quest system, so progress will follow the
same save, export and reset rules as the other games. Quests switch on with the
first playable (t-008), since every goal needs a real match to count.

## Achievements

Twelve for the first set, each with its own badge art:

Overnight Sensation (win your first game), Saved by the Script (win a showdown on
Plot Armor), Underdog Story (win after trailing in round five), Saint (win at the
top of the morality scale), Menace (win at the bottom), It Is Complicated (cash in
your nemesis in the final round), Power Couple (win with a love interest and a
matching power), Mind Reader (win a showdown after a psychic read), Not On My Watch
(put the most into the final confrontation), Hostile Takeover (hijack three of the
grand villain's schemes in one game), Self-Made (raise one attribute to five in a
Standard game), The City Is Theirs Now (finish a game the grand villain won).

Each one is checked against the match record, never against a client claim. Any
whose rule is cut at t-010 is replaced, not kept as a dead badge.

## Legacy mode

A longer self-contained career on the Standard rules. Nothing carries from one run
into the next except scrapbook entries.

- Three acts on a branching city map: origin, rise, reckoning. About four rounds each.
- A lieutenant antagonist closes acts one and two. The grand villain closes act three.
- Adds the two relationship roles Standard leaves out: the Nemesis's Partner and
  the Super Team or Syndicate.
- Two-attribute powers and morality-bound powers enter the Power Row from act two.
- Several endings (hero, villain, antihero, sell-out), each producing its own dossier.
- One save slot per player, resumable, with export and reset.

Legacy is built after the Standard game is proven (t-018). The front end reserves
its menu entry and plate now.

## The NPC draw deck

One deck of 48 people, reusing the 48 identity arcs and their finished portraits.
Any NPC can be drafted into any role, and the same person plays differently in each.

| Role | Villain name | In Standard |
| --- | --- | --- |
| Sidekick | Henchman | Yes |
| Love Interest | | Yes |
| Personal Nemesis | | Yes |
| Nemesis's Partner | | Legacy only |
| Super Team | Syndicate | Legacy only |
| Grand Villain | | Yes, one per game |

How the preview assigns things today, all of it draft and open to review:

- Each NPC keys on one attribute. Magic and psychic origins use that attribute. The
  rest use their strongest existing stat (might and grit to Strength, speed to
  Agility, smarts to Intellect, heart to Rizz, control to Psychic).
- Role powers are written once per attribute and role, thirty draft texts in all.
  Individual powers per NPC are the content task t-012, after the gate.
- Any NPC can be the grand villain. Their scheme comes from one of six archetypes
  (Supernatural Outbreak, Machine Occupation, Televised Catastrophe, Mind Games,
  Chaos Engine, City Hall Conspiracy), chosen by affinity first and origin second.
- The draw is seeded, so a shared seed gives every player the same draft row.

Open question for t-012: the stat mapping makes deck balance whatever the old stats
happen to give. The admin overview shows the count per attribute so the skew is
visible before any rebalancing.

## Admin deck console

Reached from the admin link on the title screen. It shows the full deck, each NPC's
portrait and draft power for every role, the count per attribute, and which
front-end plates still show placeholders.

For any NPC and role Silas can edit the power idea, or ask for an art revamp with
notes, and submit. Each submission becomes an agent task in the Kind Robots queue
that Conductor already reads, tagged `[Superfamous review]` with the NPC and role.
There is also a general note box. Notes do not change the deck directly: an agent
picks the task up and makes the change in a pull request.

## What comes next

1. Curate the art rounds and bind the chosen images (t-027, t-034).
2. Play the Versus build on its new table (t-033) and fix what it shows. Silas has not yet accepted the look.
3. Run the paper proof and the bot simulation (m2), then the tuned first playable (m3).
4. Owner gate t-010 on whether the game is fun enough to produce.
5. After the gate: the audio layer, live quests and achievements, online Versus, Legacy.
