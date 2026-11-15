#!/usr/bin/env python3
"""Bank 09: case C accusation scene (message table 09:5B16). Run to regenerate translation/b09.txt."""
from tl_tool import write_bank

PROOF = ("{FB 03}The proof… isn't complete yet. But once the police look into it at the station, "
         "it'll be clear right away.{PAGE}")

TL = {
'09:5B38': "{FB 1D}Ah! I've been waiting, Mr. Mouri. I hear you'll tell us the truth about this case.{PAGE}"
           "{FB 17}To hear a brilliant deduction from \"Sleeping Kogoro\" in person… It's the best! Tell us quickly.{PAGE}"
           "{FB 0C}Huh? What do you mean…{PAGE}"
           "{FB 04}(I put Uncle to sleep with my wristwatch tranquilizer gun…){PAGE}"
           "{FB 0F}(and the rest with this voice changer…){PAGE}"
           "{FB 03}Heh heh heh… Sorry to keep you waiting, everyone. Now I'll tell you the truth about this case.{PAGE}"
           "{FC 0D}Last night in the bar, Dr. Nakao's wife Keiko suddenly took potassium cyanide and died… But this was not suicide!!{PAGE}"
           "{FC 00}{FB 1D}Wh-what?!{PAGE}"
           "{FB 2B}Nonsense! Then you're saying his wife was murdered?!{PAGE}"
           "{FB 17}I knew it! Mr. Mouri, tell us quickly! Who is the culprit?!{W}",
'09:5CDB': "{FB 03}The culprit… is in this dining car. The culprit is… Mr. Saeki! You!{PAGE}"
           "{FB 20}…Hey, hey, don't be ridiculous. On what grounds would the great detective Kogoro Mouri say such a thing…!{PAGE}"
           "{FB 03}However, this crime was not yours alone…{PAGE}"
           "{FB 17}So there's an accomplice!{PAGE}"
           "{FB 1A}Is the accomplice here too?{PAGE}"
           "{FB 03}Good question… Unfortunately, the accomplice isn't among us.{PAGE}"
           "{FB 17}Then the accomplice is someone from outside?{PAGE}"
           "{FB 03}No… The accomplice is now in eternal sleep in the infirmary.{PAGE}"
           "{FB 28}…Then it was suicide after all…?{PAGE}"
           "{FB 03}No, it wasn't. The culprits never meant to kill Keiko… Keiko drank the poisoned cocktail by mistake… Dr. Nakao, the glass of potassium cyanide was really meant for you…!{PAGE}"
           "{FB 28}Keiko was trying to kill me?!{PAGE}"
           "{FB 20}Heh… Hahaha!! You're saying the doctor's wife and I were accomplices trying to kill him? Interesting, Mr. Mouri. Let's hear your deduction!{W}",
'09:5F28': "{FB 03}First, I began to doubt that his wife killed herself when I saw that note.{PAGE}"
           "{FC 04}Mr. Saeki said she killed herself because of their relationship… But in that case, the note would normally apologize first to her husband, Dr. Nakao.{PAGE}"
           "Yet the note said \"to all of you whom I have troubled…\"{PAGE}"
           "{FC 05}After that, a large stock of weapons and ammunition was found behind the secret hidden door in the casino.{PAGE}"
           "{FC 00}The note showing where they were was found by Conan and the others in Dr. Nakao's jacket pocket. But Dr. Nakao said it was his wife Keiko who was smuggling. Then it would fit the content of the note…{PAGE}"
           "But that's a lie. I asked Hattori to \"tell Dr. Nakao that guns were found, but don't say they were in the casino\". Yet the doctor himself let slip that the guns were found in the casino, didn't he?!!{PAGE}"
           "That means the note was written to a script: the person smuggling weapons felt guilty about it and killed himself…{PAGE}"
           "In other words, Dr. Nakao, it was written as if you had written it!{PAGE}"
           "Second, his wife always carried an expensive fountain pen, and wrote so well that she taught calligraphy. Yet the note was written on a word processor.{PAGE}"
           "{FC 04}And at the very bottom of the note, the space is narrow and unbalanced, as if someone had cut it off.{PAGE}"
           "What does one usually write at the very end of a letter?{PAGE}"
           "{FB 17}…A signature! Your own name!{PAGE}"
           "{FB 03}Exactly… The note probably had Mr. Nakao's name written at the end at first… And it was surely kept not in his wife's handbag, but in Dr. Nakao's luggage…{PAGE}"
           "Someone learned the murder plan had failed, hurriedly cut off the signature and moved the note.{PAGE}"
           "{FC 00}{FB 20}Hmph! And who could have done that? I don't know about the others, but I was in my room then! The president, Yamate… she can vouch for me…!{PAGE}"
           "{FB 23}Yes… Mr. Mouri, he's telling the truth.{PAGE}"
           "{FB 03}Mr. Saeki… we'll talk about that alibi later.{PAGE}"
           "{FC 0E}The second mystery is the ten cocktail glasses left at the scene.{PAGE}"
           "When his wife collapsed, there were nine people in the bar in all. Yet there were ten glasses at the scene…{PAGE}"
           "{FB 20}Heh… I told Ms. Hikari about that last night. The tenth glass is mine. I left the bar just as his wife and the doctor came in.{PAGE}"
           "{FC 00}{FB 03}Yes, that's true… But in fact there should have been eleven glasses at the scene. The eleventh glass, used for the murder trick!!{PAGE}"
           "The time his wife is estimated to have swallowed the poison capsule is twenty minutes before her death… right before she came to the bar. But that was judged from how far the capsule had dissolved… What if the capsule had already dissolved before she drank it?{PAGE}"
           "When Dr. Nakao and his wife came to the bar, Mr. Saeki got up, pretending to give the doctor his seat. Then, noticing that his wife had left her glass on the table, you handed her a glass.{PAGE}"
           "To hide the time of the crime, you had probably put the capsule in your own glass before they came to the bar, and let it start dissolving… The glass you handed her was that poisoned glass. Then you hid the glass she gave you and carried it out of the bar.{PAGE}"
           "After that, pretending to talk to me, his wife swapped the poisoned glass for an empty glass she had hidden in advance, and hid the poisoned glass under the counter…{PAGE}"
           "Then, pretending she had finished her glass, she ordered a refill and had the bartender put the empty glass away.{PAGE}"
           "The cocktail she ordered then is called a Polar Star. It differs from Dr. Nakao's favorite cocktail, the Southern Cross, only in what's inside… an olive or a pearl onion. The bar was very dark, so it's hard to tell the two apart at a glance.{PAGE}"
           "After that, she took the doctor's cocktail away, saying he was drinking too much. That's when the second swap took place.{PAGE}"
           "But this time she didn't swap the glasses… She swapped only the olive and the pearl onion inside the cocktails!{PAGE}"
           "Why? Because next she had to swap the Polar Star, which now held an olive, with the hidden poisoned Southern Cross. To make the doctor drink the poisoned glass, she had to make it look as if he'd picked up the wrong glass.{PAGE}"
           "But then an unexpected accident happened. Genta fell and stained her kimono, so she went to the restroom. Meanwhile, the doctor took the wrong glass on his own… her poisoned Southern Cross…!{PAGE}"
           "Back from the restroom, not knowing the doctor already had the poisoned glass, she said, as planned, that he'd taken the wrong glass, and took her own glass back… Her job done, she relaxed and drank it in one go… the poisoned Southern Cross she herself had swapped…!{PAGE}"
           "That's the only explanation for a pearl onion in the glass of the doctor, who drank nothing but Southern Crosses all evening. And by then, the eleventh glass used in the trick had been carried out by Mr. Saeki, leaving ten glasses at the scene.{PAGE}"
           "{FB 20}Ahahaha!! What an amusing trick. If only you had proof that I did it!{W}",
'09:6B15': "{FB 03}Are you sure, Mr. Saeki? Talking so carelessly… You say you were in your room the whole time after leaving the bar, but right before his wife collapsed, my daughter Ran saw a man in a jacket peeking into the bar from the entrance.{PAGE}"
           "{FB 20}Wh-what…?!{PAGE}"
           "{FB 03}Last night, the only men wearing a jacket that didn't match their pants were Dr. Nakao, you and me!{PAGE}"
           "{FC 0D}When you saw her collapse and realized the plan had failed, {FC 00}you swapped the fake note from the doctor's luggage into her handbag. But you couldn't find the other thing you were looking for, and you must have been quite desperate… The note showing where the guns were hidden!{PAGE}"
           "If things had gone as planned, you wouldn't have had to reveal your relationship with her. After the doctor's death, a note showing where the guns were hidden would be found in his pocket, and people would think that was why he killed himself.{PAGE}"
           "But his wife must have put that note in the doctor's jacket pocket.{PAGE}"
           "When you noticed the note was missing, you had to invent a new reason for her suicide. Since your accomplice was dead, telling some of the truth would draw less suspicion… With that in mind, you confessed your relationship with her yourself.{PAGE}"
           "{FB 20}This is getting more and more interesting. Gun smuggling, coded notes… I have no idea what any of it means. But unless my alibi falls apart, it's all a fairy tale.{W}",
'09:6E74': "{FB 03}Yes… You have a perfect alibi. But what if Ms. Yamate, who vouches for it, is lying to protect you…?!{PAGE}"
           "{FB 23}…!!{PAGE}"
           "{FB 20}Th-that's impossible…! Everyone here has seen many times how much the president hates me!! Why would she protect me?!{PAGE}"
           "{FB 03}What if that's an act to protect you too?{PAGE}"
           "{FB 20}N-nonsense…!!{PAGE}"
           "{FB 23}……{PAGE}"
           "{FB 03}Last night, a horse cuff link was thrown away in the corridor trash can.{PAGE}"
           "{FB 03}Judging by the gift box and wrapping paper thrown away with it, someone bought it as a present for someone.{PAGE}"
           "They're men's cuff links, so the recipient is naturally a man… And the wrapping paper had the shop's address on it: a town in England famous for its racecourse.{PAGE}"
           "Ms. Yamate, you went to England on business the other day, didn't you?{PAGE}"
           "{FB 23}……{W}",
'09:7086': "{FB 03}Mr. Saeki, if you don't mind my asking, when is your birthday?{PAGE}"
           "{FB 20}…Month Y, day Z, 196X.{PAGE}"
           "{FB 03}Oh! Then today is your birthday! Congratulations. In that case, these cuff links must be a birthday present for you. Look, your birthday is engraved on the back…!{PAGE}"
           "And you seem very fond of horse racing. On the calendar in your planner, every G1 race date was marked. Isn't your gambling the reason the company is drowning in debt?{PAGE}"
           "{FB 20}……!!{PAGE}"
           "{FB 23}……{PAGE}"
           "{FB 03}Even though Ran saw Mr. Saeki near the bar at the time, Ms. Yamate lied that he was in his room the whole time… That is the best proof that Ms. Yamate loved Mr. Saeki!{W}",
'09:724A': "{FB 23}Yoichi… Let's stop… We can't run anymore.{PAGE}"
           "{FB 20}Shut up!! No, not yet. The most important evidence hasn't turned up! Where is this eleventh glass you say was used in the cocktail glass trick?!{PAGE}"
           "{FB 03}What a sore loser… Oh, speak of the devil. The evidence seems to have just arrived.{W}",
'09:72FF': "{FB 08}We found it, Conan! The eleventh glass!!{PAGE}"
           "{FB 0A}We even had the cook in the kitchen check the number of glasses!{PAGE}"
           "{FB 10}He says one extra glass was mixed in on the kitchen shelf!{PAGE}"
           "{FB 20}Tch… Dammit!!{PAGE}"
           "{FB 23}Yoichi…{PAGE}"
           "{FB 20}It's your fault! You buried the company in debt! I was going to kill the old man, and when that old hag inherited his fortune, borrow the money and start a new company…!!{PAGE}"
           "{FB 23}…I'm sorry, Yoichi. Mr. Mouri, I'm his accomplice too. Please hand me over to the police with him…{PAGE}"
           "{FB 03}Ms. Yamate… A man like this doesn't deserve a wonderful woman like you. I'm sure you'll soon find a better man. Like the great detective Kogoro Mouri.{W}",
'09:7493': "{FB 03}The culprit is… Ms. Hikari! You!{PAGE}"
           "{FB 17}Heh, I wondered what you'd come up with… Do you have enough proof to brand me the culprit?{PAGE}"
           + PROOF +
           "{FB 17}Some \"Sleeping Kogoro\"! Your reputation must be a sham. Fine, I'll take you on. If that's all you've got, even I can beat you.{W}",
'09:75AA': "{FB 03}The culprit is… Ms. Kodama! You!{PAGE}"
           "{FB 1A}What?! Keiko and I were just acquaintances! Why would I have a reason to kill her? This is too unreasonable!!{PAGE}"
           "{FB 03}Now, calm down… Ms. Kodama, once the police look into it at the station, it'll be clear right away.{PAGE}"
           "{FB 1A}This is far too ridiculous! It was a job I didn't want from the start… The chairman and Dr. Nakao haven't changed a bit since back then…{PAGE}"
           "{FB 17}Be quiet, Kodama! Very well, Mr. Mouri. I'll get her a lawyer. Once we reach the station, deduce whatever you like. You'll regret this, I'm sure.{W}",
'09:7709': "{FB 03}The culprit is… Mr. Chairman! You!{PAGE}"
           "{FB 1D}What?! You're saying I killed my own subordinate's wife?! Don't underestimate me, detective!! I'm the president of a railway company! I have a responsibility to society! I would never commit murder! Detective Mouri! Show me the proof you've found!!{PAGE}"
           + PROOF +
           "{FB 1D}Very well. On my honor, I'll have you banished from society. Be prepared!{W}",
'09:7845': "{FB 03}The culprit is… Mr. Sakai! You!{PAGE}"
           "{FB 2B}I killed Keiko?! Nonsense!! Sure, I know Keiko well. She's Dr. Nakao's wife. But why would I have to kill her? Do you have proof?!{PAGE}"
           + PROOF +
           "{FB 2B}Heh, then do as you like. I'm the design engineer of this train, so I know everything about it. Whatever the police say, I'll beat them.{W}",
'09:7974': "{FB 03}The culprit is… Junko! You!{PAGE}"
           "{FB 15}What?! Me, kill Keiko?!{PAGE}"
           "{FB 12}Mr. Mouri! Junko was with me the whole time! That would make me an accomplice too! Or do you have some proof?!{PAGE}"
           "{FB 1D}That's right, Mouri! Junko couldn't possibly kill anyone.{PAGE}"
           + PROOF +
           "{FB 1D}I see! Then I'll get Junko a lawyer.{PAGE}"
           "{FB 12}Honestly… I don't understand why someone like you is called a great detective!{W}",
'09:7ACA': "{FB 03}The culprit is… Takashi! You!{PAGE}"
           "{FB 12}What?! You're saying I'm the culprit?! Wh-what's your proof for that?!{PAGE}"
           + PROOF +
           "{FB 12}It seems nothing I say will help… I'm disappointed that someone like you would say such nonsense. Come on, Junko, let's go. I can't put up with this man. All the station will reveal is that you're incompetent, Mr. Mouri.{W}",
'09:7BDC': "{FB 03}The culprit is… Dr. Nakao! You!{PAGE}"
           "{FB 29}Wh-what are you saying?! I killed Keiko?! Don't be absurd!!{PAGE}"
           "{FB 03}Doctor, Heiji told me you said it was Keiko who was smuggling weapons. That was a lie, wasn't it?{PAGE}"
           "{FB 28}…!!{PAGE}"
           "{FB 03}When Heiji questioned you, he deliberately didn't say where the guns were found. But I hear you said you knew nothing about the casino's hidden door or the code!{PAGE}"
           "{FB 28}Th-that's…!!{PAGE}"
           "{FB 03}You poisoned your wife to silence her after all, didn't you?!{PAGE}"
           "{FB 28}…I admit I was smuggling weapons. But I absolutely did not kill Keiko!! Because I love her… Only now that she's gone do I feel I know what was truly important… I'm a hopeless fool. Mr. Mouri, I'll take my time thinking it over behind bars.{PAGE}"
           "{FB 03}I see. Understood. I'll leave the rest to the police.{PAGE}"
           "{FB 28}Thank you…{W}",
'09:7E0D': "{FB 03}The culprit is… Ms. Yamate! You!{PAGE}"
           "{FB 23}You're saying I killed Keiko?! …That's a complete misunderstanding, Mr. Mouri. Or do you have some proof?{PAGE}"
           "{FB 03}Ms. Yamate, you must have special feelings for Mr. Saeki. So when you learned about him and Keiko, didn't you kill her out of jealousy?!{PAGE}"
           "{FB 23}…That's right. But he had nothing to do with it. I did it all…{PAGE}"
           "{FB 2D}…Hey, Kudo…{PAGE}"
           "{FB 00}…{W}",
}

if __name__ == '__main__':
    write_bank(0x09, TL)
