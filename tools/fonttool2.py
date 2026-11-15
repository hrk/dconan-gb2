#!/usr/bin/env python3
"""English glyphs for Conan GB2 (Giwaku no Gouka Ressha).

The lowercase / punctuation art is copied unchanged from the GB1 fonttool.py (same 6x8 cell in tile columns 1-6,
'#' = black, '.' = white) for visual coherence between the two patches. GB2's own capitals and digits are solid
black (no grey pixels) on the same grid, so they are kept as they are.

Font: bank2:0x4C40 (file 0x8C40), glyph g at 0x8C40 + 16*g. Text code c -> glyph via bank0 0x0E6F
(chartab2.code_to_glyph). New glyphs go into hiragana slots reached by PLAIN codes 0x20-0x47 (glyph = code + 0x30),
so no dakuten/handakuten mark is ever drawn for them. The password screen uses only digits and capitals."""
from chartab2 import code_to_glyph

FONT_OFF = 0x8C40

def G(*rows):
    rows = list(rows)
    while len(rows) < 8: rows.append("......")
    assert len(rows) == 8 and all(len(r) == 6 for r in rows), rows
    return rows

E = "......"
GLYPHS = {
 'a': G(E,E,".####.","....##",".#####","##..##",".#####"),
 'b': G("##....","##....","#####.","##..##","##..##","##..##","#####."),
 'c': G(E,E,".####.","##..##","##....","##..##",".####."),
 'd': G("....##","....##",".#####","##..##","##..##","##..##",".#####"),
 'e': G(E,E,".####.","##..##","######","##....",".####."),
 'f': G("..###.",".##...","#####.",".##...",".##...",".##...",".##..."),
 'g': G(E,E,".#####","##..##","##..##",".#####","....##",".####."),
 'h': G("##....","##....","#####.","##..##","##..##","##..##","##..##"),
 'i': G("..##..",E,".###..","..##..","..##..","..##..",".####."),
 'j': G("...##.",E,"..###.","...##.","...##.","...##.","...##.",".###.."),
 'k': G("##....","##....","##..##","##.##.","####..","##.##.","##..##"),
 'l': G(".###..","..##..","..##..","..##..","..##..","..##..",".####."),
 'm': G(E,E,"##.##.","######","#.##.#","#.##.#","#.##.#"),
 'n': G(E,E,"#####.","##..##","##..##","##..##","##..##"),
 'o': G(E,E,".####.","##..##","##..##","##..##",".####."),
 'p': G(E,E,"#####.","##..##","##..##","#####.","##....","##...."),
 'q': G(E,E,".#####","##..##","##..##",".#####","....##","....##"),
 'r': G(E,E,"#.###.","##..##","##....","##....","##...."),
 's': G(E,E,".#####","##....",".####.","....##","#####."),
 't': G(E,".##...","#####.",".##...",".##...",".##.##","..###."),
 'u': G(E,E,"##..##","##..##","##..##","##..##",".#####"),
 'v': G(E,E,"##..##","##..##","##..##",".####.","..##.."),
 'w': G(E,E,"#.##.#","#.##.#","#.##.#","######",".#..#."),
 'x': G(E,E,"##..##",".####.","..##..",".####.","##..##"),
 'y': G(E,E,"##..##","##..##","##..##",".#####","....##",".####."),
 'z': G(E,E,"######","...##.","..##..",".##...","######"),
 ',': G(E,E,E,E,"..##..","..##..",".##...",".#...."),
 '.': G(E,E,E,E,E,"..##..","..##.."),
 "'": G("..##..","..##..",".##...",E),
 '"': G(".##.##",".##.##",".#..#.",E),
 ':': G(E,E,"..##..","..##..",E,"..##..","..##.."),
 ';': G(E,E,"..##..","..##..",E,"..##..","..##..",".##..."),
 '-': G(E,E,E,E,".####.",E),
 '(': G("..##..",".##...","##....","##....","##....",".##...","..##.."),
 ')': G("..##..","...##.","....##","....##","....##","...##.","..##.."),
 '/': G("....##","....##","...##.","..##..",".##...","##....","##...."),
 '&': G(".###..","##.##.",".###..","###.##","##.###","##..##",".###.#"),
 '<': G(E, E, "...##.", ".##...", "##....", ".##...", "...##."),
 '>': G(E, E, ".##...", "...##.", "....##", "...##.", ".##..."),
 '…': G(E, E, E, E, E, "#.#.#.", "#.#.#."),
}

NEW_CHARS = "abcdefghijklmnopqrstuvwxyz" + ",.'\":;-()/&<>…"
NEW_CODE_BASE = 0x20
CODES = {}
for i, ch in enumerate(NEW_CHARS): CODES[ch] = NEW_CODE_BASE + i
# pre-existing GB2 glyphs we keep (code -> glyph = code - 0x78)
CODES.update({' ': 0xA4, '!': 0x9E, '?': 0xA1, '+': 0xA5, '~': 0xA9, '[': 0xB2, ']': 0xB3})
for i in range(10): CODES[str(i)] = 0x78 + i
for i in range(26): CODES[chr(65 + i)] = 0x82 + i
assert max(CODES[c] for c in NEW_CHARS) < 0x58   # stay in the plain-code range 0x19-0x57

def tile_bytes(rows):
    out = bytearray()
    for r in rows:
        bits = 0
        for x, c in enumerate("." + r + "."):
            if c == '#': bits |= 0x80 >> x
        out += bytes([bits, bits])          # both planes => colour 3 (black)
    return bytes(out)

def glyph_off(code):
    g, mark = code_to_glyph(code)
    assert mark == '', 'code %02X draws a mark' % code
    return FONT_OFF + 16 * g

def apply_font(R):
    for ch in NEW_CHARS:
        o = glyph_off(CODES[ch]); R[o:o + 16] = tile_bytes(GLYPHS[ch])
    return R

def encode(s):
    """English text -> codes (KeyError on unsupported characters)."""
    return bytes(CODES[ch] for ch in s)

def render_text(R, lines, scale=4, pad=4, row_gap=8):
    """Draw lines through the ROM's own code->glyph mapping and tiles (row_gap = mark row of the real box)."""
    from PIL import Image
    pal = [255, 170, 85, 0]
    W = 12 * 8 + pad * 2; H = len(lines) * (8 + row_gap) + pad * 2
    img = Image.new('L', (W, H), 255); px = img.load()
    for ly, l in enumerate(lines):
        for lx, ch in enumerate(l):
            o = glyph_off(CODES[ch])
            for y in range(8):
                lo, hi = R[o + y * 2], R[o + y * 2 + 1]
                for x in range(8):
                    px[pad + lx * 8 + x, pad + ly * (8 + row_gap) + y] = pal[((hi >> (7 - x)) & 1) << 1 | ((lo >> (7 - x)) & 1)]
    return img.resize((W * scale, H * scale), Image.NEAREST)

if __name__ == '__main__':
    import sys
    R = bytearray(open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read())
    apply_font(R)
    render_text(R, ["ABCDEFGHIJKL", "MNOPQRSTUVWX", "YZ0123456789", "abcdefghijkl", "mnopqrstuvwx",
                    "yz!?,.'\":;-", "()/&<>…+~", "Conan: The", "Deluxe Train", "Hey, long", "time no see!",
                    "How've you", "been? (Huh?)"]).save(sys.argv[1] if len(sys.argv) > 1 else '../build/font_preview.png')
