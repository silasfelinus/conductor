# Crossfire: the person telling the story

Owner direction, 2026-12-01 PT. Applies to the **48 bespoke six-mission scripted matchups** of Prom of Doom: Crossfire (Every Villain Tactics), both as standalone tactical stories and as optional encounters stitched into the separate 30-day Prom of Doom RPG; not an indiscriminate rewrite of the free-cast story generator. This is a private working design and authored pilot, not shipped gameplay.

## The frame

Every lead has one authored, immutable foil for its preset and two authored potential sidekick/henchperson storytellers. The player chooses one early; the unchosen candidate joins the foil. The selected partner is the default primary storyteller for the playable lead, while the foil's partner can interrupt, dispute or contribute a rival account at designed beats. A deliberately authored opposing-primary frame is also allowed, but must respect the chosen allocation. They are actual characters, not floating authorial voices. A hero's supporter is a sidekick; a villain's supporter is a henchperson. The frame is retrospective, so narrators can describe scenes they did not personally witness. Their knowledge, diction, opinions, blind spots and jokes should belong to them. Some narrators are eloquent, some bitter, some self-important, some terrified, and at least one is an absolute idiot.

Do not make every voice a quipping fourth-wall comedian. A narrator can be sincere, cruel, tender or painfully literal. Let humor arise from how they interpret what really occurred. The audience should recognize the speaker without a name tag. A silly narrator is a character choice, not a stereotype, disability, identity or automatic low-stat mapping.

## Early fork: one rival, two possible partners

The **rival is scripted; the partner allocation is not**. Give each of the 48 lead presets exactly two distinct, named candidates (neither the lead nor the rival). Introduce them with meaningful dialogue, visibly different personalities, motives and capabilities. Both should generally be eligible adult romance options for the lead, subject to canon and mutual compatibility; justify exceptions. Do not present a false choice whose outcome always produces the same ally.

- Place the decision in the prologue or early First Bell, before the first partner-dependent action, narration, tactical deployment or reward. In Prom, stage it during early school encounters (target days 1–3) before the first partner-dependent optional tactical encounter; preserve the first two solo patrols and the day-three split/concentrate story. A narrative-only playthrough makes the same decision. Do not wait until the prom or an established romance.
- Choosing A makes A the player's sidekick/henchperson and B the foil's henchperson/sidekick; choosing B reverses both assignments. For a hero lead, the foil is the villain; for a villain lead, the foil is the hero. Both candidates are people who have reasons to agree to the resulting allegiance; author those reasons on both branches, rather than treating rejection as automatic malice or romantic jealousy.
- Keep the lead, rival and ordinary supporting cast stable where compatible. Audit earlier fixed cast entries: they describe original/default allocations, not a constraint that prevents this fork. Swap the actual designated field roles, unit identities, speaker art, dialogue attribution, secrets, support effects, opponent responses and aftermath when applicable. No duplicate character on opposing teams; no unrelated roster redesign.
- Persist a versioned allocation (preset ID, lead/foil signatures, candidate pair, chosen signature, opposing signature or derived complement) independently from romance state. Validate the complement, distinct identities and actual role. New runs cannot skip the choice; old in-progress saves preserve their existing cast and remain readable, rather than being silently recast. Save before/after choice and resume without re-prompt or RNG drift.
- The lead's partner is the normal narrator; the foil's partner supplies the counter-account. Explicitly author voice and scene variants for both candidates on both sides, in both hero/villain roles. Pre-choice narration must not reveal which candidate will join which side. Later defection, injury, breakup or allegiance changes may alter the relationship and field availability, but never retroactively undo the recorded opening choice. The fixed rival stays fixed for the scripted route.
- Partner selection is a field/story allegiance decision, not consent to dating, a pledge of exclusivity or rejection of a person's worth. Both branches must support a substantial platonic story; the unchosen candidate's alliance with the foil does not establish a romance with the foil or forbid later consensual relationship development. Existing relationship choices and boundaries govern any subsequent romance.

