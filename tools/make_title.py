#!/usr/bin/env python3
"""English title screen: replaces 疑惑の豪華列車 (and its furigana) under the CONAN logo.

Title fonts and layout by the user (originally a stand-alone PNG tool); integrated into the build by Claude.

Two ways to use it:
  python3 make_title.py        -> debug PNGs, as the original tool did:
                                  title_en.png, title_en_4x.png, title_en_zoom.png,
                                  subtitle_font_specimen.png, subtitle_font_specimen_6x.png
                                  plus title_en_rom.png = the screen as the PATCHED ROM will draw it (tiles + map),
                                  which must be identical to title_en.png.
                                  Input: title_jp.png in the current directory if present (a PyBoy screenshot of the
                                  original title screen), else the screen is rendered from the ROM ($CONAN2_ROM, default
                                  conan2.gb) and also saved as title_jp.png.
  build_patch2.py              -> calls apply(R) on the ROM being built.

How the screen is stored (see claude/NOTES.md, "Title screen"):
  - tiles: block 02:43AC (0x087B codec), loaded at $8800 by graphics group 0 (load-table entry 4 at 0x036C; entry 1 at
    0x0360 points to the same block but no group uses it). Signed addressing: map index 0x80-0xFF = block tiles 0-127,
    0x00-0x7F = block tiles 128+. 173 tiles, ends exactly where the font starts (02:4C40).
  - map: raw 20x18 bytes at bank 1 0x62C4, copied by 01:5F7B (LD HL,$62C4 / LD DE,$9800 / LD BC,$1412 / CALL $0809).
  - palette BGP = E4: colour value = shade (0 white .. 3 black); PyBoy draws them as the 4 colours below.
apply() renders the original screen from the ROM, draws the English over it, then turns every changed 8x8 cell back
into tiles: identical cells share a tile, tiles only used by changed cells are recycled, unused indices of the block
are used next, and only then is the block extended. The map is patched in place; the block is written back in place
if it fits, else at the free tail of bank 2 with both load-table pointers updated. The result is checked by rendering
the patched ROM again: it must be pixel-identical to the English image.
"""
import os
from PIL import Image

WHITE, LIGHT, DARK, BLACK = (255, 255, 255), (153, 153, 153), (85, 85, 85), (0, 0, 0)
SHADES = [WHITE, LIGHT, DARK, BLACK]          # BGP E4: value 0..3
COL = {'#': BLACK, '+': DARK, '-': LIGHT}

# Title font: Mincho-flavoured caps, 7 rows. Thick 2px verticals, hairline
# horizontals, uroko-style hooks on bar ends, grey anti-aliasing like the kanji.
TITLE = {
'T': ["######",
      "+.##.#",
      "..##..",
      "..##..",
      "..##..",
      "..##..",
      ".-##-."],
'H': ["##+.+##",
      "##...##",
      "##...##",
      "#######",
      "##...##",
      "##...##",
      "##-.-##"],
'E': ["######",
      "##..-#",
      "##....",
      "####+.",
      "##....",
      "##..-#",
      "######"],
'S': [".####+",
      "##..-#",
      "###-..",
      ".####.",
      "..-###",
      "#-..##",
      "+####."],
'U': ["##+.+##",
      "##...##",
      "##...##",
      "##...##",
      "##...##",
      "+##-##+",
      ".-###-."],
'P': ["#####-",
      "##..##",
      "##..##",
      "#####-",
      "##....",
      "##....",
      "##+..."],
'I': ["+##+",
      ".##.",
      ".##.",
      ".##.",
      ".##.",
      ".##.",
      "+##+"],
'C': [".-###+",
      "+#-..#",
      "##....",
      "##....",
      "##....",
      "+#-..+",
      ".-###-"],
'O': [".-###-.",
      "+#-.-#+",
      "##...##",
      "##...##",
      "##...##",
      "+#-.-#+",
      ".-###-."],
'G': [".-####+",
      "+#-...#",
      "##.....",
      "##..###",
      "##...##",
      "+#-..##",
      ".-####+"],
'R': ["#####-",
      "##..##",
      "##..##",
      "####+.",
      "##.##.",
      "##.-##",
      "##+.##"],
'A': ["..-#+..",
      "..+##..",
      "..#-##.",
      ".-#.##.",
      ".#####.",
      "-#...##",
      "#+...##"],
'N': ["##-.-#",
      "###-.#",
      "#-##.#",
      "#.##-#",
      "#.-###",
      "#..-##",
      "#+..##"],
' ': ["...."] * 7,
}

