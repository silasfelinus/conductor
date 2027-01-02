# Living portraits

Owner direction, 2027-01-01 PT: the front-end pictures of Serendipity and Sabrina become living
portraits that breathe, change mood and use props in their own rooms, each with her own actions.
Vivienne and Ruby get the same, with their own feel. Clips are made in ComfyUI and stitched through
shared poses. A visible section shows the next action, with an editable list whose dropdowns include
actions that are wanted but not made. The look is naturalistic hand-drawn film animation of the
Treasure Planet and Heavy Metal era: a feel only, no character or frame from either film.

## How it stitches
Every action leaves one front pose and returns to it. A pose is one approved drawing. Each clip's
first and last frame are those drawings (WAN 2.2 first/last frame), so any clip that leaves a pose can
follow any clip that arrives there.

    front --in--> pose --hold, hold--> pose --out--> front

| Made once per character | Clips |
| --- | --- |
| Front pose | breathe, glance, settle, talk |
| 6 moods | in, hold, out |
| 5 props | in, one or two holds, out |

That is 12 drawings and 38 clips each. The source of truth is Kind Robots
`utils/livingPortrait/cast.ts`; change actions, rooms and wording there.

| | Temperament | Room | Props |
| --- | --- | --- | --- |
| Serendipity | curious, quick, warm | night observatory | star atlas, chipped nail, compact (ink smudge), brass star finder, tea |
| Sabrina | theatrical, sly | cabaret dressing room | paperback romance, painted nails, gold compact, fan of cards, sparkling glass |
| Vivienne | composed, dry | moonlit library | leather book, dark nails, silver compact, sealed letter, tablet |
| Ruby | sunny, cheeky | diner garage | motor manual, nail buff, red compact, record, milkshake |

Vivienne's and Ruby's temperament and room are agent proposals, not owner direction.

## Where things live (Kind Robots)
- Approved drawings and loops are `ExpressionMedia` rows and travelling clips are `ExpressionTransition`
  rows, owned by the character's Bot. No new table.
- Tries are private ArtJobs with request key `living-portrait:<who>/<slot>@<take>`.
- `/serendipity?panel=portraits` (admin): choose her look, draw, review, edit Up next.
- The chat stage plays the portrait once the breathing loop is approved, with a "Next:" button.
- An action plays only when all of its clips are approved. Until then it is passed over.

## Order of work
1. Each character's look, then her front pose.
2. Breathing for one character end to end, then the other three.
3. Moods, then props. Check hands and grips in every drawing and clip.
4. A talking clip. Until it exists the drawn portrait and its t-053 mouth shapes speak.

Agents check every drawing and clip before the owner is shown it. The look pictures are private and
never enter this public repository. All art is clothed and general audience.
