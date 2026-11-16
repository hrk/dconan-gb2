#!/usr/bin/env python3
"""Bank 0F: bomb-defusal minigame (hidden case D). 0F:4433 runs on into 0F:4485 (rules, also shown alone on request).
Run to regenerate translation/b0F.txt."""
from tl_tool import write_bank

TL = {
'0F:4433': "{FB 2D}Hold on, Kudo!! This bomb… It's the same as one my old man showed me before!!{PAGE}"
           "{FB 01}What?! Really, Hattori?{PAGE}"
           "{FB 2D}Really!{PAGE}",
'0F:4485': "Listen. This bomb works with buttons.{PAGE}"
           "Ya gotta press the 20 safe buttons.{PAGE}"
           "Which ones they are changes every time, so ya can't know.{PAGE}"
           "Press a safe button and a number shows up.{PAGE}"
           "That number tells ya how many trigger buttons are around that button.{PAGE}"
           "Press 4 trigger buttons and you're done for!{PAGE}"
           "Got it?\n Yes\n No{F7}",
'0F:453D': "{FB 00}Hmm… Which\none next?\n",          # 2 rows + newline, as in the JP
'0F:454F': "{FB 01}Uh-oh!! I got it wrong!!",
'0F:4562': "All right!!\nNailed it…\n",
'0F:4575': "{FB 02}Phew…\nSeems okay.\n",
'0F:4589': "BEEEEEEEP! CONTROL FAILURE. RESUMING COUNTDOWN.{W}",
'0F:45B3': "BEEP BEEP!! LOCK RELEASED. ALL FUNCTIONS HALTED.{W}",
'0F:45D0': "{FB 01}Damn!! I did it again…",
'0F:45E6': "{FB 01}… No more chances left…",
}

if __name__ == '__main__':
    write_bank(0x0F, TL)