## Runtime and writing contract

- Stable identity and role for both storytellers, primary speaker, authored voice profile and chapter-specific text. Derive assignments from the saved early partner choice and authored candidate pair, not random selection or living-unit order; the retrospective narrator need not be alive on the battlefield. Preserve the existing non-partner cast where compatible and all saved signature IDs. Use existing canonical portraits and contextual art, shaped fallback only where needed.
- Rewrite the prologue, six chapter openings/bridges, meaningful triggers, results, and earned epilogues. Keep existing conversations as characters speaking directly, and use narration as a separate authored layer. No template that merely swaps names into the same joke.
- Retrospective commentary may know what happened, but never reveal an unearned secret, invent a rescued civilian, award a victory after defeat, or override game choices. Source factual narration from the actual branch/flags/outcome. A narrator can speculate incorrectly or misunderstand the obvious, clearly distinguished from facts and actionable objective UI.
- Keep the mechanic labels truthful; narration is skippable, accessible, deterministic and cannot alter combat, flags, choice effects, RNG, save integrity or reward accounting. Legacy saves remain loadable; generic campaigns, one-shots and editor scripts must not accidentally acquire a fixed-cast narrator.
- Every route needs distinct opening, chapter links and outcome-aware conclusions in its storyteller's voice. Verify both early partner choices, both player perspectives, all six chapters, meaningful branch states, defeat and earned endings. Count delivered route implementations separately from authored drafts.

## Optional Prom of Doom encounter integration

The scripted tactical routes are not isolated cartridges. The RPG can offer a compatible bespoke encounter or linked sequence at a relevant day/night case, using the same authored stage and storyteller material. The player can accept tactics or continue with an authored narrative alternative; neither mode is required for a valid 30-day ending. Standalone Crossfire retains its six-chapter structure. An embedded encounter is a bounded slice, not a forced six-battle detour that advances the RPG calendar or replays an already-resolved crisis.

- Map each of the 48 presets to compatible encounter IDs, canon lead/foil signatures, the two candidate signatures, saved partner allocation, role, stage, day band and story prerequisites. Do not replace the selected RPG rival, lead, current alignment, or actual available companions with a fixed cast to force a match. A chosen storyteller may narrate retrospectively without becoming a field companion. Prom records the same early partner choice before any partner-dependent scene and passes it into the tactical encounter; a standalone scripted start asks once in its own prologue. Free-cast RPG encounters retain their existing rival selection; a fixed preset is offered only when its authored rival matches the run. If a cast or story prerequisite fails, offer another compatible scripted encounter or the existing generic/narrative path. Preserve injuries, absence, defection and prior outcomes.
- Share the authored script selectors and stable route/chapter/beat IDs, not whole standalone save objects. Adapt the RPG's current identity, role, relationship knowledge, learned secrets and encounter state into the narrative context. Resume in the correct host scene and record a validated result exactly once using the existing tactical interlude/result flow; no duplicated rewards, forced romance, clock advance, overwritten rival, or irreversible choice made by the narrator. Preserve the player's original day/night schedule, save slots and tactical-off setting.
- Use an encounter-local retrospective horizon. Standalone end-of-campaign framing can reflect an earned complete history; a mid-RPG scene cannot speak as though a later romance, heel turn, finale or discovery is already settled. Omit unearned callbacks or use an authored present-safe variant. The primary storyteller is derived from the stored early choice and authored frame, even when the player changes allegiance; if the actual role or relationship changes, update attribution and voice context without erasing the original choice.

## The sidekick may be the love interest

Make both potential partner choices generally romanceable adults, subject to canon and compatibility; either can become the lead's sidekick or henchperson, and the other may remain a possible partner where canon allows. This is an editorial default, not a mandate to make every pairing available or to romance every companion. Audit both sides of every preset for age, orientation, compatibility, established boundaries and meaningful platonic alternatives. Exceptions need a character-specific reason. Existing canon and consensual relationship constraints win; field assignment, affection and formal partnership are separate axes. Never infer romance from a fixed cast, a sidekick title, tactical success, a player's altruism or the narrator's desire.

