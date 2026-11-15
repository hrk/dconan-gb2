#!/usr/bin/env python3
"""Bank 0A: case A (Junko Nitta / "Romeo and Juliet") + its accusation scene. Run to regenerate translation/b0A.txt."""
from tl_tool import write_bank

TL = {
# --- introductions at dinner (notebook registration codes F9 01 kept) ---
'0A:40B6': "{FB 1D}What's the matter? Go on, name the culprit.{F9 01 00 01}",
'0A:40D3': "{FB 19}Hello, everyone. I'm the actress Kyoko Hikari. I'm so glad I could join such a wonderful tour.{F9 01 00 10}{F9 02}",
'0A:4112': "{FB 1C}Nice to meet you. I'm Michiru Kodama, Ms. Hikari's manager.{F9 01 01 01}{F9 02}",
'0A:413E': "{FB 14}Nice to meet you. I'm Takashi Nogami. I'm Junko's senior at university.{F9 01 01 04}{F9 02}",
'0A:416D': "{FB 25}Nice to meet you all. I'm Mika Yamate. I run a trading company.{F9 01 00 04}{F9 02}",
'0A:41A1': "{FB 22}How do you do. I'm Yoichi Saeki, President Yamate's secretary.{F9 01 00 08}{F9 02}",
'0A:41D1': "{FB 26}I am Keiko Nakao, the doctor's wife.{F9 01 01 10}{F9 02}",
'0A:41F1': "{FB 1F}{F9 14 01 01}And now, everyone, please enjoy your journey aboard the Japanesque!{F9 03 02}",
# --- library ---
'0A:4223': "{FB 0A}Aw, nothing but hard books in here. Boring!",
'0A:4242': "{FB 10}Oh! There are science books over here!",
'0A:425B': "{FB 08}There aren't many books for kids, are there?",
'0A:4271': "{FB 00}I guess not… (But there are plenty of mysteries. Lucky!)",
'0A:4296': "{FB 10}There are still some books I want to look at…",
'0A:42AE': "{FB 08}Let's stay here a bit longer.",
'0A:42BE': "{FB 07}What?! So you two are engaged?{PAGE}"
           "{FB 16}{F9 14 01 00}{F9 14 02 00}Yes.{PAGE}"
           "{FB 14}I'm her senior in the university drama club. She's playing the heroine in our next show, \"Romeo and Juliet\". Sadly, I'm only directing it.{PAGE}"
           "{FB 07}How romantic! An engaged couple playing Romeo and Juliet… I'm so jealous. Me, I…{PAGE}"
           "{FB 16}Don't you have a boyfriend, Ran?{PAGE}"
           "{FB 07}W-well, sort of… There's this pest who ran off one day and never came back…{PAGE}"
           "{FB 00}(I'm with you all the time…){PAGE}"
           "{FB 15}I see. That must be lonely.{PAGE}"
           "{FB 07}Not really. Looking after Dad and Conan keeps me busy.{F9 0C 00}",
'0A:4431': "{FC 01}{FB 0A}{F9 14 00 00}It's boring here. Let's go somewhere else.{PAGE}"
           "{FB 10}Yeah, it's a bit too difficult for us.{PAGE}"
           "{FB 08}I want to go somewhere else too.{PAGE}"
           "{FB 00}What should I do?\n I'll come\n I'll stay{F9 06}{F7}{FB 00}I'll come with you.{FC 00}",
'0A:44AD': "{FB 00}I'll stay here a little longer.{F9 15 02 01}{PAGE}"
           "{FB 0A}Hmm. Then we'll go exploring on our own!{W}{FC 00}",
'0A:44E4': "{FB 05}{F9 14 00 02}You kids, it's late. Go back to your room.",
'0A:4503': "{FB 05}Oh, look at the time… I have to put Conan and the others to bed.{PAGE}"
           "{FB 00}Uh-oh, if she finds me…{PAGE}"
           "{F9 0E}{FB 07}Oh, Conan, there you are! It's late. Time for bed. {F9 14 03 02}{FB 07}Good night, you two.{PAGE}"
           "{FB 16}Good night.{PAGE}"
           "{FB 14}Good night.{PAGE}"
           "{F9 0E}{FB 05}Come on, Conan.",
'0A:459E': "{FB 00}(Tch. I should have gone exploring with Ayumi and the others…)",
# --- morning: Junko is missing ---
'0A:45C4': "{FB 12}{F8 88}Good morning. It's Nogami.",
'0A:45DA': "{FB 05}Oh, good morning. Is something wrong? You don't look well.{PAGE}"
           "{FB 12}My head feels foggy and I feel sick… But more importantly, when I woke up, Junko wasn't in our room. I looked everywhere… I thought she might be here with you.{PAGE}"
           "{FB 05}No, she hasn't come by… I wonder what happened to her.",
'0A:4688': "{FB 08}{F9 14 00 03}Conan! They say we're going into a tunnel soon!",
'0A:46A9': "{F8 1D}We will shortly be entering a tunnel.{PAGE}"
           "{FB 00}Huh? Is it me, or is the train slowing down…{F8 0E}",
'0A:46E2': "{FB 08}{F8 89}{F8 0E}The train stopped!{PAGE}"
           "{FB 05}What's going on?",
'0A:4702': "{FB 0C}Looks like the train's broken down.",
'0A:4717': "{F8 1D}Attention, everyone. A fault has occurred in the Japanesque's electrical system, and we have made an emergency stop. For your safety, please gather in the dining car.{PAGE}"
           "{FB 00}That's Sakai's voice, the chief designer.{PAGE}"
           "{FB 05}Mr. Nogami, Junko might already be in the dining car!{PAGE}"
           "{FB 12}Oh, you're right!",
'0A:47C6': "{FB 00}Junko isn't here either.{PAGE}"
           "{FB 12}Junko… Where could she have gone?{PAGE}"
           "{FB 2B}Everyone, we're about to cut all power to the train for repairs. It's dangerous, so please don't move around.{PAGE}"
           "{FC 13}{FB 00}Is it really safe…? And I'm worried about where Junko is…{PAGE}"
           "{FB 08}Waah, I'm scared!{PAGE}"
           "{FB 0A}I-I'm not scared of this…{PAGE}"
           "{FB 05}It's okay, everyone.{PAGE}"
           "{FB 00}…{PAGE}"
           "…It's been twenty minutes since the blackout…{PAGE}"
           "{FB 12}I'm going to look for Junko again.{PAGE}"
           "{F8 0B}{FB 05}Wait, Mr. Nogami! I'm coming too!{PAGE}"
           "{F8 0B}{FB 00}Something bugs me too… I'll follow them.",
'0A:47DB': "{FB 12}Junko… Where could she have gone?{PAGE}"
           "{FB 2B}Everyone, we're about to cut all power to the train for repairs. It's dangerous, so please don't move around.{PAGE}"
           "{FC 13}{FB 00}Is it really safe…? And I'm worried about where Junko is…{PAGE}"
           "{FB 08}Waah, I'm scared!{PAGE}"
           "{FB 0A}I-I'm not scared of this…{PAGE}"
           "{FB 05}It's okay, everyone.{PAGE}"
           "{FB 00}…{PAGE}"
           "…It's been twenty minutes since the blackout…{PAGE}"
           "{FB 12}I'm going to look for Junko again.{PAGE}"
           "{F8 0B}{FB 05}Wait, Mr. Nogami! I'm coming too!{PAGE}"
           "{F8 0B}{FB 00}Something bugs me too… I'll follow them.",
'0A:47F7': "{FB 2B}Everyone, we're about to cut all power to the train for repairs. It's dangerous, so please don't move around.{PAGE}"
           "{FC 13}{FB 00}Is it really safe…? And I'm worried about where Junko is…{PAGE}"
           "{FB 08}Waah, I'm scared!{PAGE}"
           "{FB 0A}I-I'm not scared of this…{PAGE}"
           "{FB 05}It's okay, everyone.{PAGE}"
           "{FB 00}…{PAGE}"
           "…It's been twenty minutes since the blackout…{PAGE}"
           "{FB 12}I'm going to look for Junko again.{PAGE}"
           "{F8 0B}{FB 05}Wait, Mr. Nogami! I'm coming too!{PAGE}"
           "{F8 0B}{FB 00}Something bugs me too… I'll follow them.",
'0A:4915': "{F9 12 E4}{F8 1D}Attention, everyone. Repairs are complete. We will depart shortly!{F8 88}",
'0A:4918': "{F8 1D}Attention, everyone. Repairs are complete. We will depart shortly!{F8 88}",
# --- the body ---
'0A:493E': "{FB 13}Junko… Junko…",
'0A:4950': "{FB 06}Junko?!",
'0A:495B': "{FB 05}Why would Junko…",
'0A:496D': "{FC 02}{FB 00}{F8 89}Sh-she's dead…!! This is bad. I have to get Uncle!{W}{FC 80}{F9 05}{F9 03 0A}",
'0A:499D': "{FB 00}This is bad. I have to get Uncle!{F8 87}{F9 15 02 10}",
'0A:49BB': "{FB 00}Uncle, it's terrible! Junko's been stabbed in the throat. She's dead!{PAGE}"
           "{FB 0D}What?!{F9 03 0D}",
'0A:49EF': "{FB 28}…",
'0A:49F6': "{FB 0C}Doctor, when did Junko die?{F9 11 03 AE}{PAGE}"
           "{FB 28}Between seven and eight this morning, it seems.{PAGE}"
           "{FB 12}Th-that's impossible! I woke up around eight, and Junko was already gone from our room!{F9 0C 02}",
'0A:4A75': "{FB 1E}Junko! How could anyone do something so cruel…! {F9 14 06 03}{F9 14 07 03}It was you! Takashi Nogami, you did this to Junko!{PAGE}"
           "{FB 13}What?!{PAGE}"
           "{FB 06}That's crazy! They were engaged, weren't they?!{PAGE}"
           "{FB 1D}Outsiders, stay out of this. I'm sure his father put him up to it. He courted Junko and waited for his chance to take revenge on me!!{PAGE}"
           "{FB 0C}Mr. Chairman, please calm down.{PAGE}"
           "{F9 14 06 01}{FB 1D}Look, Junko's clothes are barely disturbed. That proves she was killed by someone she knew well… And Mr. Mouri, where is the weapon? I'm sure he hid it somewhere.{PAGE}"
           "{FB 0C}That's ridiculous… {F9 14 05 03}Mr. Nogami, just to be safe, I'll have to search your luggage.{PAGE}"
           "{FB 12}Go ahead. There's no way you'll find anything like that.",
'0A:4C03': "{FB 0D}Huh?! Wh-what's this…{PAGE}"
           "{F9 14 00 00}{FB 01}A bloody knife in Takashi's bag…!!{PAGE}"
           "{F9 14 06 03}{FB 1D}That settles it. He's the culprit! He killed Junko and made it look like a robbery!!{PAGE}"
           "{FB 13}No! It wasn't me!!{PAGE}"
           "{FB 06}That's right, this is too much!!{PAGE}"
           "{FB 1D}Sakai! Lock him up in the food storeroom!{PAGE}"
           "{FB 2B}Yes, sir.{PAGE}"
           "{FB 13}No! It wasn't me!",
'0A:4CD4': "{FB 1D}{F9 14 06 00}{F9 14 05 03}Mr. Mouri, I trust you understand. No objections, I presume?{PAGE}"
           "{FB 0C}W-well…",
'0A:4D0E': "{FB 06}Dad! This is too much! There's no proof Mr. Nogami did it!{PAGE}"
           "{FB 0C}But the knife turned up in Nogami's bag…{PAGE}"
           "{FB 06}Someone must have put it there to frame him!{PAGE}"
           "{FB 0C}Calm down, Ran. …Anyway, I'm going to hear the chairman out.",
'0A:4DB5': "{FB 06}I'm coming too!",
'0A:4DC0': "{FB 00}Ran's right. Something about this case is off. I'll look around this room.{F9 11 03 AE}",
'0A:4DF8': "{FB 00}Something about this case is off. I'll look around this room.",
'0A:4E1C': "{FB 00}Hm? This sheet… For all that blood, the stain is small. And for a single stab to the throat, there's no blood spattered on the wall…{PAGE}"
           "{FB 00}{FC 02}Maybe… Junko was killed somewhere else and carried here? Then where was she killed?{FC 00}{F9 0B 00}",
'0A:4EC6': "{FB 00}For now, I'll go talk to Takashi and the others.",
'0A:4EE6': "{FB 00}Hey, Mr. Mouri told me to ask where everyone was and what you were doing between seven and eight this morning.{F9 11 04 34}{PAGE}"
           "{FB 1A}Ms. Hikari and I were still in our room.{PAGE}"
           "{FB 20}Everyone went to the dining car from about 8:30 to 9:00.{PAGE}"
           "{FB 00}Hmm… Thanks.{F9 0C 03}",
'0A:4F87': "{FB 00}Hm? Do those two know each other…?{F9 0D 0F}",
'0A:4FA4': "{FB 0C}Hmm, so Mr. Nogami's father is president of a rival company.{PAGE}"
           "{FB 1D}That's right.{PAGE}"
           "{FB 0C}…Then, Mr. Kosaka, where were you between seven and eight a.m., when the crime took place?{PAGE}"
           "{FB 1D}Having breakfast in the dining car with Sakai. Does that clear me, great detective?{PAGE}"
           "{FB 0C}Of course, of course…",
'0A:5060': "{FB 00}I'll go hear what Takashi has to say.",
'0A:5075': "{FB 00}It's locked… Hello, Takashi? Can you hear me?{PAGE}"
           "{FB 12}{F9 14 01 01}Yes, I can hear you! It's Conan, right?! There's no point telling a kid, but… believe me, I didn't kill Junko!{PAGE}"
           "{FB 00}…Was anything unusual about Junko last night?{PAGE}"
           "{FB 12}Unusual… Oh, yes. Last night, after we came back from the library, Junko suddenly said she didn't want to do \"Romeo and Juliet\". She said she wanted to do \"The Merchant of Venice\" instead. She'd never been that selfish before…{PAGE}"
           "{FB 00}\"The Merchant of Venice\"…?{F9 15 00 01}{F8 19}{PAGE}"
           "{FB 12}That's right.{PAGE}"
           "{FB 00}Why would Junko suddenly say that… Uh-oh! Someone's coming. Takashi, I'll be back!{F9 0C 04}",
'0A:5200': "{FB 00}For now, I'll gather evidence at the crime scene.",
'0A:521B': "{FB 00}{F8 19}Hm? There's something under Junko's pillow… It's the script for \"Romeo and Juliet\". It has the name Junko Nitta on it… It's full of notes and worn to pieces. She even marked lines that aren't hers… \"Louder!\", huh… So why would she want to change the play? Huh? There are numbers on the very last page.{W}"
           "{F8 19}{CLR}{FC 03}{FB 00}Weird. Juice and snacks can't cost this much. And these sums are all wrong. Could this be some kind of code?{FC 00}{F9 15 00 08}",
'0A:535C': "{FB 00}Hm? A photo of the two of them… They look happy.{F8 19}{F9 15 00 02}",
'0A:5381': "{FB 00}Junko's hat. It might have something to do with the case.{F8 19}{F9 15 00 04}",
'0A:53AB': "{FB 00}…Come to think of it, how's Ran doing?{PAGE}"
           "I hope she's not too down.",
'0A:53D5': "{FB 05}Dad told me not to leave the room… It's too cruel that someone as kind as Junko was killed…{PAGE}"
           "{FB 00}(Ran's really down…)",
'0A:5431': "{FB 05}Dad told me not to leave the room… It's too cruel that someone as kind as Junko was killed…{PAGE}"
           "{FB 00}(Ran's really down…){F9 0C 05}",
'0A:5490': "{FB 17}Hello there, little detective.{PAGE}"
           "{FB 00}{F9 14 00 00}{F9 14 01 00}Ms. Hikari, what is it?{PAGE}"
           "{FB 17}I just remembered something.{PAGE}"
           "{F8 19}{FB 00}Huh?{PAGE}"
           "{FB 17}Last night, when I passed Junko's room, she was yelling at that Takashi boy very loudly. I thought they were having a fight.{PAGE}"
           "{FB 05}That's strange. They got along so well before that…{PAGE}"
           "{FB 17}If I notice anything else, I'll let you know. Bye now.{PAGE}"
           "{FB 00}Thanks, Ms. Hikari!{F9 11 01 40}{F9 15 00 10}{F9 0D 11}",
'0A:559B': "{FB 00}(Loud enough to be heard in the corridor…? Quiet Junko…?{PAGE}"
           "{FC 0B}{FB 00}That's it! Maybe Junko wanted to tell someone something she couldn't say out loud…?){FC 00}",
'0A:5611': "{FB 00}Now, shall I sort out the case a little?",
'0A:562B': "{FB 05}Conan, don't wander around too much.",
'0A:5644': "{FB 0C}Stay in your room and behave!{F9 0D 13}",
'0A:5656': "{FB 00}I want to go talk to Takashi…",
'0A:566F': "{FB 31}You seem to be in trouble, great detective.{PAGE}"
           "{FB 00}Hmph. Leave me alone.{PAGE}"
           "{FB 31}Actually, I met Junko here last night too.{PAGE}"
           "{F8 19}{F9 15 01 01}{FB 00}What?!{PAGE}"
           "{FB 31}When I was about to come in, I heard voices inside. But when I entered, Junko was alone. I asked if someone had been there, and she said she was rehearsing her lines. But she seemed a little odd.{PAGE}"
           "{FB 00}Odd how?{PAGE}"
           "{FB 31}As if she were frightened of something.{PAGE}"
           "{FB 00}…Frightened? What does that mean…?{PAGE}"
           "Who should I ask?\n The kids\n Haibara{F9 06}{F7}",
'0A:57C1': "{FB 00}Hey, Ayumi… ……{PAGE}"
           "{FB 08}Okay! Got it!{PAGE}"
           "{FB 0A}Yeah!{PAGE}"
           "{FB 10}Leave it to us!",
'0A:57F5': "{FB 08}Hey, mister!{PAGE}"
           "{FB 0C}Hm? What do you brats want?{PAGE}"
           "{FB 10}We seem to have gotten lost.{PAGE}"
           "{FB 0A}Take us back to our room!{PAGE}"
           "{FB 0C}Tch! Fine, fine.",
'0A:584C': "{FB 31}…I could take care of that detective for you, if you like.{PAGE}"
           "{FB 00}R-really?!",
'0A:5882': "{FB 31}Excuse me, mister detective.{PAGE}"
           "{FB 0C}Heh… What is it, little lady?{PAGE}"
           "{FB 31}The actress Kyoko Hikari said she's a fan of yours and would love to talk with you.{PAGE}"
           "{FB 0D}Wh-what?! Kyoko?! I must go at once!",
'0A:590C': "{FB 00}Idiot… But thanks, Haibara.{PAGE}"
           "{FB 31}Stop dawdling and go.",
'0A:5939': "{FB 00}As charming as ever…",
'0A:594D': "{FB 00}For now, let's go hear what Takashi has to say.",
'0A:596B': "{FB 00}Takashi, it's Conan. {F9 14 01 01}Did you notice anything else about Junko?{PAGE}"
           "{FB 12}Well, I didn't go out even once until I got up after eight… but Junko stayed in bed after I went to sleep, reading the script and writing notes in it very intently.{PAGE}"
           "{FB 00}Was she muttering her lines at the time?{PAGE}"
           "{FB 12}No… she was silent the whole time.{PAGE}"
           "{FB 00}Next to this line, Junko wrote \"Louder!\"{PAGE}"
           "{FB 12}What line is it?{PAGE}"
           "{FB 00}It says \"Golden slumber\".{PAGE}"
           "{FB 12}That's odd. That's not a line you'd shout.{PAGE}"
           "{FB 00}Thanks, Takashi. I'll come back.{F9 0D 19}",
'0A:5AD0': "{FB 00}No doubt about it. Junko wasn't killed in that room, but somewhere else. And she was trying to tell us that somehow.",
'0A:5B1E': "{FB 00}Was Junko killed here? But there are no bloodstains, and no sign of anyone wiping them up… And this line, \"Golden slumber\", and these strange sums… What do they mean?",
'0A:5B95': "{FB 31}What is that?{PAGE}"
           "{FB 00}A dying message Junko left behind.{PAGE}"
           "{FB 31}Sounds interesting. Let me see. Hmm… These numbers all have five digits. And they're split into two and three digits…{PAGE}"
           "{FC 03}{FB 00}{F8 1B}That's it…! I've got it!! The two digits are the library's book classification numbers! {FC 00}So this first number is, um…",
'0A:5C5A': "{FB 31}It's this book. Then what about this +?{PAGE}"
           "{FB 00}+ means add… So maybe it means push this book in?{PAGE}"
           "{FB 31}Then let's push this book in… And this book with the - sign…{PAGE}"
           "{FB 00}Minus, so let's pull it out.{PAGE}"
           "{FB 31}The answer to the sum is this book.{PAGE}"
           "{FB 00}This book is… [The Merchant of Venice]!{PAGE}"
           "{FB 31}This one has a -, so take it off the shelf…{PAGE}"
           "{FB 00}Now all that's left is the line. \"Louder!\", huh… All right: \"Golden slumber\"!",
'0A:5D4D': "{FB 00}Wh-what's this…?!{PAGE}"
           "{FB 31}A hidden door!",
'0A:5D67': "{FC 05}{FB 31}So many handguns and machine guns…{F8 19}{F9 15 01 08}{PAGE}"
           "{FB 00}Bullets and explosives too. {F8 19}{F9 15 01 10}So the Japanesque is really an arms-smuggling train…!{PAGE}"
           "{FB 31}Look! There's a bloody plastic sheet {F8 19}{F9 15 01 02}on the floor…{PAGE}"
           "{FB 00}And over here, a timed crossbow… {F8 19}{F9 15 01 04}It fires a bolt automatically when the time comes.{FC 00}",
'0A:5E2C': "{FB 00}Right, let's gather a bit more evidence.",
'0A:5E43': "{FB 00}The emergency door is open…{PAGE}"
           "Hm? There's a mark on the floor where it opened… It wasn't made just now…!{PAGE}"
           "If I remember right, you can pass from room to room through these. I see…! Now I've got the other trick…!{F9 15 02 02}{F9 1C}",
'0A:5ED6': "{FB 00}Huh? It's locked.{F9 0C 09}",
'0A:5EE9': "{FC 01}{FB 0A}You can't go in there anymore.{F9 14 00 01}{PAGE}"
           "{FB 10}The conductor locked it a moment ago.{PAGE}"
           "{FB 00}Hmm… (Damn, there should be important evidence in there.){PAGE}"
           "{FB 08}Conan, I found this here before the conductor came.{PAGE}"
           "{FB 00}It's a case for an announcement cassette tape… but it's empty. Ayumi, did you find the tape anywhere?{PAGE}"
           "{FB 08}No, just this empty case.{PAGE}"
           "{FC 00}{FB 00}I see… Can I borrow this?{F9 0D 1C}",
'0A:5FEA': "{FB 20}I love the sea, so I often go abroad for yachting and surfing.{PAGE}"
           "{FB 17}For me it's Broadway. I love New York.{PAGE}"
           "{FB 2B}Nice. For me it's Canada. Camping and hunting by the lakes was the best.{PAGE}"
           "{FB 00}Hmm… They're all rich.{PAGE}"
           "{FB 2B}By the way, I hear the police will arrive soon.{PAGE}"
           "{FB 01}(Uh-oh! At this rate, Takashi will be blamed for the murder.)",
'0A:60C5': "Investigate more?\n Yes\n No{F9 06}{F7}{FB 00}Let's go back to the armory again.{F9 0D 1D}",
'0A:60F3': "{FB 1D}Ugh… I'm sorry, Junko… This is all my fault…{PAGE}"
           "{FB 00}(The chairman is crying…) Um… Mr. Chairman?{PAGE}"
           "{FB 1D}{F9 14 01 02}Hm?… Oh, you're Mr. Mouri's boy. What is it?{PAGE}"
           "{FB 00}What is \"Saito Electric\"?{PAGE}"
           "{FB 1D}Saito Electric is an affiliate of our Kosaka Railway. The rescue team that came when the train stopped earlier were Saito Electric people too. Why do you know about that, boy?{PAGE}"
           "{FB 00}Hmm… I see. Thank you, Mr. Chairman!{F9 0B 01}",
'0A:6210': "{FB 00}{F9 14 00 01}{F9 14 01 03}Oh, that's right! Mr. Mouri said he's figured out who really killed Junko, and he wants everyone gathered in the library!{PAGE}"
           "{FB 1D}What?! The real culprit?! …Very well, I'll arrange it.{F9 0B 00}{F9 0D 1F}",
'0A:629A': "{FB 00}Now I know the real culprit. I have to go get Uncle!",
'0A:62C3': "{FB 0D}Dammit! I only needed one more…{PAGE}"
           "{FB 00}(Honestly, a grown man…) Mister! Mister!{PAGE}"
           "{FB 0C}Shut up, Conan. Kids, go away!{PAGE}"
           "{FB 00}The chairman says he has something important to tell you, so please come to the library.{PAGE}"
           "{FB 0C}The chairman…? Tch, fine.{F9 0C 0A}",
'0A:635B': "{FB 00}The emergency door is open…{PAGE}"
           "Hm? There's a mark on the floor where it opened… It wasn't made just now…!{PAGE}"
           "If I remember right, you can pass from room to room through these. I see! Now I've got the other trick…!{F9 1C}",
# --- first evening, around the train ---
'0A:63E8': "{FB 0D}Aaagh, dammit! I only needed one more… It's because you brats talked to me! Kids should be in bed!{PAGE}"
           "{FB 00}(Honestly, a grown man…)",
'0A:6436': "{FB 20}We don't have to talk about work even now, do we? I'm going to the bar for a drink.",
'0A:646B': "{FB 23}How can you be so carefree? Do you know what state our company is in right now?{PAGE}"
           "{FB 00}Looks like they're busy here…",
'0A:64BC': "{FB 00}I don't see Haibara anywhere… Hey, Hattori, are you asleep already?{PAGE}"
           "{FB 2D}Don't be daft… Cough… That cheeky brat Haibara gave me her cold… Cough, cough!{PAGE}"
           "{FB 02}…Get well soon, Heiji. (Idiot…)",
'0A:653C': "{FB 28}I was too busy to attend the dinner party, but I'm Nakao, the doctor.",
'0A:6569': "{FB 28}{F9 14 01 00}As I keep telling you, I'm only taking medicine to the chairman's room.{PAGE}"
           "{FB 26}You say that, but you're going to stop at that bar on the way, aren't you? I'm coming with you.{PAGE}"
           "{FB 00}(Hmm, Uncle would do exactly that…)",
'0A:65FC': "{FB 19}Oh, it's Detective Mouri's kids. Good evening.{PAGE}"
           "{FB 00}Good evening, Ms. Hikari.{PAGE}"
           "{FB 09}U-um! I'm a huge fan of yours, Ms. Hikari!{PAGE}"
           "{FB 11}A-actually, so am I!!{PAGE}"
           "{FB 0B}M-me too, me too!!{PAGE}"
           "{FB 19}Hehe… Thank you. But I have some business to discuss now. Let's play tomorrow.",
'0A:66A6': "{FB 1A}Sorry, after you came all this way.{PAGE}"
           "{FB 02}That's okay. Good night, then.",
'0A:66CE': "{FB 2B}I was too busy with maintenance to attend the dinner party, but I'm Sakai, the chief designer.{PAGE}"
           "{FB 1D}{F9 14 02 03}We'll discuss that matter at breakfast tomorrow.{PAGE}"
           "{FB 2B}Understood. I'll contact you about it later too.{PAGE}"
           "{FB 00}Sounds like they're talking about something complicated…",
'0A:670C': "{FB 1D}{F9 14 02 03}We'll discuss that matter at breakfast tomorrow.{PAGE}"
           "{FB 2B}Understood. I'll contact you about it later too.{PAGE}"
           "{FB 00}Sounds like they're talking about something complicated…",
'0A:677C': "{FB 02}Hello, Junko.{PAGE}"
           "{FB 16}Hello. You're Conan, right? Nice to meet you.",
'0A:67AA': "{FB 02}Hello, Takashi.{PAGE}"
           "{FB 14}Hello. You're the boy who was with Detective Mouri, right? Nice to meet you.",
# --- after the murder ---
'0A:67DF': "{FB 20}So much for our trip.",
'0A:67F3': "{FB 17}{F9 14 02 01}{F9 14 03 03}It's not decided that he's the culprit yet… And the chairman was acting a little strange, wasn't he?",
'0A:6835': "{FB 1A}{F9 14 02 01}{F9 14 03 03}How could this have happened…",
'0A:6856': "{FB 23}How could this have happened…",
'0A:686F': "{FB 20}You came alone…? Where's the doctor?{PAGE}"
           "{FB 26}He's busy with Junko's body… I feel uneasy.{PAGE}"
           "{FB 20}This case has nothing to do with our business, so don't worry.{PAGE}"
           "{FB 00}\"Our business\"… What are they talking about…?",
'0A:6900': "{FB 1D}I never should have brought that man on this tour…",
'0A:6926': "{FB 2B}That's what I told you. The son of President Nogami of Seikyu Railway can't be trusted.{PAGE}"
           "{FB 0C}Hmm, so Mr. Nogami's father is…",
'0A:6987': "{FB 28}Good grief, so much for my vacation.{PAGE}"
           "{FB 26}It can't be helped. The chairman's granddaughter was murdered.{PAGE}"
           "{FB 00}Nothing here that could be a clue…",
'0A:69EE': "{FB 05}Where have you been, Conan? If Dad finds you, he'll scold you again.",
'0A:6A18': "{FB 28}You, how do you know that Saeki man?{PAGE}"
           "{FB 26}What?… Wh-what do you mean?{PAGE}"
           "{FB 28}I heard you two were whispering in the dining car.{PAGE}"
           "{FB 26}It was nothing. His company imports jewelry, so I was just asking him about it.",
# --- accusation scene (case A) ---
'0A:6B2B': "{FB 05}Dad! Is it true you know who the real culprit is?!{PAGE}"
           "{FB 20}Wasn't that case already closed?{PAGE}"
           "{FB 17}To hear a brilliant deduction from \"Sleeping Kogoro\" in person… How wonderful! Tell us the real culprit, quick.{PAGE}"
           "{FB 0C}The real culprit? What on earth…{PAGE}"
           "{FB 04}I put Uncle to sleep with my wristwatch tranquilizer gun… {FB 0F}…{W}",
'0A:6BE5': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Mr. Sakai!{PAGE}"
           "{FB 2B}Heh… What's gotten into you? This, from the great detective Kogoro Mouri!{W}",
'0A:6C51': "{FB 03}First, I noticed that the bloodstains at the scene were wrong. A single stab to the throat would spill a lot of blood and leave spatter on the wall… Yet the stain on the sheet was small, and there was hardly any blood on the wall… In other words, Junko was killed somewhere else and carried to her room afterwards.{PAGE}"
           "The culprit made it look as if Takashi had taken Junko out, led her to the library, and killed her right here!{PAGE}"
           "{FB 2B}Oh? Yet there's no blood here, nor any sign it was wiped up.{PAGE}"
           "{FB 03}Then let me show you the real murder scene. Conan, move the books the way I taught you.{W}",
'0A:6DED': "{FC 05}{FB 18}Ah?!{PAGE}"
           "{FB 21}Wh-what is this…!!{PAGE}"
           "{FB 24}Guns… and so many of them…{PAGE}"
           "{FB 1E}Wh-what is the meaning of this… Who put these on my Japanesque…?!{PAGE}"
           "{FB 03}It was Junko who told me the secret of this hidden door…{PAGE}"
           "With the coded notes in her script, by selfishly asking to change our next play from \"Romeo and Juliet\" to \"The Merchant of Venice\", and by saying it unnaturally loudly, she tried somehow to pass the secret of this door on to us…{PAGE}"
           "When she learned the secret, she must have been unlucky enough to be seen by the culprit, who threatened to kill Takashi if she told anyone…{PAGE}"
           "She spoke strangely loudly, and she didn't mutter while reading her script, because she was afraid the culprit in the next room would suspect she'd told Takashi the secret.{PAGE}"
           "{FB 12}Junko… To protect me…{PAGE}"
           "{FB 03}And inside this hidden door: a bloody plastic sheet and this timed crossbow…{PAGE}"
           "At five a.m., Mr. Sakai entered Junko's room through the emergency door.{PAGE}"
           "He put Takashi to sleep with an anesthetic, put on Takashi's jacket to pass as him, and led Junko to the library.{PAGE}"
           "There, he knocked Junko out with the anesthetic and wrapped her in this plastic sheet.{PAGE}"
           "Then he set the crossbow to fire automatically at the time of the murder.{PAGE}"
           "When the time came, the crossbow fired inside the empty hidden room and struck Junko in the throat. The blood stayed inside the sheet…{W}",
'0A:714C': "{FB 2B}…Besides, at the time of the murder, I was having breakfast with the chairman.{W}",
'0A:717E': "{FB 03}Exactly… In this case, everyone except Takashi had an alibi… But I found a way to kill Junko without being at the scene at the time of the murder!{W}",
'0A:71EB': "{FB 03}During the blackout, you went back to the murder scene, returned Junko in the sheet to room 301, and scattered the blood from the sheet around the room to make it look right. Then you put the knife in Takashi's bag and went back to your own room through the same emergency door you came in by… That's when opening the door left a mark on the floor…{PAGE}"
           "As for this crossbow, it's called a survival trap, adapted from a trap for catching animals… Mr. Sakai, I hear hunting is your hobby.{PAGE}"
           "{FB 2B}…Anyone could rig something like that. Besides, during the blackout I was in the conductor's room the whole time giving repair orders. Everyone here heard my voice!{W}",
'0A:7376': "{FB 03}You faked a breakdown to cause the blackout so you could move Junko's body… And while you moved it, you played a running repair commentary you'd recorded in advance on the train's announcement tape, so it seemed you were in the conductor's room!{PAGE}"
           "Earlier, the children found this empty cassette case in the conductor's room. I'm sure the tape will turn up in your luggage.{W}",
'0A:7478': "{FB 03}And this plastic sheet has the name \"Saito Electric\" on it… These sheets are kept on board to keep off wind and rain when work is done outside the train in an emergency.{W}",
'0A:74E7': "{FB 03}Add the blackout trick… and the only person who could do all this is you, Mr. Sakai…!{PAGE}"
           "{FB 2B}Well, a fine deduction. Heh… You win. You deserve to be called a great detective… I thought my plan was perfect… That girl didn't even change color when I came to take her out… Actresses… no, women… are really something…{W}",
'0A:75C9': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Mr. Chairman!{PAGE}"
           "{FB 1D}Wh-what?! You say I killed my own beloved granddaughter?! Then show me where your proof is!{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 1D}Grr… Remember this. Don't think you can make an enemy of me and get away with it…!!{W}",
'0A:76D3': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Dr. Nakao!{PAGE}"
           "{FB 29}Wh-what?! Me, kill the young lady? Nonsense!! What proof do you have for such a false charge?!{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 28}Very well, investigate all you like. I look forward to the day the great Kogoro Mouri becomes a laughingstock.{W}",
'0A:77DD': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Keiko!{PAGE}"
           "{FB 27}Me, the culprit…? Ohohoho…!! What an amusing thing to say, for the great detective Kogoro Mouri. Where is your proof?{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 26}Then I'll arrange for my lawyer to meet us at the station.{W}",
'0A:78F3': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Ms. Hikari!{PAGE}"
           "{FB 17}Me, the culprit…? Ahahaha… As expected of a great detective. What a unique deduction… But although I've killed people in movies, I've never become a real murderer. Besides, where is your proof that I'm the culprit?{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 17}What a pity, Mr. Mouri. I was a big fan of yours… but that's over now.{W}",
'0A:7A55': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Ms. Kodama!{PAGE}"
           "{FB 1B}What?! M-me?! B-but… What proof could you have to say such a thing?!{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 1A}This is too much… Me, kill Junko… That's impossible. If the police investigate, they'll see…!!{W}",
'0A:7B72': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Ms. Yamate!{PAGE}"
           "{FB 24}Me, the culprit…? My! So even great detectives make mistakes. Where on earth is your proof that I'm the culprit?{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 23}Is that so? Then I'll have my lawyer called once we reach the station.{W}",
'0A:7C89': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Mr. Saeki!{PAGE}"
           "{FB 20}Me, the culprit? You gather everyone here, and this is what you come up with… Ridiculous! Where is your proof that I did it?!{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 20}Thanks, but that's a waste of time… I'll be calling my lawyer as soon as we reach the next station.{W}",
'0A:7DC0': "{FB 03}…I've worked it out. The person who really killed Junko. The culprit is… you, Takashi!{PAGE}"
           "{FB 12}What?! N-no! Please, Mr. Mouri, look into it again!! Someone planted that knife to frame me!{PAGE}"
           "{FB 03}To tell the truth, I'm not quite sure you're the real culprit either… But for now, you're the only one with both a motive and evidence against you… When we reach the next station, we'll have the police look into it more closely.{PAGE}"
           "{FB 12}P-please…{W}",
}

if __name__ == '__main__':
    write_bank(0x0A, TL)
