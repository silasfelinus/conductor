# Crossfire: the person telling the story

Owner direction, 2026-12-01 PT. Applies to the **48 bespoke six-mission scripted matchups** of Prom of Doom: Crossfire (Every Villain Tactics), not the separate 30-day RPG or free-cast story generator. This is a private working design and authored pilot, not shipped gameplay.

## The frame

Every lead and foil has a named sidekick or henchperson who is a character in the story, not a floating authorial voice. Assign one storyteller to each side from the actual fixed supporting cast, and explicitly choose the primary storyteller for each preset/viewpoint; the other can interrupt, dispute or contribute a rival account at designed beats. A hero's supporter is a sidekick; a villain's supporter is a henchperson. The frame is retrospective, so narrators can describe scenes they did not personally witness. Their knowledge, diction, opinions, blind spots and jokes should belong to them. Some narrators are eloquent, some bitter, some self-important, some terrified, and at least one is an absolute idiot.

Do not make every voice a quipping fourth-wall comedian. A narrator can be sincere, cruel, tender or painfully literal. Let humor arise from how they interpret what really occurred. The audience should recognize the speaker without a name tag. A silly narrator is a character choice, not a stereotype, disability, identity or automatic low-stat mapping.

## Runtime and writing contract

- Stable identity and role for both storytellers, primary speaker, authored voice profile and chapter-specific text. Derive assignments from preset cast, not random selection or living-unit order; the retrospective narrator need not be alive on the battlefield. Preserve the existing combat roster and saved signature IDs. Use existing canonical portraits and contextual art, shaped fallback only where needed.
- Rewrite the prologue, six chapter openings/bridges, meaningful triggers, results, and earned epilogues. Keep existing conversations as characters speaking directly, and use narration as a separate authored layer. No template that merely swaps names into the same joke.
- Retrospective commentary may know what happened, but never reveal an unearned secret, invent a rescued civilian, award a victory after defeat, or override game choices. Source factual narration from the actual branch/flags/outcome. A narrator can speculate incorrectly or misunderstand the obvious, clearly distinguished from facts and actionable objective UI.
- Keep the mechanic labels truthful; narration is skippable, accessible, deterministic and cannot alter combat, flags, choice effects, RNG, save integrity or reward accounting. Legacy saves remain loadable; generic campaigns, one-shots and editor scripts must not accidentally acquire a fixed-cast narrator.
- Every route needs distinct opening, chapter links and outcome-aware conclusions in its storyteller's voice. Verify both player perspectives, all six chapters, meaningful branch states, defeat and earned endings. Count delivered route implementations separately from authored drafts.

## Pilot: Monolith versus Cornerstone

Existing fixed cast from `utils/everyVillainTactics/personalCasts.ts`: Monolith (alien-earth) has Groundtruth (psychic-earth) and Granny Mayhem (magic-earth); Cornerstone (accident-earth) has Rebar (tech-earth) and Sterling (tech-birthright). Keep those identities and the existing tactical cast. In the preset with Monolith as the playable villain and Cornerstone as the heroic foil, make **hero-mode Sterling the primary narrator** and Monolith's henchperson Groundtruth the contrasting voice. In the reciprocal hero viewpoint Groundtruth can lead and Sterling can give rival testimony. These are proposed explicit assignments for the pilot, not a change to the 48 permanent codenames or the combat statistics.

Sterling is an absolute idiot in his heroic storytelling role: astonishing confidence, no grasp of obvious implications, endless misuse of familiar words, a genuine urge to help and the resources to make his errors spectacular. He is not merely a smart man making one bad pun. His suit's competence and existing villain-role business acumen do not require his heroic narrator persona to be intelligent. Groundtruth is a dry, exacting countervoice who cares about evidence. Neither becomes the other character's mouthpiece.

### Six-stage sample narration

These opening/bridge samples are not statements of victory; use branch-conditioned lines after actual outcomes. Expand each to the existing stage graph and both player viewpoints during t-055.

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

t-055: shared runtime/first complete pilot. t-056–t-061: eight identities per origin family; each family closes only on implemented, checked routes. t-062: full matrix, transcript and device QA. t-013 final campaign QA depends on t-062 so the new framing cannot silently disappear into completed older dialogue work. No additional publication or subjective approval is inferred.
