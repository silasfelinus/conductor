# Slime City Radio

Owner direction 2026-12-01 PT (CONTROL slime-city, LATEST SLIME CITY RADIO). Task: slime-city/t-082.
Card sound effects are the separate, secondary slime-city/t-083.

## What it is

Six radio stations for Slime City, each a playlist of crafted songs interleaved with commercials,
news, public service announcements, call-in shows and skits. The tone is a punk-rock fever dream:
Lynch's dreamlike menace meets Tarantino's petty, sincere digressions, broadcast over rock and roll
in the spirit of Pat Benatar, Joan Jett, Oingo Boingo, emo, the Beastie Boys, Trent Reznor and
Nirvana. Those artists are vibe references in pitches only. Generation prompts describe sound in
genre terms, and every lyric, title and character is original.

## Where it lives

- Admin studio: kind_robots `/admin/slime-city-radio` (admin channel tab "Slime City Radio").
  Every song and every scene is its own entry. Songs: pitch, genre, ACE-Step style tags, BPM,
  length, key and a section-by-section lyric line editor. Scenes: pitch, segment type, script
  cast from voice cards with per-line direction and effects, and the generated audio. Create,
  edit, remove, render and a station mode that plays the ready entries in order.
- Data: `SlimeRadioEntry` and `SlimeRadioAudio` (additive migration `20261201040000_slime_radio`).
  The canon set lives in `utils/slimeCity/radio/` and seeds only missing slugs, so Silas's edits
  in the studio are never overwritten.
- Songs render as private ACE-Step 1.5 ArtJobs (`designer: slime-radio:<slug>`, priority 900,
  project `slime-city`) and attach their ArtImage when the job finishes.
- Scenes are voiced server-side, one line at a time, with each speaker's voice card, then stitched
  with short gaps and procedural radio effects (dial static, news sting, censor bleep, chime,
  siren, cash register, pause) into one 24 kHz WAV.

## Voice cards: the stand-in for a voice LoRA

There is no voice-cloning engine on the relay yet. A voice card pins one OpenAI TTS voice
(`gpt-4o-mini-tts`, the same provider the Mandarin tutor uses) plus standing acting instructions;
a script line can add its own direction on top. That keeps a recurring character recognizable
across every scene. A true voice LoRA equivalent would be a reference-audio voice-cloning TTS model
staged on the render box as a new relay engine, with a short reference clip per character. That is
a possible follow-up, not part of t-082.

Canon note: Saint Kaboom's gender is inconsistent in the repo (campaign text says "she", current
art prompts say "he"). The radio scripts avoid pronouns for Saint Kaboom and use an expressive voice;
settle it when the canon is settled.

## Stations

- **KSLM The Ooze** (66.6 FM), host Mother Static. *Rock and roll from the bottom of the gutter.* The city-wide rock station: Bloodfairy singles, crew anthems, news at the top of the hour.
- **Big Top Pirate FM** (101.1 pirate), host Saint Kaboom. *Unlicensed, uninsured, unforgettable.* ANARKISS broadcasting from inside the tent: the full soundtrack of the rock opera The Beautiful Catastrophe.
- **WMEAT The Ledger** (1313 AM), host Auditor Prime Gilt. *The contract is older than the city. So is the playlist.* What the meat market listens to: industrial hymns, candlelit dirges, Meat futures and sponsored sermons.
- **Undertow Frequency** (0.0), host Sister Sump. *We already heard you.* A numbers station with feelings: emo, darkwave and public service announcements from the sewer.
- **Foundry Union Radio** (99 FM), host Forewoman Rivet. *Escaped. Mutated. On the air.* Shift-change rap rock and grunge, broadcast from the foundry floor.
- **Purr FM** (9.9 FM), host Calico Nine. *Nine lives. Zero patents. All requests.* Chimera Heights pop punk, new wave and the Nine Lives Advice call-in hour.

## Recurring cast (voice cards)

