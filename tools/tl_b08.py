#!/usr/bin/env python3
"""Bank 08: deduction notebook (results of combining clues). Conan's thoughts, no portrait codes.
Several entries are fragments that the game chains together depending on the chosen clues.
Run to regenerate translation/b08.txt."""
from tl_tool import write_bank

TL = {
# --- case A ---
'08:6B12': "The night before she was killed, Junko suddenly said she wanted to change Romeo and Juliet to The Merchant of Venice.",
'08:6B50': "And she spoke so loudly on purpose that people outside could hear…",
'08:6B76': "And the strange notes left in this script, and the sums that don't add up… What code could this be…",
'08:6BBF': "Were they fighting with Takashi? But judging by this photo, they seem to get along… What does it mean?",
'08:6C08': "…Hm? This hat has Junko's initials on it. It's more natural to think it was a present from Takashi than something she had made herself. So why would a couple like that…",
'08:6C67': "…The night before, Junko seems to have talked with Takashi loudly on purpose, so people outside could hear.",
'08:6C9D': "But judging by the photo, the two got along well… So they don't seem to have been fighting.",
'08:6CDB': "The culprit is someone else. There's no way either of these two would kill the other…!",
'08:6D0C': "A photo of the two of them looking happy…",
'08:6D2E': "…They really make a good couple… Maybe these two should have played Romeo and Juliet…",
'08:6D65': "…The murder scene is inside the hidden door. Junko probably opened the library's hidden door by accident while practicing her lines with the books. The culprit found out, threatened her and silenced her. So as not to drag Takashi into it, Junko left us a dying message to pass on the secret.",
'08:6E33': "This bloody plastic sheet and",
'08:6E44': "the timed crossbow explain the murder trick.",
'08:6E62': "Then the culprit is…",
'08:6E6E': "…Wait. He killed her with the crossbow, then shot her with a gun…?",
'08:6E91': "…Hm? W-wait a minute. A crossbow and ammunition? Hey, what weapon did the culprit actually use?",
'08:6ED1': "And he covered her with this plastic sheet and shot her with a gun… Ha! What an idiot. The weapon is the easiest thing to trace.",
'08:6F22': "…Wait? Hahaha, what was I thinking… You can't kill someone with ammunition alone. And it doesn't explain the blood on this plastic sheet.",
'08:6F72': "…And he killed her with this gun… But wait a minute. Would the culprit do something so easy to trace? And that would mean the culprit is used to handling guns.",
# --- case B ---
'08:6FDB': "…However I think about it, it's strange. Why did the chairman go to the trouble of taking down the chandelier to hang himself?",
'08:701C': "This saber,",
'08:7026': "these sleeping pills…{PAGE}"
           "There were plenty of ways to kill himself…",
'08:704F': "And the unnatural way this rope is tied… First tied to the curtain rail, then run through the chandelier hook. Far too unnatural…",
'08:70A3': "Could this be murder?",
'08:70B0': "The saber on the wall, or these sleeping pills… Either way, why did the chairman kill himself…?",
'08:70E1': "Wait…! Last night, when we were hanging around here, Dr. Nakao was really angry… Something about Ms. Hikari and the chairman… Is it connected to that…?",
'08:7145': "Wait…! What does that receiver off the hook mean…? If it had been left off, anyone would have noticed… I see! Someone was in this room?! …But something still bugs me…",
'08:71CA': "…Didn't Dr. Nakao say something last night? Something about Ms. Hikari and the chairman… And he was really angry when we were hanging around there…",
'08:7222': "And right after that, the chairman's suicide…",
'08:7237': "And the saber on the wall… It really looks like it could kill someone…?",
'08:725C': "The chairman killed himself…",
'08:726C': "And this saber, which really looks like it could kill…",
'08:728B': "But what about these sleeping pills? The chairman died by hanging… You don't mean someone made him take sleeping pills…?",
'08:72DF': "And all the traces left in this room… The sleeping pills, the receiver off the hook… Everything starts to look suspicious. Let's decide on a direction for my thinking…",
'08:7343': "…Am I forgetting something important? What was I thinking about in the first place?",
'08:7378': "…The ashtray message pointing to where the safe is…",
'08:739A': "…This gunpowder",
'08:73A3': "…And this coded note with crosses…?",
'08:73BB': "…Jewels? What are they supposed to point to?",
'08:73DB': "And the train's blueprints. With these, I could learn everything about this train… So a trick using that would be possible too?",
'08:742E': "But I feel like I had something else to think about…",
'08:7454': "And these jewels… What do they point to?",
'08:7474': "Wait a minute… I'm starting to lose track of what I'm thinking about.",
'08:749F': "…Isn't my line of thinking drifting off somewhere? Let's think it over again.",
# --- case C ---
'08:74CE': "The suicide note has a few odd points. First, if his wife killed herself over her relationship with Mr. Saeki, as Dr. Nakao says, the content of the note is a little strange.{PAGE}"
           "But… if, say, his wife had been smuggling guns, the note's content would fit perfectly.{PAGE}"
           "But the one actually smuggling weapons was definitely Dr. Nakao.",
'08:7592': "Another odd point is that the note was written on a word processor. Would someone who carries an expensive fountain pen write an important suicide note on a word processor?",
'08:75EB': "And it bothers me that the space under the last line of the note was unnaturally narrow…{PAGE}"
           "I see! What if someone cut it off to hide something written at the end of this note…?! But there's no proof yet.",
'08:766F': "…The note was in his wife's bag. If it wasn't suicide, someone else must have put it in her bag…",
'08:76C0': "…The handkerchief she had shows no sign of use… So the handkerchief she used when she left the bar was a different one.",
'08:770C': "…But there was something else bothering me…",
'08:7731': "…But at this stage, the thing to focus on is the suicide note…",
'08:775B': "…So if I find that other handkerchief, I might learn something…",
'08:7787': "…Wait? There was another odd point in the content of the note…",
'08:77B7': "…These initials look natural. That makes the layout of the note bother me even more…",
'08:77F1': "The note's lettering… and where it was found… and the handkerchief with initials that seems to be hers… No good! Let's decide on a direction for my thinking.",
'08:784B': "…Surely she didn't hide the note in her bag because its layout looked bad…? And what does this handkerchief mean?",
'08:78A3': "While in the bar, Dr. Nakao kept drinking a cocktail called a Southern Cross, with an olive. Yet when his wife died, her glass was empty, and the doctor's glass had a pearl onion, which goes in the Polar Star his wife should have been drinking.",
'08:7939': "Ayumi says that while the wife was in the restroom, Dr. Nakao once took her glass by mistake. But afterwards she noticed the mistake and took her own glass back.{PAGE}"
           "Before that, she had once taken the doctor's glass away, saying he was drinking too much.",
'08:79D8': "And at the scene, one empty glass was left whose owner is unknown… I see! Maybe this glass was left by Mr. Saeki, who was in the bar at first?",
'08:7A34': "…Except for Uncle's, the glasses all have the same design. Was that decided on purpose?",
'08:7A6D': "…After Dr. Nakao moved to the counter, his wife moved there too… Did that mean something…?",
'08:7AAD': "…Wait. Shouldn't I think about what the doctor did at that moment?",
'08:7ADC': "…Wait. What did those two do after that? Shouldn't I think about that?",
'08:7B04': "…This won't do! I don't know what the two key people did. That's the key to solving the case…!",
'08:7B42': "…Then who could have done it…? If only I knew…",
'08:7B71': "…So if I knew what that meant… But wait? Who am I supposed to ask about that?",
'08:7BA9': "Wait? At that time, only Uncle's glass was different. And the two who sat at the same counter as Uncle… Is there some connection?",
'08:7BFB': "…Let's calm down. For now, what happened to those two matters more than everything around them.",
# --- notebook prompts ---
'08:7C46': "I don't have enough information yet.",
'08:7C56': "Let's gather a little more evidence.",
'08:7C6A': "Right, let's think it over a bit.",
'08:7C7A': "Confirm?\n OK\n Cancel{F7}",
}

if __name__ == '__main__':
    write_bank(0x08, TL)
