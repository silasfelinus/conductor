# Triangle Hero: Nam Edition — script

Written 2026-12-22 PT for kind-band/t-007. Read with [NAM-EDITION-BIBLE.md](NAM-EDITION-BIBLE.md), which has the scenes these lines sit in.

- **ID** is permanent. It names the recording, the caption and the line in `friend.ts` or `words.ts`. Never reuse one; add a letter for a new take.
- **When** uses the bible's landmarks. A line waits for the one before it and is dropped if it would start more than two seconds late, except
  in the interludes and the epilogue, which wait for their lines.
- **Hush** runs from 1, a whisper, to 0, full voice, as `whisper()` takes it.
- **Now** says what main has today: *spoken* is already said aloud, *text* is on screen only, *new* is not in the game. Words marked spoken or text
  are copied from the code exactly.
- "Once" lines and the reaction ladders reset at the start of each act.

## Prelude: backstage

The house is heard through a door. Nothing in this scene is a joke to anyone in it.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `pre-1` | Announcer | `doors` | Five minutes, please. Five minutes. The triangle is in the building. | 0 | Over a backstage speaker. Calm, enormous, reverent. | new |
| `pre-2` | Herman | `doors` + 6 s | Beater. Spare beater. Clean shirt. | 0.6 | To himself, checking pockets. | new |
| `pre-3` | Herman | `tuning` | Nobody here has to know. It is only a triangle. | 0.6 | Steadying himself. Do not play it sad. | new |
| `pre-4` | Announcer | `tuning` + 7 s | Ladies and gentlemen. Strings, by the orchestra. Brass, by the orchestra. | 0 | A state occasion. | new |
| `pre-5` | Announcer | `walk-on` | On the triangle. Herman. | 0 | One full second before the name. | new |

## Act I: The debut

Only Herman, and only in his head. He never speaks over the hymn aloud.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `debut-1` | Herman | `hymn-1`, beat 3 | Thirteen notes. You practised. | 0.6 | A coach, talking to himself. | text |
| `debut-4` | Herman | After his first strike | They heard that at the back. | 0.6 | Astonished. Proud. | new |
| `debut-2` | Herman | `hymn-3`, 2 beats after the first glimpse | That was a cough. Somebody coughed. | 0.7 | Too quick. | text |
| `debut-5` | Herman | `hymn-4` | Leaves. There are no leaves in here. | 0.7 | Reasonable, which is worse. | new |
| `debut-3` | Herman | `wrong-drum` | Who turned the lights down? | 0.8 | Small. | text |

## Interlude 1: The lights

Between I and II. The bank of house lights goes out from the back row forward.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `warn-1` | Sully | `dark` | Herman. Herman! Get down. | 1 | Urgent whisper, close to the left ear. The first time we hear him. | spoken |
| `warn-2` | Sully | After warn-1 | Charlie's out there. Right in that treeline. Not a sound, okay? | 1 | All business. | spoken |
| `warn-3` | Sully | In place of warn-2 on a second visit | Same treeline. Same rule. Not a sound. | 1 | He has said this before. | new |

## Act II: Not a sound

