# Conan GB2 (Giwaku no Gouka Ressha) - reverse-engineering notes

Raw notes, same style as the GB1 NOTES.md. Addresses are file offsets unless written bank:addr.
Decisions: fixed-width (12x3) pipeline first, VWF later as a separate step. Names: original JP names, Western
order (Name Surname); honorifics dropped where space requires.

## ROM
- Title `DETECTIVCONAN2`, JP, v1.0. DMG + SGB (0x146=03), no CGB.
- MBC1 (0x147=01), 256 KB (0x148=03), no cart RAM (0x149=00) -> saving is probably by password.
- Base ROM: CRC32 `1DC5C31A`, SHA-1 `125db863bad5d48033d0bf94ed808b2b8d34ca2f`.
- Free space (trailing FF/00 padding per bank, bytes): b0 0, b1 1668, b2 561, b3 4266, b4 162, b5 3652, b6 2910,
  b7 2164, b8 498, b9 220, b10 264, b11 109, b12 268, b13 2304, b14 1706, b15 1662 (~22 KB total).
- Bank 0 free area: 0x0061-0x00FF (159 x FF after the interrupt vectors) -> used for the text redirect hook.

## Text: NOT compressed (unlike GB1)
- Dialogue is stored as plain bytes, message = tokens up to FF. No 128-byte buffer: text is read straight from ROM
  (one finale message, 09:5F28, is 3053 bytes).
- Text pointer: HRAM $FFB7 = bank, $FFB8/$FFB9 = address. Byte fetch routine bank0 0x0F3E.
- Control dispatcher bank0 0x0AC8:
  FF end | FE wait | FD newline (3 rows/page; 4th row auto-waits and clears) | FA clear page | F7 (after choices)
  FB xx portrait (portrait gfx via table 0x0FEA -> decompressor 0x087B -> $D000) | FC xx | F8 xx
  F9 nn [args] = script sub-command, jump table 0x0B55 (29 entries). Arg bytes per nn:
  00:0 01:2 02-06:0 07:1 08:2 09:2 0A:0 0B:1 0C:1 0D:1 0E-10:0 11:2 12:1 13:0 14:2 15:2 16:0 17:2 18:2 19:1 1A:2 1B:0 1C:0
  (08/09/1A always consume 2 even when their condition fails: the 2nd byte is skipped via JP $0F3E.)
- Text box: 12 glyphs x 3 rows (canvas tiles A0-C3; a 13th glyph overwrites the frame). Verified in game.

## Font / character table (chartab2.py)
- Font: uncompressed 2bpp 8x8 tiles, bank2:0x4C40 (file 0x8C40). Glyph g at 0x8C40 + 16*g (loader 0x1476/0x14EF/0x157F).
- Glyphs: 00-09 digits, 0A-23 A-Z, 24 ー 25 ・ 26 ! 27 ( 28 ) 29 ? 2A 、 2B 。 2C space 2D + 2E 『 2F 』 30 . 31 ~ 32 ' 33 "
  34 《 35 》 36 × 37 ○ 38 z 39 s 3A [ 3B ] 3C-3F 人大日入, **40-4F blank (free)**, 50- small kana, あいうえお,
  なにぬねの..., then か-ほ grouped (so voiced codes are contiguous), then katakana in the same order.
- Code -> (glyph, mark) routine bank0 0x0E6F:
  00-13 +AA dakuten | 14-18 +A5 handakuten | 19-57 +30 plain | 58-6B +1B dakuten | 6C-70 +16 handakuten |
  71-BF -78 plain (78='0', 82='A', A4=space, 9D=・, A1=?) | C0-F6 -39 plain.
  Marks are separate tiles on the row ABOVE (88 dakuten, 89 handakuten; 8A/8B = frame-border variants on row 1).
  English must only use plain codes -> no stray marks in dialogue.
- Unused codes in the whole script: 94, A8, B8. B8 is now the REDIRECT code.

## Where messages come from (pointer sources found so far)
- 0x2D13: index < 0x80 -> common table 0B:74C9; index >= 0x80 -> per-case table from 0x2D42 by $C92B:
  0A:4000, 0D:4000, 0E:4000, 0E:6D85 (3 cases + hidden case).
- Hardcoded: 0B:5754 (first dialogue, code 0x2808), 0B:568A (code 0x2718).
- Per-case tables in bank 0: 0x24B7 / 0x256A (bank, ptr) -> 0B:4000/4012, 0B:4945/4951, 0B:505E/506A (index $C945).
- Accusation scenes: 0x20A4/0x20DA set bytecode ptr ($C941 bank, $C942/3), 0x212E message tables per case:
  0A:6B05, 0B:59A9, 09:5B16 (bytecode at 0A:6ACB, 0B:596F, 09:5AE5).
- Notebook (deduction) texts: bank 8 table 0x6A8A/0x6A8C (code 0x16BF), 08:7C38 (code 0x1B17).
- Bank 9 event-script pointers ($FFC1-3, reader 0x0F5A): tables 09:4F04 / 09:4F79 (helpers 0x145B / 0x1440).
- Menu / list strings read from the current bank by 0x29A0, 0x2A6E, 0x3A37, 0x3B9F (bank 0/1 strings) -> non-dialogue, TODO.
- Peek routines that look at a message's first tokens (FC xx, FB xx) before fetching: 0x1153, 0x12E8, 0x282E, 0x3208, 0F:40A2.
- msgset.py: seeds from all tables above, chained forward through consecutive messages:
  **554 messages, 75,177 bytes** in banks 08, 09, 0A, 0B, 0D, 0E.

## Relocation without repointing: the redirect hook (relocate.py)
- 0x0F3E replaced by JP $0061. New fetch at 0x0061: if the byte is B8, read (bank, lo, hi) into $FFB7-$FFB9 and fetch again.
- Every original message start becomes [original FC/FB prefix][B8 bank lo hi]; the copy in banks 16+ keeps the full message,
  the redirect points past the prefix. Copies keep the original order inside each contiguous run (continuation past FF works).
- Messages shorter than their stub (e.g. 'FE FF') stay in place and must not be translated (build asserts it).
- ROM expanded to 512 KB (0x148=04), header + global checksum recomputed.
- Identity test (all 554 messages relocated, unchanged): original vs patched in lockstep from all 4 save states,
  3 random-input seeds x 6000 frames each: **0 differing screens**; redirects confirmed taken (hook counter).
  Marker test: replaced first dialogue shows from bank 0x12. JP text uses banks 0x10-0x14.
- Bug caught: prefix length counted the token tag (off by one); identity test could not see it (same bytes), marker test did.

## Graphics codec (bank0 0x087B, not yet decoded)
- Input (HL) -> output (DE). Header byte: count = (b>>2 & 0x3F)+1 ... then a 2-bit-per-tile mode stream:
  mode 0 / 1 (special cases), mode 2 = 16-bit mask + only the non-zero bytes, mode 3 = mode 2 + XOR delta (byte i ^= byte i-2).
  TODO: full decoder + bit-exact encoder (portraits, title logo, signs).

## Tooling
- PyBoy 2.x runs ROM and the user's save states (01 after title, 02 first dialogue, 03 deduction notebook, 04 game start).
- GB1 sm83.py / gbdis.py work unchanged on this ROM.
- New: chartab2.py, script2.py (lossless tokenizer), msgdump.py, msgset.py, relocate.py, compare_run.py (lockstep screen
  diff), count_redirects.py, t_marker.py.
