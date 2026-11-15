"""Map text-like regions per bank: runs of bytes that decode as kana/controls, split at FF."""
from chartab2 import char
R = open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read()
def score(seg):
    ok = 0
    for c in seg:
        if c >= 0xF7 or char(c): ok += 1
    return ok / max(1, len(seg))
res = {}
for bank in range(16):
    b = R[bank*0x4000:(bank+1)*0x4000]
    segs = []; s = 0
    for i, c in enumerate(b):
        if c == 0xFF:
            seg = b[s:i]
            if len(seg) >= 8 and score(seg) > 0.97 and sum(1 for x in seg if 0x19 <= x < 0x71 or x >= 0xC0) > len(seg) * 0.4:
                segs.append((s, i + 1))
            s = i + 1
    tot = sum(e - s for s, e in segs)
    res[bank] = segs
    if segs: print('bank %2d: %4d msgs  %6d bytes  first 0x%04x last 0x%04x' % (bank, len(segs), tot, 0x4000 + segs[0][0] if bank else segs[0][0], 0x4000 + segs[-1][1] if bank else segs[-1][1]))
