#!/usr/bin/env python3
"""Non-dialogue text of GB2 (strings drawn with the font but not through the message engine).
Every patch verifies the original bytes first, so a wrong address is an error, not a corrupted ROM.

* Pause menu (bank 1 0x4032, reader bank0 0x3371): rows of 15 and 16 cells, item columns 0 and 9 (cursor positions fixed).
* Notebook items (bank 1, per-case tables 01:48DF -> lists, reader 0x3A37/0x3B9F/0x1A30/0x1AB0): each string is
  [optional FB xx] + exactly 8 glyphs + FF; the FB pair is skipped by the readers and is kept.
* Tutorial practice list (bank 0 0x29FD.., table 0x29F3, 5 entries): too small in place -> moved to the free bank 0
  area after the redirect hook, table rewritten."""
from fonttool2 import encode

def pad(s, n):
    assert len(s) <= n, (s, n)
    return s + ' ' * (n - len(s))

PAUSE_MENU = (0x4032, bytes.fromhex('16dff4c19cdda4a4a45e46414b2a3cfd14eae09c0ea4a4a4a4a4a4a4a4a4a4a4ff'),
              ['Profile', 'Review', 'Password'])

NOTEBOOK = {  # bank-1 address of the string: English (<= 8)
    0x492A: 'New play', 0x4935: 'Photo', 0x493E: 'Her hat', 0x4947: 'Script', 0x4950: 'Shouting',
    0x495B: 'Voices', 0x4966: 'Sheet', 0x496F: 'Crossbow', 0x497A: 'Guns', 0x4983: 'Ammo',
    0x498C: 'Doc talk', 0x4997: 'Suicide?', 0x49A2: 'Saber', 0x49AB: 'Pills', 0x49B4: 'Off hook',
    0x49BF: 'Ashes', 0x49C8: 'Powder', 0x49D3: 'Jewels', 0x49DE: 'Cipher', 0x49E9: 'Plans',
    0x49F4: 'Note bag', 0x49FF: 'Typeface', 0x4A0A: 'Layout', 0x4A15: 'Hankie', 0x4A20: 'Doc lie',
    0x4A2B: 'Glasses', 0x4A36: 'Seats', 0x4A41: 'Empty', 0x4A4C: 'Actions', 0x4A57: '2 drinks',
}

# Password screen remark (bank 0 0x3DD9, set by code 0x3DB8 `3E D9 E0 B8 3E 3D E0 B9`; read through the message
# engine with $FFB7=1, harmless since the address is in bank 0). Moved to the bank 0 free area, immediates repointed.
PW_SITE = 0x3DB8
PW_ORIG = bytes.fromhex('3ed9e0b83e3de0b9')
PW_TEXT = ["I'd better", 'write down', 'this code.']

# Culprit-selection remark right after the header map in bank 0 (0x23DC, 24 bytes): patched in place (shorter is fine).
CULPRIT_MSG = 0x23DC
CULPRIT_ORIG = bytes.fromhex('fb004c2b439ea44043284d619efd52412f41529d9d9dfdff')
CULPRIT_EN = ['Got it!', 'Culprit is…', '']   # trailing empty row as in the JP

TUTORIAL_TABLE = 0x29F3
TUTORIAL_ORIG = bytes.fromhex('fd29022a082a0c2a122aa4e7cee1ffa449412a4effa43b41ffa4475c3f2bffa4522851 3cff'.replace(' ', ''))
TUTORIAL = [' Conan', ' Kudo', ' Ran', ' Kogoro', ' Hattori']   # 8 cells incl. the leading space

def apply(R, free_at):
    """R: bytearray of the 512 KB ROM being built. free_at: first free byte in bank 0's 0x0061-0x00FF area.
    Returns the new free_at."""
    # pause menu
    a, orig, (i1, i2, i3) = PAUSE_MENU
    o = 0x4000 + a - 0x4000 + 0x0000 + 0x4000 - 0x4000   # bank 1: file offset = 0x4000 + (a - 0x4000)
    o = 1 * 0x4000 + (a - 0x4000)
    assert bytes(R[o:o + len(orig)]) == orig, 'pause menu bytes differ'
    new = encode(pad(i1, 9) + pad(i2, 6)) + b'\xFD' + encode(pad(i3, 16)) + b'\xFF'
    assert len(new) == len(orig)
    R[o:o + len(new)] = new
    # notebook items
    for a, en in NOTEBOOK.items():
        o = 1 * 0x4000 + (a - 0x4000)
        p = o + (2 if R[o] == 0xFB else 0)
        assert R[p + 8] == 0xFF and 0xFF not in R[p:p + 8], 'notebook item %04X has unexpected length' % a
        R[p:p + 8] = encode(pad(en, 8))
    # tutorial list -> bank 0 free area
    assert bytes(R[TUTORIAL_TABLE:TUTORIAL_TABLE + len(TUTORIAL_ORIG)]) == TUTORIAL_ORIG, 'tutorial list differs'
    for i, name in enumerate(TUTORIAL):
        data = encode(name) + b'\xFF'
        assert free_at + len(data) <= 0x100 and all(x == 0xFF for x in R[free_at:free_at + len(data)])
        R[free_at:free_at + len(data)] = data
        R[TUTORIAL_TABLE + 2 * i] = free_at & 0xFF; R[TUTORIAL_TABLE + 2 * i + 1] = free_at >> 8
        free_at += len(data)
    # culprit remark (in place)
    o = CULPRIT_MSG; l = len(CULPRIT_ORIG)
    assert bytes(R[o:o + l]) == CULPRIT_ORIG, 'culprit remark differs'
    data = b'\xFB\x00' + b'\xFD'.join(encode(x) for x in CULPRIT_EN) + b'\xFF'
    assert len(data) <= l
    R[o:o + len(data)] = data
    # password remark
    assert bytes(R[PW_SITE:PW_SITE + 8]) == PW_ORIG, 'password remark code differs'
    data = b'\xFD'.join(encode(l) for l in PW_TEXT) + b'\xFF'
    assert all(len(l) <= 12 for l in PW_TEXT) and free_at + len(data) <= 0x100
    assert all(x == 0xFF for x in R[free_at:free_at + len(data)])
    R[free_at:free_at + len(data)] = data
    R[PW_SITE + 1] = free_at & 0xFF; R[PW_SITE + 5] = free_at >> 8
    free_at += len(data)
    return free_at