# Subtitle font: tiny sans, 3px wide, x-height 4, ascender 6, descender 1.
def sub(asc, x=None, d=None):
    w = len((asc or x)[0])
    rows = (asc if asc else ['.' * w] * 2 + x) + [d or '.' * w]
    return rows
SUB = {
'E': sub(["###", "#..", "##.", "#..", "#..", "###"]),
'n': sub(None, ["##.", "#.#", "#.#", "#.#"]),
'g': sub(None, [".##", "#.#", ".##", "..#"], "##."),
'l': sub(["#", "#", "#", "#", "#", "#"]),
'i': sub(["#", ".", "#", "#", "#", "#"]),
's': sub(None, [".##", "#..", "..#", "##."]),
'h': sub(["#..", "#..", "##.", "#.#", "#.#", "#.#"]),
'f': sub([".##", "#..", "##.", "#..", "#..", "#.."]),
'a': sub(None, [".##", "#.#", "#.#", ".##"]),
't': sub(["...", ".#.", "###", ".#.", ".#.", "..#"]),
'r': sub(None, ["#.#", "##.", "#..", "#.."]),
'o': sub(None, [".#.", "#.#", "#.#", ".#."]),
'v': sub(None, ["#.#", "#.#", ".#.", ".#."]),
'.': sub(None, [".", ".", ".", "#"]),
'0': sub([".#.", "#.#", "#.#", "#.#", "#.#", ".#."]),
'1': sub([".#.", "##.", ".#.", ".#.", ".#.", "###"]),
'2': sub([".#.", "#.#", "..#", ".#.", "#..", "###"]),
'3': sub(["##.", "..#", ".#.", "..#", "..#", "##."]),
'4': sub(["#.#", "#.#", "#.#", "###", "..#", "..#"]),
'5': sub(["###", "#..", "##.", "..#", "..#", "##."]),
'6': sub([".##", "#..", "##.", "#.#", "#.#", ".#."]),
'7': sub(["###", "..#", "..#", ".#.", ".#.", ".#."]),
'8': sub([".#.", "#.#", ".#.", "#.#", "#.#", ".#."]),
'9': sub([".#.", "#.#", "#.#", ".##", "..#", "##."]),
' ': sub(["..", "..", "..", "..", "..", ".."]),
}

# ---- layout -----------------------------------------------------------------------------------------------------
REGION = (25, 57, 136, 82)                    # X0, Y0, X1, Y1: blanked to white (inside the logo frame)
VERSION = ''                                  # If not empty, remember to prepend a space, eg: ' v1.0'
LINES = [                                     # (font, text, top row); each line is centred between X0 and X1
    (TITLE, 'THE SUSPICIOUS', 57),
    (TITLE, 'GORGEOUS TRAIN', 66),
    (SUB, 'English fan translation' + VERSION, 75),
]

def rows_for(font, s):
    h = len(next(iter(font.values())))
    out = [''] * h
    for i, ch in enumerate(s):
        g = font[ch]
        assert len(g) == h and len({len(r) for r in g}) == 1, ch
        for r in range(h):
            out[r] += g[r] + ('.' if i < len(s) - 1 else '')
    return out

def blit(px, font, s, x0, x1, top):
    rows = rows_for(font, s)
    w = len(rows[0])
    sx = x0 + (x1 - x0 + 1 - w) // 2
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in COL:
                px[sx + x, top + y] = COL[c]
    return sx, w

