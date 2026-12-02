# One deck system — owner direction, 2026-12-01 PT

> I want to get rid of the distinction between alliance and faction. That means killing and merging several achievements, daily, weekly, and evergreen quests, and the front end. Don't worry about removing rewards, the only playtesters are me and my wife. If something is pertinent and earned, it can be lost and reearned, whatevs. But basically: the faction decks are the start. The user can edit those decks and add mercenaries and up to one other faction. Those decks can be encountered in vs (and should be kept as vs opponents). If someone is challenged, they can play with any deck they want that we've let them build. We don't worry about confusing people with faction and alliance. So it needs to go away.

## Acceptance

- One 20-card deck model; primary faction determines boss/power. No duplicates, owned cards only, optional second distinct faction and mercenaries. Six exact starters, named editable copies, no forced splash. Existing legal saved decks remain usable; old replay and wire format may remain compatibility internals, never user-facing.
- One Collection workbench and shelf, one match-deck selector, no format preferences, split labels or second power. Both VS and Tower use any legal deck; exact original starter quests remain meaningful. Existing mixed CPU recipes remain encounterable. PvP creator, challenged player and rematch may independently choose any legal deck, with server ownership validation and hidden hands maintained.
- Collapse duplicate format-specific bounty pools into distinct useful themes (six daily and six weekly if viable); count both old formats equally; audit evergreen and achievements. Retire obsolete definitions safely; preserve earned wallet and inventory. Owner permits obsolete achievement/quest progress to be lost/re-earned. No destructive DB reset.
- Prior owner follow-up: Tower battles pay virtual Meat under verified settlement; complete verified run earns bonus Meat and a random missing card drawn from entire collectible catalog, including Mythics and the last missing card. Server must validate run and fight transitions, prevent replays/duplicates, distinguish practice and guest play, keep Scrap and relics run-local. No account reward on PvP. No production mutations to seed rewards manually.
- End-to-end tests for starters, editing/saving, optional second faction, third-faction rejection, mercenary ownership, independent PvP selections, mixed opponents, Tower drafts, reward claims, and viewport checks. No schema or deployment change authorized.

## Collection purge — owner direction, 2026-12-02 PT

> Since we're merging alliance and faction ..., I would like to do a larger game collection purge. The users entire collection starts at zero. Any card can be opened in a pack. Any starter deck can be augmented with an opened card (useless if it's a starter card and the starter faction, but it can swap out a card in another starter set, max of two factions, the starter faction still determines faction power).

Asked in the same session, Silas chose: wipe every account's opened cards once and keep Meat (quests, achievements and deck names stay); mercenaries do not count toward the two-faction limit.

- The collection is exactly the cards opened in packs; packs draw from the whole catalog, starter cards included; duplicates still refund Meat.
- The six faction starters stay free to play. A deck's own faction starter cards are free to it; every other card (another starter's cards, mercenaries, everything else) must be opened first.
- A deck: 20 distinct cards, its starter faction (boss and one power), at most one other faction, plus mercenaries.
- Implemented in kind_robots#6404 (collection edition 3). Supersedes the 2026-12-01 "base is exactly the six starter decks (120 owned)" collection reset. t-106's "random unowned card" draws from this purged collection.

## Collection edition 4 (owner, 2026-12-02 PT, supersedes the edition-3 purge)

"Users should have all start cards. So they have 120 to begin (all 20 of their faction cards) and the meat packs again block those starter cards." Implemented in kind_robots#6416: every account owns BASE_CARD_IDS, cards opened under edition 3 stay, and packs deal only non-starter cards. Smog Moth left the Bloodfairies starter for packs; the Escape Crab is the guest. t-106's "random unowned card" draws from the non-starter pool.