Author a distinct emotional register for the same narrator based on actual relationship state:

| Context | Storytelling treatment |
| --- | --- |
| Unmet / not recruited | A retrospective observer or rival witness, not a person claiming a shared intimate history. |
| Platonic / recruited sidekick | Familiarity earned by actual events; no automatic flirting or pet names. |
| Unreciprocated interest | Attraction can color the narrator's own account, without claiming the lead reciprocates; respect explicit boundaries. |
| Mutually interested / partnered | A warmer, more intimate or more conflicted telling grounded in actual reciprocal choices; do not invent dates, kisses or commitments. |
| Declined / separated / betrayed | Respect a refusal and acknowledge changed trust without rewriting the player's decision or treating refusal as failure. |
| Consensual non-monogamy / triad | Respect each person's separately earned consent and relationship knowledge; no assumed jealousy, exclusivity or permission to speak for a third partner. |

The narrator can love someone and still find them ridiculous, disagree with their ethics, become their enemy or decline to continue as sidekick. They can say what *they* felt; they cannot declare what the player felt. Never use narration to make a romance canonical when it is merely possible. Standalone presets default to a non-romantic account unless their own explicitly authored and earned relationship choices establish otherwise. Embedded play reads the RPG's saved relationship state; an unmapped canonical identity is not silently treated as a romanceable recruit. Extend the actual recruit/relationship mapping where appropriate, using canonical IDs and voluntary, adult, reciprocal choices rather than invented compatibility.

### A sample of the tricky perspective

Same fictional moment, same factual outcome: Cornerstone held a collapsing beam. Sterling is telling the story from Cornerstone's side. These are example conditional lines, not a declaration that a romance is already supported in the runtime.

- Platonic: "He held up the ceiling. I stood underneath it to show solidarity. Rebar explained that solidarity is less helpful than getting everybody out."
- Private crush, not reciprocated: "He held up the ceiling. I thought he looked magnificent. I kept that to myself, except for the part where I said it into the emergency radio."
- Earned mutual romance: "He held up the ceiling. I told him I loved him. He asked me to move the civilians, which is also a lovely thing to say to somebody."
- Declined romance: "He held up the ceiling. We're friends. He was very clear about that. I am still allowed to think the ceiling was lucky to have him."

The mutual-romance line requires a permitted declaration at that moment; if it was not an actual authored choice, use a retrospective statement of the narrator's own feeling instead. If Monolith is the playable lead, Sterling narrates his own side and never assumes the player has a romance with him; the RPG's current relationship with its own sidekick is the authoritative player-facing context. No new romance is earned merely by hearing a line.

## Pilot: Monolith versus Cornerstone

Existing cast from `utils/everyVillainTactics/personalCasts.ts`: Monolith (alien-earth) has Groundtruth (psychic-earth) and Granny Mayhem (magic-earth); his scripted foil Cornerstone (accident-earth) has Rebar (tech-earth) and Sterling (tech-birthright). Proposed pilot: make **Groundtruth and Sterling** the two early selectable partners, retaining Granny Mayhem and Rebar as ordinary supporting cast. Choosing Groundtruth gives Monolith Groundtruth and Cornerstone Sterling; choosing Sterling reverses the designated partner slots. When Monolith is a hero and picks Sterling, Sterling tells the whole story as the idiotic heroic sidekick. When Monolith is a villain and picks Groundtruth, heroic foil-side Sterling can be the deliberately authored primary narrator of the opposing account. Write both candidates in both alignments, with role-appropriate voices and relationship branches; the table below supplies samples for the latter allocation, not the only permitted allocation. These are proposed pilot identities, not owner-mandated choices or a change to the 48 permanent codenames/combat statistics.