The centrepiece. One protest answers each strike, in this order, and he never talks over himself. Every line is a little louder than the one before.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `ting-1` | Sully | Reply 1, to a strike | What was that? | 1 | Alert. | spoken |
| `ting-2` | Sully | Reply 2, to a strike | Herman. Was that you? | 1 |  | spoken |
| `ting-3` | Sully | Reply 3, to a strike | Is that a triangle? | 1 | He cannot have heard that right. | spoken |
| `ting-4` | Sully | Reply 4, to a strike | Why do you have a triangle? | 0.95 |  | spoken |
| `ting-14` | Sully | Reply 5, to a strike | Who issued you a triangle? | 0.95 | Looking for somebody to report. | new |
| `ting-5` | Sully | Reply 6, to a strike | Put the triangle down, Herman. | 0.9 | As to a man holding a very full tray. | spoken |
| `ting-6` | Sully | Reply 7, to a strike | You did it again! | 0.85 |  | spoken |
| `ting-15` | Sully | Reply 8, to a strike | There is a war on, Herman. | 0.85 | In case it had slipped his mind. | new |
| `ting-7` | Sully | Reply 9, to a strike | What part of not a sound was unclear? | 0.8 |  | spoken |
| `ting-8` | Sully | Reply 10, to a strike | Stop. Tinging. | 0.7 | Two separate sentences. | spoken |
| `ting-16` | Sully | Reply 11, to a strike | Give me the stick. Give me the little stick. | 0.65 | Hand out. | new |
| `ting-9` | Sully | Reply 12, to a strike | Why is it getting faster? | 0.6 |  | spoken |
| `ting-17` | Sully | Reply 13, to a strike | Why do I know this one? | 0.55 | He hates that he knows this one. | new |
| `ting-10` | Sully | Reply 14, to a strike | What do you mean, it's on the beat? | 0.5 |  | spoken |
| `ting-11` | Sully | Reply 15, to a strike | I don't care what the conductor wants! | 0.35 |  | spoken |
| `ting-18` | Sully | Reply 16, to a strike | There is no conductor! It's a jungle! | 0.3 |  | new |
| `ting-12` | Sully | Reply 17, to a strike | Okay, that one was lovely. Stop it! | 0.25 | The first half is completely sincere. | spoken |
| `ting-13` | Sully | Reply 18, to a strike | Herman, I am begging you! | 0.12 | The top of the ladder. | spoken |
| `hush-1` | Sully | Missed note 1, if he let it go by | Good. Nice and quiet. | 1 |  | spoken |
| `hush-2` | Sully | Missed note 2, if he let it go by | Thank you, Herman. | 1 | Means it. | spoken |
| `hush-3` | Sully | Missed note 3, if he let it go by | See? Was that so hard? | 1 |  | spoken |
| `hush-4` | Sully | Missed note 4, if he let it go by | Beautiful. Not one sound. | 1 |  | spoken |
| `fine-1` | Sully | 5 perfect in a row | That was perfect. I hate that it was perfect. | 0.7 | Hissed. | new |
| `fine-2` | Sully | 10 perfect in a row | You never rush. Why do you never rush? | 0.7 | Professional admiration, badly timed. | new |
| `fine-3` | Sully | All of them perfect, at `creep-4` | When we get home, I'm buying a ticket. | 0.7 | Said as a joke. The epilogue remembers it. | new |
| `off-1` | Sully | 1st unwritten strike | That one wasn't even on the beat! | 0.6 | More offended by this than by the noise. | new |
| `off-2` | Sully | 3rd unwritten strike | If you're going to do it, do it right! | 0.6 |  | new |
| `found` | Sully | `found`, if he played | Herman! Great. Now they know. Run! | 0 | Full voice at last. | spoken |
| `slipped` | Sully | `found`, if he never played | It wasn't you. I know it wasn't you. Run! | 0 | Kind, at the top of his lungs. The epilogue answers this line. | spoken |
| `loud-1` | Sully | Noise meter passes a third, from tings nobody wrote | Shh! That's too much. | 1 | Two takes of every line in this ladder. | new |
| `loud-2` | Sully | The second time | Only the ones in the music. Only those. | 0.9 | Bargaining. He has given up on none. | new |
| `loud-3` | Sully | The third time | They can hear us in Ohio, Herman. | 0.7 |  | new |
| `loud-4` | Sully | Noise meter nearly full, whatever made the noise | One more like that and it's the whole treeline. | 0.4 | The last warning. The act never stops before he has said a warning. | new |
| `room-1` | Sully | Microphone on: noise in the player's own room | Who said that? Was that you? | 1 | To the player. He has never met them. | new |
| `room-2` | Sully | The second time | Whoever that is, shh! | 0.9 |  | new |
| `room-3` | Sully | The third time | That was not a triangle. I know what a triangle sounds like now. | 0.7 | Bitter experience. | new |
| `room-4` | Sully | Microphone on: fifteen seconds of a quiet room, once | That's it. Not even a breath. | 1 | Real admiration. | new |
| `flee-1` | Sully | `run-2` | Don't stop now! They already know! | 0.1 | Running. | new |
| `flee-2` | Sully | `run-4` | Why is there a faster part? | 0 | Running harder. | new |
| `flee-3` | Sully | `chords` | Is that the end? Tell me that is the end! | 0 | Between the last chords, in the gaps. | new |

