# Checkmate Chaos — rules contract v1 with v2 owner addendum

Task checkmate-chaos/t-002. Rules and numeric defaults are initial playtest
values, not balance signoff. See REUSE-AUDIT.md for source assets and integration.

## What a player needs to know

Make a chess move every turn. Before moving, either play one card, discard any
number of cards, or keep your hand. After moving, draw until you have three.
Your king must be safe. You may keep two ongoing card effects in play; when
playing a third, choose which one to retire. A swap or permanent transformation
is just a change to the board. No reactions during the opponent's turn.

Classic and Chess960 use orthodox chess, no decks or card effects.
Constructed and Shared are the two primary card formats; optional draft is a
Constructed setup. Either can use a standard or Chess960 starting board.
The v2 addendum below supersedes private-hand timing for Shared only. Campaign and puzzles use this engine with authored positions
and one optional scenario rule.

## Initial configuration

| Parameter | Default |
| --- | --- |
| Hand size | 3 |
| Cards playable per turn | 1 |
| Constructed deck size | 15 |
| Total deck point budget | 30 |
| Copies per card ID | 2 |
| Card point range | 1–4 |
| Ongoing slots per player | 2 |
| Scenario rule slots | 1 |
| Desired instant / ongoing catalog mix | approximately 75% / 25% |

All values are versioned configuration, frozen when a match starts. Campaigns
may specify different deck budgets or sizes before an encounter starts. Cards
never cost mana; deck points are only a construction constraint.

## Complete turn

1. At the turn boundary expire effects whose expiry is this player's start.
   The authoritative position and resulting active effects determine whether
   there is any legal complete turn. A terminal game cannot accept a card.
2. Choose exactly one card action: keep; discard a subset of distinct hand
   instance IDs (including the entire hand); or play one card with explicit
   targets and, if necessary, the ID of an effect to replace. No further card
   action this turn. A player who discards cannot play a drawn card this turn.
3. Apply the instant operation or install the ongoing effect in a scratch
   state. Validate targets, unique rule keys, slot cap and effect compatibility.
   A retired effect stops immediately. Neither player gets a response window.
4. Make one legal chess move, including promotion choice or explicit
   kingside/queenside castling. After card resolution and before the move, an
   existing check against the acting king may remain only if the chosen move
   resolves it. A card cannot introduce a new check on the acting king or
   create an illegal position with both kings checked. No king capture,
   removal, swap, transformation or placement by cards.
5. Resolve mandatory after-move rules in fixed order: scenario, then acting
   player slots oldest first, then opposing slots oldest first (only rules
   explicitly applicable to this turn). Targets are supplied in the command.
   A mandatory effect with no eligible target is a no-op; if eligible targets
   exist, choose one. Do not use a later effect to excuse an otherwise illegal
   chess move. Validate final king safety, castling rights and board invariants.
6. Move played/discarded cards to the appropriate zone, refill acting hand up
   to three, then expire end-of-turn effects. Ongoing cards in play do not
   enter discard until retired or expired. Increment ply, advance side to move,
   process new side's start expiry, and evaluate terminal outcome. Do not
   expose any opponent hand or future draw to the acting player.

The entire turn is one authoritative command, submitted only after local
preview. Cancellation or invalid target leaves the board, hand, RNG, expiry
and match revision unchanged. Draft and draw happen before any new turn is
committed, not as interruptible reaction windows. The UI may offer several
local clicks to assemble the single command. Pass is not a legal chess move.

## Card lifecycle and rule slots

Card definition: stable ID, version, title, one-sentence rules text, point
cost, timing class, typed effect and target descriptor, duration for ongoing,
rule key for ongoing, original art reference. Card instances carry unique IDs
within a match. Card text describes engine behavior; never execute text as code.

- Instant: resolve once, then discard. Swaps, ordinary-piece transformations
  and pawn placement leave their ordinary board result; they use no slot.
- Temporary: install in one visible slot, expire at a specified owner's
  start or end turn (default temporary duration: until start of owner's next
  turn). Never infer duration from real-world time.
- Continuous: occupy a slot until explicitly replaced or removed by a card.
  No stacking multiple copies of a rule key on the same affected scope.
- Scenario: fixed, public rule selected before the game, not a card or player
  slot. It cannot be replaced or dispelled by a player.

