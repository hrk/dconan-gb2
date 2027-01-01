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
- Bank 0 free area 0x0061-0x00FF (after the interrupt vectors): redirect hook 0x0061-0x008B, address-only helpers
  0x008C-0x00A5, tutorial list strings, password remark; ~23 bytes left. Bank 2 tail now holds block 5BED (moved).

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
  Drawing: 0x0BA7 -> 0x0EC2 copies the glyph's 16 bytes from the font to $C705 and queues a VBlank upload into the
  cell's own canvas tile; cell from column $FFBC / row $FFBD (relevant for a future VWF: the box is a private bitmap).
- The blinking ▼ arrow of a waiting page sits on row 3, cell 12: that glyph is visible half the time
  (JP does this 248 times) -> build WARNING, not error.
- Choices (user report, Jan 2027): the box is [question][ option 1][ option 2]{F7}; the cursor is drawn at rows 2 and
  3 of the box (column 1, hence the leading space). So the two option rows must be rows 2-3 of ONE box: {F7} must
  come on the 3rd row of a box (row % 3 == 2). An English question wrapped to 2 rows pushed option 2 onto a new box,
  with the cursor still on row 2 col 1. F7 (0x0AD9) sets $FFBA bit 4 (choice mode) and clears $FFBE (= choice result,
  read by F9 08/09 conditional jumps, 0x0C5C). {F9 06} (handler 0x0C4E) only does XOR A / LDH ($FFBE),A, i.e. resets
  the result to option 1: redundant before {F7}, which does the same; harmless. 8 choice messages in the game
  (08:7C7A, 0A:4431, 0A:566F, 0A:60C5, 0D:7356 (empty question row), 0E:5F78, 0E:5FD0, 0F:4485).
  Now: translate2.check() ERRORs when {F7} is not on row 3 of a box (0 false positives on all JP choices);
  tl_tool.wrap() fixes it by ending the row before the question's last row with {PAGE}. Draft 8 shortened the 3
  offending questions to one row: 0A:4431 "What to do?", 0A:566F "Who to ask?", 0A:60C5 "Investigate?".
  Not yet seen on screen after the fix (no save state at a choice).
- A trailing FD before FF matters: after a full 3-row page it starts a 4th row = an extra wait (minigame lines were
  shortened to 2 rows + newline, as in the JP). Written {NL} at the end of the last line in the translation files.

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
- Symptom to remember: an UNDUMPED JP message in the English ROM shows as random lowercase/punctuation (hiragana codes
  now draw English glyphs) -> "garbage text" in playtest = a message missing from msgset.

## Where messages come from (pointer sources)
- 0x2D13: index < 0x80 -> common table 0B:74C9; index >= 0x80 -> per-case table from 0x2D42 by $C92B:
  0A:4000, 0D:4000, 0E:4000, 0E:6D85 (3 cases + hidden case).
- Hardcoded with bank: 0B:5754 (first dialogue, code 0x2808), 0B:568A (code 0x2718).
- Hardcoded ADDRESS ONLY (bank assumed to still be 0B): 0B:580E (code 0x29E6) and 0B:5856 (code 0x2AAE), the tutorial.
  Whole-ROM scan for `3E lo E0 B8 3E hi E0 B9`: the only others are 01:4921 (0x3A19, 0x3B73, bank 1 menu strings,
  not relocated) and 01:3DD9 (0x3DB8, with bank).
- Per-case tables in bank 0: 0x24B7 / 0x256A (bank, ptr) -> 0B:4000/4012, 0B:4945/4951, 0B:505E/506A (index $C945).
- Accusation scenes: 0x20A4/0x20DA set bytecode ptr ($C941 bank, $C942/3), 0x212E message tables per case:
  0A:6B05, 0B:59A9, 09:5B16 (bytecode at 0A:6ACB, 0B:596F, 09:5AE5).
