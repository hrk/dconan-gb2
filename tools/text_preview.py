#!/usr/bin/env python3
"""Render a string with the Conan GB2 English font -> text_preview.bmp (black on white).

The glyphs are taken from the ROM after fonttool2.apply_font, through the game's own code -> glyph mapping
(chartab2.code_to_glyph), so the preview shows exactly the tiles the patched game draws.

Usage:
  python text_preview.py "Hey, long time no see!"
  python text_preview.py "Line one\\nLine two{NL}Line three" --rom conan2.gb --scale 4 --box

Rows: '\\n' (typed as a literal backslash-n or a real newline) and {NL} start a new row; {PAGE} / {CLR} / {W}
are treated as row breaks too. Rows longer than 12 glyphs are reported (the 13th overwrites the box frame).
ROM: --rom, else $CONAN2_ROM, else conan2.gb. Either the original JP ROM or the built English ROM works:
apply_font writes the same bytes the build does, so on the English ROM it changes nothing.
"""
import argparse, hashlib, os, re, sys

from fonttool2 import CODES, apply_font, glyph_off

BASE_SHA1 = '125db863bad5d48033d0bf94ed808b2b8d34ca2f'
ROW_GLYPHS = 12          # text box width
BREAK_RE = re.compile(r'\\n|\n|\{NL\}|\{PAGE\}|\{CLR\}|\{W\}')


def split_rows(text):
    return BREAK_RE.split(text)


def check(rows):
    """Return a list of problems (unsupported characters, rows wider than the box)."""
    problems = []
    for n, row in enumerate(rows, 1):
        bad = sorted({ch for ch in row if ch not in CODES})
        if bad:
            problems.append('row %d: unsupported character(s) %s' % (n, ' '.join(repr(c) for c in bad)))
        if len(row) > ROW_GLYPHS:
            problems.append('row %d: %d glyphs (max %d): %r' % (n, len(row), ROW_GLYPHS, row))
    return problems


def render(R, rows, scale=3, pad=4, row_gap=8, box=False):
    """Draw rows with the ROM tiles. row_gap = the mark row between text rows in the real box."""
    from PIL import Image, ImageDraw
    cols = max([ROW_GLYPHS if box else 0] + [len(r) for r in rows]) or 1
    W = cols * 8 + pad * 2
    H = max(len(rows), 1) * (8 + row_gap) - row_gap + pad * 2
    img = Image.new('L', (W, H), 255)
    px = img.load()
    for ly, row in enumerate(rows):
        oy = pad + ly * (8 + row_gap)
        for lx, ch in enumerate(row):
            code = CODES.get(ch)
            if code is None:                       # unsupported: grey block so it stands out
                for y in range(8):
                    for x in range(8):
                        px[pad + lx * 8 + x, oy + y] = 170
                continue
            o = glyph_off(code)
            for y in range(8):
                lo, hi = R[o + 2 * y], R[o + 2 * y + 1]
                for x in range(8):
                    c = ((hi >> (7 - x)) & 1) << 1 | ((lo >> (7 - x)) & 1)
                    px[pad + lx * 8 + x, oy + y] = 255 if c == 0 else 0   # any ink -> black
    img = img.resize((W * scale, H * scale), Image.NEAREST)
    if box:                                        # mark the 12-cell box edge (light grey, drawn after scaling)
        d = ImageDraw.Draw(img)
        x = (pad + ROW_GLYPHS * 8) * scale
        d.line([(x, 0), (x, H * scale - 1)], fill=200, width=1)
    return img


def main():
    ap = argparse.ArgumentParser(description='Preview text in the Conan GB2 English font.')
    ap.add_argument('text', help=r'text to render; \n or {NL} for a new row')
    ap.add_argument('--rom', default=os.environ.get('CONAN2_ROM', 'conan2.gb'), help='ROM path (default $CONAN2_ROM or conan2.gb)')
    ap.add_argument('-o', '--output', default='text_preview.bmp', help='output file (default text_preview.bmp)')
    ap.add_argument('--scale', type=int, default=3, help='pixel scale (default 3)')
    ap.add_argument('--gap', type=int, default=8, help='pixels between rows (default 8 = the mark row, as in game)')
    ap.add_argument('--box', action='store_true', help='always 12 cells wide and mark the box edge')
    a = ap.parse_args()

    try:
        R = bytearray(open(a.rom, 'rb').read())
    except OSError as e:
        sys.exit('cannot read ROM: %s (use --rom or set CONAN2_ROM)' % e)
    if len(R) <= 0x8C40 + 16 * 0x100:
        sys.exit('%s is too small to be the Conan GB2 ROM' % a.rom)
    if R[0x134:0x142] != b'DETECTIVCONAN2':
        print('warning: ROM title is %r, not DETECTIVCONAN2' % bytes(R[0x134:0x142]), file=sys.stderr)
    elif len(R) == 0x40000 and hashlib.sha1(R).hexdigest() != BASE_SHA1:
        print('warning: 256 KB ROM but not the base JP v1.0 (SHA-1 differs)', file=sys.stderr)
    apply_font(R)

    rows = split_rows(a.text)
    for p in check(rows):
        print('warning:', p, file=sys.stderr)
    render(R, rows, scale=a.scale, row_gap=a.gap, box=a.box).save(a.output, 'BMP')
    print('%s: %d row(s), %s' % (a.output, len(rows), ' | '.join('%d' % len(r) for r in rows) + ' glyphs'))


if __name__ == '__main__':
    main()
