#!/usr/bin/env python3
"""Editable text format for GB2 messages  <->  message bytes.

Message block in a translation file:

    --- 0A:40D3 ---  T0.001          <- id = original bank:address (never edit), then where it is referenced
    # JP | {FB 19}みなさん、はじめまして  <- original, one comment line per screen row (for the reviewer)
    {FB 19}Ladies and
    gentlemen, I
    am Kyoko...{PAGE}
    {F9 01 00 01}{F9 02}

Rules
* Each file line is one row of the text box; consecutive lines are joined with FD (newline).
* A line ending in {PAGE} (FE FA = wait for A, clear) or {W} (FE = wait) is joined to the next one WITHOUT FD.
* The message terminator FF is added automatically at the end.
* Control codes are written in hex braces exactly as in the original: {FB xx} portrait, {FC xx}, {F8 xx},
  {F9 nn ...args}, {F7}, {CLR} (FA alone), {NL} (explicit FD, rarely needed), {xx} a raw glyph code.
* A message whose body is the single word TODO keeps the original Japanese bytes.
Rows hold 12 glyphs, pages 3 rows (a 4th row auto-waits). Text uses fonttool2.CODES.
"""
import re
from chartab2 import char
from script2 import tokenize, F9_ARGS

NAMED = {0xFE: '{W}', 0xFA: '{CLR}', 0xF7: '{F7}'}

def _tok_str(x):
    if x[1] in NAMED and len(x) == 2: return NAMED[x[1]]
    return '{' + ' '.join('%02X' % v for v in x[1:]) + '}'

# ---------- bytes -> template lines ----------
_REV = {}
def jp_char(c):
    """lossless JP rendering: a char if its first code is c, else {xx}."""
    ch = char(c)
    if ch is None: return '{%02X}' % c
    _REV.setdefault(ch, c)
    return ch if _REV[ch] == c else '{%02X}' % c

def to_lines(toks, glyph=jp_char):
    lines = ['']
    i = 0
    while i < len(toks):
        x = toks[i]
        if x[0] == 'ch': lines[-1] += glyph(x[1])
        elif x[1] == 0xFF: break
        elif x[1] == 0xFD:
            if lines[-1].endswith('{W}') or lines[-1].endswith('{PAGE}'): lines[-1] += '{NL}'
            else: lines.append('')
        elif x[1] == 0xFE and i + 1 < len(toks) and toks[i + 1][0] == 'c' and toks[i + 1][1] == 0xFA:
            lines[-1] += '{PAGE}'; lines.append(''); i += 1
        elif x[1] == 0xFE:
            lines[-1] += '{W}'; lines.append('')
        else: lines[-1] += _tok_str(x)
        i += 1
    if len(lines) > 1 and lines[-1] == '':
        lines.pop()
        if not (lines[-1].endswith('{PAGE}') or lines[-1].endswith('{W}')):
            lines[-1] += '{NL}'          # trailing FD before FF, written explicitly (blank lines are trimmed)
    return lines

# ---------- template lines -> bytes ----------
TOKRE = re.compile(r'\{([^}]*)\}')
def parse_line(s, encode):
    out = bytearray(); pos = 0
    for m in TOKRE.finditer(s):
        out += encode(s[pos:m.start()]); pos = m.end()
        body = m.group(1).strip()
        if body == 'PAGE': out += b'\xFE\xFA'
        elif body == 'W': out += b'\xFE'
        elif body == 'CLR': out += b'\xFA'
        elif body == 'F7': out += b'\xF7'
        elif body == 'NL': out += b'\xFD'
        else: out += bytes(int(v, 16) for v in body.split())
    out += encode(s[pos:])
    return bytes(out)

def from_lines(lines, encode, ends_with_break=None):
    out = bytearray()
    for i, l in enumerate(lines):
        out += parse_line(l, encode)
        if i < len(lines) - 1 and not (l.endswith('{PAGE}') or l.endswith('{W}')):
            out.append(0xFD)
    out.append(0xFF)
    return bytes(out)

def jp_encode(s):
    out = bytearray()
    for ch in s:
        out.append(_REV[ch])
    return bytes(out)

# ---------- validation of a built message ----------
LAYOUT = {0xFD, 0xFE, 0xFA, 0xFF}
def controls(toks):
    """non-layout control tokens in order (must match JP)."""
    return [x[1:] for x in toks if x[0] == 'c' and x[1] not in LAYOUT]

def check(jp_toks, en_bytes, R_unused=None):
    """returns (errors, warnings)"""
    errs, warns = [], []
    try: t, e = tokenize(en_bytes, 0, len(en_bytes) + 1)
    except Exception as ex: return ['does not parse: %s' % ex], []
    if e != len(en_bytes): errs.append('data after FF')
    if controls(t) != controls(jp_toks):
        errs.append('control codes differ from JP: %s vs %s' % (
            ' '.join(_tok_str(('c',) + x) for x in controls(t)), ' '.join(_tok_str(('c',) + x) for x in controls(jp_toks))))
    row = 0; n = 0
    for i, x in enumerate(t):
        if x[0] == 'ch':
            n += 1
            g = x[1]
            if 0x00 <= g < 0x19 or 0x58 <= g < 0x71: errs.append('code %02X draws a dakuten mark' % g)
            continue
        c = x[1]
        if c in (0xFD, 0xFE, 0xFF):
            if n > 12: errs.append('row of %d glyphs (max 12)' % n)
            elif n == 12 and row % 3 == 2 and c in (0xFE, 0xFF): warns.append('12th glyph on row 3 is under the blinking arrow')
            row = 0 if c == 0xFE else row + 1; n = 0
        elif c == 0xF7:
            # choice: the cursor is drawn at rows 2 and 3 of the box, so option 1 and option 2 (the two rows just
            # before {F7}) must be rows 2-3 of one box, i.e. {F7} must come on the 3rd row of a box.
            if row % 3 != 2:
                errs.append('choice: option 2 is on row %d of its box, must be row 3 (the cursor sits on rows 2-3). '
                            'Shorten the question to 1 row, or end the row before its last row with {PAGE}' % (row % 3 + 1))
            row = 0; n = 0
        elif c == 0xFA: row = 0; n = 0
    return errs, warns

if __name__ == '__main__':
    # self-test: every message -> template (JP) -> bytes must be identical
    from msgset import build, R, off
    seeds, msgs = build()
    fails = 0
    for (b, a), (l, t) in sorted(msgs.items()):
        lines = to_lines(t)
        back = from_lines(lines, jp_encode)
        from msgset import is_split
        if is_split(t): back = back[:-1]          # first part of a split message: no FF
        if back != bytes(R[off(b, a):off(b, a) + l]):
            fails += 1
            if fails <= 5: print('MISMATCH %02X:%04X' % (b, a), lines[:4])
    print(len(msgs), 'messages,', fails, 'failures')