- Notebook (deduction) texts: bank 8 table 08:6A8A, 68 entries (code 0x16BF), and 08:7C38, 7 entries (code 0x1B17).
  BUG 3 (found by the user in playtest, draft 4): the seeds were 6A8C/67 and 7C3C/5, i.e. they skipped entry 0 of each
  table, so 08:6B12 (first Romance notebook entry) and 08:7C46 ("まだ、じょうほうが たりないな", shown when examining
  the notebook too early) were never dumped and showed as garbage. Fixed in draft 5 (571 messages). Lesson: take a
  table's start and size from the code that indexes it (`LD HL,table / ADD HL,BC / LD A,(HL+) / LDH ($FFB8),A`), never
  from the first pointer that looks right; a table ends where its first target begins (7C38 + 7*2 = 7C46: an 8th
  'entry' would be message bytes). Whole-ROM scan for that lookup pattern finds only 0x16BF, 0x1B17 and the tutorial
  list 0x29F3: all covered now.
- Character profiles: table 01:4BF6 (code 0x3907, index $C911*2+$C915), 10 messages, one page each.
- Bomb minigame (hidden case D): bank 15, set via 0F:441E/0F:442A with bank 0F; 11 messages.
- Bank 9 event-script pointers ($FFC1-3, reader 0x0F5A): tables 09:4F04 / 09:4F79 (helpers 0x145B / 0x1440).
- Peek routines that look at a message's first tokens (FC xx, FB xx) before fetching: 0x1153, 0x12E8, 0x282E, 0x3208,
  0F:40A2. All checked: they consume only the FC/FB prefix, which the stubs keep -> safe with the redirect.
- msgset.py: seeds from all tables above, chained forward through consecutive messages: **571 messages** in banks
  01, 08, 09, 0A, 0B, 0D, 0E, 0F.
- Entry points INSIDE another message are common (0A:47C6 -> 47DB -> 47F7, 0E:6428 -> 644C, 0E:6F03 -> 6F9A, 0F:4433 ->
  4485 -> 4539, ...): msgset cuts the outer message there; its first part has no FF and runs on into the next one.
  relocate keeps them adjacent; the build drops the FF for these parts (msgset.is_split). Their English must stop where
  the inner message starts.
- Messages reached only by reading on past the previous FF are common too (0B:7618 -> 766E -> 7725 -> 7743, the room
  banter before dinner): no pointer anywhere, they are "chain" entries in msgset.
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
  original bytes verified before patching. Lesson: trace the pointer (tools/trace_ptr.py), not only the screens.
- Save states: every rebuild moves the English text, so a state saved WHILE a message is printing reads the wrong bytes
  on the next build. States saved with no text on screen (walking around) stay valid.
- build_patch2.py also writes `<rom>.map` (JSON id -> [copy bank, copy addr, prefix len]). Since Dec 2026 dualPyBoy2 no
  longer needs it (it reads the stubs from the ROM); it only cross-checks it when present.

## Translation pipeline (same shape as GB1)
- `make_templates.py` -> translation/bNN.txt, one file per original text bank (b01 profiles, b08 notebook, b09 accusation C,
  b0A case A + accusation A, b0B common/opening/tutorial/endings/ranks + accusation B, b0D case B, b0E case C + hidden
  case D, b0F bomb minigame).
- Block: `--- BB:AAAA ---  <table refs>`, `# JP | ...` one comment per screen row, then English lines or TODO.
  Lines are joined with FD; a line ending in {PAGE} (FE FA) or {W} (FE) is joined without FD; FF is added automatically.
  Controls written as hex: {FB xx} {FC xx} {F8 xx} {F9 nn ..} {F7} {CLR} {NL} {xx}.
  translate2.py self-test: all 571 messages JP -> template -> bytes identical.
- `build_patch2.py [tdir] [rom] [ips]` (CONAN2_ROM = original): ERROR on row > 12 glyphs, unsupported character,
  control codes different from JP (FB/FC/F8/F9/F7 in order), changed leading prefix, mark-drawing codes, translating a
  too-short message, message overlapping a pointer table, choice options not on rows 2-3 of one box; WARN on a
  12-glyph row 3 before a wait. Then applies nondialogue2 + gfxpatch + make_title. Writes ROM + IPS.
- **Draft 8 = draft 5 text + 3 one-row choice questions (see Choices) + English title screen.** 567 / 571 translated
  (the other 4 have no text), 0 errors, 0 warnings. Main line. The user now revises the .txt files directly
  (tl_bNN.py would overwrite them).