## Interlude 2: Into the water

Between II and III. The last chord is still ringing when the water closes over it.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `water-1` | Sully | `splash` | In here. In the water. Up to your chin. | 0.9 | Out of breath. | new |
| `water-2` | Herman | `splash` + 4 s | The shirt is rented. | 0.8 | His only concern. | new |

## Act III: The marsh

The quietest act for talk. Leave the oboe alone.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `marsh-1` | Sully | `theme-1`, beat 2 | Breathe, Herman. Slow. | 1 |  | spoken |
| `marsh-2` | Sully | 1 bar before the first light | Light coming. Go under. Triangle stays up. | 1 | Priorities. | spoken |
| `marsh-3` | Sully | `climb-1` | Keep it out of the water. If it rusts, I'll never hear the end of it. | 0.9 |  | spoken |
| `marsh-7` | Sully | 8 notes in a row, once | Nobody heard that but me. It was nice. | 1 | He has stopped fighting it. | new |
| `marsh-8` | Sully | 2 missed in a row, once | Take your time. Swans do. | 1 |  | new |
| `marsh-5` | Herman | `turn`, on the hall glimpse | There is a red velvet seat in the water. Fine. | 0.7 |  | text |
| `marsh-4` | Sully | `still` | Still with me? Good. | 1 | He needs to know. | spoken |

## Interlude 3: The road

Between III and IV.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `road-1` | Sully | `bank` | There's a road. There's a light on the road. | 0.8 | Hopeful. | new |
| `road-2` | Herman | `bank` + 4 s | That is not a light. | 0.7 |  | new |

## Act IV: The village

The comedy stops here, except for Herman, who is being very reasonable. Sully is only ever kind.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `village-3` | Herman | `hammer-1`, beat 2 | The exits are at the back of the hall. The hall is on fire. | 0.6 | Reading the safety card. | text |
| `village-1` | Sully | `wrath-1` | Everybody got out, Herman. Keep moving. | 0.1 | This has to be believed. It is true. | spoken |
| `village-5` | Sully | 1st flinch, once | You're all right. That one was far. | 0.1 | It was not far. | new |
| `village-6` | Sully | 16 notes in a row, once | That's it. Louder than the fire. | 0.1 |  | new |
| `village-2` | Sully | `hammer-2` | Don't look back. Just play. | 0.1 | The first time he asks him to play. | spoken |
| `village-4` | Herman | `verdict-2`, on the hall glimpse | Page four. Where is page four? | 0.6 |  | text |

## Interlude 4: The edge

Between IV and V. Everything stops at once. Four seconds with no sound but his own breath.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `edge-1` | Sully | `black` | Stay close. I can't see my own hands. | 0.9 |  | new |
| `edge-2` | Herman | `black` + 4 s | I can see the exit sign. | 0.8 | He can. It is green, and it is a long way off. | new |

## Act V: Into the dark

He fires at nobody. The lines get shorter as the dark gets bigger.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `dark-1` | Sully | `gallop`, beat 1 | Can you see anybody? | 0.9 |  | spoken |
| `dark-4` | Herman | `ride-1` | Shoot at the dark. Only the dark. | 0.6 | A rule he made himself. | text |
| `dark-2` | Sully | `ride-2`, on the hall glimpse | I can't see anybody! | 0.2 |  | spoken |
| `dark-6` | Sully | 1st flinch, once | It's all right. It's only loud. | 0.2 |  | new |
| `dark-5` | Herman | `press` | Was that the drums? | 0.6 | The first true thing he has asked all night. | text |
| `dark-3` | Sully | `stop` | Hold it. Hold it. There's nobody out there, Herman. | 0.5 | Gently. He has known for a while. | spoken |

