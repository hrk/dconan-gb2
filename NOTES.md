# Conan GB2 (Giwaku no Gouka Ressha) - reverse-engineering notes

Raw notes, same style as the GB1 NOTES.md. Addresses are file offsets unless written bank:addr.
Decisions: fixed-width (12x3) pipeline first, VWF later as a separate step. Names: original JP names, Western
order (Name Surname); honorifics dropped where space requires. Font: GB1 lowercase/punctuation art reused unchanged.
Translation: Claude drafts everything, the user refines while playing. See claude/glossary.md.

## ROM
- Title `DETECTIVCONAN2`, JP, v1.0. DMG + SGB (0x146=03), no CGB.
- MBC1 (0x147=01), 256 KB (0x148=03), no cart RAM (0x149=00) -> saving by password (digits + capitals only).
- Base ROM: CRC32 `1DC5C31A`, SHA-1 `125db863bad5d48033d0bf94ed808b2b8d34ca2f` (build_patch2.py refuses any other ROM).
- Free space (trailing FF/00 padding per bank, bytes): b0 0, b1 1668, b2 561, b3 4266, b4 162, b5 3652, b6 2910,
  b7 2164, b8 498, b9 220, b10 264, b11 109, b12 268, b13 2304, b14 1706, b15 1662 (~22 KB total).
- Bank 0 free area: 0x0061-0x00FF (159 x FF after the interrupt vectors): redirect hook 0x0061-0x008B, address-only
  helpers 0x008C-0x00A5, rest free.

## Text: NOT compressed (unlike GB1)
- Dialogue is stored as plain bytes, message = tokens up to FF. No 128-byte buffer: text is read straight from ROM
  (one finale message, 09:5F28, is 3053 bytes).
- Text pointer: HRAM $FFB7 = bank, $FFB8/$FFB9 = address. Byte fetch routine bank0 0x0F3E.
- Control dispatcher bank0 0x0AC8:
  FF end | FE wait | FD newline (3 rows/page; 4th row auto-waits and clears) | FA clear page | F7 (after choices)
  FB xx portrait (portrait gfx via table 0x0FEA -> decompressor 0x087B -> $D000) | FC xx | F8 xx
  F9 nn [args] = script sub-command, jump table 0x0B55 (29 entries). Arg bytes per nn:
  00:0 01:2 02:0 03:1 04-06:0 07:1 08:2 09:2 0A:0 0B:1 0C:1 0D:1 0E-10:0 11:2 12:1 13:0 14:2 15:2 16:0 17:2 18:2 19:1 1A:2 1B:0 1C:0
  (08/09/1A always consume 2 even when their condition fails: the 2nd byte is skipped via JP $0F3E.)
  CORRECTION: F9 03 takes 1 arg (stored to $C92C). The first table said 0: data bytes at 0x0C29 desynchronised the linear
  disassembly and hid the CALL $0F3E at 0x0C2F. Lesson: disassemble every handler from its own entry address.
- Text box: 12 glyphs x 3 rows (canvas tiles A0-C3; a 13th glyph overwrites the frame). Verified in game.
- The blinking ▼ arrow of a waiting page sits on row 3, cell 12: that glyph is visible half the time
  (JP does this 248 times) -> build WARNING, not error.
- Choices: question row + option rows with a leading space (cursor column), then {F9 06}{F7}; {F7} restarts the box.

## Font / character table (chartab2.py, fonttool2.py)
- Font: uncompressed 2bpp 8x8 tiles, bank2:0x4C40 (file 0x8C40). Glyph g at 0x8C40 + 16*g (loader 0x1476/0x14EF/0x157F).
- Glyphs: 00-09 digits, 0A-23 A-Z, 24 ー 25 ・ 26 ! 27 ( 28 ) 29 ? 2A 、 2B 。 2C space 2D + 2E 『 2F 』 30 . 31 ~ 32 ' 33 "
  34 《 35 》 36 × 37 ○ 38 z 39 s 3A [ 3B ] 3C-3F 人大日入, **40-4F blank (free)**, 50- small kana, あいうえお,
  なにぬねの..., then か-ほ grouped (so voiced codes are contiguous), then katakana in the same order.
- Code -> (glyph, mark) routine bank0 0x0E6F:
  00-13 +AA dakuten | 14-18 +A5 handakuten | 19-57 +30 plain | 58-6B +1B dakuten | 6C-70 +16 handakuten |
  71-BF -78 plain (78='0', 82='A', A4=space, 9D=・, A1=?) | C0-F6 -39 plain.
  Marks are separate tiles on the row ABOVE (88 dakuten, 89 handakuten; 8A/8B = frame-border variants on row 1).