- Drafting: tools/tl_bNN.py hold the English as prose per message (control codes in place); tl_tool.py word-wraps it
  (12 glyphs/row, 11 on row 3 of a page; '\n' forced row; leading spaces kept for choice cursors and centred END lines;
  trailing '\n' kept as {NL}; choice fix-up, see Choices); pyphen hyphenation for words longer than a row.
- Honorifics: a variant with the JP honorifics kept (draft 6: tools/honor.py, claude/honorifics.md, English in
  tools/honorifics_variant/tl_bNN.py) was made and set aside by the user for a possible special edition, to be redone
  once the main text is final. The main line stays WITHOUT honorifics.
- Playtest fixes so far: draft 4 - 0A:40B6 / 0D:40A2 / 0E:4094 しめい = "call on someone (to introduce themselves)", not
  "name the culprit". Draft 5 - two notebook messages added (BUG 3). Draft 8 - choice layout (user report).

## Translation memory (tm_report.py, Dec 2026)
- Purpose: find JP text that occurs more than once so the English stays consistent (user request; design agreed first).
- Unit = TURN, not page: text between the control codes the build forces to match ({FB} portrait, {F9}, {F7}, {FC},
  {F8}); turns made only of codes are glued to the previous one. JP pages do not align with English pages (the English
  re-wraps), turns always do: 1535 turns in 571 messages, 0 mismatches.
- Sections: 1 should match (identical JP after removing codes, row/page breaks and spaces; different English; a note
  when only the codes differ, the user keeps each one's codes - so 95%+ near-identical text without code differences
  goes to fuzzy, by the user's choice) | 2 consistent | 3 shared pages (a JP page inside different turns; sets already
  in one fuzzy family are left out) | 4 fuzzy families (difflib ratio >= 0.75 on the JP key, min 10 chars,
  union-find into families, reference = most frequent then longest; JP diff char-level with 1-2 char islands merged,
  English diff word-level). English compared without codes, row breaks and hyphenation.
- Revision link: members marked [R] from translation-revised.txt; a group with some revised and some not is flagged
  PARTLY REVISED (--partial lists only those). --id BB:AAAA filters on one message. Console + tm_report.html.
