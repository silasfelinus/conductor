# Feasibility memo: sources, dates, maps and cost

Task t-001, 2026-12-27. Trial records: [research/trial-events.json](research/trial-events.json).
Everything marked *measured* was counted in this pilot. Everything marked *estimate* is a judgement.
No money was spent, nothing was published, and no software was built.

## Update, 2026-12-27: Wikipedia, agent checking, thousands of events

The owner decided after reading this memo: Wikipedia is the single source, agents do every check, live disputes are shown and not decided, and the atlas needs many more than 500 events. This section replaces the review plan, the 300 to 500 size and the open decision below.

**Tested on all 64 atlas events** (*measured*, kind_robots#7907)

| Result | Events |
| --- | --- |
| Already agreed with the article | 22 |
| Corrected to match it | 42 |
| Carry a "Not settled" line | 24 |
| Left for a person | 0 |

- Reading the articles and correcting 64 records took about 10 minutes of agent time. At that rate 5,000 events is about 13 hours of agent time and 20,000 about 52 (*estimate*), split across as many sessions as wanted.
- Most corrections were dates where the earlier source and Wikipedia differ, not mistakes in the earlier source.
- Wikipedia has its own errors. One article's map position puts fossils from Yunnan in the Pacific. Two articles disagree about the date of Ulugh Beg's star catalogue. Check coordinates against the named country, and show conflicts between articles as "Not settled".

**How many events**

Wikipedia keeps ranked lists of its most important articles, so it can also set the order of work. Counts read on 2026-12-27:

| Pool | Core list (level 4) | Longer list (level 5) |
| --- | --- | --- |
| People | 1,812 | 12,093 |
| History | 622 | 2,576 |
| Biology and health | 1,364 | 4,198 |

Cliopatria adds 1,644 named territories with start and end dates, and 12,869 dated border records.

| Stage | Contents | Events (*estimate*) | Data, compressed (*estimate*) | Pictures at 87 KB each (*estimate*) |
| --- | --- | --- | --- | --- |
| 1 | Core people and history, every current country, the start of each named territory, main species, wars and disasters | about 5,000 | 2 MB | 435 MB |
| 2 | Longer lists, ends of territories, main border changes | about 20,000 | 8 MB | 1.7 GB |

Pictures load one at a time, so nobody downloads the set. These stages are the pilot's proposal, not an owner requirement.

**Things to get right**

- **Balance.** Wikipedia's lists lean toward Europe and North America. Fill the grid of eras and regions first, then follow the ranking inside each cell.
- **Border changes** come from Cliopatria shapes. The event, its date and any dispute come from Wikipedia. Its list of territorial disputes is the check for active ones.
- **Text.** Use the facts and write the words fresh. Copied Wikipedia text carries its share-alike license.
- **Access.** Ask Wikipedia for up to 20 article openings at a time. Wikidata's query service refused this pilot's browser. A larger import should use Wikimedia's official downloads or a properly identified client.
- **Pictures** still need to be looked at one by one. That is the slowest step left, and an agent can do it.

---

The original pilot memo follows, unchanged.

## Findings

1. **A 300 to 500 event start is realistic.** Data and pictures are small. Checking them is the slow part.
2. **Half the trial needs an editor's decision.** 16 of 33 events have sources that disagree, a date conversion that can go wrong, or a labelling choice (*measured*).
3. **No open border dataset covers the world evenly.** The best one is strong for Eurasia and close to empty for Oceania, most of Africa and the Americas before 1800. A blank area must read "no data", never "nobody here".
4. **There is no sourced world map before about 1 billion years ago** in the plate models recommended here. Use a non-map scene there.
5. **A picture must be looked at, not just licensed.** Two of the 31 pictures chosen had a good license and a fitting file name but showed the wrong thing (*measured*).

## What was trialled

33 events from 13.79 billion years ago to 2023, each with a dated range, place, summary, caption, sources and a picture record.

| Measured | Result |
| --- | --- |
| Sources cited | 61, or 1.85 per event: 21 peer-reviewed, 28 institutional, 11 reference, 1 primary |
| Events with a peer-reviewed source | 18 of 33 |
| Events resting on one source | 13 of 33 |
| Events needing an editor's decision | 16 of 33 |
| Date confidence | 25 established, 3 approximate, 3 debated, 2 contested |
| Places | 20 points, 6 regions, 2 paths, 2 global, 3 with no place on Earth |
| Pictures | 28 usable, 2 rejected as wrong subject, 2 missing, 1 with unresolved rights |

Events by region (one event can touch several): Asia 12, Africa 8, North America 6, Oceania 3, polar 2, and one each for South America, Europe and the Caribbean. That is a trial spread, not a model for the full set.

## Sources and licenses

Licenses were read at the publisher's page or in the repository.

| Source | Use | License | Verdict |
| --- | --- | --- | --- |
| [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria) | Historical territories, 3400 BCE to 2024 | CC BY 4.0 | Use, with a visible coverage warning |
| [Merdith 2021 plate model](https://zenodo.org/records/13635864) | Plates and coastlines, 0 to 1000 Ma | CC BY 4.0 | Candidate |
| [Müller 2022 plate model](https://zenodo.org/records/10910449) | Same span, mantle reference frame | CC BY 4.0 | Candidate |
| [Scotese and Wright PaleoDEMs](https://zenodo.org/records/5460860) | 117 elevation maps, 540 Ma to now | CC BY 4.0 | Candidate for land and sea shading |
| [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) | Modern land and coast | Public domain | Use |
| [Paleobiology Database](https://paleobiodb.org) | Fossil occurrences | CC BY | Use for lookups |
| [Pleiades](https://pleiades.stoa.org) | Ancient place coordinates | CC BY 3.0 | Use for lookups |
| [Smithsonian volcano database](https://volcano.si.edu) | Eruptions | CC0 for data, photos separate | Use |
| NASA images | Space and satellite pictures | Generally not copyrighted, with exceptions | Use, check each |
| Wikimedia Commons | Pictures | Set per file | Use, check each |
| NOAA hazard database | Earthquakes and tsunamis | Asks for a citation, states no license | Cite facts, do not copy the set |
| UNESCO listings | Site facts | Written permission needed to republish | Cite and link only |
| International Chronostratigraphic Chart | Geological ages | Copyright ICS | Cite ages, do not copy the chart |
| [historical-basemaps](https://github.com/aourednik/historical-basemaps) | World borders | GPL-3.0, marked work in progress | Avoid |
| CShapes 2.0 | Borders 1886 to 2019 | CC BY-NC-SA 4.0 | Avoid, non-commercial |
| Other Seshat datasets | Polity facts | CC BY-NC-SA | Avoid, non-commercial |
| Native Land Digital | Indigenous territories | No storing or redistribution without permission | Do not ingest. Ask, or link |

Wikidata and other search tools are for finding candidates only. In the trial, a library index gave a different publication day from the journal itself, so metadata is not a source for dates.

## Time

Store three things and never rebuild one from another:

1. **Sort value:** signed astronomical years on the proleptic Gregorian calendar, as a double. Year 0 is 1 BCE. "Before present" counts from 1950. Do not use JavaScript `Date`.
2. **The date as the source gives it,** with its calendar.
3. **What people see,** with precision and a confidence label: established, approximate, debated or contested.

Traps found in the trial, each a good test case for t-003:

- **Radiocarbon:** Caral's 4090 years before present is uncalibrated. Plain subtraction gives 2140 BCE. The calibrated date is 2627 BCE.
- **Lunar months:** Jikji's "July 1377" is the seventh lunar month, about 5 August to 3 September 1377 (Julian), by calculation.
- **Julian dates:** the supernova of 4 July 1054 is 10 July on the Gregorian scale.
- **Time zones:** Cascadia, 26 January 1700 at 9 pm local time, is listed as 27 January in UTC. Apollo 11 landed on 20 July and the first step was on 21 July, UTC.
- **Minimum ages:** Sulawesi is "at least 51,200 years ago". It needs a bound, not a plus or minus.
- **Publication days:** the ozone paper is 1 May 1985 in one index and 16 May at the journal.

## Maps

**Borders.** Share of land covered by any Cliopatria polity, equal-area (*measured*):

| Year | Africa | Asia | Europe | Russia | North America | South America | Oceania |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1300 | 10% | 82% | 82% | 40% | 1% | 0% | 0% |
| 1700 | 13% | 85% | 95% | 88% | 14% | 30% | 0% |
| 1800 | 13% | 88% | 95% | 97% | 20% | 88% | 0% |

- 6 of 16 trial places tested have no polity at their date, among them Great Zimbabwe, Caral and Aotearoa.
- Haiti on its independence day comes back as "French Louisiana", because the records jump from 1802 to 1805.
- Its authors say it does not record uncertain or disputed borders and gives only one version of each territory.
- So borders are an optional layer. Events carry their own places and never depend on it.

**Deep time.** Pick one plate model and rotate every ancient pin with it, because models drift apart further back. Merdith's longitudes are not constrained by its method. Two longer models exist (Cao 2024 to 1800 Ma, PALEOMAP to 1100 Ma), but their licenses were not checked. Four trial events need rotating and five are older than 1 billion years.

**Places.** A place can be a point, a region, a path, the whole globe, the Moon, or nowhere. White Sands is vague on purpose, because the paper withholds the spot.

## Data shape for t-003

The trial file is a working example, not a final schema. Fields that earned their place:

- stable `id`, `title`, `categories`, `regions`
- `time`: `start`, `end`, `precision`, `confidence`, `display`, `original`, `bound`
- `place`: `kind`, `label`, `point`, `body`, `basis`, `needsPlateReconstruction`
- `summary` (plain fact), `caption` (the wit), `tone` (`dry`, `plain`, `solemn`)
- `sources`: link, kind, and what each one supports
- `image`: page, license, credit, alt text, status, and `shows`
- `review`: `needsDecision` and a note

What this asks of the t-002 card and timeline:

- a line saying what the picture shows, since 14 of 28 usable pictures show something other than the event itself
- a credit and license line, and a design that works with no picture
- spans as well as points on the timeline, and a visible confidence label
- a solemn style with no joke, a Moon view, a non-map scene, and a "no border data" state

## Ingestion plan

1. **Find:** agents propose candidates against a grid of eras and regions, filling empty cells first.
2. **Source:** open at least two sources, one peer-reviewed or primary. Record what each supports.
3. **Convert:** script the date conversion. Keep the original.
4. **Picture:** read the license, look at the picture, then write the alt text.
5. **Validate:** schema, ranges, license fields, duplicates, and no jokes on conflicts or disasters.
6. **Review:** a person decides every flagged event and samples the rest.
7. **Build:** a light timeline index, event details by era, borders by century, pictures on demand.

## Size

| Item | Measured | 500 events (*estimate*) | 5,000 events (*estimate*) |
| --- | --- | --- | --- |
| Event data, minified | 1,581 bytes each | 0.8 MB | 7.9 MB |
| Event data, compressed (Brotli) | 397 bytes each | 0.2 MB | 2.0 MB |
| Timeline index, minified | 150 bytes each | 75 KB | 750 KB |
| Pictures, 320 and 640 px WebP | 87 KB each, from 18 samples | 43 MB | 430 MB |

- **Borders:** every Cliopatria record at 25 km detail is 9.7 MB, or 908 KB compressed. One year is 0.5 to 21 KB compressed.
- **Modern land:** 13 KB compressed at the coarsest useful detail, 42 KB at the next.
- **Ancient coastlines:** not measured. By analogy with modern land, 10 to 13 KB per time slice (*estimate*).
- **Originals:** the 31 chosen files total 131 MB, so originals must never be served.

The picture sample was re-encoded from browser captures, so its sizes are approximate.

## Effort and cost

- **Agent time (*measured*):** about 11 minutes for 33 events from first lookup to written records, with many reads running at once. Later checks and fixes are extra. This is not human time.
- **Human review (*estimate*, not timed):** 8 to 13 minutes per event, from 2 to 3 minutes per source, 2 to 3 per picture, and the rest for caption and place.

| Review plan (*estimate*) | 300 events | 500 events |
| --- | --- | --- |
| A person checks everything | 40 to 65 hours | 67 to 108 hours |
| A person decides flagged events and skims the rest | 25 to 39 hours | 41 to 65 hours |

This is above the plan's 25 to 83 hours for 500. The cheaper plan trusts the agent's flags. Both wrong pictures were caught only by looking, so the skim must include every picture.

**Money:** zero spent. All sources used are free to read. Hosting and agent usage were not priced.

## Gaps

- No historian or scientist has reviewed any of this.
- Pages were read mostly through a tool that summarises them. Re-read exact quotes and figures at t-003.
- Nearly all sources are in English. Māori and other oral histories were not consulted, and should be.
- Site coordinates are unconfirmed for Bhinmal (Brahmagupta) and missing for the India and Asia collision site.
- The plate models were not downloaded, so nothing was rendered or rotated.
- No phone or browser performance was tested. That is t-012.
- Tupaia's chart is credited on Commons to James Cook alone. Credits need an editor as well as a license check.

## Decision for the owner

Who signs off on events: a person checks every one, or a person decides the flagged ones and skims the rest, pictures included. The pilot's recommendation is the second for the 300 to 500 start, with the time actually spent recorded from the first batch.

## Dataset versions

- Cliopatria `04b4e06bb4cce4f4834a057efbd23d4453619256`
- historical-basemaps `2bc211ee968eef5706857a171e68c199ae47c80f`
- Natural Earth `ca96624a56bd078437bca8184e78163e5039ad19` (5.2.0-pre)
