#!/usr/bin/env python3
"""Bank 0E: case C (Keiko Nakao poisoned in the bar / cocktail glasses) and the hidden case D (Kaitou Kid, bomb).
Run to regenerate translation/b0E.txt."""
from tl_tool import write_bank

TL = {
'0E:4094': "{FB 1D}What's the matter? Go on, name the culprit.{F9 01 00 01}",
'0E:40B1': "{FB 19}Hello, everyone. I'm the actress Kyoko Hikari. I'm so glad I could join such a wonderful tour.{F9 01 00 10}{F9 02}",
'0E:40F0': "{FB 1C}Nice to meet you. I'm Michiru Kodama, Ms. Hikari's manager.{F9 01 01 01}{F9 02}",
'0E:411C': "{FB 14}Nice to meet you. I'm Takashi Nogami. I'm Junko's senior at university.{F9 01 01 04}{F9 02}",
'0E:414B': "{FB 25}Nice to meet you all. I'm Mika Yamate. I run a trading company.{F9 01 00 04}{F9 02}",
'0E:417F': "{FB 22}How do you do. I'm Yoichi Saeki, President Yamate's secretary.{F9 01 00 08}{F9 02}",
'0E:41AF': "{FB 26}I am Keiko Nakao, the doctor's wife.{F9 01 01 10}{F9 02}",
'0E:41CF': "{FB 1F}{F9 14 01 01}And now, everyone, please enjoy your journey aboard the Japanesque!{F9 03 02}",
# --- the death in the bar ---
'0E:4201': "{FB 2D}Hey, Kudo! It's bad!{PAGE}"
           "{FB 00}Don't shout \"Kudo\" so loud… What happened?{PAGE}"
           "{FB 2D}Dr. Nakao's wife suddenly collapsed in the bar and died, just like that. And it looks like she took poison.{PAGE}"
           "{FB 00}Poison…?!{PAGE}"
           "{FB 2D}I'm headin' to the bar now. You comin'?{PAGE}"
           "{FB 00}Of course!",
'0E:42B0': "{FB 00}Huh?! Those guys are still here?",
'0E:42C7': "{FB 00}Ayumi, what happened?{PAGE}"
           "{FB 08}Conan! It's terrible! The lady suddenly fell down and died…!{PAGE}"
           "{FB 00}Ayumi! Could you tell me what happened?{PAGE}"
           "{FB 08}Okay, well…{W}{FC 82}{F9 03 05}",
'0E:4340': "{FB 08}…It was fun, so we stayed in the bar the whole time. Then the doctor and his wife, who were sitting at a table, got up saying they'd swap seats. The doctor wanted to talk with Ms. Hikari.",
'0E:43BD': "{FB 08}Mr. Saeki said he was going straight back to his room, but the doctor's wife forgot her glass, so he took it to her.",
'0E:4408': "{FB 08}Kogoro found us and got mad at us. But Ms. Hikari forgave us and said she'd treat us to juice.",
'0E:4452': "{FB 08}Kogoro got grumpy because we came, and told us to go home even though we still had juice left. Then Genta said no, bumped into the doctor's wife while holding his juice, and spilled it on her.",
'0E:44D4': "{FB 08}The doctor's wife went out to clean up in the restroom. Her face was all pale.",
'0E:4502': "{FB 08}Then Ran came in instead. She was a bit angry and told us to go home.",
'0E:452E': "{FB 08}Was the doctor's wife drunk? She took the doctor's glass and drank it all in one go.{PAGE}"
           "{FC 0D}{FB 27}Ugh… uuh…{F8 21}{W}{FC 00}{F9 14 03 00}",
'0E:457F': "{FB 08}It was so scary. She suddenly fell over and stopped moving.{PAGE}"
           "{FB 00}Hmm, I see…{F9 15 01 01}{F9 15 01 02}",
'0E:45BD': "{FB 0C}Everyone, please don't move. This may be a murder.{PAGE}"
           "{FB 18}Murder?!{PAGE}"
           "{FB 29}N-nonsense! Who would kill Keiko?!{PAGE}"
           "{FB 2B}Exactly… There's also the possibility of suicide…{PAGE}"
           "{FB 0C}Suicide… That's certainly possible too.",
'0E:464B': "{FB 0C}Your wife's belongings are this travel bag and this handbag.{PAGE}"
           "{FB 28}That should be all…{PAGE}"
           "{FB 00}Hey, mister, there's a letter in the handbag!{PAGE}"
           "{FB 0C}{F9 14 01 00}{F9 14 02 00}Give it here! Let's see…{PAGE}"
           "{FC 04}{FB 26}I have committed a grave sin. I choose death to apologize to all of you whom I have troubled.{PAGE}"
           "{FB 00}(The note was written on a word processor… Wait, the space under the last line feels strangely cramped.){FC 00}{PAGE}"
           "{FB 0C}So it was suicide after all…{PAGE}"
           "{FB 28}What sin could Keiko have…?",
'0E:4767': "{FB 00}This bothers me. Something about this note is unnatural… I'll check her belongings while Uncle isn't here.{PAGE}"
           "{F9 15 00 02}{F9 15 00 04}{FB 00}Let's see… a compact, a lipstick, a handkerchief with initials, a fountain pen, a planner and a wallet…{F9 15 00 01}{F9 15 00 08}{PAGE}"
           "{FB 00}For now, I'll go ask everyone about it.{F9 06}",
'0E:4825': "{FB 20}It's noisy around here. Did something happen?{PAGE}"
           "{FB 00}Dr. Nakao's wife died.{PAGE}"
           "{FB 21}Wh-what?!{W}{F9 0C 25}",
'0E:4868': "{FB 23}Is it true? The doctor's wife is dead?{PAGE}"
           "{FB 00}Yes, well…{PAGE}"
           "{FB 23}I see… How terrible. I'm a bit worried, so I'll go to the bar.",
'0E:48B8': "{FB 0C}What's the cause of death?{PAGE}"
           "{FB 28}Probably… potassium cyanide. Judging from the capsule left in her mouth, more than twenty minutes passed after she swallowed it.{PAGE}"
           "{FB 00}Twenty minutes ago… right around when we came to the bar.{PAGE}"
           "{FB 20}I… I drove her to this…!{PAGE}"
           "{FB 23}Saeki?! What are you saying all of a sudden?!{PAGE}"
           "{FB 20}I'm sure she was tormented by our relationship and killed herself!{PAGE}"
           "{FB 0C}Relationship… You don't mean you were seeing the doctor's wife?{PAGE}"
           "{FB 28}N-no…! Keiko betrayed me?!{PAGE}"
           "{FB 20}She'd been suffering all along. She felt sorry for deceiving the doctor…{PAGE}"
           "{FB 2B}You must be relieved, with that troublesome woman dead.{PAGE}"
           "{FB 20}What?! Why, you…!!{PAGE}"
           "{FB 0C}Now, now… Then this case is solved as a suicide.",
'0E:4A7F': "{FB 00}Was this really suicide? It bothers me.{F9 0D 0C}",
'0E:4AA2': "{FB 00}Hey, mister, you were in the bar the whole time. Did you notice anything odd about the lady?{PAGE}"
           "{FB 2B}Well, I was drinking alone, so I don't really know, but she kept standing up and sitting down. Restless. She had two refills too.{PAGE}"
           "{FB 00}Two refills… So the poison was in her first glass…",
'0E:4B4C': "{FB 00}Huh? Ms. Hikari isn't here.{PAGE}"
           "{FB 1A}She went back to the bar a moment ago. She said something was bothering her.{PAGE}"
           "{FB 00}Huh…{F9 0D 0E}",
'0E:4B90': "{FB 17}It's strange after all…{PAGE}"
           "{FB 00}Hm?… Come to think of it, it is strange… There were nine people here when she died, counting Ayumi and the kids, right? But there are ten glasses here now. These two are Ms. Hikari's and Uncle's… Except for Uncle's, they're all the same shape.{PAGE}"
           "{FB 17}And this is Dr. Nakao's… Oh?!{PAGE}"
           "{FB 00}What is it?{PAGE}"
           "{FB 17}The doctor's glass… has a pearl onion in it.{PAGE}"
           "{FB 0A}Pearl oni…? Wh-what's that???{PAGE}"
           "{FB 10}It's a tiny onion.{PAGE}"
           "{FB 00}What about it?{PAGE}"
           "{FB 17}Well, the doctor kept ordering a cocktail called a Southern Cross.{PAGE}"
           "{FB 01}I see! A Southern Cross has an olive in it. The one with a pearl onion is, um…{PAGE}"
           "{FB 17}A cocktail called a Polar Star. His wife drank that all evening.{PAGE}"
           "{FB 08}The glass the doctor's wife was drinking from is empty.{PAGE}"
           "{FB 17}Yes. And this is the glass Mr. Sakai was drinking from, next to her…{PAGE}"
           "{FB 00}And this is the one extra glass. It must have fallen on the floor and spilled.{PAGE}"
           "{FB 00}Just before she collapsed, she swapped glasses, saying the doctor had taken the wrong one. But if the last thing she drank was a Polar Star, then she's the one who got it wrong.{PAGE}"
           "{FB 08}Oh… No, Conan. The doctor really did take the wrong glass.{PAGE}"
           "{FB 00}Ayumi…?{PAGE}"
           "{FB 08}I saw it. When we were about to leave, the doctor picked up his wife's glass by mistake.{PAGE}"
           "{FB 17}Then there should be an olive left in the doctor's glass.{PAGE}"
           "{FB 00}Then why is there a pearl onion in his glass? The key to this mystery seems to be this tenth glass.{PAGE}"
           "{FB 17}Phew… I'll go think it over quietly in my room. Let's see who solves this first, little detective.{PAGE}"
           "{FB 00}(Gulp…!){PAGE}"
           "{FB 08}Hey, what's that about?! Conan!{F9 15 01 10}{F9 15 01 04}{F9 15 01 08}{F9 0D 0F}",
'0E:4F70': "{FB 15}Poor Mrs. Nakao… Taking poison like that…{PAGE}"
           "{FB 12}I promise I'll make you happy, so nothing like this ever happens.{PAGE}"
           "{FB 16}Takashi…{PAGE}"
           "{FB 00}Haha… Sorry to bother you. (Hopeless…)",
'0E:4FE4': "{FB 00}It's locked… Oh well, I'll come back later.",
'0E:5003': "{FB 00}Hm? Something's on the floor… A cuff link.{PAGE}"
           "{FB 09}Wow, it's pretty! Look, it has a horse pattern on it.{PAGE}"
           "{FB 00}The wrapping paper has the shop's address and phone number. The address is… abroad.{PAGE}"
           "The box has a neat ribbon on it. So it probably wasn't bought for personal use, but as a present for someone.{PAGE}"
           "They're large cuff links, so the present is for a man. And there are numbers engraved on the back of the pin… 196X Y Z. Must be a date. The year is over thirty years ago, but the month and day are tomorrow's date.{PAGE}"
           "It might have something to do with the case. I'll keep the wrapping and the cuff link.{PAGE}"
           "{F9 19 02}{F9 15 02 01}{F9 0C 26}{F9 05}Now, I'll go talk to everyone again.{PAGE}",
'0E:5199': "{FB 00}Excuse me, ma'am.{PAGE}"
           "{FB 23}What is it?{PAGE}"
           "{FB 00}Where did that Saeki guy who was crying in the bar go? Mr. Mouri told me to find him.{W}{F9 0C 27}{F9 05}{F9 04}",
'0E:51F3': "{FB 00}{F9 14 00 01}Hey, mister, where have you been all this time?{PAGE}"
           "{FB 20}What? This brat, talking like a cop…{PAGE}"
           "{FB 00}S-sorry! Bye!",
'0E:5244': "{FB 00}Looks like Hattori went somewhere.{PAGE}"
           "{FB 08}Haibara, what's wrong?{PAGE}"
           "{FB 31}I'm not feeling well. Sorry, but leave me alone.{PAGE}"
           "{FB 0A}Tch. Stuck-up as always.",
'0E:52AB': "{FB 0A}Hm? What's up, Conan?{PAGE}"
           "{FB 00}Shh! Quiet…{PAGE}"
           "{FB 28}What on earth is going on… It's a dangerous trip as it is…{PAGE}"
           "{FB 00}(A dangerous trip…?){PAGE}"
           "{FB 28}Maybe I'll get some air and cool my head…{W}{F9 0C 28}{F9 05}",
'0E:5339': "{FB 00}Nothing's changed since earlier…{PAGE}"
           "{FB 08}Hey, Conan, isn't this the jacket the doctor was wearing?{PAGE}"
           "{FB 00}There's something like a note in the pocket… Wh-what's this…?!{PAGE}"
           "{FB 0A}Let me see!! …Wh-what is this???{PAGE}"
           "{FB 02}Stuff like this gets me excited. I'll copy it into my notebook.{PAGE}"
           "{FB 08}Oh, me too!{PAGE}"
           "{FB 10}Me too, me too!{PAGE}"
           "{FB 0A}M-me too, I guess…{PAGE}"
           "{FB 00}Okay, it's late. Let's go back to our room. Otherwise, any minute now…",
'0E:5431': "{FB 05}Hey!! Conan, what are you all doing here?!{PAGE}"
           "{FB 00}{F9 14 00 03}Uh-oh, too late…{PAGE}"
           "{FB 05}Do you know what time it is?! Come on, everyone, back to your room!!",
'0E:5495': "{FB 07}Good night, Conan.{PAGE}"
           "{FB 00}Good night, Ran.",
'0E:54B8': "{FB 00}Phew, now I can get to work decoding that note in peace.",
'0E:54DB': "{FB 2D}Yo! Kudo, it's me.{PAGE}"
           "{FB 00}Hattori! Perfect timing…{PAGE}"
           "{FB 2D}I got the gist from old man Mouri. What's that note?{PAGE}"
           "{FB 00}Well, it's like this…{PAGE}"
           "{FB 2D}I see. I thought this case was weird too.{PAGE}"
           "{FB 00}About the code in this note… What do you think?{PAGE}"
           "{FB 2D}Lemme see… I know! What if ya do this with the code?!{PAGE}"
           "{FB 00}Th-that's it! I've got it!!{PAGE}"
           "{FB 00}And so we headed for the casino, as the code said.",
'0E:55DD': "{FC 05}{FB 01}Wh-what is this…?!{PAGE}"
           "{FB 2E}Holy cow… Handguns, machine guns… There must be over a hundred…!!{PAGE}"
           "{FB 00}Ammunition too… So the true face of the Japanesque is… a train smuggling huge amounts of weapons!!{FC 00}{PAGE}"
           "{FB 00}When Dr. Nakao said it was a \"dangerous trip\", this must be what he meant.{PAGE}"
           "{FB 00}{F9 14 00 01}{F9 14 01 03}Right, Hattori, I have a favor to ask.{PAGE}"
           "{FB 2D}What?{PAGE}"
           "{FB 00}To find out how this is connected to Mrs. Nakao's death… Let's go, Hattori.",
'0E:5701': "{FB 2D}You used your position as the chairman's personal physician to smuggle with this train. Your wife found out, so you poisoned her to shut her up. She saw the danger and tried to tell us about the smuggling with this note… Am I wrong?! Mr. Nakao!!{PAGE}"
           "{FB 29}I-I don't know!! I don't know anything about the casino's hidden door or the note!! The one smuggling guns was… my wife, Keiko!{PAGE}"
           "{FB 2D}What?!{PAGE}"
           "{FC 04}{FB 28}Her note said \"to all of you whom I have troubled\". If she'd killed herself over that man Saeki, she wouldn't have written it like that.{PAGE}"
           "{FB 2D}Hmm, that's true… Seen that way, the note makes more sense.{PAGE}"
           "{FC 00}So his wife really did kill herself? …Well, fine. We'll hear the rest later.{PAGE}"
           "{FB 28}……",
'0E:58C4': "{FB 2D}Hey, Kudo…{PAGE}"
           "{FB 00}Yeah, no doubt about it. Dr. Nakao is lying. When we confronted him, I asked you not to mention the guns were found in the casino.{PAGE}"
           "{FB 2D}Yeah… And yet Nakao knew the guns were in the casino…{F9 15 00 10}{PAGE}"
           "{FB 2D}Hey, Kudo, why don't ya sort out the case a bit?{PAGE}"
           "{FB 00}Good idea.",
'0E:595B': "{FB 2D}Hey, Kudo, why don't ya sort out the case a bit?{PAGE}"
           "{FB 00}Good idea.",
'0E:5983': "{FB 00}…For now, let's go around the train again.",
'0E:59A0': "{FB 00}Mr. Saeki, the other glass left in the bar was yours, right?{PAGE}"
           "{FB 20}Yes, I did leave my glass on the counter then… But why do you ask?{PAGE}"
           "{FB 2D}Haha… Old man Mouri asked us to find out. Well, bye!",
'0E:5A3F': "{FB 00}Hey, did you two know the lady who died before?{PAGE}"
           "{FB 15}When I was little, I learned calligraphy from her. Her handwriting was beautiful, and she always carried a fountain pen when she went out.{PAGE}"
           "{FB 00}Then, as I thought…{PAGE}"
           "{FB 2D}Yeah, no doubt about it now!",
'0E:5ADD': "{FB 17}Ugh, I'm in a bad mood now. Maybe I'll get off at the next station and take a trip abroad.{PAGE}"
           "{FB 23}Sounds nice. I just got back from England last week. Sadly, it was for work, not fun.{PAGE}"
           "{FB 17}I love Europe too!{PAGE}"
           "{FB 00}(They're really getting along…){F9 0D 16}",
'0E:5B8C': "{FB 2D}Well, Kudo? What's your deduction?{PAGE}"
           "{FB 00}Yeah… I have a good idea who the culprit is. But there's not enough proof yet.{PAGE}"
           "{FB 2D}Right. So it's a race to see who finds the proof first… Bring it on, Kudo!{PAGE}"
           "{FB 00}Hmph. I won't lose to you.{PAGE}"
           "{FB 2D}That's my line! Well… I'd better go back and check on that Haibara kid.",
'0E:5C47': "{FB 00}Huh… He's not so bad after all.{PAGE}"
           "{FB 00}…For now, I'll go around the train again.",
'0E:5C80': "{FB 00}Right, let's go back to the scene once more.",
'0E:5C98': "{FB 00}These were in the dead woman's handbag: a lipstick, a compact, a handkerchief with initials, a planner, a fountain pen and a wallet.{PAGE}"
           "{FB 00}The dead woman's planner… Hm?{PAGE}"
           "{FB 00}There's a mark on the calendar. A black X on today's date… and a red circle on tomorrow's date…{PAGE}"
           "Nothing else out of the ordinary.",
'0E:5D62': "{FB 00}Not good… I can't look for evidence with Mr. Saeki here… I know!",
'0E:5D8A': "{FB 00}Mister, mister!{PAGE}"
           "{FB 20}You brat, still wandering around! If you don't cut it out, I'll tell Detective Mouri…{PAGE}"
           "{FB 00}Mr. Mouri was looking for you. If I found you, he wanted you to come to the chairman's room.{PAGE}"
           "{FB 20}Detective Mouri…?! Wh-what does he want in the middle of the night…",
'0E:5E2B': "{FB 00}Now then…{F9 06}",
'0E:5E36': "{FB 00}Let's see, the calendar in Mr. Saeki's planner… There's a mark on today's date. And besides that… Hm?{PAGE}"
           "What's this mark on this date?{PAGE}"
           "{FB 00}Anything else to look for?{F9 07 01}{F9 09 03 17}",
'0E:5EA4': "{FB 00}This is Ms. Yamate's planner. On her calendar…{PAGE}"
           "Something's written on tomorrow's date. \"Y's\"…?{PAGE}"
           "{FB 00}Nothing else unusual.{F9 07 02}{F9 09 03 17}{F9 15 02 02}",
'0E:5F0C': "{FB 00}Now… what's left is…",
'0E:5F1C': "{FB 00}The most important evidence in this case should be hidden here.",
'0E:5F44': "{FC 0E}{FB 00}Found it…! Okay, I'll note how many glasses are here… There.{FC 00}{F9 19 01}{F9 0B 00}",
'0E:5F78': "{FB 00}Yaawn… It'll be dawn soon.{PAGE}"
           "Go back now?\n Yes\n No{F9 06}{F7}",
'0E:5FA9': "{FB 00}Phew… Ran doesn't seem to have noticed anything.",
'0E:5FC9': "Zzz…",
'0E:5FD0': "{FB 05}Conan, wake up!{PAGE}"
           "{FB 00}Mmm… Just a little longer…{PAGE}"
           "{FB 05}Geez! That's why I told you to go to bed early yesterday! Do you know how long I searched the train for you last night? I never thought you'd be in the bar!{PAGE}"
           "Honestly!\n (Shut up!!)\n (Maybe…){F9 06}{F7}",
'0E:6068': "{FB 05}If you won't get up, I'm going ahead.",
'0E:607D': "{FB 00}Okay, a little more sleep.",
'0E:608B': "{FB 00}(…?! M-maybe…){PAGE}"
           "{FB 00}Ran! Last night, when you came looking for us at the bar, did you see anyone near it?{PAGE}"
           "{FB 05}Now that you mention it… Yes! I did!{PAGE}"
           "{FB 00}Who was it?!{PAGE}"
           "{FB 05}I couldn't tell. They were standing by the entrance, peeking into the bar. When I went over to ask if they'd seen you, they left as if running away. So I didn't see their face…{PAGE}"
           "{FB 00}Was it a man? Or a woman?!{PAGE}"
           "{FB 05}A man. And he was wearing a jacket that didn't match his pants.{PAGE}"
           "{FB 00}(Yes…!! Now I have all the evidence!){PAGE}"
           "{FB 05}Come on, let's go to the dining car. We'll miss breakfast.{F9 15 02 04}",
'0E:6221': "{FB 00}Okay, time to get up…!? Ran, you're still here?",
'0E:6246': "{FB 05}{F9 14 01 01}You didn't come, so I came back after all.{PAGE}"
           "{FB 00}(Idiot, mind your own business.){PAGE}"
           "{FB 05}Shall we go, then?",
'0E:628E': "{FB 00}No time for that.",
'0E:629B': "{FB 09}Good morning, Conan!{PAGE}"
           "{FB 10}Good morning…{PAGE}"
           "{FB 0A}…So sleepy…{PAGE}"
           "{FB 05}Good morning, everyone. Oh, where's Dad?{PAGE}"
           "{FB 08}He hardly slept last night, so he said he doesn't want breakfast.{PAGE}"
           "{FB 00}(Not good… Without Uncle, I can't get everyone to hear my deduction…){PAGE}"
           "{FB 05}Oh, really? What should I do…{PAGE}"
           "{FB 00}{F9 14 01 03}Ran! I'll go wake him up again! He told me last night that when everyone gathered in the dining car this morning, he'd explain the truth of the case!{PAGE}"
           "{FB 05}Really?! That's my dad!{PAGE}"
           "{FB 08}Amazing!{PAGE}"
           "{FB 0A}R-really?!{PAGE}"
           "{FB 10}That's the great detective Kogoro Mouri for you!{PAGE}"
           "{FB 05}Then we'll go on ahead to the dining car and wait.",
'0E:6428': "{FB 00}Oh, that's right, Ayumi!{PAGE}"
           "{FB 08}{F9 14 04 03}What is it, Conan?{PAGE}"
           "{FB 00}I have a favor to ask…{PAGE}"
           "{FB 0A}What's this?! What are you two whispering about?!{PAGE}"
           "{FB 10}Tell me too!",
'0E:644C': "{FB 00}I have a favor to ask…{PAGE}"
           "{FB 0A}What's this?! What are you two whispering about?!{PAGE}"
           "{FB 10}Tell me too!",
'0E:6497': "{FB 00}Okay, then the three of you… (…whisper whisper…){PAGE}"
           "{FB 09}Okay! Got it!{PAGE}"
           "{FB 0B}All right! We'll find it for sure!{PAGE}"
           "{FB 11}Wait for us!{F9 15 02 08}",
'0E:64EC': "{FB 00}Okay, now all that's left is Uncle.",
'0E:64FF': "{FB 05}Conan, what are you up to now?{PAGE}"
           "{FB 00}(Oops!!){PAGE}"
           "{FB 05}Go get Dad, quick.{PAGE}"
           "{FB 00}Okay, Ran.",
'0E:6545': "{FB 00}Mister! Wake up! Wake up!{PAGE}"
           "{FB 0C}Shut up… I told you I don't want breakfast…{PAGE}"
           "{FB 00}You know, the actress Ms. Hikari really wants to hear you talk!{PAGE}"
           "{FB 0C}{F9 14 01 00}Wh-what…?! Ms. Hikari!! Why didn't you say so sooner, you idiot!!",
'0E:65D4': "{FB 00}(Honestly…)",
# --- first evening ---
'0E:65E0': "{FB 05}Oh, Conan. I'm going to the library to talk with Junko and the others. Want to come?{PAGE}"
           "{FB 00}Sure, I'll come later.{PAGE}"
           "{FB 05}Okay, see you later.{F9 07 01}{F9 09 1F 03}",
'0E:6651': "{FB 00}Huh? Where did Ms. Hikari go?{PAGE}"
           "{FB 1A}Oh, it's Mr. Mouri's boy. Ms. Hikari went out to the bar a moment ago. I have to make a work call now, so please wait outside for a bit.{F9 07 02}{F9 09 1F 03}",
'0E:66CC': "{FB 00}Huh? Where did the secretary, Mr. Saeki, go?{PAGE}"
           "{FB 23}He heard the actress Kyoko Hikari was in the bar, so off he went… Maybe I'll go to the casino to unwind too.{F9 07 04}{F9 09 1F 03}",
'0E:673F': "{FB 31}That Hattori went out a while ago, saying he'd look around the train.{PAGE}"
           "{FB 00}And what are you doing?{PAGE}"
           "{FB 31}Reading a book I borrowed from the library. I'm at a good part, so don't bother me.{PAGE}"
           "{FB 00}Fine. (Charming as ever…){F9 07 08}{F9 09 1F 03}",
'0E:67D9': "{FB 16}Oh, you're the Conan that Ran mentioned.{PAGE}"
           "{FB 12}Ran went looking for you a moment ago, saying it was time to put the kids to bed.{PAGE}"
           "{FB 00}Huh, then I'll go back to my room. (Uh-oh… Being sent to bed at this hour would be so boring.){F9 07 10}{F9 09 1F 03}",
'0E:6873': "{FB 00}Where should I go next?",
'0E:6882': "{FB 00}Well, I've looked around the whole train. What should I do now?",
'0E:68AA': "{FB 00}Huh?! Ayumi and the others are in there. What are they doing here…?! It'd be bad if they saw me. I'll come back later.",
'0E:68F0': "{FB 00}This is the \"Bar\".{W}{F9 0C 20}",
'0E:6900': "{FB 00}This is the \"Bar\".{W}{F9 0C 21}",
'0E:6910': "{FB 1D}…",
'0E:6916': "{FB 0C}This is very hard to say… but just now, Dr. Nakao's wife passed away in the bar here.{PAGE}"
           "{FB 1D}Wh-what?! What do you mean?!{PAGE}"
           "{FB 0C}I'll explain the details later. In any case, please come to the scene.{PAGE}"
           "{FB 1D}Very well.{W}{F9 0C 22}{F9 0D 09}{F9 06}{F9 04}{F9 05}",
'0E:69B3': "{FB 16}Oh, Conan, you're still up? Did you find Ran?{PAGE}"
           "{FB 00}It's terrible! Just now, Dr. Nakao's wife collapsed in the bar and died!{PAGE}"
           "{FB 15}What?! The doctor's wife died…?! H-how…{PAGE}"
           "{FB 12}Junko, let's go see what's happening too.{PAGE}"
           "{FB 15}Yes, let's.{W}{F9 19 02}{F9 0C 23}{F9 05}",
'0E:6A63': "{FB 1A}Oh, little boy, you're still up?{PAGE}"
           "{FB 00}It's terrible! Just now, Dr. Nakao's wife suddenly collapsed in the bar and died. Ms. Hikari was there too!{PAGE}"
           "{FB 1B}Wh-what?! I'm worried… I'll go see.{W}{F9 19 04}{F9 0C 24}{F9 05}",
'0E:6AF2': "{FB 17}This is getting interesting. Maybe I'll do some investigating too.{PAGE}"
           "{FB 1A}Please, that's enough. What if the press finds out you were at a murder scene?!{F9 0D 0D}",
'0E:6B59': "{FB 17}This is getting interesting. Maybe I'll do some investigating too.{PAGE}"
           "{FB 1A}Please, that's enough. What if the press finds out you were at a murder scene?!",
'0E:6BBD': "{FB 12}I know it's a shock, what happened to the doctor's wife, but you should get some rest.{PAGE}"
           "{FB 15}Yes… I know. I'm sorry for worrying you.{PAGE}"
           "{FB 00}(Junko seems really shaken… I hope she's okay.)",
'0E:6C3D': "{FB 2B}It was noisy over by the casino a moment ago. Did something happen?{PAGE}"
           "{FB 00}(…What's he doing in front of the emergency exit…?) No, I don't know.{PAGE}"
           "{FB 2B}I see… Now, kids should go back to their rooms.",
'0E:6CB3': "{FB 17}Hey, I thought I heard Dr. Nakao's voice upstairs a moment ago. Did something happen?{PAGE}"
           "{FB 00}(Better not let Ms. Hikari know about the guns yet…) No, I don't know.{PAGE}"
           "{FB 17}I see…{PAGE}"
           "{FB 1A}Ms. Hikari, please stop wanting to poke your nose into dangerous things.{PAGE}"
           "{FB 17}Okay, okay… It's late. I'll get some rest. Good night, Conan.{PAGE}"
           "{FB 00}Good night.",
# --- hidden case D: Kaitou Kid ---
'0E:6D9F': "{FB 05}{F9 14 00 00}Conan! What are you doing? Everyone's already gotten off. The only ones left are you and Heiji!{PAGE}"
           "{FB 00}(Hattori…?){PAGE}"
           "{FB 05}Heiji seems to be somewhere in here too. The police are coming to search the train soon, so I came to get you.{PAGE}"
           "{FB 00}Okay. I'll find Heiji, so wait outside, Ran.{PAGE}"
           "{FB 05}Geez, hurry up.{PAGE}"
           "{FB 02}Okay, I'll be right there.",
'0E:6E75': "{FB 00}Heh. A detective always wants to make sure his deduction was really right, even after the case is over.",
'0E:6EB8': "And someone who nitpicks afterwards is called a critic.",
'0E:6ED7': "{FB 01}Wh-what?! That voice?!{PAGE}"
           "{FC 11}{FB 01}{F8 85}C-could it be… This feeling…{W}{FC 00}",
'0E:6F03': "{FB 00}This card is…{PAGE}"
           "Good day, detective. Did you grasp the truth here? I can see a truth you cannot. A Pandora's box that brings calamity lies hidden on this train. Can you find it? Kaitou Kid{PAGE}"
           "{FB 01}Kaitou Kid! Is he saying he's here?! {FB 00}And this phrase bothers me. \"A Pandora's box that brings calamity\". What could it be? …Anyway, I'll find Hattori!{F9 0D 01}",
'0E:6F9A': "{FB 01}Kaitou Kid! Is he saying he's here?! {FB 00}And this phrase bothers me. \"A Pandora's box that brings calamity\". What could it be? …Anyway, I'll find Hattori!{F9 0D 01}",
'0E:7001': "{FB 00}(I'll keep Kid a secret from Hattori.) Hattori…{PAGE}"
           "{FB 2F}Oh, Kudo! I know, ya want me to get out of here quick. I was just sortin' out the case in my head.{PAGE}"
           "{FB 00}Hattori, isn't something still bugging you?{PAGE}"
           "{FB 2D}Hm? What? The culprit's already been arrested.{PAGE}"
           "{FB 00}Call it a hunch, but there's still something on this Japanesque!{PAGE}"
           "{FB 2D}…If you're that sure, I'll let ya do what ya want.{PAGE}"
           "{FB 00}Thanks, Hattori.{PAGE}"
           "{FB 2F}Don't mention it. Ya can thank me plenty later! For now, hide in my clothes. If the cops find ya, it'll be a pain.{F9 0C 30}",
'0E:713D': "{FB 00}…{F9 06}{F9 0C 31}{F9 05}",
'0E:714A': "{FB 00}This is it! I'm getting a really bad feeling from here!{PAGE}"
           "{FB 2D}Right, let's open it.{PAGE}"
           "{FC 05}{FB 01}Ah! Th-this is…!!{PAGE}"
           "{FB 2E}A bomb, and it's armed!{PAGE}"
           "{FB 01}This wasn't here when I came before… (So this is the \"Pandora's box\"…) Anyway, I have to defuse it.{F9 06}",
'0E:71DB': "{FB 01}No good, it won't stop!{PAGE}"
           "{FB 2E}This is bad! We gotta evacuate everyone!{PAGE}"
           "{FB 01}Hurry!",
'0E:720E': "{FB 00}That was close… Luckily everyone got out safely, but it almost turned into a disaster.{PAGE}"
           "{FB 00}But… who did such a thing?{PAGE}"
           "{FB 00}……{PAGE}"
           "{FB 00}Everything remains wrapped in mystery.{PAGE}"
           "    E N D{W}",
'0E:7295': "{FB 00}Yes, it worked!{PAGE}"
           "{FB 2D}Really?!{PAGE}"
           "{FB 00}Yeah… Somehow…{PAGE}"
           "{FB 2D}…What's wrong, Kudo?{PAGE}"
           "{FB 00}……{PAGE}"
           "{FC 11}{FB 01}(This feeling again…!){PAGE}"
           "{FB 2D}Ya feelin' sick? If so…{PAGE}"
           "{FB 00}Heh. Now I can see it too. The real truth…{PAGE}"
           "{FB 2D}Huh?{PAGE}"
           "{FB 00}Hattori, sorry, but could you stay here?{PAGE}"
           "{FB 2D}What're you gonna do?{PAGE}"
           "{FB 00}I'm going…",
'0E:736B': "{FB 00}I've been all over the train. Then the only place left is… there!{PAGE}"
           "{FC 12}{FB 30}Hey, great detective. Looks like my message got through.{PAGE}"
           "{FB 00}A Pandora's box, huh… What a show-off.{PAGE}"
           "{FB 30}I heard the chairman here was quite the jewel lover. I came after we reached the station, but found something strange instead.{PAGE}"
           "{FB 00}I was sure it was your doing.{PAGE}"
           "{FB 30}A phantom thief is a creative artist. I don't do anything so crude.{PAGE}"
           "{FB 01}Don't act so high and mighty, you thief! Isn't it us detectives who dig out the truth people like you bury?!{PAGE}"
           "{FB 30}Then let me ask you: could you stop the tragedy that happened here? However seriously you took it on, didn't it just end with you nitpicking afterwards?{PAGE}"
           "{FB 01}……!!{PAGE}"
           "{FB 30}Heh. Don't make such a scary face. You and I are alike. I saw a deep shadow behind you, so I just got a little carried away.{PAGE}"
           "{FB 00}Behind me…!!{PAGE}"
           "{FB 30}Farewell, great detective. I look forward to the day our threads of fate cross again.",
'0E:75AB': "{FB 2F}What happened, Kudo? Did ya settle things the way ya wanted?{PAGE}"
           "{FB 00}……{PAGE}"
           "{FB 2D}If ya don't wanna talk, ya don't have to. Come on, let's go back to the others.",
'0E:75F5': "{FB 0C}Hey, you two. Forensics just got here. Get out already.{PAGE}"
           "{FB 2F}Well, your daughter said this kid got lost, so I was lookin' for him.{PAGE}"
           "{FB 0C}Huh? I heard Conan was looking for you.{PAGE}"
           "{FB 2F}Eh?{PAGE}"
           "{FB 02}Hahaha… Ran must have heard wrong.{PAGE}"
           "{FB 0D}Whatever, just hurry up!",
'0E:76A2': "{FB 0F}Whoaaa…",
'0E:76AB': "{FB 2D}Whoops, he tripped right over.{PAGE}"
           "{FB 07}Geez, Dad…{PAGE}"
           "{FB 02}(Haha… Must be nice to be so carefree.){PAGE}"
           "{FB 2F}People are at their best when they're laughin'. Well, case closed, I guess.{PAGE}"
           "{FB 02}Yeah. I'm glad everyone can laugh.",
'0E:7725': "{FC 0F}{FB 00}{F8 81}And so we got off the Japanesque safely. Later, the police investigation suggested that they were involved with that bomb. The men in black who did this to my body…!{PAGE}"
           "Apparently someone even saw people like them before departure… ……Dammit! Them again…! Just you wait. I'll expose your crimes for sure!{PAGE}"
           "{FB 05}Conan! Conan, geez!{PAGE}"
           "{FB 02}Oh, Ran, you're here?{PAGE}"
           "{FB 05}\"You're here?\" Honestly… I called you so many times.{PAGE}"
           "{FB 02}What is it?{PAGE}"
           "{FB 05}Everyone's already headed to the department store. Hurry up, Conan.{PAGE}"
           "{FB 02}Okay, I'm coming. (Today Ran's going shopping with Ayumi and the others… but why do I have to tag along?){PAGE}"
           "{FC 10}{FB 05}Geez, Conan!{PAGE}"
           "{FB 02}(Give me a break.){PAGE}"
           "{FB 05}I'm leaving without you!{PAGE}"
           "{FB 02}How long will this life go on…{PAGE}"
           "{FB 02}Ha… haha… ha… hahaha…{PAGE}"
           "   TRUE END",
'0E:7930': "{FB 00}…Nothing's happening. Oh well. The case is solved…",
}

if __name__ == '__main__':
    write_bank(0x0E, TL)
