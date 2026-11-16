#!/usr/bin/env python3
"""Menu screens drawn from tile maps (compressed with the 0x087B codec, decoded to $D000 and copied to the BG map).
Map index n -> tile n of block 02:6604 (loaded at $9000): 'A'-'Z' = 0x30-0x49, '0'-'9' = 0x26-0x2F, blank = 0x8C.
Each map is edited row by row: only kana / mark tiles are replaced (the frame and other tiles are verified unchanged),
re-encoded, and written back in place if it fits, else appended to bank 15's free space with the LD HL repointed."""
from gfxcodec import decode, encode

BLANK = 0x8C
KANA = set(range(0x09, 0x10)) | set(range(0x1A, 0x20)) | set(range(0x4B, 0x60)) | {0x0A, 0x0F, 0x61, 0x71}   # 0x61/0x71: blank tiles

def tile_of(ch):
    if ch == ' ': return BLANK
    if 'A' <= ch <= 'Z': return 0x30 + ord(ch) - ord('A')
    if '0' <= ch <= '9': return 0x26 + ord(ch) - ord('0')
    raise KeyError(ch)

# (name, LD-HL site in bank 15, block address, {row: (col, text)}, rows to blank out (marks above kana))
MAPS = [
    ('title menu', 0x5ACC, 0x5B12, {4: (5, 'NEW GAME'), 9: (5, 'CONTINUE'), 14: (5, 'OPTIONS')}, []),
    ('options',    0x5AE1, 0x5C00, {3: (3, 'TEXT SPEED'), 7: (6, 'FAST'), 10: (6, 'NORMAL'), 13: (6, 'SLOW')}, [2]),
    ('password',   0x578B, 0x57D5, {2: (4, 'PASSWORD')}, [1]),
]
# bank-0 maps (must fit in place: bank 0 has no free space). (name, LD-HL site, block, rows, mark rows, width)
MAPS0 = [
    ('password display', 0x1965, 0x1B30, {4: (3, 'P A S S W O R D')}, [3]),   # spaced: fits in 136 bytes
]

def edit_map(m, rows, blanks, name):
    m = bytearray(m)
    for r in blanks:
        for c in range(20):
            if m[20 * r + c] in KANA: m[20 * r + c] = BLANK
    for r, (col, text) in rows.items():
        # clear the kana of this row, then write the text
        for c in range(20):
            if m[20 * r + c] in KANA: m[20 * r + c] = BLANK
        for i, ch in enumerate(text):
            assert m[20 * r + col + i] == BLANK, '%s: cell %d,%d not free (%02X)' % (name, r, col + i, m[20 * r + col + i])
            m[20 * r + col + i] = tile_of(ch)
    return bytes(m)

def apply0(R):
    for name, site, addr, rows, blanks in MAPS0:
        assert R[site] == 0x21 and (R[site + 1] | (R[site + 2] << 8)) == addr, name
        orig, size = decode(R, addr)
        new = edit_map(orig, rows, blanks, name)
        enc = encode(new); assert decode(enc, 0)[0] == new
        assert len(enc) <= size, '%s: %d > %d bytes' % (name, len(enc), size)
        R[addr:addr + len(enc)] = enc

def apply(R, free15):
    """R: ROM bytearray. free15: first free address in bank 15. Returns new free15."""
    B = 15 * 0x4000
    for name, site, addr, rows, blanks in MAPS:
        assert R[B + site - 0x4000] == 0x21 and (R[B + site - 0x3FFF] | R[B + site - 0x3FFE] << 8) == addr, name
        orig, size = decode(R, B + addr - 0x4000)
        new = edit_map(orig, rows, blanks, name)
        enc = encode(new)
        assert decode(enc, 0)[0] == new
        if len(enc) <= size:
            R[B + addr - 0x4000: B + addr - 0x4000 + len(enc)] = enc
        else:
            assert free15 + len(enc) <= 0x8000
            R[B + free15 - 0x4000: B + free15 - 0x4000 + len(enc)] = enc
            R[B + site - 0x3FFF] = free15 & 0xFF; R[B + site - 0x3FFE] = free15 >> 8
            free15 += len(enc)
    return free15