| Character | Role | Base voice |
| --- | --- | --- |
| Mother Static | KSLM overnight DJ, the voice between songs | sage |
| Rex Ransom | Anchor, Slime City News at the Top of the Hour | onyx |
| Dee Dee Dumpster | Field reporter, always live, always in danger | nova |
| Saint Kaboom | Ringmaster of ANARKISS and host of Big Top Pirate FM | verse |
| Queen Safety Pin | Frontwoman of Queen Pin & the Bloodfairies | coral |
| Auditor Prime Gilt | Collections chief of the Meat Exchange, voice of its sponsored hour | fable |
| The Drain Oracle | Spymaster of Undertow Intelligence, public service voice | ballad |
| Sister Sump | Keeper of the Undertow microphones | shimmer |
| Calico Nine | Host of Nine Lives Advice, the call-in hour | marin |
| Forewoman Rivet | Strike boss of the Ironjaw line, Foundry Union Radio | shimmer |
| Grandmaster Gutterball | Keeper of the Grand Pit, Pitworks color commentator | echo |
| The Masked Announcer | Voiceover for commercials and stolen billboards | cedar |
| The Man in the Drain | Anonymous caller who phones in from below the street | alloy |
| Clockwork Grandmother | Regular caller and retired mercenary | fable |
| Discount Archangel | Spokesangel with a halo on clearance | ash |
| Brine the Janitor | Needle Alley janitor and late-night philosopher | cedar |

## Songs

### Small Wings, Big Amps
*Queen Pin & the Bloodfairies* · Glam punk anthem · KSLM The Ooze

The Bloodfairies' signature single and the crew motto turned into a fist in the air. It is the three-chord, hand-clap stomp of Joan Jett with a blood-magic swarm screaming the backups. Queen Pin wrote it after a club owner said the band was too small to headline. It's the song the whole Needle Alley swarm screams back, and the reason every other station in the city has to turn its volume down.

### Safety Pin Crown
*Queen Pin & the Bloodfairies* · Arena rock power anthem · KSLM The Ooze

Queen Pin's coronation song: a Pat Benatar-sized belter about building your own crown out of the cheapest thing in the junk drawer. It's the slow-build, fists-up song of the set, with a soaring chorus that makes everyone in the Needle music hall hold up a lighter, or a small flaming fairy. Queen Pin's lyrics are about refusing every crown the Meat Exchange tries to sell her. If the Bloodfairies have a hit, this is it.

### Encore or Die
*Queen Pin & the Bloodfairies* · Hardcore punk · KSLM The Ooze

Ninety seconds of a tour van on fire. This is the song the Bloodfairies play when the venue cuts the power, and the crowd lights the stage with lighters and bad decisions. It's named after the card that brings the whole band back for one more round. The breakdown is literally a mosh-pit instruction manual. Best heard at a volume that is technically a crime in Crown Market.

### Blood Moon Headliner
*The Bloodsprites (Bloodfairies backup screamers)* · Emo / post-hardcore · KSLM The Ooze

The Bloodsprites are Queen Pin's backup screamers, and this is their side project, recorded on the roof between sets. It's emo in the purest sense: twinkly guitars, a quiet confession, then a chorus that turns into a scream. It's about being the voice behind the frontwoman and singing your whole heart into somebody else's spotlight. The Bloodsprites insist they are 'just doing this for fun'. It is the most played song in Chimera Heights.

### Tour Van Radio
*Queen Pin & the Bloodfairies* · Rock and roll · KSLM The Ooze

The road-trip song. It's pure three-chord rock and roll with a bar-room piano, about the Bloodfairies' van and its one working speaker, which can only pick up pirate stations. Every verse lands on a different Slime City district, so it doubles as a map. It's the song you put on when the boss fight is over and you're driving home through the Slag Causeway with the windows down and the acid rain off.

### Union of the Damned
*Queen Pin & the Bloodfairies* · Street punk / oi · KSLM The Ooze

Queen Pin is a frontwoman and the union leader of the damned, and this is her picket-line anthem. It's a mid-tempo stomp built for a hundred voices, with an oi chant that the Ironjaw strikers have adopted as their own. That makes it the only song both crews' fans agree on. The lyrics read like meeting minutes from a union of roadies, ghosts and backup singers. Play it loud near a landlord.

### Curfew on Joy (Overture)
*ANARKISS (The Beautiful Catastrophe cast)* · New wave ska rock opera overture · Big Top Pirate FM

