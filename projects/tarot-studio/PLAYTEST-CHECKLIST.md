# Kind Tarot: human playtest checklist

For Silas, superkate and any trusted testers, at [kindrobots.org/play/tarot](https://kindrobots.org/play/tarot).
This is a handoff sheet, not a gate. It lists what to try and what each thing should feel like,
so the verdict can be specific. Plan on about 20 minutes on a phone and 10 on a desktop.

Automated evidence lives in [docs/ACCEPTANCE.md](docs/ACCEPTANCE.md) and the t-009 and t-018
notes in [roadmap.yaml](roadmap.yaml):

- axe-core WCAG 2.1 A/AA on all 9 views at 390, 768, 1440 and 1280x600.
- Every deck with every reader at phone and desktop sizes.
- All 237 deck faces and backs serve to signed-out visitors.
- No broken images, page errors or sideways scrolling.

The items below are the ones a script can't judge, or that need a signed-in account or a real device.

## 1. First visit

- [ ] The parlor painting shows while the deck shuffles. Each view (Readings, Horoscope, Chart, Deck, Collection, Journal, Circle) has its own painted header strip.
      *Question: does it feel like a place you'd come back to each morning?*
- [ ] The three readings are ready without a tap: Today's Companion (one card), The Path (three) and The Heart of It (five).
      Cards reveal one by one. Draw again, Shuffle all and Today's draw work.

## 2. Readers and decks

- [ ] Switch reader (Kind Oracle, Celestine, Sprocket). The portrait, opening, passages, pairs and closing all change voice.
      *Question: is Celestine lyrical without going vague? Is Sprocket funny without mocking the querent?*
- [ ] Switch deck (Kind Robots watercolor, SuperKate gilded, Zuzu gilded).
      *Question: does each deck feel finished? Any card that jars?*
- [ ] Deck view: tap any card to read its upright and reversed meanings.

## 3. Horoscope and chart

- [ ] Add a birth profile (name, date, time or "I don't know the birth time", city). Add a second person.
- [ ] Horoscope shows today's reading for the active profile. The readings mention it ("Readings are tuned to …").
- [ ] Chart view: the wheel, placements, aspects and element balance.
      *Question: is the depth right for someone new to astrology?*

## 4. Journal, collection and achievements

- [ ] Keep a reading in the journal, then reopen it from Journal.
- [ ] Signed in: claim the daily reward, finish a task, open a pack and see the new card in the scrapbook. Check that the Moonbeams and streak count up.
- [ ] Card backs unlock from streaks and completed groups.
- [ ] Achievements view: the 12 badges show, and one awards on a real deed and doesn't award twice.

## 5. Tarot Circle

- [ ] Two signed-in adult accounts exchange messages. Remove your own message. A blocked person's messages stay hidden.

## 6. Settings, sound and saves

- [ ] Music and effects play after your first tap, at separate volumes.
      *Question: is the ambient loop pleasant for a long session?*
- [ ] Text size, reveal speed, reduced motion, high contrast and painted scene art take effect at once and persist.
- [ ] Signed in on two devices: a profile added on one appears on the other.
- [ ] Reset progress asks to confirm first.

## Verdict

Note anything that felt wrong, thin or confusing. A broken behaviour goes back to agents as a new
`playtest_iteration` task. Public promotion and any print or giftshop work are separate decisions.