if __name__ == '__main__':
    R = bytearray(open('conan2.gb', 'rb').read())
    for name, site, addr, rows, blanks in MAPS:
        orig, size = decode(R, 15 * 0x4000 + addr - 0x4000)
        new = edit_map(orig, rows, blanks, name)
        print(name, 'orig', size, 'new', len(encode(new)))
        for r in range(1, 17):
            print('  ' + ''.join(' ' if x == BLANK else (chr(0x41 + x - 0x30) if 0x30 <= x < 0x4A else ('#' if x in KANA else '.')) for x in new[20 * r:20 * r + 20]))

# ---- graphic headers in block 02:5892 (loaded at $9400 -> map index 0x40+t; bank-2 load table at 0x035C) ------
# "はんにんしめい" (culprit selection): tiles 0-5, raw 7x2 map at bank0 0x23CE (mark row + 40 41 42 41 43 44 45), copied
#   by code 0x2274. -> "CULPRIT" in cells 2-7 = tiles 0..5 (cell 1 blank).
# "プロフィール" (profile / naming screens): tiles 8-12, raw map rows (mark 89 + 48 49 48 4A 4B 4C 8C) at 0x36CE/0x36E2
#   and 0x3829/0x3830 -> "PROFILE" in cells 1-6 = tiles 8,9,13,10,11,12 (tile 13 is blank and referenced nowhere).
# Text drawn in the thin 1-px style of the original kana (header_art.py). The bigger block no longer fits before the
# next block (02:5BED), so 5BED is moved to the free tail of bank 2 and its load-table pointer (0x037A) updated.
TABLE_5892, TABLE_5BED = 0x0376, 0x037A          # src pointers in the load table (dest byte just before)
BLK_5892, BLK_5BED = 0x5892, 0x5BED
HEADERS = [  # (word, tiles for the 6 text cells, [(mark row addr, text row addr, orig mark, orig text, new text)])
    ('CULPRIT', [0, 1, 2, 3, 4, 5],
     [(0x23CE, 0x23D5, '8c8c8c8c8c8c8c', '40414241434445', '8c404142434445')]),
    ('PROFILE', [8, 9, 13, 10, 11, 12],
     [(0x36CE, 0x36E2, '898c8c8c8c8c8c', '4849484a4b4c8c', '48494d4a4b4c8c'),
      (0x3829, 0x3830, '898c8c8c8c8c8c', '4849484a4b4c8c', '48494d4a4b4c8c')]),
]

def apply_headers(R):
    from header_art import render, to_tiles
    B = 2 * 0x4000
    def ptr(at): return R[at] | (R[at + 1] << 8)
    assert R[TABLE_5892 - 1] == 0x94 and ptr(TABLE_5892) == BLK_5892
    assert R[TABLE_5BED - 1] == 0x90 and ptr(TABLE_5BED) == BLK_5BED
    data, size = decode(R, B + BLK_5892 - 0x4000)
    assert BLK_5892 + size == BLK_5BED
    nxt, nsize = decode(R, B + BLK_5BED - 0x4000)
    # move 5BED to the free tail of bank 2
    free = 0x4000 + len(bytes(R[B:B + 0x4000]).rstrip(b'\xff')) + 1
    enc_n = encode(nxt); assert decode(enc_n, 0)[0] == nxt and free + len(enc_n) <= 0x8000
    R[B + free - 0x4000:B + free - 0x4000 + len(enc_n)] = enc_n
    R[TABLE_5BED] = free & 0xFF; R[TABLE_5BED + 1] = free >> 8
    # redraw headers
    data = bytearray(data)
    assert not any(data[16 * 13:16 * 14]), 'tile 13 is not blank'
    for word, tiles, maps in HEADERS:
        for cell, tile in zip(to_tiles(render(word, 48)), tiles):
            data[16 * tile:16 * tile + 16] = cell
        for m, t, om, ot, nt in maps:
            assert bytes(R[m:m + 7]).hex() == om and bytes(R[t:t + 7]).hex() == ot, '%s header map differs' % word
            R[m:m + 7] = bytes([0x8C] * 7); R[t:t + 7] = bytes.fromhex(nt)
    enc = encode(bytes(data)); assert decode(enc, 0)[0] == bytes(data)
    assert len(enc) <= size + nsize, 'header block too big even with 5BED moved'
    R[B + BLK_5892 - 0x4000:B + BLK_5892 - 0x4000 + len(enc)] = enc
    return len(enc), size + nsize