Slots belong to the card's controller even if a rule affects the opponent.
A card that would duplicate an active rule key on overlapping scope must
replace the duplicate if it belongs to the controller, or is illegal if it
belongs to another controller or the scenario. Compatible disjoint scopes
may coexist. When full, choose exactly one owned slot to retire; a replacement
is atomic and cannot be used merely to discard an existing effect. Reject
multiple after-move pawn-spawn effects on the same player; one spawn maximum
per turn. Use predicates and explicit applicability, not card-specific timing
exceptions. Ongoing effects that refer to a piece must follow its stable
identity and retire when that identity is captured or transformed, unless
the rule explicitly targets a square instead. No per-piece ongoing powers
in the initial catalog unless their slot and visible marker are unambiguous.

## Concrete variant semantics

- **Light, Dark, Repeat:** track each affected player's previous chess move's
  destination square color independently. First move unrestricted; next move
  must end on the other color. Castling counts the king destination; card
  swaps, transformations and pawn placements do not change the tracker.
  No eligible complete turn is adjudicated using the terminal rules below.
- **Pawn Garden:** after the controller's legal chess move, place one pawn on
  an empty square in that player's own second through fourth ranks (mirror
  for Black). The spawned pawn cannot double-step; no automatic promotion.
  The move plus placement must leave the acting king safe. If no eligible
  placement exists, skip. A scenario version applies to both sides.
- **Switcheroo:** swap two friendly non-king pieces on distinct squares,
  neither resulting pawn on the first or eighth rank. Both moved pieces
  lose any original-rook castling rights or pawn double-step eligibility.
  The card does not count as the turn's chess move.
- **Change of Plans:** change a friendly non-king, non-pawn piece into a
  specified ordinary knight or bishop, excluding its current type. The new
  piece has ordinary movement, not a special ongoing status. Retire any
  effect linked to the old identity and clear any original-rook castling right.

General card operations never create a second king, remove a king, restore
lost castling rights or leave invalid pawn ranks. Preserve en-passant only
while the eligible pawn and target remain valid; any ordinary chess move
consumes it. Pawn double-step eligibility is explicit in variant positions,
not inferred solely from rank. Use a single movement/capture/attack model;
capture restrictions must participate in attack detection so check, mate and
CPU evaluation agree.

## Cards, decks, and draft

Each deck contains exactly 15 cards totaling at most 30 points and at most
two instances per definition ID. Validate eligibility, counts and point
budget server-side against the frozen catalog. A new deck is independently
seed-shuffled per player; draw three before White's first turn. No opening
mulligan in v1. Deck order and hand are private; hand/deck counts, discard
pile and active effects are public. Draw from deck head. If exhausted,
deterministically shuffle the discard pile into the deck when another draw
is needed; leave active cards out. If both piles are empty, leave hand below
three without penalty. No RNG use for rejected commands or UI previews.

Draft default: identical 30-card offered pools for each player, shuffled with
a separate deterministic draft seed, comprising balanced cost bands and
at least one legal 15-card completion. Each player privately selects 15
under the same budget and copy cap; picks do not consume the other player's
pool. Reveal neither picks nor deck order to the opponent. The draft ends
only when both decks validate. Require a feasible remaining completion after
each pick (or allow undo before final lock); CPU uses the same options,
constraints and public information. This is a small simultaneous sealed-style
draft, not a competitive shared-pool auction. A future shared-pool draft can
be added only if explicitly scoped; the first playable version is simpler.

## Chess terminal outcomes

Classic/960: orthodox checkmate, stalemate, dead position, draw agreement,
resignation, threefold/fifty-move claim and automatic fivefold/75-move draw.
Checkmate takes precedence over automatic draw on the final move. Chess960
uses original rook-origin castling rights and final king/rook squares g/f
or c/d; allow stationary king/rook and crossing paths when otherwise legal.
Use a validated FEN representation with explicit rook-origin rights; never
derive Chess960 castling from orthodox two-square king displacement.

