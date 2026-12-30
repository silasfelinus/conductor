# Audit of the first full set (t-008)

2026-12-29, brought up to date on 2026-12-30 after the second read of every event. Dataset 2.20.0 in
kind_robots, 5,034 events (kind_robots#8015, kind_robots#8032). To print these tables
again: `npx tsx scripts/timeline_gap_report.ts [countries.geojson]` in kind_robots.

## Events by era and region

| Era | All | Africa | Asia | Europe | North America | South America | Oceania | Antarctica |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before 540 Ma | 47 | 6 | 3 | 5 | 13 | 1 | 8 | 1 |
| 540 to 2.6 Ma | 210 | 32 | 34 | 48 | 61 | 28 | 7 | 8 |
| 2.6 Ma to 10,000 BCE | 129 | 26 | 41 | 37 | 22 | 5 | 14 | 0 |
| 10,000 to 3000 BCE | 82 | 13 | 37 | 14 | 9 | 12 | 6 | 0 |
| 3000 to 500 BCE | 238 | 57 | 148 | 30 | 9 | 6 | 4 | 0 |
| 500 BCE to 500 CE | 395 | 52 | 220 | 118 | 15 | 12 | 2 | 0 |
| 500 to 1000 | 411 | 38 | 216 | 142 | 15 | 14 | 5 | 0 |
| 1000 to 1500 | 635 | 71 | 292 | 254 | 30 | 11 | 16 | 0 |
| 1500 to 1800 | 667 | 68 | 191 | 261 | 93 | 65 | 34 | 1 |
| 1800 to 1900 | 735 | 97 | 111 | 237 | 184 | 74 | 68 | 3 |
| 1900 to 1950 | 576 | 71 | 146 | 153 | 136 | 51 | 51 | 7 |
| 1950 to today | 909 | 205 | 247 | 120 | 192 | 77 | 106 | 8 |
| All | 5034 | 736 | 1686 | 1419 | 779 | 356 | 321 | 28 | 

## Events by era and layer

| Era | All | Cosmos | Earth and Moon | Life | Disasters | Wars | Journeys | Societies | Culture | Ideas | People |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before 540 Ma | 47 | 9 | 24 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 540 to 2.6 Ma | 210 | 3 | 32 | 163 | 10 | 0 | 0 | 0 | 0 | 2 | 0 |
| 2.6 Ma to 10,000 BCE | 129 | 1 | 17 | 54 | 8 | 1 | 16 | 5 | 11 | 16 | 0 |
| 10,000 to 3000 BCE | 82 | 0 | 4 | 23 | 5 | 0 | 6 | 15 | 9 | 19 | 1 |
| 3000 to 500 BCE | 238 | 0 | 0 | 10 | 6 | 12 | 14 | 108 | 26 | 32 | 30 |
| 500 BCE to 500 CE | 395 | 0 | 0 | 2 | 16 | 37 | 13 | 207 | 35 | 29 | 56 |
| 500 to 1000 | 411 | 0 | 2 | 0 | 12 | 19 | 18 | 266 | 35 | 22 | 37 |
| 1000 to 1500 | 635 | 1 | 1 | 3 | 18 | 42 | 24 | 386 | 48 | 22 | 90 |
| 1500 to 1800 | 667 | 0 | 0 | 9 | 46 | 79 | 40 | 203 | 52 | 50 | 188 |
| 1800 to 1900 | 735 | 0 | 0 | 20 | 32 | 67 | 47 | 230 | 53 | 55 | 231 |
| 1900 to 1950 | 576 | 0 | 0 | 34 | 28 | 36 | 35 | 140 | 56 | 49 | 198 |
| 1950 to today | 909 | 16 | 13 | 106 | 93 | 58 | 29 | 268 | 132 | 95 | 99 |
| All | 5034 | 30 | 93 | 438 | 274 | 351 | 242 | 1828 | 457 | 391 | 930 | 

## What the records hold

- Events: 5034
- With a dispute line: 1426
- With a viewed picture: 5012
- With a Wikipedia revision: 5034
- Without a pin on Earth: 15

## What was checked

- **Sources:** every event has a Wikipedia article and the revision that was read.
- **Dates:** no event ends before it starts, none lies in the future, and every debated date has a
  dispute line.
- **Duplicates:** pairs with the same article, or a close date and place, were compared by hand. About
  20 moments that were told twice became one. Eight articles still serve two events each, because each
  pair is two moments, such as the coelacanth's origin and its rediscovery.
- **Places:** 3,900 pins were compared with the outline of the country they name. One was wrong and
  is corrected. Two labels were unclear and are corrected. The rest of the list is small islands
  and places at sea that the coarse outlines leave out. About 840 more labels that name no
  present-day country were read next to the country their pin falls in.
- **Regions:** 14 events lacked their continent and now have it.

## How often the text is wrong

Every event has now been read against Wikipedia a second time.

| Reading | Read | Needed a correction | Contradicted by the article |
| --- | --- | --- | --- |
| Random, 2026-12-29 | 161 | 32 | 3 |
| Text with "never", "nobody" and the like | 326 | 27 | 5 |
| All the others, 2026-12-30 | 4,547 | 796 | 152 |

Of the 796, another 173 gave a detail the article does not hold, 139 were told too strongly, 233 left
out a rival date or account, and 99 needed only a better wording or pin note. All of it was corrected.

A card was read beside the live opening, the fact box and the best matching sentences of its article,
with a search of the whole article where those did not settle a claim. Most articles were not read
from end to end. The eight stretches with the fewest corrections, 947 events, were read once more.

**What is left:** a random sample of 120 of the 4,547 was read a third time after the main
corrections. In 102 nothing needed changing, and 4 stated something the article contradicts. So about
3 in 100 events still hold a wrong detail (the sample allows 1 to 8 in 100), and about 1 in 7 could be
more exact or say more about what is not settled. The earlier estimate of 2 in 100 was a little low.

## Known omissions

- Oceania, Antarctica and the Americas before 1500 are thin. Asia and Europe hold most events before
  1800.
- 119 names in Cliopatria have no matching event (cliopatria-coverage.md).
- Wikipedia's level 4 list of people is covered in part: 930 people events, chosen for balance.
- 22 events have no picture that is clearly free to use and fits.
- Dates for the domestication of the reindeer, carp, ferret and yam aren't in their articles, so
  those events are missing.
- Before 540 million years ago there is no map. The atlas shows an illustration and says so.
- The exact revision of the plate model behind the ancient coastlines isn't known.

## Throughput

One worker reads, writes and checks about 250 events in 20 to 25 minutes, and two sets can run side
by side. A second reading takes about 2 to 6 seconds an event, side by side work included. At that
rate another 15,000 events is a matter of days of agent time, not months. Agent usage is the limit,
not hours. The second read of 4,547 events took about four hours with up to eight readers.