## Interlude 5: What do you hear

Between V and VI, and the hinge of the night. Unhurried. One second between lines. Far off, the orchestra is tuning.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `answer-1` | Sully | `tuning-far` | Listen. What do you hear? | 0.7 |  | new |
| `answer-2` | Herman | After the last | Strings. | 0.5 | Aloud, for the first time. | new |
| `answer-3` | Sully | After the last | There are no strings out here. | 0.6 |  | new |
| `answer-4` | Herman | After the last | No. | 0.5 |  | new |
| `answer-5` | Sully | After the last | So where are you? | 0.5 | He knows. He wants Herman to say it. | new |
| `answer-6` | Herman | After the last | Carnegie Hall. | 0.3 | Finding out as he says it. | new |
| `answer-7` | Sully | After the last | Then what are we whispering for? | 0 | Full voice, grinning. The orchestra lands on the last word. | new |

## Act VI: Every cannon

Sully wants the opposite of what he wanted in Act II, and he is just as loud about it.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `end-5` | Herman | `stair` | It says cannon. It is written in the score. | 0.5 | Holding on to that. | text |
| `end-1` | Sully | `bells-1` | That's only the music, Herman. It's only the cannon in the music. | 0.1 |  | spoken |
| `end-2` | Sully | `charge-1` | You don't have to be quiet any more. | 0 | The answer to Act II. Leave room round it. | spoken |
| `end-7` | Sully | 24 notes in a row, once | That's my friend! That's my friend on the triangle! | 0 | To the whole house. | new |
| `end-8` | Sully | 3 missed in a row, once | Never mind that one! There's another one coming! | 0 |  | new |
| `end-3` | Sully | Late in `charge-3` | Loud as you want! | 0 |  | spoken |
| `end-6` | Herman | `silence` | Everybody is still here. | 0.5 | The best news he has ever had. | text |
| `end-4` | Sully | `silence` + 3 s | Go on. One more. | 0.9 | Barely there. | spoken |

## When an act stops

The music breaks off, the lights go down and the house curtain comes in. Backstage, one red lamp. Nobody is ever hurt, and Sully says
so. It is short, because the player is waiting to go again.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `fall-1` | Sully | Act II, too much noise, the first time | They heard us. Everybody's fine. Go back, and quieter this time. | 0.3 | Out of breath, and nearly laughing. | new |
| `fall-2` | Sully | Act II, too much noise, after that | And again. Everybody's still fine. Still quieter, please. | 0.3 |  | new |
| `fall-3` | Sully | Act II, the orchestra gave up, and he never struck a note | Not one sound. That was the best night of my life. | 0.8 | Blissful. He has no idea there was an orchestra. | new |
| `fall-4` | Sully | Acts III to VI, the orchestra gave up | You're all right, Herman. Take it from the top. | 0.2 |  | new |
| `stop-1` | Announcer | The first stop of the night, after Sully | One moment, please. The triangle is collecting himself. | 0 | This happens to great artists. | new |
| `stop-2` | Announcer | Any stop after that | The orchestra will go back. The triangle will go with it. | 0 | Still not amused. | new |

## The bow

After the ting. Three whole seconds of nothing, then the house.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `bow-1` | Announcer | Applause at its height | Ladies and gentlemen. The triangle. | 0 | As one would announce the moon. | new |
| `bow-2` | Announcer | In place of `bow-1`, polite applause | Ladies and gentlemen. That was the triangle. | 0 | Accurate. | new |
| `bow-3` | Announcer | In place of `bow-1`, they stood | Ladies and gentlemen. You may sit down. | 0 | They do not. | new |

## Epilogue: One light on