Card modes: no legal complete turn and king in check means checkmate; if not
in check, stalemate. A legal card rescue prevents premature mate/stalemate.
Only the authoritative engine knows whether a private hand contains a legal
rescue; do not expose possible opponent cards in the result explanation.
Draw agreement and resignation remain. No ordinary board-only repetition
or insufficient-material draw in card modes: cards can change material and
available moves. Use automatic fivefold recurrence only of full rule-relevant
state (board, side, rights, hand/deck/discard order, slots, expiry relative to
current ply, modifier history and RNG state), and an initial 200-ply hard
draw cap after checking mate and authored objectives. Avoid leaking private
state in draw messages. Campaign scenario may set an explicit shorter move
limit and objective; this is shown before play. Authored wins/losses resolve
after legal turn completion and cannot authorize king capture.

## Deterministic contract and test obligations

Server snapshot: versioned mode/config, board and rights, side, ply, distinct
piece/card instances, card zones, per-seat ongoing slots and expiry,
scenario state, draw RNG states, history/repetition bookkeeping, outcome.
Pure transition receives an immutable snapshot and canonical command:
card action with instance IDs and target(s), move with optional promotion or
castling side, ordered mandatory target choices. Sort discard IDs for
canonicalization; reject duplicates, unexpected fields, unknown IDs and
irrelevant targets. No floating random/time dependency. Use stable action
ordering and seeded tie breaks. All moves, cards and mandatory targets are
generated by the same engine for preview, CPU and server. Enumerate legal
complete turns lazily/bounded for CPU search without silently dropping legal
rescue paths from terminal detection. Player projection hides opponent hand,
future draw order, RNG, raw events and private draft picks.

Required fixtures for t-003/t-004/t-007:
- Classic perft opening depths 1–3 (20, 400, 8902); promotion, en passant pin,
  castling through check, Chess960 stationary/crossing cases, all 960 unique
  legal starts, mate/stalemate/draw and replay.
- A full hand can play one or discard 0–3, never both; draw after move, no
  extra play after drawing, empty deck and discard reshuffle, active card
  excluded from recycle, invalid command changes no state.
- Two slots accepted, third requires explicit valid replacement, no duplicate
  overlapping rule, expiry exactly at declared turn boundary; retired effect
  no longer changes legal moves. Scenario never consumes player slot.
- Swap/transform permanent and slot-free, king targets invalid, original rook
  rights and pawn eligibility lost correctly. No new own-check from card;
  legal card-assisted escape from existing check; invalid final position
  rejects atomically.
- Alternate destination color tracked per seat, spawn at most one on eligible
  square, no legal square skip, required target cannot be omitted, simultaneous
  modifiers deterministic and no legal complete turn adjudicated correctly.
- Draft choices always retain legal completion; same budget for both seats,
  private picks and deterministic order. Identical seed/commands replay
  identically; opponent view/CPU has no hidden state.

UI: show the scenario banner and two persistent art-card slots beside each
player, including remaining duration and replacement preview. Keep instant
effects on the board/history only, no clutter in slots. All cards display
their point cost and timing icon. This contract defines behavior, not
implementation or runtime verification.

## v2 owner addendum: card formats, local and live play (2026-12-05 PT)

This addendum supersedes earlier mode/collection assumptions. Match format
and opponent/session type are independent choices, not separate game engines.

| Format | Hand | Availability |
| --- | --- | --- |
| Classic / Chess960 | None | Everyone |
| Constructed | Three private cards per seat | Owned cards; starter access for everyone |
| Shared | One public ordered row of three cards | Everyone, irrespective of collection |

Constructed defaults remain 15 cards, 30 points, two copies per definition;
these are tunable, not final owner-specified numbers. Validate owned-copy
counts in addition to budget and deck size. Draft is an optional setup using
a separately frozen legal pool, not a third principal card format.

Shared uses a curated common deck, deterministic order and three public
stable instances in fixed slots. At most one card may be played before a
normal legal chess move, or skip; no private discard. Refill just the played
slot as part of successful turn commit, and hand both remaining unchanged
slots plus the replacement to the opponent. Skip preserves all three.
Failed commands, previews and retries cannot reveal or draw new cards.
Ongoing cards leave the row and occupy the controller's existing active
slots until retired; they do not recycle while active. Refill from seeded
discard shuffle if needed; if neither deck nor discard can supply a card,
leave that slot empty. The shared row and its ordering, deck/discard state,
RNG and active effects participate in repetition and replay. Both players and
CPU see the public row, never the unseen deck order.

### Opponents and session presentation