Sterling is an absolute idiot in his heroic storytelling role: astonishing confidence, no grasp of obvious implications, endless misuse of familiar words, a genuine urge to help and the resources to make his errors spectacular. He is not merely a smart man making one bad pun. His suit's competence and existing villain-role business acumen do not require his heroic narrator persona to be intelligent. Groundtruth is a dry, exacting countervoice who cares about evidence. Neither becomes the other character's mouthpiece.

### Six-stage sample narration

These opening/bridge samples are not statements of victory; use branch-conditioned lines after actual outcomes. Expand each to the existing stage graph, both partner allocations and both player viewpoints during t-055.

| Chapter | Sterling, heroic sidekick | Groundtruth, opposing account |
| --- | --- | --- |
| First Bell | "I knew it was an emergency because the bell said so. If it had been a regular bell, it would have rung normally, which is what it did. Anyway, I put on my emergency trousers." | "The bell was an alarm. The useful question was who had locked the exits, not what anyone was wearing." |
| Science Wing | "Science is basically a complicated kind of cooking where you mustn't eat the soup. I figured that out before almost anyone had to tell me." | "A laboratory is a workplace. The shutters mattered because there were people behind them." |
| Crosswalk Crisis | "We had a crossing to cross. The brilliant thing was that we could cross it from either side, essentially doubling our options." | "The signal was a trap. Every minute spent admiring the road was a minute the stranded people could not afford." |
| Rooftop Broadcast | "The engineer explained that the transmitter was on the air. I checked underneath it. It was definitely on the roof." | "A warning and an instruction to obey are not the same thing. Listen to the words before you celebrate the microphone." |
| Under-Comet Breach | "Containment is when you put a thing in a container. I suggested a bigger container, which everyone agreed was a technically different suggestion." | "The seals did not make the tunnels safe. Someone had decided who could be locked inside." |
| Prom Night | "At last, prom. I brought my tuxedo, a spare tuxedo, and a third tuxedo for emergencies involving the other two tuxedos." | "By then the room had learned who wrote the emergency orders. The next choice belonged to the people inside it." |

### Examples of conditional retrospective lines

- If the laboratory rescue is earned: Sterling: "We opened the doors, which was an excellent idea. The researchers were much easier to rescue once they weren't on the other side of a door."
- If laboratory evidence is earned: Sterling: "They gave us the incriminating files. I thought they were called that because they were in Crimea. Apparently that's not where crimes come from."
- If the crossing is abandoned: Sterling: "I would like to say everyone got across. Groundtruth says I can't say that. I don't see why, because it's only five words." Groundtruth: "Because they didn't."
- If a battle is lost: Sterling: "For legal reasons, I call this the first half of a win. We still had to go back and actually win the other half."
- If the earned heroic finale rescues the crowd: Sterling: "They said we saved the day. I checked tomorrow's calendar and it was still there. You're welcome."
- If an ending preserves coercive control instead: Sterling: "The microphone belonged to the winning side. I thought that meant they could sing. Turns out it meant the rest of us had to ask permission to speak." Groundtruth: "That is the part worth remembering."

The joke does not erase loss or rewrite a serious character's own speech. At least one complete scripted run must keep this degree of foolishness from the opening to its earned ending, not just a cameo.

## Delivery slices

t-055: shared runtime/first complete two-choice pilot, reusable encounter and relationship context, standalone/embedded parity. New route framing has four base branches per preset (two partner allocations × two lead roles), or 192 campaign configurations and 1,152 chapter contexts before outcome/romance variants. t-056–t-061: eight identities per origin family; each family closes only on implemented, checked routes. t-062: full matrix, transcript and device QA. t-013 final campaign QA depends on t-062 so the new framing cannot silently disappear into completed older dialogue work. Prom t-052 owns the host encounter integration and round-trip acceptance, reusing the tactical selector rather than duplicating the scripts. No additional publication or subjective approval is inferred.
