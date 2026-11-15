#!/usr/bin/env python3
"""Bank 0D: case B (Chairman Kosaka found hanged in the VIP room / perfume clues). Run to regenerate translation/b0D.txt."""
from tl_tool import write_bank

ACCUSE = None  # case B accusation texts live in bank 0B (FINALE_B)

TL = {
'0D:40A2': "{FB 1D}What's the matter? Go on, name the culprit.{F9 01 00 01}",
'0D:40BF': "{FB 19}Hello, everyone. I'm the actress Kyoko Hikari. I'm so glad I could join such a wonderful tour.{F9 01 00 10}{F9 02}",
'0D:40FE': "{FB 1C}Nice to meet you. I'm Michiru Kodama, Ms. Hikari's manager.{F9 01 01 01}{F9 02}",
'0D:412A': "{FB 14}Nice to meet you. I'm Takashi Nogami. I'm Junko's senior at university.{F9 01 01 04}{F9 02}",
'0D:4159': "{FB 25}Nice to meet you all. I'm Mika Yamate. I run a trading company.{F9 01 00 04}{F9 02}",
'0D:418D': "{FB 22}How do you do. I'm Yoichi Saeki, President Yamate's secretary.{F9 01 00 08}{F9 02}",
'0D:41BD': "{FB 26}I am Keiko Nakao, the doctor's wife.{F9 01 01 10}{F9 02}",
'0D:41DD': "{FB 1F}{F9 14 01 01}And now, everyone, please enjoy your journey aboard the Japanesque!{F9 03 02}",
# --- first night ---
'0D:420F': "{FB 08}We can't get in.{PAGE}"
           "{FB 10}It seems to be locked.{PAGE}"
           "{FB 0A}Tch. Boring!{PAGE}"
           "{FB 00}(Well, of course. This is the chairman's room.)",
'0D:425C': "{FB 28}{F9 14 00 01}Hey! What are you children doing there?!{PAGE}"
           "{FB 0A}Uh-oh! Run!",
'0D:428B': "{FB 00}(What's the point of running…)",
'0D:42A0': "{FB 17}{F9 14 00 03}Oh, Dr. Nakao, what's wrong? Raising your voice like that.{PAGE}"
           "{FB 2A}Ah, Ms. Hikari. The children were about to get into mischief, so I… By the way, have you finished talking with the chairman?{PAGE}"
           "{FB 17}Yes… And you, Doctor?{PAGE}"
           "{FB 28}Yes, I'm delivering his bedtime medicine.{PAGE}"
           "{FB 17}I see… Good night, then.",
'0D:4359': "{FB 09}{F9 14 00 03}Ms. Hikari smelled really nice, didn't she, Conan?{PAGE}"
           "{FB 02}Yeah… (The smell of perfume, huh.)",
'0D:4392': "{FB 05}Hey! So here you all are! Do you know what time it is?! Come on, we're going back!",
# --- morning: the chairman is found ---
'0D:43C6': "{FB 2D}Hey, Kud… I mean, Conan!",
'0D:43DC': "{FB 01}(Y-you idiot!! Don't scare me like that!) …Wh-what is it, Heiji?{PAGE}"
           "{FB 2D}Chairman Kosaka's been found hanged in the VIP room!{PAGE}"
           "{FB 01}Wh-what?!",
'0D:4445': "{FB 0D}{F8 87}Hey! Forget about Conan, show me the scene, quick!{F9 15 02 10}{PAGE}"
           "{FB 2D}{F9 14 02 00}I told ya, it's the VIP room! Let's go, Ku… {F9 14 02 01}I mean, Conan!{PAGE}"
           "{FB 00}Right!",
'0D:44AE': "{FC 07}{FB 00}!!!{PAGE}"
           "{FC 00}{FB 28}{F8 82}I-I came to bring the chairman his morning medicine, but there was no answer when I knocked. I got worried and had the conductor open it with the spare key, and found him like this…{PAGE}"
           "{FB 0C}Hmm… So the room was locked. Who had keys?{PAGE}"
           "{FB 28}Apart from the conductor, only the chairman. His key was in his pocket.{PAGE}"
           "{FB 0C}So this room was a locked room. I'd like to hear from everyone, so please gather in the dining car.",
'0D:45D0': "{FB 00}…There's a lot that's odd about this scene. {F8 19}{F9 15 00 02}Wait… Come to think of it, last night when we were hanging around in front of this room, Dr. Nakao got really angry.{F9 15 00 01}",
'0D:463A': "{FB 2D}…",
'0D:4640': "{FB 00}This saber looks really sharp…{F8 19}{F9 15 00 04}{F9 1B}",
'0D:4660': "{FB 00}{F8 19}The ashtray's been knocked over and the ash is scattered on the carpet… Did he kick it while standing on the table to hang from the rope?",
'0D:46B3': "{FB 00}{F8 19}Sleeping pills on the bedside table, huh…{F9 15 00 08}{F9 1B}",
'0D:46DA': "{FB 00}{F8 19}Huh? This phone's receiver is off the hook. Normally, if a receiver is left off, a loud buzzer goes off to warn you… Who took it off, and when?{F9 15 00 10}{F9 1B}",
'0D:4752': "{FC 0B}{FB 00}{F8 19}Hm…? What's this smell…?{W}{FC 00}",
'0D:4772': "{FC 07}{FB 2D}Hey, Kudo, don't ya think it's weird?{PAGE}"
           "{FB 00}{FB 00}Yeah, the way this rope is tied… Why tie it to the curtain rail first, then run it through the chandelier hook?{PAGE}"
           "{FB 2D}Exactly. If ya just wanted to hang yerself, tyin' the rope to the chandelier hook would do… However ya look at it, this ain't a simple suicide…{FC 00}{F9 15 02 01}{F9 0C 11}{F9 0D 05}{F9 05}{F9 06}",
'0D:478D': "{FB 00}Yeah, the way this rope is tied… Why tie it to the curtain rail first, then run it through the chandelier hook?{PAGE}"
           "{FB 2D}Exactly. If ya just wanted to hang yerself, tyin' the rope to the chandelier hook would do… However ya look at it, this ain't a simple suicide…{FC 00}{F9 15 02 01}{F9 0C 11}{F9 0D 05}{F9 05}{F9 06}",
'0D:483E': "{FB 00}Uncle should be questioning everyone about now! I'll go too.",
'0D:486A': "{FB 0C}Now then, I'll hear from each of you.{PAGE}"
           "{FB 00}(I'll listen in too.){F9 06}",
'0D:4897': "{FB 17}I was in the chairman's room from 10:45 to about 11 last night. It was such a ridiculous conversation that I got angry.{PAGE}"
           "{FB 0C}What kind of conversation?{PAGE}"
           "{FB 17}Of all things, he asked me to star as the heroine in an amateur film he's directing! As if! After he stole all my commercial work…{F9 07 01}{F9 08 0F 12}",
'0D:496B': "{FB 0C}Your manager, Ms. Kodama, didn't go to the chairman's room?{PAGE}"
           "{FB 1A}N-no…{PAGE}"
           "{FB 0C}Where were you between midnight and 1 a.m. last night?{PAGE}"
           "{FB 17}{F9 14 03 01}I was drinking at the bar. She was in our room talking to my agency on the phone. Ask the phone company for the cell phone records and you'll see.{PAGE}"
           "{FB 1A}Yes, it's as Ms. Hikari says.{PAGE}"
           "{FB 17}Great detective, if you suspect us, you'd better look into that lady president, Yamate, too… Her company is drowning in debt. Last night she went to ask the chairman for a loan, and not only did he flatly refuse, he told her to pay back what he'd already lent her.{F9 07 02}{F9 08 0F 12}",
'0D:4AF2': "{FB 20}Last night I went to Chairman Kosaka's room with the president. We talked from ten for about forty minutes.{PAGE}"
           "{FB 0C}Where were you between midnight and 1 a.m.?{PAGE}"
           "{FB 20}In our room, talking business.{PAGE}"
           "{FB 0C}I see…{PAGE}"
           "{FB 20}Mr. Mouri, if you're suspicious, you'd better hear what those lovely {F9 14 02 01}young ladies have to say too… Those two were in the chairman's room before us, and I could hear him shouting at them furiously.{PAGE}"
           "{FB 0C}Oh?…{F9 07 04}{F9 08 0F 12}",
'0D:4C12': "{FB 15}We went to Grandfather's room from about 9:30 to 10 last night. I wanted him to accept my relationship with Takashi, but he scolded me, saying he'd never give me to someone like him…{PAGE}"
           "{FB 12}No wonder… My father is the president of Seikyu Group, your grandfather's rival company.{PAGE}"
           "{FB 0C}I see… And where were you two between midnight and 1 a.m.?{PAGE}"
           "{FB 12}In the library, talking with her about our next play.{PAGE}"
           "{FB 15}We met in the university drama club.{F9 07 08}{F9 08 0F 12}",
'0D:4D48': "{FB 00}Seven people went to the chairman's room after dinner last night.{PAGE}"
           "{FB 00}Everyone except Dr. Nakao, Keiko and Mr. Sakai had a reason to hold a grudge against him… But why aren't those three here now?{PAGE}"
           "…And when his body was found, the room was locked… Was it suicide after all?",
'0D:4E0C': "{FB 00}…What if the chairman didn't kill himself, but was murdered…? Th-that's it! I've got it!{PAGE}"
           "…If this isn't suicide, what does the cigarette ash scattered on the floor mean…{F9 0C 13}",
'0D:4E89': "{FB 32}You seem to be in trouble, great detective.{PAGE}"
           "{FB 00}{F9 14 00 03}Haibara… Leave me alone. Don't get in my way.{PAGE}"
           "{FB 31}Over there, that Hattori is running around questioning everyone… Oh, what's this?",
'0D:4EFE': "{FB 31}{F9 14 00 03}This… It's hard to tell with the tobacco smell, but it's gunpowder.{PAGE}"
           "{FB 00}G-gunpowder?!{PAGE}"
           "{FB 31}Very high-grade, too… The kind used in pistol bullets…{PAGE}"
           "{FB 00}Then the chairman didn't kick this over when he killed himself… Someone made it look like the ash was spilled on purpose. But who, and why?{PAGE}"
           "{FB 31}The chairman's dying message, perhaps?{PAGE}"
           "{FB 00}Wait. This ash looks scattered, but it runs in a straight line toward this shelf…{F9 15 01 02}{F9 15 01 01}",
'0D:5039': "{FC 08}{FB 00}{F8 0C}There's a safe in here!{PAGE}"
           "{FB 31}It's locked.{PAGE}"
           "{FB 00}The secret of the case might be hidden in this safe… Does anyone know how to open it?{FC 00}",
'0D:50AF': "{FB 00}Mister, mister, do you know how to open the safe in the chairman's room? Mr. Mouri told me to ask everyone, because his will might be inside.{PAGE}"
           "{FB 2B}{F9 14 02 00}No idea. A cautious man like the chairman would never tell anyone how to open his safe.{PAGE}"
           "{FB 20}{F9 14 01 00}I didn't even know there was a safe in that room.{PAGE}"
           "{FB 00}I see… Thanks, mister.",
'0D:5196': "{FB 15}How to open the safe? I don't know… I don't know anything about Grandfather's work. I didn't even know there was a safe in that room.{PAGE}"
           "{FB 12}I didn't notice it either.{PAGE}"
           "{FB 00}Hmm… Thanks, Junko.",
'0D:5208': "{FB 23}How to open the safe? A cautious man like the chairman would never tell anyone that.{PAGE}"
           "{FB 26}I only just learned there was a safe in that room too.{PAGE}"
           "{FB 00}Isn't Ms. Hikari here?{PAGE}"
           "{FB 23}She was here a moment ago, but Ms. Kodama is unwell, so she went to check on her… Oh, she's back now.{F9 14 00 00}{F9 0C 14}",
'0D:52C2': "{FB 17}{F9 14 01 00}{F9 14 02 00}The poor girl seems quite sick. I took her to the infirmary earlier, and when I went to check just now, she was throwing up in the washroom there.{PAGE}"
           "{FB 23}Poor thing…{PAGE}"
           "{FB 17}And I can't find Dr. Nakao anywhere.{PAGE}"
           "{FB 26}My husband got a call on his cell phone a while ago and went off somewhere…{PAGE}"
           "{FB 00}Ms. Hikari, Mr. Mouri asked me… Do you know how to open the safe in the chairman's room?{PAGE}"
           "{FB 17}Yes, I do. I saw him open it last night to show me his jewels. You turn the dial left 4, right 7, right again to 11, and left 3.{PAGE}"
           "{FB 00}Left 4, right 7, right 11, left 3, right?! Thanks, Ms. Hikari!{F9 11 01 C4}{F9 11 02 C4}{F9 11 03 C4}{F9 05}{F9 0D 08}",
'0D:5452': "{FB 17}{F9 14 01 00}{F9 14 02 00}The poor girl seems quite sick. I took her to the infirmary earlier, and when I went to check just now, she was throwing up in the washroom there.{PAGE}"
           "{FB 23}Poor thing…{PAGE}"
           "{FB 17}And I can't find Dr. Nakao anywhere.{PAGE}"
           "{FB 26}My husband got a call on his cell phone a while ago and went off somewhere…",
'0D:5507': "{FC 08}{FB 00}Let's see… Dial left 4, right 7, right 11, left 3… there.{PAGE}"
           "(Click!){F8 0D}{PAGE}"
           "{FB 00}{F8 1B}Yes! It's open!{FC 00}{F9 17 15 16}",
'0D:5553': "{FB 2D}Hey, Kudo! I've figured out the locked-room trick!{PAGE}"
           "{FB 00}{F9 14 00 00}{F8 19}What?! The locked-room trick?{PAGE}"
           "{FB 2D}Look at this. This fishing line was thrown in the trash can in the corridor. And this key ring was on the key in the chairman's pocket. There's tape stuck on the back, and a gap about the size of a needle. The culprit probably taped one end of the line to the key ring, ran a needle through the chairman's pocket, locked the room from outside the door, then pulled the line to put the key back in his pocket…!! I've checked for the needle hole too.{PAGE}"
           "{FB 00}So this isn't suicide. It's clearly a locked-room murder…{PAGE}"
           "{FB 2D}That's right!! …Huh? There was a safe in there?",
'0D:56EE': "{FB 00}{F9 14 00 03}Yeah. There might be something that could be a clue.{PAGE}"
           "{FB 2D}Let's have a look…{PAGE}"
           "Inside are…{PAGE}"
           "a scrap of paper, jewels, and blueprints…{PAGE}"
           "{F9 15 01 04}{F9 15 01 08}{F9 15 01 10}{FB 00}This note has cross marks?{F8 19}{PAGE}"
           "{FB 00}{F8 1B}Wait, this code…",
'0D:5776': "{FB 00}Ms. Kodama, I heard you're not feeling well. Are you okay?{PAGE}"
           "{FB 1A}{F9 14 01 03}Yes… I feel a little better after throwing up in the washroom… But why are you all here together?{PAGE}"
           "{FB 00}We found a coded note in the dead chairman's safe.{PAGE}"
           "{FB 1A}A coded note?{PAGE}"
           "{FB 2D}Let's see… The thing shaped like this in this room is this bed! Under here…",
'0D:5839': "{FB 2D}Huh? What's this switch?{PAGE}"
           "(Click){F8 0D}{PAGE}"
           "{FB 1B}{F8 09}Eek! The bed is tilting…{PAGE}"
           "{FB 00}No!! The wall is turning, bed and all!",
'0D:588A': "{FB 01}{F9 14 00 02}{F9 14 02 02}Wh-what is this?!{PAGE}"
           "{FB 2E}{F9 14 02 01}You stay here.{PAGE}"
           "{FB 1A}Y-yes.",
'0D:58BB': "{FC 05}{FB 2D}What the heck… All these handguns and machine guns…?!{PAGE}"
           "{FB 00}…Then the true face of the Japanesque {F8 1B}is… an arms-smuggling train!!{PAGE}"
           "{FB 2D}L-look at that!!{PAGE}"
           "{FB 00}D-Dr. Nakao…?!{PAGE}"
           "{FB 2D}No good… One shot to the temple with a pistol… Killed instantly.{PAGE}"
           "{FB 00}Hm? There's a letter in the doctor's jacket pocket.{PAGE}"
           "{FB 00}The letter said that Chairman Kosaka was really the boss of an international arms-smuggling syndicate, that the doctor had been forced to help, and that unable to bear the guilt, he killed the chairman and made it look like suicide, and would now die to atone for his crimes…{PAGE}"
           "{FB 00}Is the case really solved…? Something bothers me…{PAGE}"
           "{FB 2D}He hasn't been dead more than thirty minutes… Hm?{PAGE}"
           "{FB 00}What is it?{PAGE}"
           "{FB 2D}This body's weird! The gun's in his hand to make it look like suicide… but if he'd shot himself in the temple, there'd be burn marks around the wound. This body doesn't have any!{PAGE}"
           "{FB 00}I knew it…! So this is a murder made to look like suicide, just like the chairman…?!{PAGE}"
           "{FB 2D}That's about it.{PAGE}"
           "{FB 00}…Then it's probably the same person who killed the chairman.{PAGE}"
           "{FB 2D}But who, and for what…?{FC 00}{F9 04}",
'0D:5B9B': "{FB 00}…Maybe I should sort out the case a little.",
'0D:5BB2': "{FB 00}…Maybe I should sort out the case a little.{F9 05}",
'0D:5BCB': "{FB 1A}Oh, it's Conan.{PAGE}"
           "{FB 00}How are you feeling, Ms. Kodama?{PAGE}"
           "{FB 1A}Thank you. After what happened, I was so shocked my sickness seems to have gone away.{PAGE}"
           "{FB 00}That's good… When did you go to the infirmary?{PAGE}"
           "{FB 1A}Let's see… I don't remember well, but maybe an hour before you all came? In the meantime I was in the washroom for about fifteen minutes… I wonder if Dr. Nakao went into that hidden room and killed himself then.{PAGE}"
           "{FB 00}Did you see Dr. Nakao when you went to the infirmary?{PAGE}"
           "{FB 1A}When Ms. Hikari and I got there, he was already gone.{PAGE}"
           "{FB 00}Hmm… Take care, Ms. Kodama.",
'0D:5D20': "{FB 00}For now, I'll go hear what everyone has to say.",
'0D:5D39': "{FB 00}{F9 14 01 00}{F9 14 02 00}Hey, mister, did you see Dr. Nakao at all in the last hour or so?{PAGE}"
           "{FB 20}No, we were playing in the casino the whole time, and never saw the doctor once.{PAGE}"
           "{FB 2B}We just got here because Detective Mouri told us to gather.{PAGE}"
           "{FB 00}Hmm…{F9 14 01 02}{F9 14 02 02}",
'0D:5DD8': "{FC 0B}{FB 00}{F8 1B}(Sniff sniff… Huh? Th-this smell…?!){PAGE}"
           "{FC 00}{FB 23}Mrs. Nakao, don't lose heart.{PAGE}"
           "{FB 26}My husband killed Chairman Kosaka… I just can't believe it.{PAGE}"
           "{FB 00}Hey, ladies, you smell really nice.{PAGE}"
           "{FB 23}Oh, that's perfume. It's called Byzantine.{PAGE}"
           "{FB 17}Ms. Yamate, Mrs. Nakao and I all love perfume.{PAGE}"
           "{FB 23}And by chance, all three of us were wearing the same Byzance last night.{PAGE}"
           "{FB 00}(All three wore the same perfume last night?!) …Hmm, do all ladies wear perfume?{PAGE}"
           "{FB 23}No, I think Junko didn't.{PAGE}"
           "{FB 17}My Kodama doesn't either.{PAGE}"
           "{FB 00}Huh, I see…{F9 0D 0C}",
'0D:5F57': "{FB 00}Perfume, huh… Maybe I'll look into that.",
'0D:5F72': "{FB 12}Dr. Nakao killed your grandfather… I can't believe it.{PAGE}"
           "{FB 15}…But I knew lots of people resented him… When I was little, a man who was competing with Grandfather for the president's chair hanged himself after he was caught embezzling company money. But there was a rumor it was a lie Grandfather made up to bring him down… So when I heard Grandfather had hanged himself, my heart skipped a beat.",
'0D:6093': "{FB 00}Huh? What are you guys doing here?{PAGE}"
           "{FB 09}Hey, look, look! Conan, it's a photo we took with Genta and the others a while ago.{PAGE}"
           "{FB 0B}I took it!{PAGE}"
           "{FB 11}With the Polaroid camera I brought.{PAGE}"
           "{FB 02}(Spoiled brats…) Let's see…{PAGE}"
           "{FC 09}{FB 00}{F8 19}Hmm, it's the corridor in front of the washroom… Huh? Who's that in the picture…{PAGE}"
           "{FB 08}Oh, that's Ms. Kodama, Ms. Hikari's manager!{PAGE}"
           "{FB 00}Hey, can I borrow this photo for a bit?{PAGE}"
           "{FB 09}Sure! Let's take one with you later, Conan!{PAGE}"
           "{FB 01}The culprit was probably someone wearing perfume, hiding in the VIP room's bathroom. Three people wore perfume last night: Ms. Hikari, Ms. Yamate and the doctor's wife, Keiko. By chance, all three wore the same perfume… But the scent I smelled when I met Ms. Hikari in front of the VIP room last night was different from the one left in the bathroom… And the bathroom scent was the same as the perfume Ms. Yamate was wearing just now…!! {FC 0B}So the culprit is either Ms. Yamate or someone wearing the same perfume she wears today. But Ms. Yamate wore a different perfume yesterday…{PAGE}"
           "{F8 1B}Th-that's it! I've got it!!{FC 00}{F9 14 01 00}{F9 14 02 00}{F9 14 03 00}{F9 15 02 04}",
'0D:6354': "{FB 00}This is Ms. Yamate and Mr. Saeki's room.{F9 0C 1C}",
'0D:636E': "{FB 23}{F9 14 00 03}Oh, little boy. Done playing detective?{PAGE}"
           "{FB 00}(Sniff sniff…) Ms. Yamate, the perfume you're wearing now is different from yesterday's.{PAGE}"
           "{FB 23}My, you noticed. Last night I wore Byzance, but now I'm wearing one with a very similar name, Byzantine.{PAGE}"
           "{FB 00}Byzance and Byzantine…?{PAGE}"
           "{FB 23}Come here, I'll show you.",
'0D:642B': "{FB 23}There, take a look.{PAGE}"
           "{FC 0A}{FB 23}They look alike, don't they? Just like sisters…{PAGE}"
           "{FB 00}Like sisters…? Th-that's it!! Ms. Yamate, can I borrow this perfume for a bit?{PAGE}"
           "{FB 23}What? You're not going to wear it, are you?{PAGE}"
           "{FB 02}Ran said she wanted to try perfume once.{PAGE}"
           "{FB 23}Oh, that girl… Sure, I don't mind.{PAGE}"
           "{FB 02}Thank you!!{FC 00}",
'0D:64FF': "{FB 00}Now, let's go look for it.{PAGE}"
           "The place where this scent lingers… and the person who was there is…{F9 0D 0D}{F9 05}",
'0D:6541': "{FC 0B}{FB 00}{F8 1B}Just as I thought… These two scents are the key to solving both murders…!!{FC 00}",
'0D:6584': "{FB 00}(Sniff sniff…) Just as I thought. Now I know the secret of both murders!! I have to go get Uncle!{F9 18 1D 1E}",
'0D:65D4': "{FB 00}Hey, mister, Ms. Hikari has something to tell everyone, so she wants you all in the dining car.{PAGE}"
           "{FB 0D}{F9 0A}What! Ms. Hikari?!{PAGE}"
           "{FB 00}Oh, and mister! Ms. Hikari is a stage name, right? Do you know her real name?{PAGE}"
           "{FB 0C}Hm? I think it's… Kiyomi Takahashi or something… You idiot! This is no time for that!{F9 0C 1F}",
'0D:669A': "{FB 00}{F9 14 00 00}(Geez…)",
# --- first evening ---
'0D:66A9': "{FB 23}About the herbal tea we bought in England the other day…",
'0D:66D0': "{FB 20}Please stop. I don't want to talk business in a place like this.{PAGE}"
           "{FB 00}I guess these two don't get along very well…",
'0D:6712': "{FB 2D}I took a look around the whole train just now, but there wasn't anythin' interestin'. Wish some kinda unusual case would happen.{PAGE}"
           "{FB 00}Don't say such creepy things. See ya.",
'0D:6779': "{FB 00}Huh? The doctor isn't here. Where did he go?{PAGE}"
           "{FB 26}My husband went to bring the chairman his medicine. Is somebody unwell?{PAGE}"
           "{FB 08}No, that's not it, ma'am.{PAGE}"
           "{FB 0A}We're the Detective Boys!{PAGE}"
           "{FB 10}We're exploring the Japanesque.{PAGE}"
           "{FB 26}Then you children should go back to your room and go to sleep.",
'0D:6837': "{FB 2B}……{PAGE}"
           "{FB 00}He's listening to something on headphones… I wonder what tape it is.",
'0D:6868': "{FB 14}Hi. Did you kids come to look at books too?",
'0D:687F': "{FB 16}What a nice library. It has every one of the Shakespeare books we love.",
'0D:68B0': "{FB 31}They don't seem to have many science books. How dull.{PAGE}"
           "{FB 00}There seem to be quite a few of the mysteries I like… I'll come back later.",
# --- after the first murder ---
'0D:6904': "{FB 08}Hey, Conan, why did that important chairman die?",
'0D:692F': "{FB 10}I bet that doctor poisoned the medicine he talked about last night!",
'0D:695E': "{FB 0A}No way! It was that Sakai guy! He looks just like the bad guys on TV!",
'0D:69A1': "{FB 00}(Knock yourselves out…)",
'0D:69B2': "{FB 05}…{PAGE}"
           "{FB 00}What's wrong, Ran?{PAGE}"
           "{FB 05}Oh, Conan… I passed Ms. Yamate in the corridor a moment ago. She dropped her planner, so I picked it up for her, and she asked me \"Did you look inside?!\" really angrily.{PAGE}"
           "{FB 00}…?{PAGE}"
           "{FB 05}Did I do something wrong…?",
'0D:6A57': "{FB 00}Hey, did you find any new information?",
'0D:6A75': "{FB 2D}Nah… I'm workin' out the case right now. Don't talk to me for a bit.",
'0D:6AA1': "{FB 31}So Chairman Kosaka hanged himself? A man like that would never commit suicide.",
'0D:6ADF': "{FB 00}How can you tell?",
'0D:6AF2': "{FB 31}Even back in the Organization, I heard he was a man surrounded by dark rumors…",
'0D:6B30': "{FB 00}So it's true… That was no ordinary suicide.",
'0D:6B50': "{FB 05}Oh, Conan. Heiji came by looking for you a moment ago.{PAGE}"
           "{FB 00}Heiji did? (Did he find some clue?) Hmm, then I'll go look for him.",
'0D:6BBE': "{FB 15}Grandfather committing suicide… I just can't believe it… He was really looking forward to traveling with me on the Japanesque.{PAGE}"
           "{FB 12}Your grandfather was an important man… I'm sure he had all sorts of troubles he couldn't tell anyone about.{PAGE}"
           "{FB 00}(Junko seems to have doubts about the chairman's suicide too…)",
'0D:6C95': "{FB 17}Oh, little boy… Conan, wasn't it? Well? What does Detective Mouri think of the case? Is it murder after all, and not suicide?!{PAGE}"
           "{FB 1A}{F9 14 02 03}Ms. Hikari…!! Please, that's enough! What if you get caught up in this mess and it turns into a scandal?!{PAGE}"
           "{FB 17}I know, I know… What's the harm? I was just getting bored.",
'0D:6D60': "{FB 26}Dear… you're not hiding something from me…?!{PAGE}"
           "{FB 28}Wh… What are you saying all of a sudden?{PAGE}"
           "{FB 26}But isn't it strange…! The chairman killing himself at a time like this…!{PAGE}"
           "{FB 28}Well, that's true… but I really don't know anything… Still, I have to do something to stop that detective sniffing around any more…{PAGE}"
           "{FB 00}(Dr. Nakao seems to know something about the chairman's death…)",
'0D:6E5F': "{FB 20}What a trip this turned out to be… Who'd have thought the owner of this train would kill himself.{PAGE}"
           "{FB 2B}Heh… You really think that was suicide?{PAGE}"
           "{FB 20}Wha…?! Mr. Sakai, are you saying you're sure the chairman was murdered?{PAGE}"
           "{FB 2B}Who knows… I'm not sure of anything… but I can't believe the chairman would kill himself either.{PAGE}"
           "{FB 00}(That man Sakai… Does he know something?)",
'0D:6F6C': "{FB 23}Oh, little boy. You're not with that detective?{PAGE}"
           "{FB 00}Why are you alone, Ms. Yamate?{PAGE}"
           "{FB 23}Saeki went off to the casino… He just can't stand looking at my face…{PAGE}"
           "{FB 00}…But Mr. Mouri often sneaks off to play pachinko and mahjong behind Ran's back too.{PAGE}"
           "{FB 25}I see… Saeki loves gambling too. His favorite is horse racing, I think. Hehe… You wouldn't understand, little boy.{PAGE}"
           "{FB 02}Hahahaha…",
'0D:7068': "{FB 17}Are you really okay, Michiru…? You're pale as a sheet. Shall we get Dr. Nakao?{PAGE}"
           "{FB 1A}No… I'm fine, I'm just a little motion sick…{PAGE}"
           "{FB 17}I see… But don't push yourself.{PAGE}"
           "{FB 00}(Ms. Kodama doesn't look well… I hope she's okay.)",
'0D:7108': "{FB 2D}Oh, here ya are. What're ya doin'?{PAGE}"
           "{FB 00}{F9 14 00 00}What does it look like… More importantly, did you get any clues?{PAGE}"
           "{FB 2D}Yeah. I went round askin' about the chairman's connections, and it seems that Sakai guy had somethin' on him.{PAGE}"
           "{FB 00}Something like what?{PAGE}"
           "{FB 2D}Couldn't find that out… Maybe the chairman was bein' blackmailed by Sakai…{PAGE}"
           "Huh? There was a safe in there?",
'0D:7206': "{FB 05}Conan, where have you been?! Dad just said Dr. Nakao was murdered. Is it true?{PAGE}"
           "{FB 00}…Heiji said it's true.{PAGE}"
           "{FB 05}Conan, please, be good. If you wander around too much, you'll get in the way of Dad's work.{PAGE}"
           "{FB 00}Okay… but I promised to play with Heiji. (As if I could sit still at a time like this.){PAGE}"
           "{FB 05}With Hattori? Then it's fine. Don't go anywhere dangerous.{PAGE}"
           "{FB 00}Okay, I got it, Ran.",
'0D:7325': "{FB 00}Hey, Hattori, I have a favor to ask.{PAGE}"
           "{FB 2D}Hm? What is it? Spit it out.{PAGE}"
           "{F9 0C 1A}{F9 11 01 CF}{F9 19 02}",
'0D:7356': "{FB 00}\n Dr. Nakao\n Chairman{F9 06}{F7}",
'0D:7375': "{FB 2D}Nakao, huh…{PAGE}"
           "Got it. I'll let ya know if I find anythin'.{F9 05}",
'0D:7398': "{FB 2D}The chairman, huh…{PAGE}"
           "Got it. I'll let ya know if I find anythin'.{F9 15 02 02}{F9 05}",
'0D:73C1': "{FB 2D}…",
'0D:73C7': "{FB 2D}{F9 14 00 02}…Looks like nobody saw Nakao around the time of his suicide… Kudo, did you find anythin'?{PAGE}"
           "{FB 00}Yeah… but I feel like I'm missing something important…",
'0D:7436': "{FB 2D}{F9 14 00 02}…Looks like nobody saw the chairman. But I heard an interestin' story.{PAGE}"
           "{FB 00}What story?{PAGE}"
           "{FB 2D}Seems the old man drove someone to suicide long ago, fightin' over the chairman's seat.{PAGE}"
           "{FB 00}What?{PAGE}"
           "{FB 2D}The name of the guy who killed himself was…{PAGE}"
           "{FB 00}!? (Hey, hey, that's…!){F9 15 02 02}",
'0D:74EA': "{FB 20}What a bossy woman. If she wants to call the office, she can do it herself… Grumble grumble…{PAGE}"
           "{FB 00}Where did Ms. Yamate go…",
'0D:753E': "{FB 2B}…The volume's a bit low here… Mutter mutter…{PAGE}"
           "{FB 00}What tape has he been listening to all this time?",
'0D:7582': "{FB 12}I know it's hard after losing your grandfather like that, but do your best in the school festival play. You're the heroine, after all.{PAGE}"
           "{FB 15}I know, Takashi. I'm sure Grandfather would want to cheer me on to give a good performance.{PAGE}"
           "{FB 00}Junko is a strong person. Even though her own grandfather was murdered…",
'0D:7644': "{FB 00}Ma'am, are you okay?{PAGE}"
           "{FB 26}Thank you, little boy… But I just can't believe it… My husband killing the chairman… He's not the kind of man who could do something so outrageous… He was really a timid, faint-hearted man…{PAGE}"
           "{FB 00}Hmm, I see… Cheer up, ma'am.",
}

if __name__ == '__main__':
    write_bank(0x0D, TL)