The opening number of ANARKISS's rock opera The Beautiful Catastrophe. It's a manic new wave ska overture in the Oingo Boingo tradition, with horns, marimba and a cast of thirty yelling the plot at you. The city council has banned fun after midnight, and the circus announces it will be performing anyway. It's catchy enough that the council tried to ban the song, which turned out to be the second verse.

### Get Anarkissed
*ANARKISS (The Beautiful Catastrophe cast)* · Glam rock stomp · Big Top Pirate FM

The rock opera's big audience-participation number, and the closest thing ANARKISS has to a national anthem. A boot-stomping glam rocker you can hear from three districts away. Saint Kaboom leads the crowd through the steps of getting Anarkissed: glitter, a vow and a small controlled explosion. It's sung by the whole cast with the audience joining in, as the midnight-movie tradition demands. Wear fishnets.

### Spies in Sequins
*ANARKISS (The Beautiful Catastrophe cast)* · Spy surf new wave duet · Big Top Pirate FM

Act two of The Beautiful Catastrophe: two performers find out that both of them are spies, from rival crews, and neither will admit it. It's a reverb-drenched surf-spy duet with a bass line that slinks like a getaway car. The punch line is that every number in the show has secretly been a coded message, including this one. Lynchian, with a wink and a switchblade.

### Hold My Sequins
*ANARKISS (The Beautiful Catastrophe cast)* · Patter song / new wave · Big Top Pirate FM

Every rock opera needs a list song, and this one is a stunt performer's checklist delivered at a speed that should be illegal. It's named after the card and the famous last words before the stunt. It's nervous new wave with xylophone runs, and every verse adds one more impossible thing to do before the cannon fires. The audience yells 'HOLD MY SEQUINS' at each pause. It gets faster every night.

### The Last Cannonball
*ANARKISS (The Beautiful Catastrophe cast)* · Rock opera power ballad · Big Top Pirate FM

The emotional heart of The Beautiful Catastrophe. The circus's oldest human cannonball climbs into the barrel for her last flight and sings to the city she has flown over a thousand times. It starts as a piano confession and ends with the whole band, strings and a guitar solo that sounds like flying. It's the moment when Slime City's most cynical crowd goes quiet. Firebrand Dolly has never made it through rehearsal without crying.

### The Last Curtain (Finale)
*ANARKISS (The Beautiful Catastrophe cast)* · Glam rock finale · Big Top Pirate FM

The grand finale of The Beautiful Catastrophe, in which the whole cast blows up the stage on purpose. It's a choir-backed glam anthem in the great rock opera tradition: brass fanfares, stacked harmonies and a key change you can feel in your teeth. Its message is the circus's whole philosophy: the show must go on, especially when it shouldn't. Saint Kaboom's final bow happens during the last chord. Nobody knows where Saint Kaboom goes after that.

### Escaped, Mutated, Unionized
*The Ironjaw Shift Crew* · Rap rock / old school hip hop · Foundry Union Radio

Three mutant lizard MCs from the foundry floor trading bars in the Beastie Boys tradition: shouty, funny, tag-team rhymes over a breakbeat and a fuzzed-out riff. It's the Ironjaw motto turned into a hip hop origin story, from the lab tank to the sewer to the union hall. Forewoman Rivet appears in the bridge, hissing the demands. It's the most requested song at every Foundry shift change.

### Back to the Sewer
*Old Basker* · Grunge · Foundry Union Radio

Old Basker is the oldest lizard on the line, and this is his quiet-loud grunge confession, in the Nirvana tradition: a mumbled verse, a chorus like a dropped engine block. It's named after the beaten shout Ironjaw players hear when they lose. The song is about the comfort of failure, warm wet darkness and starting over. Somehow it's the most romantic song on Foundry Union Radio.

### The Ledger Bleeds
*The Collections Choir* · Industrial · WMEAT The Ledger

What the meat market listens to while it counts. It's a crawling industrial track in the Trent Reznor tradition: whispered verses over grinding machines, then a chorus that tears the ledger open. The lyrics are an audit performed by something that has never once lost money. The percussion was sampled from Crown Market cleavers. It's the Meat Exchange's official hold music, which explains a lot about the Meat Exchange.