- GB2 capitals/digits are solid black (no grey pixels), cells in tile columns 1-6, rows 0-6: same grid as GB1 lowercase.
- English: a-z and , . ' " : ; - ( ) / & < > … = GB1 art, codes 0x20-0x47 (plain, glyph = code+0x30, overwriting hiragana).
  Kept GB2 glyphs: A-Z (82-9B), 0-9 (78-81), space A4, ! 9E, ? A1, + A5, ~ A9, [ B2, ] B3.
- Unused codes in the whole script: 94, A8, B8. B8 is the REDIRECT code.

## Where messages come from (pointer sources)
- 0x2D13: index < 0x80 -> common table 0B:74C9; index >= 0x80 -> per-case table from 0x2D42 by $C92B:
  0A:4000, 0D:4000, 0E:4000, 0E:6D85 (3 cases + hidden case).
- Hardcoded with bank: 0B:5754 (first dialogue, code 0x2808), 0B:568A (code 0x2718).
- Hardcoded ADDRESS ONLY (bank assumed to still be 0B): 0B:580E (code 0x29E6) and 0B:5856 (code 0x2AAE), the tutorial.
  Whole-ROM scan for `3E lo E0 B8 3E hi E0 B9`: the only others are 01:4921 (0x3A19, 0x3B73, bank 1 menu strings,
  not relocated) and 01:3DD9 (0x3DB8, with bank). Bank 15 (0F:441E) sets bank 0F explicitly: strings from 0F:45B3.
- Per-case tables in bank 0: 0x24B7 / 0x256A (bank, ptr) -> 0B:4000/4012, 0B:4945/4951, 0B:505E/506A (index $C945).
- Accusation scenes: 0x20A4/0x20DA set bytecode ptr ($C941 bank, $C942/3), 0x212E message tables per case:
  0A:6B05, 0B:59A9, 09:5B16 (bytecode at 0A:6ACB, 0B:596F, 09:5AE5).
- Notebook (deduction) texts: bank 8 table 0x6A8A/0x6A8C (code 0x16BF), 08:7C38 (code 0x1B17).
- Bank 9 event-script pointers ($FFC1-3, reader 0x0F5A): tables 09:4F04 / 09:4F79 (helpers 0x145B / 0x1440).
- Menu / list strings read from the current bank by 0x29A0, 0x2A6E, 0x3A37, 0x3B9F (bank 0/1 strings) -> non-dialogue, TODO.
- Peek routines that look at a message's first tokens (FC xx, FB xx) before fetching: 0x1153, 0x12E8, 0x282E, 0x3208, 0F:40A2.
- msgset.py: seeds from all tables above, chained forward through consecutive messages:
  **548 messages, ~75 KB** in banks 08, 09, 0A, 0B, 0D, 0E.
- DANGER found while translating: the forward chain had swallowed 6 data blocks whose bytes all happen to be valid glyph
  codes (accusation bytecode 0A:6ABB / 0B:595F, pointer tables 0B:4945 / 0B:54E4 / 08:7C38, data 08:7C8F). A stub there
  would corrupt the game, and random-play identity tests never reached those scenes. Now listed in msgset.NOT_TEXT, and
  check_overlap.py (run by every build) refuses any message that overlaps a known pointer table.

## Relocation without repointing: the redirect hook (relocate.py)
- 0x0F3E replaced by JP $0061. New fetch at 0x0061: if the byte is B8, read (bank, lo, hi) into $FFB7-$FFB9 and fetch again.
- Every original message start becomes [original FC/FB prefix][B8 bank lo hi]; the copy in banks 16+ keeps the full message,
  the redirect points past the prefix. Copies keep the original order inside each contiguous run (continuation past FF works).
- A run that does not fit in the current bank is split: a `B8 bank 00 40` redirect is placed right after the last FF that fits.
  Stress test with banks artificially limited to 6 KB (runs split everywhere): 0 differing screens.
- Messages shorter than their stub (e.g. 'FE FF') stay in place and must not be translated (build asserts it).
- ROM expanded to 512 KB (0x148=04), header + global checksum recomputed.
- Identity test (all messages relocated, unchanged): original vs patched in lockstep from all save states,
  random-input seeds x 4000-6000 frames each: **0 differing screens**; redirects confirmed taken (hook counter).
- Bug caught: prefix length counted the token tag (off by one); identity test could not see it (same bytes), marker test did.
- BUG 2 (found by the user in playtest, draft 1): the tutorial sets only $FFB8/$FFB9 (to 580E / 5856) and keeps the current
  $FFB7. After a redirect $FFB7 = relocated bank (0x13), so the game read 13:580E = accusation text mid-sentence.
  Identity tests could not see it (the JP copy of 580E sits right after 57DF, so the wrong read looked identical).
  Fix (relocate.ADDR_ONLY_SITES): the 8-byte `ld a/ldh` pair at each site -> CALL helper (sets $FFB7=0B + address) + 5 NOP;
  original bytes verified before patching. Retrace: 13:55A2 -> 0B:580E (stub) -> 13:55A4. Lesson: tests with unchanged text
  cannot detect wrong-bank reads when copies keep the original layout; trace the pointer instead (tools/trace_ptr.py).