All four formats support CPU, local pass-and-play, live synchronous
head-to-head and asynchronous friend play. Live and async use the same
authoritative match ID, revisioned command protocol and seat projections.
The player only submits a complete legal turn, never intermediate previews.
Live displays both names/colors, both effect lanes, current turn and board;
each viewer sees their own side at bottom by default, their private hand in
Constructed or the identical public row in Shared. Both clients update
without manual refresh after commit; reconnect obtains the latest
authoritative revision. Presence is advisory, not game state. Do not enforce
a timer or forfeiture on disconnect by default.

Local mode supports two human seats on one device, including guests. After
turn commit show a clear handoff screen and conceal constructed card art,
text and previews until the incoming seat confirms. Optionally rotate the
board to incoming player; fixed orientation and tabletop presentation are
settings. Shared cards are public and need no secrecy curtain. Persist local
match state and handoff phase; back/reload must not expose an outgoing or
opponent hand. Local privacy is presentation-level only, not a claim that
device owners cannot inspect local storage. Do not award ranked or
farmable online rewards from unverified local matches.

### Collection and packs

All accounts get a one-time starter grant sufficient for legal starter
decks; guest mode uses starter cards. The remainder of the 160-card
collection comes through earned boosters. Use explicit rarity metadata
(Common, Uncommon, Rare, Epic as provisional tiers), unique art, owned copy
counts, a rarity/ownership filter and a dedicated Packs section. Start with
five-card boosters and soft currency earned from quests/achievements;
disclose versioned rarity odds before opening. Opening, reward grants and
duplicate sales are server-authoritative, atomic and idempotent. Sell only
spare copies for lower value than acquisition; protect last copy, starter
grant and copies needed by saved legal decks. Never promise a cash-out,
paid random packs or billing integration; those are not authorized.
Numeric economy values and rarity distributions must be simulation-tested
and editable before human playtests. Every card must have an individual
generated image and verified runtime asset, not only an art prompt.

QA must verify both formats in local and live sessions, state equality
after each accepted turn, all privacy boundaries, shared-row replacement
and no-refresh updates, reload/handoff and reconnect, legal deck ownership,
pack odds, reward/sale deduplication and device layout before closure.

## v3 owner addendum: the chaos clock (2026-12-21 PT)

Constructed, Shared, draft and solo-run battles land a chaos rule after every
third turn, counting both players: White first, then Black, alternating. Card
slots and scenario rules above are unchanged.

- A landed rule stays until that player's next one replaces it. It uses no
  ongoing card slot, cannot be replaced by a card and never enters a discard
  pile. A card that retires an opposing effect may retire it.
- It lands after a complete legal turn, so it never changes which turns were
  legal. It may give check to the player about to move, but never exposes the
  player who just moved and never ends the game. If no rule fits, none lands.
- When the next rule lands and for whom is public. Which rule it is stays
  hidden, along with the seed.
- Classic, Chess960, campaign chapters and puzzles have no clock. A match keeps
  the schedule it was created with.

## v4 owner addendum: stacking powers (2026-12-22 PT)

Owner direction: "More flavorful and interesting power changes. Multiple
stacking powers instead of the power cap." In matches that start under this
version it replaces the two-slot cap, the no-duplicate rule and the
replace-the-last-rule behavior above. Constructed, Shared, draft and solo runs
(run version 4) stack, against the CPU, on one device and online.

- A landed power stays for the whole battle. There is no cap on how many a
  player holds, and played ongoing cards pile up beside them.
- Copies of one power stack into levels, two to four per power. A copy past the
  last level would change nothing, so it cannot land or be played.
- The pool is 20 new powers plus five movement cards that become permanent when
  they land. About two landings in five deepen a power that side already holds.
- What a move sets off resolves in a fixed order: what the captured piece leaves
  behind, what the capturing piece gains, what its landing does, then marching
  pawns. Pulls, shoves, marches and new pawns that would open the mover's own
  king are skipped. King safety is judged after all of it.
- Granted moves count as attacks, so check, mate and the CPU agree with them.
- Effects that hand out free pawns stop while that side has eight pawns.
- A card that retires an opposing effect removes one level.
- A match, local save or solo run keeps the schedule it was created with.
  Classic, Chess960, campaign chapters and puzzles do not stack.