def render_en(jp, verbose=False):
    """English title screen drawn over the original one (PIL image, 160x144)."""
    im = jp.convert('RGB').copy()
    px = im.load()
    X0, Y0, X1, Y1 = REGION
    for y in range(Y0, Y1 + 1):
        for x in range(X0, X1 + 1):
            px[x, y] = WHITE
    for font, text, top in LINES:
        r = blit(px, font, text, X0, X1, top)
        if verbose: print('%-30r x=%d width=%d' % (text, r[0], r[1]))
    assert {c for _, c in im.getcolors()} <= set(SHADES), 'only the 4 Game Boy shades are allowed'
    return im

# ---- ROM side ---------------------------------------------------------------------------------------------------
BANK2 = 2 * 0x4000
BLOCK = 0x43AC                                # tiles, bank 2
TABLE_PTRS = (0x0362, 0x036E)                 # load-table src pointers that name the block (dest $8800 before each)
MAP = 0x62C4                                  # bank 1 raw 20x18 map (file offset == address in bank 1)
MAP_SITE = 0x5F7B                             # 01:5F7B  LD HL,$62C4
KEEP = {0x8C}                                 # 8800-range tile used by the menus drawn after the title: never touch

def _slot(idx):                               # map index -> tile number in the block (signed addressing at $8800)
    return idx - 0x80 if idx >= 0x80 else idx + 0x80

def _index(slot):
    return slot + 0x80 if slot < 0x80 else slot - 0x80

def _tile_pixels(t):
    return [[((t[2 * y] >> (7 - x)) & 1) | (((t[2 * y + 1] >> (7 - x)) & 1) << 1) for x in range(8)] for y in range(8)]

def _cell_tile(px, c, r):
    out = bytearray(16)
    for y in range(8):
        lo = hi = 0
        for x in range(8):
            v = SHADES.index(px[c * 8 + x, r * 8 + y])
            lo |= (v & 1) << (7 - x); hi |= (v >> 1) << (7 - x)
        out[2 * y], out[2 * y + 1] = lo, hi
    return bytes(out)

def _read_block(R):
    from gfxcodec import decode
    ptrs = [R[p] | R[p + 1] << 8 for p in TABLE_PTRS]
    assert all(R[p - 1] == 0x88 for p in TABLE_PTRS) and len(set(ptrs)) == 1, 'title load-table entries changed'
    data, size = decode(R, BANK2 + ptrs[0] - 0x4000)
    return ptrs[0], bytearray(data), size

def render_rom(R):
    """The title screen exactly as the game draws it from this ROM (tiles + map, BGP E4)."""
    assert bytes(R[MAP_SITE:MAP_SITE + 3]) == bytes([0x21, MAP & 0xFF, MAP >> 8]), 'title map pointer changed'
    _, tiles, _ = _read_block(R)
    im = Image.new('RGB', (160, 144)); px = im.load()
    for r in range(18):
        for c in range(20):
            s = _slot(R[MAP + 20 * r + c])
            for y, row in enumerate(_tile_pixels(tiles[16 * s:16 * s + 16])):
                for x, v in enumerate(row):
                    px[c * 8 + x, r * 8 + y] = SHADES[v]
    return im