The house has gone home. One bare bulb on a stand. A programme on a seat in row F. Herman speaks aloud here, and so does Sully; nobody whispers. Never say what happened to Sully, and never explain him.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `home-1` | Sully | `bulb`, if he played | That was loud. | 0 | Pleased. | new |
| `home-1b` | Sully | `bulb`, if he missed more than half | You missed a few. | 0 | Fond. | new |
| `home-1c` | Sully | `bulb`, if he never played a note | That was quiet. | 0 | Honestly moved. | new |
| `home-2` | Herman | After home-1 | You said I could. | 0 |  | new |
| `home-2b` | Herman | After home-1b | I ducked. | 0 |  | new |
| `home-2c` | Herman | After home-1c | You asked me to. | 0 |  | new |
| `home-1d` | Sully | `bulb`, if they stood | Herman. They stood up. | 0 | He has been waiting to say it. | new |
| `home-2d` | Herman | After home-1d | I thought they were leaving. | 0 | He did. | new |
| `home-3d` | Sully | After home-2d, in place of `home-3` | Nobody left. | 0 | Plain. It means more than the hall. | new |
| `home-1e` | Sully | `bulb`, if they asked for more | They asked for you again. | 0 | Proud. | new |
| `home-2e` | Herman | After home-1e | You asked me to stop. | 0 |  | new |
| `home-3e` | Sully | After home-2e, in place of `home-3` | I was wrong about the triangle. | 0 | A man admitting a great deal. | new |
| `home-3` | Sully | Next | I did, didn't I. | 0 | To all three. | new |
| `home-4` | Herman | Next | I kept you a seat. Row F. | 0 |  | new |
| `home-5` | Sully | Next | I know. Good seat. You could really hear the triangle. | 0 | He was there. | new |
| `home-6` | Herman | After 2 s | I made a noise. Out there. I always thought it was me. | 0 | It has taken him all night, and longer, to say it. Do not hurry him. | new |
| `home-7` | Sully | Next | It wasn't you. I told you so at the time. | 0 | Plain. No music under this line. | new |
| `home-8` | Herman | Next | You also told me to run. | 0 | A laugh he was not expecting. | new |
| `home-9` | Sully | Next | And you ran. And you learned the triangle. I call that a good life. | 0 |  | new |
| `home-10` | Herman | Next | Thirteen notes. | 0 |  | new |
| `home-11` | Sully | Next | Every one of them on the beat. It drove me up the wall. | 0 | The most loving line in the piece. | new |
| `home-12` | Herman | After 2 s | Good night, Sully. | 0 |  | new |
| `home-13` | Sully | Next | Go home, Herman. Leave the light on. | 0 |  | new |
| `home-13b` | Sully | In place of `home-13`, after polite applause | Come back and play it again, Herman. Leave the light on. | 0 | An invitation, not a mark. | new |
| `home-14` | Sully | If the player rings the triangle once more, before the light fades | Lovely. | 0.4 | And this time he does not say stop it. | new |

## Programme and encore

Read by the announcer when one act is played alone, and when the house asks for more.

| ID | Who | When | Words | Hush | Direction | Now |
| --- | --- | --- | --- | --- | --- | --- |
| `act-1` | Announcer | Before Act I alone | The debut. Tchaikovsky, with triangle. | 0 |  | new |
| `act-2` | Announcer | Before Act II alone | Not a sound. Grieg, with triangle, against advice. | 0 |  | new |
| `act-3` | Announcer | Before Act III alone | The marsh. Tchaikovsky, with triangle, held above the water. | 0 |  | new |
| `act-4` | Announcer | Before Act IV alone | The village. Verdi, with triangle. | 0 |  | new |
| `act-5` | Announcer | Before Act V alone | Into the dark. Wagner, with triangle, at nobody. | 0 |  | new |
| `act-6` | Announcer | Before Act VI alone | Every cannon. Tchaikovsky, with sixteen cannon. And triangle. | 0 |  | new |
| `encore-1` | Announcer | The bow, when the night was brilliant and never stopped | The house has asked for the triangle again. | 0 | It is not surprised. | new |
| `encore-2` | Announcer | After that one more ting | Thank you. There is no more triangle. Good night. | 0 | As one would close a museum. | new |