### Hymn for the Thing That Hungers
*Auditor Prime Gilt & the Drowned Saints* · Gothic lounge hymn · WMEAT The Ledger

The Meat Exchange's Sunday-night sermon set to a jazz lounge band. A velvet-voiced crooner and a choir of drowned monks serenade the thing beneath Crown Market like it's a lover at a corner table. It is beautiful and completely wrong. Imagine a Lynch roadhouse singer performing at a funeral for the concept of money. Gilt insists it's a love song. The thing beneath the market has not said otherwise.

### We Already Saw You
*Static Listener* · Darkwave / synth emo · Undertow Frequency

A surveillance love song from the Undertow. The singer has been watching you through the streetlights and thinks that's romantic. It's cold darkwave with a warm, broken heart: chorus guitars, gated drums and a melody that sticks like the Frog Trooper's tongue. It's named after the Undertow motto. Every lyric is a real Undertow report filed under 'personal'. Creepy, gorgeous and very danceable.

### The Frequency for Falling
*Sister Sump* · Emo ballad · Undertow Frequency

Named after a canon story chapter, this is the Undertow's late-night heartbreaker. Sister Sump sings it alone into the microphone she guards, to a frequency nobody is supposed to be listening to. It starts as a whispered acoustic confession over radio static and ends in a wall of guitars. It's pure emo catharsis for anyone who ever called into a radio show at 4 a.m.

### Nine Lives, Zero Patents
*The Gene Riot Litter* · Pop punk · Purr FM

The Gene Riot Catgirls' anthem: bratty, bouncy pop punk about being an escaped lab experiment who refuses to be anyone's intellectual property. It's all palm-muted verses, woah-oh choruses and a breakdown that's just the band hissing. Catchy enough to get stuck in your head for nine lifetimes. Calico Nine plays it at the start of every Nine Lives Advice hour.

### Laser Pointer
*Neon Lynx* · New wave synth punk · Purr FM

A jittery new wave love song about the red dot: the one thing in the universe a genetically engineered super-cat can't resist. Twitchy synth arpeggios chase the melody around the room the way the dot does. Neon Lynx sings it while sprinting. The verses get more desperate and the chorus never catches the hook, which is the joke and the reason you'll play it again.

## Scenes