def apply(R, verbose=True):
    """Patch ROM bytearray R in place (tiles, map, maybe block location). Returns the English image."""
    from gfxcodec import encode, decode
    start, tiles, size = _read_block(R)
    ntiles = len(tiles) // 16
    jp = render_rom(R)
    en = render_en(jp)
    pj, pe = jp.load(), en.load()
    mp = bytearray(R[MAP:MAP + 360])
    changed = [(r, c) for r in range(18) for c in range(20)
               if any(pj[c * 8 + x, r * 8 + y] != pe[c * 8 + x, r * 8 + y] for y in range(8) for x in range(8))]
    chg = set(changed)
    kept = {mp[20 * r + c] for r in range(18) for c in range(20) if (r, c) not in chg} | KEEP
    used = {mp[i] for i in range(360)}
    by_content = {}                              # tile bytes -> index, for tiles that stay
    for i in sorted(kept):
        by_content.setdefault(bytes(tiles[16 * _slot(i):16 * _slot(i) + 16]), i)
    # free indices: tiles used only by changed cells, then indices of the block nobody uses
    recycled = sorted(used - kept)
    unused = [_index(s) for s in range(ntiles) if _index(s) not in used]
    pool = recycled + unused
    new_count = 0
    for r, c in changed:
        t = _cell_tile(pe, c, r)
        if t not in by_content:
            if pool:
                i = pool.pop(0)
            else:                                # extend the block
                i = _index(len(tiles) // 16)
                assert len(tiles) // 16 < 256 and i < 0x80, 'title tile block full'
                tiles += bytes(16)
            s = _slot(i)
            tiles[16 * s:16 * s + 16] = t
            by_content[t] = i
            new_count += 1
        mp[20 * r + c] = by_content[t]
    R[MAP:MAP + 360] = mp
    enc = encode(bytes(tiles))
    assert decode(enc, 0)[0] == bytes(tiles)
    if len(enc) <= size:
        where = start
    else:                                        # free tail of bank 2 (after the blocks moved by gfxpatch)
        where = 0x4000 + len(bytes(R[BANK2:BANK2 + 0x4000]).rstrip(b'\xff')) + 1
        assert where + len(enc) <= 0x8000, 'no room in bank 2 for the title tiles (%d bytes)' % len(enc)
        for p in TABLE_PTRS:
            R[p], R[p + 1] = where & 0xFF, where >> 8
    R[BANK2 + where - 0x4000:BANK2 + where - 0x4000 + len(enc)] = enc
    assert render_rom(R).tobytes() == en.tobytes(), 'patched title screen differs from the English image'
    if verbose:
        print('title: %d cells changed, %d new tiles (%d recycled + %d unused indices available), block %d -> %d tiles, '
              '%d -> %d bytes at 02:%04X' % (len(changed), new_count, len(recycled), len(unused), ntiles,
                                             len(tiles) // 16, size, len(enc), where))
    return en

# ---- stand-alone: debug PNGs ------------------------------------------------------------------------------------
def main():
    if os.path.exists('title_jp.png'):
        jp = Image.open('title_jp.png').convert('RGB')
        print('input: title_jp.png')
    else:
        rom = os.environ.get('CONAN2_ROM', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conan2.gb'))
        jp = render_rom(bytearray(open(rom, 'rb').read()))
        jp.save('title_jp.png')
        print('input: rendered from %s (saved as title_jp.png)' % rom)
    im = render_en(jp, verbose=True)
    im.save('title_en.png')
    im.resize((640, 576), Image.NEAREST).save('title_en_4x.png')
    im.crop((16, 48, 146, 90)).resize((130 * 8, 42 * 8), Image.NEAREST).save('title_en_zoom.png')

    # specimen of the subtitle font
    lines = ['English fan translation v1.0', '0123456789 . v', 'v0.9  v1.2.3  v10.45  v2026.12']
    sp = Image.new('RGB', (130, 10 * len(lines) + 4), WHITE)
    spx = sp.load()
    for i, l in enumerate(lines):
        blit(spx, SUB, l, 0, 129, 2 + i * 10)
    sp.save('subtitle_font_specimen.png')
    sp.resize((sp.width * 6, sp.height * 6), Image.NEAREST).save('subtitle_font_specimen_6x.png')

    # what the patched ROM will show (needs the original ROM)
    rom = os.environ.get('CONAN2_ROM', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conan2.gb'))
    if os.path.exists(rom):
        R = bytearray(open(rom, 'rb').read())
        if render_rom(R).tobytes() != jp.tobytes():
            print('note: title_jp.png differs from the ROM\'s title screen; title_en_rom.png is built from the ROM')
        apply(R).save('title_en_rom.png')
        render_rom(R).resize((640, 576), Image.NEAREST).save('title_en_rom_4x.png')

if __name__ == '__main__':
    main()
