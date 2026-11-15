"""In-game font test: first dialogue (0B:5754) replaced by English pages. -> ../build/font_test2.gb"""
from msgset import build as msgbuild, R as ORIG
from relocate import build
from fonttool2 import encode, apply_font
def msg(pages, portrait=0x00):
    out = bytearray([0xFB, portrait])
    for i, page in enumerate(pages):
        for j, line in enumerate(page):
            assert len(line) <= 12, line
            out += encode(line)
            if j < len(page) - 1: out.append(0xFD)
        out += bytes([0xFE, 0xFA]) if i < len(pages) - 1 else bytes([0xFE, 0xFF])
    return bytes(out)
PAGES = [["ROW ONE 0123", "ROW TWO 4567", "ROW 3 ABCDEF", "ROW 4 GHIJKL"],
         ["Hey, long", "time no see!", "How've you"],
         ["been? (Huh?)", "jumpy quick", "gray fog..."],
         ["Pack my box:", "five dozen", "liquor jugs;"],
         ["\"Train No.3\"", "A-Z & a-z/", "0-9 <ok> …"]]
seeds, msgs = msgbuild()
R, placed, end = build(ORIG, msgs, {(0x0B, 0x5754): msg(PAGES)})
apply_font(R)
from relocate import fix_header; fix_header(R)
open('../build/font_test2.gb', 'wb').write(R)
