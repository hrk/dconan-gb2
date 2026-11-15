#!/usr/bin/env python3
"""Bank 0B: opening + tutorial, first evening, room names, wrong-accusation hints, endings and ranks,
case B accusation scene. Run to regenerate translation/b0B.txt."""
from tl_tool import write_bank

def room(name, tail='{F9 0B 80}'):
    return "{FB 00}This is the " + name + "." + tail

PROOF = ("{FB 03}The proof… isn't complete yet. But once the police look into it at the station, "
         "it'll be clear right away.{PAGE}")

TL = {
# --- case A: failed accusation of Sakai / hints ---
'0B:4024': "{FB 00}(? Wait… Damn! There's no proof…?){PAGE}"
           "{FB 2B}Some great detective. What are you going to do about this?{PAGE}"
           "{FB 12}Th-then who on earth killed Junko…?!",
'0B:408F': "{FB 2B}…At the time of the murder, I was having breakfast with the chairman. Sure, I left my seat once, but that was to go back to my room. I'm sure someone saw me. So how could I have carried her?{PAGE}"
           "{FB 00}(…That's true. Calm down… There must have been a way. But…){PAGE}"
           "{FB 2B}…What a nuisance.{PAGE}"
           "{FB 00}Damn! Was I wrong?!",
'0B:4177': "{FB 2B}Wait a minute. First of all, I was having breakfast with the chairman at the time of the murder, and when the body was found, I was repairing the train. You heard the announcement too, didn't you? So how could I have killed her and carried her to her room?{PAGE}"
           "{FB 00}(…That's true… He has an alibi. Was I wrong?){PAGE}"
           "{FB 2B}…What a nuisance.{PAGE}"
           "{FB 17}Oh, what a letdown. I thought I'd get to hear an interesting story.",
'0B:427A': "{FB 2B}Wait a minute. I was having breakfast with the chairman at the time of the murder. So how could I have killed her and carried her to her room?{PAGE}"
           "{FB 00}(…That's true. He has an alibi. Where? Where did my deduction go wrong? Damn! All the information points to my deduction… but something is still missing…){PAGE}"
           "{FB 2B}…What a nuisance.{PAGE}"
           "{FB 17}Oh, what a letdown. I thought I'd get to hear an interesting story.",
'0B:4385': "{FC 06}{FB 00}…Sakai was arrested by the police at the next station. It was later revealed that he was a member of an international crime organization. To apologize to Takashi, the chairman lent him a big theater to stage the \"Romeo and Juliet\" he was directing… And Junko, who should have played Juliet, watched over Takashi's play from inside a photograph…",
'0B:4464': "{FB 00}…I really messed up this time. To prove a crime, solving the trick matters, but so do motives and alibis… You thought about the case in various ways along the way, right? Think back on that carefully. Then the real culprit should come into view. Don't let this get you down. Try again as many times as you like. Even a great detective gets nowhere if he gives up.",
'0B:455A': "{FB 00}…On Uncle's word, the police were waiting at the next station. The suspect was arrested on the deduction of the great detective Kogoro Mouri, but was soon released for lack of evidence… Damn! If only I'd been more careful… The case went unsolved.",
'0B:460C': "{FB 00}…This is basic stuff, but to prove a crime you need a few things. First, solve the trick and break the suspects' alibis. What they point to is the real culprit. Also, to solve a case there are some pieces of evidence you must get. But no culprit leaves evidence lying around forever, so be careful.",
'0B:46E3': "{FB 00}…It's frustrating, but I couldn't break Sakai's alibi. It's probably useless to check now how he carried the body… Hm? Now…? That's it! Shouldn't I have checked that around the time of the murder? How he carried the body… That bastard… I'll break his alibi for sure. Just you wait…",
'0B:4798': "{FB 00}…It's frustrating, but Sakai's alibi was perfect. But wait a minute… Didn't he let something odd slip earlier? …He left his seat once…? What for? Damn! Shouldn't I have gone to Sakai's room then? …That bastard… I'll break his alibi for sure…! Just you wait!",
'0B:4851': "{FB 00}…It's frustrating, but Sakai's alibi is perfect. But there's no such thing as a perfect crime… The problem is that announcement. It's the decisive proof Sakai was there… Isn't there a way to make an announcement without being there? Why am I so fixated on Sakai? A hunch. Don't get me wrong, a hunch is a real talent. In other words, something might have been going on while the announcement was playing.",
# --- case B ending, accusation scene and failures ---
'0B:495D': "{FC 0C}{FB 00}The two were arrested by the police at the next station… But since the actress Kyoko Hikari was said to have no idea she'd been used to build an alibi for her real sister and the main culprit, Michiru Kodama, she was soon released and made a comeback in show business…{PAGE}"
           "Even after leaving the Japanesque, no one on that train ever spoke of the fact that the case was really the revenge drama of the Hikari and Kodama sisters…",
'0B:4A5B': "{FB 03}…In other words, you went to the scene through some hidden passage in the train and committed the crime! This way you could build an alibi no matter where you were!{PAGE}"
           "{FB 17}Hohoho! How amusing, Mr. Mouri. But do you have any proof that I'm connected to this train? And where exactly is this hidden passage?{PAGE}"
           "{FB 2B}…Mr. Mouri, I'm the chief designer of this train, and there is no hidden passage anywhere…{PAGE}"
           "{FB 00}… (What? There isn't one? Then how on earth…?)",
'0B:4B9B': "{FB 03}…In other words, you went to the scene through some hidden passage in the train and committed the crime! This way you could build an alibi no matter where you were!{PAGE}"
           "{FB 1A}…{PAGE}"
           "{FB 2B}…Mr. Mouri, I'm the chief designer of this train, and there is no hidden passage anywhere…{PAGE}"
           "{FB 00}… (What? There isn't one? Then how on earth…?)",
'0B:4C7C': "{FB 17}You live up to your reputation as a great detective, Mr. Mouri. A wonderful deduction. But do you have any proof that Kodama and I switched places? Without it, your deduction is nothing but an armchair theory.{PAGE}"
           "{FB 1A}……{PAGE}"
           "{FB 00}(…Proof? That they switched places…?){PAGE}"
           "{FB 17}Well, Mr. Mouri?{PAGE}"
           "{FB 00}(…Damn, she's right! There's no proof. But… why did Ms. Kodama's face change color like that…?)",
'0B:4D7B': "{FB 17}…Thank you.{PAGE}"
           "{FB 03}…But there's just one thing I don't understand. Why did you do this…?{PAGE}"
           "{FB 1A}…{PAGE}"
           "{FB 17}…Never mind. Now we're no different from that Kosaka, that's all…{PAGE}"
           "{FB 00}…?",
'0B:4DF7': "{FB 00}…Haha, I really messed up… My reasoning was a mess. If they used a hidden passage, I should find proof of it before accusing anyone. But Mr. Sakai said there's no such thing… So there must be another way to commit the crime at the same time, right?",
'0B:4E9C': "{FB 00}…They definitely switched places. But it's also true there's no proof to settle it… Wait. The way Ms. Kodama's face changed… Maybe she left something behind that gives her away…? Then it must be somewhere. Finding it is the key to solving this case.",
'0B:4F64': "{FB 00}…What an unsatisfying ending… If you don't know why they did it, you're bound to feel like this… Wait. There must be a reason the chairman was killed. So shouldn't I have talked to someone who knew him well? Damn… If only I'd asked, I wouldn't feel this way… I can't forget the sad faces of those two…!",
# --- case C ending and failures ---
'0B:5072': "{FB 00}Saeki and Dr. Nakao were arrested by the police at the next station. Ms. Yamate was with them, but since she didn't help with the murder, Inspector Megure said her sentence would be very light.{PAGE}"
           "Still, this case left me unable to understand a woman's heart. Just like two cocktails that differ only in what's inside…{W}",
'0B:5125': "{FB 00}(…Proof? He may be right. After all, he was in his room the whole time after leaving the bar…){PAGE}"
           "{FB 20}What's wrong? Have you gathered your thoughts?{PAGE}"
           "{FB 00}……{PAGE}"
           "{FB 20}…This is plain defamation. What do you intend to do about it?",
'0B:51BA': "{FB 00}(…? He certainly has an alibi…){PAGE}"
           "{FB 20}What's wrong? Let's hear the rest of your deduction.{PAGE}"
           "{FB 00}……{PAGE}"
           "{FB 20}Hahaha! You can't put your thoughts together, because I'm not the culprit.{PAGE}"
           "{FB 00}(…Damn!){PAGE}"
           "{FB 23}……",
'0B:524C': "{FB 20}Wh-what grounds do you have for such nonsense…? An act? Covering? Her, for me? There's no proof she did anything like that!{PAGE}"
           "{FB 23}…{PAGE}"
           "{FB 00}(…There's no proof. But the look on Ms. Yamate's face…){PAGE}"
           "{FB 20}Ha! What a joke. Do detectives these days frame people with such flimsy reasoning? …Either way, without proof there's nothing to talk about!{PAGE}"
           "{FB 00}……",
'0B:5336': "{FB 00}…I've mostly figured out the trick. But there's no proof it was him… If only someone had seen Saeki somewhere after he supposedly left the bar… Anyway, I need to go around asking everyone.",
'0B:53BE': "{FB 00}…Saeki has a perfect alibi. But isn't it strange? His alibi is too perfect… This is my hunch, but an alibi like that is surprisingly easy to make, and to break. Say, with an accomplice close at hand…",
'0B:5455': "{FB 00}…There's almost certainly something between those two. Did you see Ms. Yamate's face? …The problem is there's no proof to back it up… They work together, right? Maybe it's worth focusing on that.",
# --- detective ranks ---
'0B:54EE': "{FB 00}…Your deductive powers are… about the same as my dad's…{PAGE}"
           "…It's frustrating, but that's amazing…{PAGE}"
           "But I'd figured out the mystery too, you know.{PAGE}"
           "{FB 31}…Quite the confidence.{PAGE}"
           "{FB 00}……",
'0B:5562': "{FB 00}Phew, the case is solved.{PAGE}"
           "In other words, your deductive powers are about the same as mine.{PAGE}"
           "But don't forget there's always someone better.",
'0B:55B5': "{FB 00}Phew, the case is solved.{PAGE}"
           "Your deductive powers are… about the same as Hattori's.{PAGE}"
           "Hey, hey, I can't let my guard down either.",
'0B:5600': "{FB 00}Your deductive powers are… What? About the same as Uncle's?!{PAGE}"
           "…Don't let this get you down. Try again as many times as you like!",
'0B:5642': "{FB 00}…That took forever. At this rate you're no better than Ayumi and the others.{PAGE}"
           "{FB 08}What are you doing, Conan?{PAGE}"
           "{FB 00}Sigh…",
'0B:568A': "{FC 13}{FB 00}The case is solved…{PAGE}"
           "Hm? …Wait a minute. There's still something written on the safe memo I found in this VIP room. What's this…? This six-letter sequence… I see! It's that thing I saw during the case I solved at the underground amusement park? …Let's give it a little thought.",
'0B:5730': "{FB 00}…Nothing's happening. Oh well. The case is solved.",
# --- opening and tutorial ---
'0B:5754': "{FB 00}Hey there! Long time no see.{PAGE}"
           "That last case was a real mess. Who'd think it'd happen in a new underground amusement park…{PAGE}"
           "So, in case that happens again, I'll teach you the basics of detective work. Listen up!",
'0B:57DF': "{FB 00}First, the column on the left holds the evidence and information I've found.",
'0B:580E': "Once you've gathered some, combine them and start deducing!{PAGE}"
           "Choose the items you want to think about…",
'0B:584B': "{FB 00}and move them to the right.",
'0B:5856': "You need at least three items to make a deduction. If not, gather more evidence.{PAGE}"
           "{FB 00}As soon as you've moved them, the result of the deduction appears.{PAGE}",
'0B:58C0': "{FB 00}…But be careful. If you make a wrong deduction here, the story won't move forward.{PAGE}"
           "When that happens, try building your deduction again.{PAGE}"
           "If your deduction is right, you'll surely make a new discovery or hear a new story.{PAGE}"
           "See? Easy, right?{PAGE}",
# --- case B accusation scene ---
'0B:59CF': "{FB 15}Mr. Mouri! Is it true you know who really killed Grandfather and Dr. Nakao?!{PAGE}"
           "{FB 20}However you look at it, I thought this case was closed with Dr. Nakao's suicide…{PAGE}"
           "{FB 17}What's the harm? To hear a brilliant deduction from \"Sleeping Kogoro\" in person… How wonderful. Come, tell us quickly, Mr. Mouri.{PAGE}"
           "{FB 0C}Huh? I thought Ms. Hikari had something to tell everyone…{PAGE}"
           "{FB 04}(I put Uncle to sleep with my wristwatch tranquilizer gun…){W}",
'0B:5AD9': "{FB 0F}Ahem, ahem… I've worked out who really committed these two murders…{PAGE}"
           "{FB 2C}So those two didn't kill themselves, they were murdered?!{PAGE}"
           "{FB 24}You don't mean the culprit is among us…{PAGE}"
           "{FB 03}Exactly… The person who killed Chairman Kosaka and Dr. Nakao and made it look like suicide is… you, Kyoko Hikari!!{PAGE}"
           "{FB 19}Me, the culprit…? Hohoho!! How amusing, Mr. Mouri. I'd love to hear how I killed Chairman Kosaka and Dr. Nakao.{PAGE}"
           "First of all, when the chairman was killed I was in the bar with Mr. Sakai and the others, and when Dr. Nakao died I was in the dining car, wasn't I?{PAGE}"
           "{FB 03}Yes… You always had a perfect alibi… But that all-too-perfect alibi was created, no, performed, with a truly brilliant trick…!{W}",
'0B:5CBD': "{FB 03}But you couldn't have done this alone, Ms. Hikari… Your understudy was always playing your double… And that understudy is you, Ms. Kodama!{PAGE}"
           "{FB 1B}What?! I-I was Ms. Hikari's double…?!{PAGE}"
           "{FB 23}Mr. Mouri, that's impossible… Ms. Kodama and Ms. Hikari look nothing alike.{W}",
'0B:5D80': "{FB 03}Yes… Ms. Hikari is glamorous, beautiful and wears heavy makeup… Ms. Kodama, on the other hand, is plain, shy and leaves little impression… They probably did that on purpose, to make every passenger on the Japanesque think so… But what if Ms. Kodama wore the same makeup as Ms. Hikari, put on a wig and a dress… Everyone, please imagine it.{PAGE}"
           "{FB 20}Hm?…… {FB 21}Ah!!{PAGE}"
           "{FB 26}What? {FB 27}……My!!{PAGE}"
           "{FB 15}What?…… Th-that can't be!!{PAGE}"
           "{FB 03}…That's right. Ms. Hikari and Ms. Kodama are actually twin sisters.{PAGE}"
           "First, I had doubts about how Chairman Kosaka killed himself… If he wanted to die, that room had a sharp saber for a weapon and plenty of sleeping pills for poison.{PAGE}"
           "{FC 07}…So why did the chairman take down that huge chandelier, wrap the rope once around the curtain rail, pass it over the chandelier hook and hang himself… It occurred to me that maybe it wasn't suicide, and the person who killed him was determined to make him hang…{PAGE}"
           "{FC 00}Ms. Hikari, at the dinner on the night the chairman was killed, you had already switched places with Ms. Kodama…{PAGE}"
           "Between 10:45 and 11, when you were said to be in the chairman's room, Ms. Kodama hid in her own room while you went to the chairman's room as Kyoko Hikari…{PAGE}"
           "There, you seduced the chairman, asked to see his jewels so he'd open the safe, and when Dr. Nakao came, you hid in the bathroom, saying you didn't want to be seen… And a faint trace of your perfume was left in the bathroom… However, {FC 0A}that day Ms. Kodama wore a perfume called Byzance, while Ms. Hikari wore one called Byzantine, which is very similar to Byzance… That was the one and only difference between you two! You thought you'd prepared perfectly, but the two perfumes are so alike that the one who mixed them up was probably Ms. Kodama, who doesn't usually wear perfume…{PAGE}"
           "{FC 07}Then Ms. Hikari made the chairman take sleeping pills, and once he was asleep, wrapped the rope around his neck, ran it through the chandelier hook, passed it over the curtain rail and hoisted his body up! For a woman to lift the chairman's body, the only way is to use leverage…{PAGE}"
           "{FC 00}",
'0B:62CD': "{FB 03}Then, with the fishing line and needle trick, you made the room a locked room, removed your makeup, became Ms. Kodama again and went back to your room…{PAGE}"
           "And leaving the line and needle so carelessly in the corridor trash can… You probably left them where they'd be seen on purpose, hoping we'd eventually notice the hidden meaning of this case…{W}",
'0B:6389': "{FC 08}{FB 03}Next, the ash scattered on the carpet contained fresh gunpowder, and the chairman's safe was hidden in the direction the ash pointed… And the coded memo inside that safe described how to open the hidden door in the infirmary… However you look at it, someone left a message wanting the secret of the hidden door solved… In fact, it was you who told Conan how to open the safe, wasn't it, Ms. Hikari…?{PAGE}"
           "{FC 00}And while we were working out the coded memo, Ms. Hikari and Ms. Kodama went to the infirmary together. There, Ms. Kodama disguised herself as Ms. Hikari and went to the dining car.{PAGE}"
           "Ms. Hikari, disguised as Ms. Kodama, called Dr. Nakao's cell phone and lured him out, saying she'd be waiting inside this hidden door… When he came running, she shot him dead inside the hidden room and went straight back to bed… That's why the scent of Byzantine was left on the infirmary bed… The perfume Ms. Yamate and Keiko wore last night was Byzance… In other words, the one who was here was the real Ms. Hikari.{PAGE}"
           "Now, as for \"Ms. Hikari\": while talking with Ms. Yamate and the others, she left her seat once, saying she'd check on Ms. Kodama… Then she quickly removed her makeup in the restroom, changed her dress and pretended to be throwing up in the washroom next door… Then she disguised herself as Ms. Hikari again in the restroom and went back to the dining car… Such a quick change is impossible for ordinary people… But Ms. Hikari is a professional actress. On stage there are quick changes, when makeup and costume must be changed in just a few minutes… She must have made Ms. Kodama practice quick changes once she came up with this plan…{W}",
'0B:6776': "{FB 03}But there was just one pitfall in that quick change…! Hey, Conan, the photo!{W}",
'0B:67AA': "{FB 00}Okay! This one, right?{PAGE}"
           "{FC 09}{FB 1A}That's definitely me in it. But where in this photo is the proof that it's me in disguise?{FC 00}",
'0B:6805': "{FC 09}{FB 03}Look closely… at your legs sticking out from under the curtain… Do you always wear such pretty black lace stockings?{PAGE}"
           "{FB 1A}……!! Th-that's…!{PAGE}"
           "{FC 00}{FB 17}…That's enough, Michiru. It's all right…{PAGE}"
           "{FB 1A}S-sister…{W}",
'0B:68A1': "{FB 03}How did you find out about the arms smuggling?{PAGE}"
           "{FB 17}I found out by chance while digging into Kosaka's crimes… Nakao was originally a corporate spy for the Kosaka Group, and it was Nakao who leaked my father's scandal to the press… When I heard the great detective Kogoro Mouri was on the Japanesque, I thought you'd surely see through the smuggling, so I left that gunpowder message and the coded memo…{PAGE}"
           "…But there's one thing even the great detective got wrong.{PAGE}"
           "{FB 03}What…?{PAGE}"
           "{FB 17}The real Kyoko Hikari isn't me. It's her.{PAGE}"
           "{FB 03}Wh… what?!{PAGE}"
           "{FB 05}…You mean the Ms. Hikari we always see on TV is…?!{PAGE}"
           "{FB 17}So the one who did the quick change in the washroom when Nakao was killed was the real actress Kyoko Hikari.{PAGE}"
           "{FB 1A}My sister said… only she should get blood on her hands… If the crime came out, at the trial she'd say she tricked me into a disguise game to tease everyone… so I could keep being an actress…{PAGE}"
           "{FB 17}…Don't say more than you need to, silly…{W}",
'0B:6B24': "{FB 03}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Ms. Yamate!!{PAGE}"
           "{FB 23}Me, the culprit…?! Don't be ridiculous! Me, kill those two? What would I gain from it? Where's your proof, anyway?!{PAGE}"
           + PROOF +
           "{FB 23}Fine, investigate all you like. I'll be contacting my lawyer right away.{W}",
'0B:6C4B': "{FB 03}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Mr. Saeki!!{PAGE}"
           "{FB 20}Me, the culprit…? Don't be ridiculous!! What would I gain by killing those two?! Where's your proof that I'm the culprit, anyway?!{PAGE}"
           + PROOF +
           "{FB 20}This is absurd. An investigation will clear it up right away. I'll contact my lawyer at once.{W}",
'0B:6D7C': "{FB 03}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Junko!!{PAGE}"
           "{FB 15}What?! Are you saying I killed Grandfather and the doctor?! That's cruel… That's too much!{PAGE}"
           "{FB 12}That's right! What proof do you have to say such a thing?!{PAGE}"
           + PROOF +
           "{FB 12}Fine. If we talk to the police, they'll see right away… that you're not the great detective everyone says you are.{W}",
'0B:6EBE': "{FB 03}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Takashi!!{PAGE}"
           "{FB 12}What?! Y-you're saying I killed them?! That's crazy!! What proof do you have for that?!{PAGE}"
           + PROOF +
           "{FB 12}You suspect me because I'm the son of the president of the chairman's rival company… Fine. An investigation will show the truth. I won't run or hide.{W}",
'0B:6FF9': "{FB 03}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Mr. Sakai!!{PAGE}"
           "{FB 2B}I killed those two…? Nonsense!! What proof do you have for such drivel?!{PAGE}"
           "{FB 03}The proof… isn't complete yet. But once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 2B}Interesting. Let them investigate. And if no proof turns up, I'll make sure you never work as a detective again.{W}",
'0B:710F': "{FB 03}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Keiko!!{PAGE}"
           "{FB 27}M-me, the culprit…?! Mr. Mouri, have you lost your mind? Do you have any proof that I killed the chairman and my husband?{PAGE}"
           + PROOF +
           "{FB 26}Very well. My husband and I have many acquaintances in the police. You'll regret this, I'm sure.{W}",
'0B:7240': "{FB 0F}Exactly… The person who killed the chairman and Dr. Nakao and made it look like suicide is… you, Ms. Kodama!!{PAGE}"
           "{FB 1B}What?! Me, kill those two? That's… That's impossible!!{PAGE}"
           "{FB 17}She's right, Mr. Mouri. This must be some kind of joke. When the chairman was killed, she was in our room on the phone with my agency. When the doctor died, she was in the infirmary, but she left it once to go to the washroom, so she couldn't have had time to kill him.{PAGE}"
           "{FB 03}Yes… Ms. Kodama has an alibi… But that alibi was created, no, performed, with a truly brilliant trick…!{PAGE}"
           "Certainly you couldn't have done this alone, Ms. Kodama… But you were always perfectly playing someone's double… The person who is the real star and the culprit of these two murders is… you, Kyoko Hikari!!{PAGE}"
           "{FB 17}Kodama played my double? Hohoho! Mr. Mouri, you really are a man of humor. Do you think she could stand in for me?{PAGE}"
           "{FB 23}Mr. Mouri, even so…{W}",
# --- first evening (common) ---
'0B:752D': "{FB 05}You have to listen to the introductions properly.",
'0B:7545': "{FB 00}(Ran's room and mine is room 3.){PAGE}"
           "{FB 07}What a lovely room. I'd love to go on my honeymoon on a luxury train like this.{PAGE}"
           "{FB 02}(Hey, hey… Don't jump that far all of a sudden…) (It's bad enough that Hattori and those guys are here…){PAGE}"
           "{FB 05}{F9 14 01 03}Hm? Conan, what's wrong? Your face is red.{PAGE}"
           "{FB 02}N-no, it's nothing… Oh, it's Uncle.",
'0B:7618': "{FB 0D}{F9 14 01 00}Hey, Ran, do something about those brats. They're so noisy I can't stand it.{PAGE}"
           "{FB 05}It can't be helped. Your room just happens to be next to theirs.",
'0B:766E': "{FB 09}Hey, Conan, let's go to the dining car together!{PAGE}"
           "{FB 00}The dining car?{PAGE}"
           "{FB 05}Oh, there's a message card here.{PAGE}"
           "{FB 00}The message was from the chairman of the railway company that owns this luxury train.{PAGE}"
           "{FB 1F}A dinner party will be held in the dining car tonight from 7 p.m. Everyone, please attend.{PAGE}"
           "{FB 00}That's what it said.",
'0B:7725': "{FB 0B}I bet there'll be tons of amazing food!",
'0B:7743': "{FB 11}We'll also find out who else is riding this train.{PAGE}"
           "{FB 0C}These guys won't shut up in the room… Let's go already, Ran.{PAGE}"
           "{FB 07}Okay. Shall we go, Conan?",
'0B:77A4': "{FB 1F}Nice to meet you all. I am the chairman, Takeshi Kosaka. You are the guests I have invited to the memorable test run of the Japanesque. Among you, our special guest is the famous great detective, Mr. Kogoro Mouri!{PAGE}"
           "{FB 0E}Hahaha, oh, no, no, I'm not that great…{PAGE}"
           "{FB 02}(Oh, no, no, I'm not that great…){PAGE}"
           "{FB 05}(…Why is Conan blushing too?){PAGE}"
           "{FB 1F}This train uses the latest railway technology, so it hardly shakes at all. Also, our chief designer Sakai,{PAGE}"
           "our physician Nakao,{PAGE}"
           "and my granddaughter Junko could not attend for various reasons. Please say hello to them later. Now, let's have the people Mr. Mouri names introduce themselves.{F9 00}{F9 01 00 03}{F9 01 01 0A}{F9 07 FF}",
'0B:793F': "{FC 01}{FB 0B}Hey, Conan! Let's all go explore the Japanesque!{PAGE}"
           "{FB 09}There seem to be lots of rooms besides this dining car.{PAGE}"
           "{FB 11}It's educational, after all.{PAGE}"
           "{FB 02}Won't we get scolded by your uncle… (It's your bedtime, you know.){PAGE}"
           "{FB 0A}What? Conan, are you scared of getting scolded?{PAGE}"
           "{FB 02}N-no, I'll come too. (Oh well, babysitting duty.){PAGE}"
           "{FB 0B}All right! Japanesque exploration team, move out!{FC 00}",
'0B:7A35': "{FC 01}{FB 0A}{F9 14 00 03}Hey, Conan! Let's all go explore the Japanesque!{PAGE}"
           "{FB 08}There seem to be lots of rooms besides this dining car.{PAGE}"
           "{FB 10}It's educational, after all.{PAGE}"
           "{FB 00}Sorry, but Ran told me to go back to my room… (I didn't come all this way to babysit you guys.){PAGE}"
           "{FB 0A}Aw, boring!{PAGE}"
           "{FB 08}If Ran told you to, it can't be helped.{PAGE}"
           "{FB 10}Tomorrow we'll tell you all about our adventure!{FC 00}",
'0B:7B3A': "{FB 00}Well, well… Now I can take my time looking around the Japanesque.{F9 06}",
'0B:7B6B': "{FB 0D}What are you doing? Let's go already.",
'0B:7B7F': "{FB 00}Junko shouldn't have been in there.",
'0B:7B98': "{FB 00}Huh? It's locked.",
'0B:7BA8': "{FB 00}…Something feels off.",
'0B:7BBD': "{FB 00}No time for that.",
'0B:7BCB': "{FB 00}The \"VIP Room\" is locked.{F9 0C 10}",
'0B:7BE6': "{FB 00}Uh-oh… Uncle's there.",
'0B:7BF9': "{FC 05}{FB 00}…Hm? I didn't notice before, but the plastic sheet has a company name on it: \"Saito Electric\"… What could that be?{F9 15 02 04}{F9 0D 1E}{FC 00}",
'0B:7C4E': "{FB 00}What is Saito Electric?{PAGE}"
           "Isn't there anyone who knows…?",
'0B:7C76': "{FB 00}And that place is…",
'0B:7C87': "{FB 00}…Not yet. Something still bugs me.{PAGE}"
           "A place where there might be evidence…{PAGE}"
           "…Honestly, what was I thinking…{PAGE}"
           "There's still a place I haven't checked, right? No, before that, let's sort out the case once more.",
# --- room names ---
'0B:7CFE': room("\"Dining Car\""),
'0B:7D12': room("\"VIP Room\""),
'0B:7D25': room("\"Bar\""),
'0B:7D34': room("\"Library\""),
'0B:7D46': room("\"Kitchen\""),
'0B:7D59': room("\"Casino\""),
'0B:7D69': room("\"Infirmary\""),
'0B:7D7A': "{FB 00}The \"Conductor's Room\" is locked.",
'0B:7D93': room("kids' room"),
'0B:7DA6': room("Uncle's room"),
'0B:7DB9': room("room Ran and I share"),
'0B:7DCC': room("room of Junko and Takashi"),
'0B:7DE7': room("room of Mr. Sakai"),
'0B:7DFA': room("room of Ms. Hikari and Ms. Kodama"),
'0B:7E14': room("room of Ms. Yamate and Mr. Saeki"),
'0B:7E2E': room("room of Hattori and Haibara"),
'0B:7E46': room("room of Dr. Nakao and Keiko"),
# --- examine messages ---
'0B:7E60': "{FB 00}? This is… It looks like a door, but…",
'0B:7E77': "{FB 00}There doesn't seem to be any evidence here for now.",
'0B:7E8F': "{FB 00}Wh-what's this?! …If Ran caught me reading this, I'd be in trouble… Better put it away.",
'0B:7EC3': "{FB 00}…Someday I'd like to dance in a place like this too… Nah.",
'0B:7EE9': "{FB 00}Hmm, it'd feel great to get in one of these…",
'0B:7F08': "{FB 00}…What's this painting? The chairman's taste?",
'0B:7F23': "{FB 00}This saber really looks sharp…",
'0B:7F3A': "{FB 00}…There are glasses in here. Cocktail glasses, huh…",
'0B:7F58': "{FB 00}…What are they making? …Oh well.",
'0B:7F74': "{FB 00}…Everything Uncle likes is here…",
}

if __name__ == '__main__':
    write_bank(0x0B, TL)