- **Mother Static Signs On** (dj, KSLM The Ooze): The voice that holds the whole radio together. Mother Static opens the overnight shift like a bedtime story told by someone who has seen what is under the bed and made friends with it. It sets the tone: calm, funny and slightly wrong.
- **Slime City News at the Top of the Hour** (news, KSLM The Ooze): The news desk, where Rex Ransom reads catastrophes in the voice of a man announcing a new bridge. Dee Dee Dumpster files live from the Grand Pit while the Grand Pit tries to eat her. It's the recurring news format the whole station orbits.
- **Meat Exchange Easy Loans** (commercial, WMEAT The Ledger): The Meat Exchange's flagship commercial: a payday loan ad where the collateral is your soul. Gilt is reverent, the announcer is a used-car salesman, and the fine print takes a speed-read that ends in a scream. It explains the whole economy in forty seconds.
- **Discount Archangel's Halo Outlet** (commercial, KSLM The Ooze): Slime City's saddest spokesperson: a heavenly being whose halo is on clearance, selling salvation at a markdown. Celestial reverb meets used-car desperation, and it's funnier every time it airs.
- **The Sewer Sommelier Tasting Hour** (commercial, WMEAT The Ledger): A fine-dining commercial for ancient drainwater 'with the tears of landlords'. The announcer sells luxury; Brine the janitor, who mops the tasting room, quietly undercuts every claim. A two-hander in the Tarantino tradition of people arguing about the details of something disgusting.
- **Undertow PSA: We Already Heard You** (psa, Undertow Frequency): A public service announcement from the city's spies, reminding you, warmly, that privacy is a myth. Sister Sump reads a few of tonight's 'highlights' like bedtime stories. It's pure Lynch: kindly, slow and deeply unsettling.
- **PSA: Hostile Parking Meters** (psa, KSLM The Ooze): A safety announcement about the city's parking meters, which have become aggressive. Bureaucratic advice for an absurd threat, with Dee Dee in the field getting bitten. Its rhythm is the tone of the whole city: rules invented after the disaster.
- **Nine Lives Advice: The Grandmother Line** (talk, Purr FM): Purr FM's call-in hour, where Calico Nine, who has died eight times, gives blunt life advice. Tonight's regular caller is the Clockwork Grandmother, a retired mercenary asking how to tell her grandchildren about her past. Wholesome and murderous in exactly equal amounts.
- **The Man in the Drain Calls In** (skit, KSLM The Ooze): The recurring Lynchian heart of the radio: an anonymous caller who phones in from beneath the street, polite and dreamlike, describing things no one should be able to see. Mother Static always takes his call. Nobody knows why the line is always open.
- **Pitworks Sports Hour** (talk, KSLM The Ooze): Sports radio for a card-battle coliseum. The undefeated keeper of the Grand Pit does color commentary on last night's CLASH bouts and keeps steering everything back to his own glory days. Rex plays the straight man. Every crew gets roasted.
- **Acid Drizzle Weather Report** (weather, KSLM The Ooze): The weather in Slime City is mostly bad decisions falling from the sky. Dee Dee does the forecast from a rooftop, as always, too close to the weather. Short, punchy and a reliable laugh between songs.
- **Meat Futures Market Report** (news, WMEAT The Ledger): The Meat Exchange's market report, read like a liturgy: futures, indices and the mood of the Thing That Hungers. It's what the meat market listens to between hymns, and it makes the city's ridiculous economy feel ancient and holy.
- **Saint Kaboom Hijacks the Signal** (dj, Big Top Pirate FM): ANARKISS takes over every frequency in the city to announce tonight's performance of The Beautiful Catastrophe. Saint Kaboom is the most theatrical voice on the dial and treats a radio hijack as both a crime and a love letter.
- **Bag of Very Angry Bees** (commercial, Big Top Pirate FM): A late-night infomercial for a product that is exactly what it says. The announcer sells home security, conflict resolution and party favors, all of which are one bag of very angry bees. It's the best kind of stupid.
- **Exact Change** (skit, KSLM The Ooze): Two old men in a Pitworks back hallway get into an escalating philosophical argument over whether a vending machine has to accept Meat as legal tender. It's a Tarantino-style digression: tense, petty and completely sincere. It ends with the most Slime City answer possible.
- **Union Hall Bulletin** (psa, Foundry Union Radio): Forewoman Rivet reads the strike update on a bullhorn: grievances, victories and heat-lamp policy. It's what working-class lizard radio sounds like: proud, funny and furious about lunch breaks.
- **Queen Pin in the Studio** (talk, KSLM The Ooze): The frontwoman of the Bloodfairies drops by the KSLM studio to talk about the new single, the union and why the Meat Exchange keeps trying to buy her crown. Mother Static's calm meets Queen Pin's punk energy, with the censor bleep doing heavy lifting.
- **The Rooftop Dentist** (commercial, Purr FM): A dental office that only operates on rooftops, at night, in the rain. Calico Nine provides a testimonial, Purr FM's sponsor read in its purest form. It's the bargain-basement trust of late-night local radio ads.
- **Edible Kevlar** (commercial, Foundry Union Radio): The snack that protects you from the inside out. A breakfast-cereal commercial for body armor that you eat, with Forewoman Rivet as reluctant celebrity spokeslizard. The Ironjaw armor mechanic as a jingle-free cereal ad.
- **Undertow Lost and Found** (skit, Undertow Frequency): The Undertow's lost-and-found hour, in which Sister Sump gently reads out items recovered from the sewers. Each object is a tiny horror story or an unexpected heartbreak. The Man in the Drain calls in to claim something. It's the most Lynch the radio gets.

## Sample run, 2026-12-01 (t-082 done)

Rendered and verified in production by downloading each file and probing it with ffprobe.

- 20 songs: ACE-Step 1.5 turbo mp3s, ArtJobs 80239-80258, 120-200 seconds each, mean loudness
  about -14 dB.
- 20 scenes: voiced 24 kHz 16-bit WAVs, 41-80 seconds each, mean loudness -21 to -30 dB.
  The scenes sit quieter than the songs; a loudness-normalize pass on voiced scenes is the
  obvious next polish for station mode.