- First run on the draft 5 text: 2 should match (0A:5D4D / 0E:55DD "Wh-what's this", 0B:7E14 / 0D:6354 the
  Yamate-Saeki room), 31 consistent groups (largest: the "evidence not complete" line x17), 1 shared-pages set
  (0B:5562 / 55B5 ending ranks), 24 fuzzy families (accusation templates with the suspect's name changed, room names, ...).

## VWF study (Dec 2026, no code yet, on hold)
- Feasible: the box is already a private 12x3-tile canvas (see Text box). Needs: pixel cursor, shift+OR into 1-2 tiles,
  RAM row buffer, 2-tile VBlank uploads, routine in an expansion bank with a bank-0 trampoline (~23 bytes free there).
  Other font users (notebook lists, pause menu, tutorial list, choice cursor) stay fixed-width.
- Measured on the draft 5 text (page breaks kept, rows re-wrapped greedily): with the CURRENT font (letters 6 px + 1)
  9.7 -> 12.6 chars/row, rows -23%, boxes -20%; with a narrower font (avg ~5 px, i/l 2 px) rows -46%, boxes -40%.
  So VWF pays off mainly together with a new narrower font (caps too).
- Line splitting: same greedy wrap in pixels, one width table generated from the font art shared by ROM, wrapper,
  validator and preview; 96 px/row, 88 px on row 3 before a wait, choice rows start at 8 px. Wrap offline (tools), not
  at runtime. Tools needed: pixel-width build errors, re-wrap command with a marker for deliberate breaks, HTML preview.
- Open decisions for the user: who designs the narrow font; re-wrap with break marker vs manual breaks + width check.

## Non-dialogue text (nondialogue2.py, gfxpatch.py)
- Font-drawn strings (code converter 0x0E6F callers: 0x0BA7 dialogue, 0x1A3D/0x1ABD/0x3A4A/0x3BB2 notebook lists,
  0x29AC/0x2A7A tutorial list, 0x33A5 pause menu):
  - Pause menu 01:4032 (rows of 15 and 16 cells, columns 0/9): "Profile  Review / Password". The notebook header
    ("じけんせいり") reuses the glyph tiles of this string, so it follows automatically.
  - Notebook items: 30 strings, [FB xx]? + 8 glyphs + FF, per-case lists from 01:48DF; placeholder 01:4921 (spaces).
  - Tutorial list (table 0x29F3, 5 entries, 8 cells incl. leading space) -> moved to bank 0 free area.
  - Bank-0 remarks: password screen 0x3DD9 (moved, code 0x3DB8 repointed); culprit selection 0x23DC (in place).
- Graphics: codec at 0x087B (gfxcodec.py, encoder reproduces the original sizes exactly):
  block [n][ceil((n+1)/4) mode bytes][data]; per 16-byte tile 2-bit mode MSB-first: 0 zero, 1 raw, 2 mask16 (LE, bit15 =
  byte0) + non-zero bytes, 3 = mode 2 then b[j+2] ^= b[j] for j 0..13. The SAME codec holds tile maps (16-byte chunks of
  map bytes) -> menus are maps decoded to $D000 and copied by 0x0809.
  - Graphics groups: CALL $0308 with A = group; group list pointers at 0x033B -> lists of load-table indices (FF-ended)
    in bank 0 at 0x0349.. : 0=[0,4] title, 1=[0,3,5], 2=[0,5], 3=[6], 4=[7], 5=[0,2], 6=[2]. Load table 0x035C, 4 bytes
    per entry [dest lo][dest hi][src lo][src hi], source always bank 2. Entry 1 (= 43AC, like entry 4) is used by no group.
  - Menu tile set 02:6604 at $9000 (signed addressing on these screens): A-Z = map 0x30-0x49, 0-9 = 0x26-0x2F, blank 0x8C.
    The menus drawn after the title use only index 0x8C from the $8800 range (left over from the title tiles).
  - Maps edited (letters from that tile set): title menu 0F:5B12 (NEW GAME / CONTINUE / OPTIONS), options 0F:5C00 (TEXT
    SPEED / FAST / NORMAL / SLOW), password entry 0F:57D5 (PASSWORD), password display bank0 0x1B30 (P A S S W O R D,
    spaced to fit its 136 bytes in place). Text one column right of the JP so the pencil cursor does not cover it.
  - Headers in block 02:5892 (bank-2 load table at 0x035C: [dest lo][dest hi][src lo][src hi], fixed bank 2):
    "プロフィール" -> PROFILE (raw maps 0x36CE/0x36E2 and 0x3829/0x3830, tiles 8,9,13,10,11,12; tile 13 was blank/unused),
    "はんにんしめい" -> CULPRIT (raw map 0x23CE/0x23D5, copied by 0x2274; tiles 0-5). Drawn in a thin 1-px font
    (header_art.py) matching the original kana. Block grew 859 -> 877 bytes: block 02:5BED (447 bytes) moved to the bank-2
    tail and its table pointer (0x037A) updated.
  - Verified on screen: title screen, title menu, options, password entry + display, pause menu, PROFILE screen.
  - Not yet seen on screen: CULPRIT header and culprit remark.
  - Notebook screen header "じけんせいり" (graphic, top right) is still JP: seen in the user's draft-4 save state.

## Title screen (make_title.py, Dec 2026)
- Fonts and layout by the user (make_title.py: TITLE = 7-row Mincho-style caps with grey anti-aliasing, SUB = 3-px sans;
  '.' white '#' black '+' dark '-' light). Region (25,57)-(136,82) inside the logo frame: "THE SUSPICIOUS" /
  "GORGEOUS TRAIN" / "English fan translation v1.0" (VERSION constant), each centred.
- Storage: tiles = block 02:43AC (173 tiles, 2196 bytes, ends exactly at the font 02:4C40), group 0 load-table entry 4
  (src ptr 0x036E; entry 1 ptr 0x0362 names it too), loaded at $8800, signed addressing (index 0x80-0xFF = tiles 0-127,
  0x00-0x7F = tiles 128+). Map = raw 20x18 at bank1 0x62C4, copied by 01:5F7B (LD HL,$62C4 / DE $9800 / BC $1412 /
  CALL $0809). BGP E4. Rendering block + map reproduces the PyBoy screenshot pixel for pixel, so the tool needs no
  emulator: make_title.render_rom(R).
- apply(R) (called by build_patch2 after gfxpatch.apply_headers): render JP from ROM -> draw English -> every changed
  8x8 cell becomes a tile (identical cells share one; tiles used only by changed cells are recycled, then unused block
  indices 0x21-0x27, then the block is extended from 0x2D); tile 0x8C is never touched (menus). Map patched in place;
  block in place if it fits, else bank-2 free tail with both load-table pointers updated. Self-check: rendering the
  patched ROM must equal the English image.
- Result: 55 cells changed (incl. 13 cells of the frame's bottom row, reached by the subtitle's descenders: those were
  all the shared tile 0x2B, so each got its own tile), 52 new tiles, block 173 -> 178 tiles, 2154 bytes, still in place.
  Verified in PyBoy: the English ROM's title screen equals title_en.png exactly; the menus after it are unchanged.
- `python3 make_title.py` (any directory) keeps the user's debug outputs (title_en*.png, subtitle_font_specimen*.png)
  from title_jp.png, or from the ROM if that file is absent; it also writes title_en_rom.png = what the patched ROM shows.

## Coverage (dualPyBoy2.py, coverage_report2.py)
- Hook bank0 0x0F3E in BOTH ROMs (it is the JP to the redirect in the translated one). Logged when (FFB7, FFB9:FFB8)
  equals a message start or start+prefix -> id `BB:AAAA` (same id as the translation blocks).
- In the translated ROM a follow-on message (reached by reading on past the previous FF) is read from the relocated
  copy. dualPyBoy2 finds every copy by following the stubs in the translated ROM itself (load_copy_map), so both ROMs
  log every message, with or without `<rom>.map`.
- BUG 4 (user report, Dec 2026, draft 5): the user's log went 0B:7618 -> 77A4, missing 766E / 7725 / 7743.
  Reproduced headless (dualPyBoy2's own DualRunner, same save state, auto-A): with `<rom>.map` absent (it had to be the
  ROM's exact file name + .map) and only the right ROM logging (left detached or out of step, or --coverage-from right),
  every follow-on message was dropped. With the map, or with the left ROM in step, all 5 were logged. Fixed: copies
  are now read from the ROM. Lesson: a tool that depends on a side file must not fail quietly when it is missing.
- coverage_report2.py looked for ../translation relative to the CURRENT directory: run from the project root it found
  no files and printed all zeros. Now it finds translation/ next to tools/ wherever it is run from, and stops with an
  error if no bNN.txt is found. (GB1's coverage_report.py cannot read GB2 files.) A coverage file is cumulative.
- Each new message prints its id with the JP and the English text, plus a two-cursor divergence check (translated
  ROM shows X AGAIN / original shows X again / mismatch). English text is slower to print, so lockstep runs drift:
  divergences are hints, not proof.

## Tooling
- PyBoy 2.x; GB1 sm83.py (VRAM/WRAM write logs with PC: used to find the menu map writer) and gbdis.py unchanged.
- New: chartab2, script2, msgdump, msgset, check_overlap, relocate, translate2, fonttool2, make_templates, tl_tool,
  tl_b01/08/09/0A/0B/0D/0E/0F, build_patch2, ips, nondialogue2, gfxcodec, gfxpatch, header_art, make_title, dualPyBoy2,
  coverage_report2, tm_report, compare_run, count_redirects, trace_ptr, autoplay2, jpdump, gfxlog/gfxlog2, findblk,
  t_marker, t_font2, t_portraits, test_dual2, test_dual3, honor, hon_scan, show_seg.

## Open items
- Title screen: the big 名探偵コナン logo stays as is (only the subtitle under it is translated).
- Notebook screen header じけんせいり still JP (graphic).
- User report (draft 3): same Conan-Kogoro dialogue shown twice after the first body. Not reproduced by the user in
  later playthroughs; not reproduced headless either.
- Accusation scenes, CULPRIT header and culprit remark not yet seen on screen: need save states before each accusation.
- Choice screens after the draft 8 fix not yet seen on screen (no save state at a choice).
- Credits / staff roll not checked yet.
- tm_report: possible later step "propagate" (copy a chosen English turn to its twins, then re-wrap) - not built.
- VWF: on hold (see VWF study).