## Translation pipeline (same shape as GB1)
- `make_templates.py` -> translation/bNN.txt, one file per original text bank (b08 notebook, b09 accusation C, b0A case A
  + accusation A, b0B common/opening/tutorial/endings/ranks + accusation B, b0D case B, b0E case C + hidden case D).
- Block: `--- BB:AAAA ---  <table refs>`, `# JP | ...` one comment per screen row, then English lines or TODO.
  Lines are joined with FD; a line ending in {PAGE} (FE FA) or {W} (FE) is joined without FD; FF is added automatically.
  Controls written as hex: {FB xx} {FC xx} {F8 xx} {F9 nn ..} {F7} {CLR} {NL} {xx}.
  translate2.py self-test: all messages JP -> template -> bytes identical.
- `build_patch2.py [tdir] [rom] [ips]` (CONAN2_ROM = original): ERROR on row > 12 glyphs, unsupported character,
  control codes different from JP (FB/FC/F8/F9/F7 in order), changed leading prefix, mark-drawing codes, translating a
  too-short message, message overlapping a pointer table; WARN on a 12-glyph row 3 before a wait. Writes ROM + IPS.
  Verified with a file of deliberate errors (all caught).
- **First full draft: 546 / 548 messages translated** (the other 2 are 2-byte {W} messages with no text). 0 errors,
  0 warnings; English uses banks 0x10-0x16 (110 KB of 256 KB).
- Drafting: tools/tl_bNN.py hold the English as prose per message (control codes in place); tl_tool.py word-wraps it
  (12 glyphs/row, 11 on row 3 of a page to keep clear of the arrow; '\n' forced row for choices; leading spaces kept for
  choice cursors and centred END lines) and writes translation/bNN.txt with the JP comments. Words longer than a row
  are hyphenated with pyphen (en_US), at least 3 letters on each side. Edit EITHER tl_bNN.py (then rerun it) OR the .txt.
- Save states taken in the ORIGINAL ROM while a message is printing show that one message as garbage in the English ROM
  (the pointer is already past the stub, inside the JP bytes). The next message is fine. Make new states on the English ROM.

## Coverage (dualPyBoy2.py, coverage_report2.py)
- Hook bank0 0x0F3E in BOTH ROMs (it is the JP to the redirect in the translated one). Logged when (FFB7, FFB9:FFB8)
  equals a message start or start+prefix -> id `BB:AAAA` (same id as the translation blocks).
- Limitation: in the translated ROM, a message reached by reading past the previous FF is not logged; the original
  ROM logs it -> default --coverage-from both.
- coverage_report2.py: per-file table (msgs / translated / seen / seen-but-TODO / to-revise), --missing, --pending, --show.
  translation-revised.txt works as in GB1.

## Graphics codec (bank0 0x087B, not yet decoded)
- Input (HL) -> output (DE). Header byte: count = (b>>2 & 0x3F)+1 ... then a 2-bit-per-tile mode stream:
  mode 0 / 1 (special cases), mode 2 = 16-bit mask + only the non-zero bytes, mode 3 = mode 2 + XOR delta (byte i ^= byte i-2).
  TODO: full decoder + bit-exact encoder (portraits, title logo, signs).

## Tooling
- PyBoy 2.x runs ROM and the user's save states (01 after title, 02 first dialogue, 03 tutorial in the notebook, 04 game
  start, tutorial.left/right = tutorial in JP / English ROM).
- GB1 sm83.py / gbdis.py work unchanged on this ROM.
- New: chartab2.py, script2.py, msgdump.py, msgset.py, check_overlap.py, relocate.py, translate2.py, fonttool2.py,
  make_templates.py, tl_tool.py, tl_b08/09/0A/0B/0D/0E.py, build_patch2.py, ips.py, dualPyBoy2.py, coverage_report2.py,
  compare_run.py, count_redirects.py, trace_ptr.py, autoplay2.py, jpdump.py, t_marker.py, t_font2.py, t_portraits.py,
  test_dual2.py.

## Open items
- Non-dialogue text (still JP, and GARBLED in the English ROM because the hiragana glyph slots now hold English letters):
  title menu, password/config screens, notebook item list and header, culprit list, other menus, bank 15 strings (0F:45B3).
  Readers: 0x29A0/0x2A6E (bank 0 strings, e.g. title menu at 0x29FE), 0x3A37/0x3B9F (bank 1 strings), 0F:441E.
- Graphics codec + title logo + kana baked into graphics.
- Accusation scenes not yet seen in emulation: need save states before each accusation (cases A, B, C, D).
