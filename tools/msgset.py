"""Confirmed message set: seeds (pointer tables + hardcoded) chained forward through consecutive FF-terminated
messages that parse cleanly and are mostly glyph codes."""
from script2 import tokenize
from chartab2 import char
R = open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read()
def off(b, a): return b * 0x4000 + a - 0x4000
# (bank of table, table addr, n entries, text bank) ; n=None -> read until first pointer target
# NB: start/size taken from the code that indexes them (0x16BF -> 08:6A8A, 0x1B17 -> 08:7C38); entry 0 matters.
SEED_TABLES = [
    (0x0B, 0x74C9, None, 0x0B), (0x0A, 0x4000, None, 0x0A), (0x0D, 0x4000, None, 0x0D),
    (0x0E, 0x4000, None, 0x0E), (0x0E, 0x6D85, None, 0x0E),
    (0x08, 0x6A8A, 68, 0x08), (0x08, 0x7C38, 7, 0x08), (0x09, 0x5B16, None, 0x09), (0x0A, 0x6B05, None, 0x0A), (0x0B, 0x59A9, None, 0x0B),
    (0x0B, 0x4000, None, 0x0B), (0x0B, 0x4945, None, 0x0B), (0x0B, 0x505E, None, 0x0B), (0x0B, 0x54E4, None, 0x0B),
    (0x0B, 0x74ED, 5, 0x0B),
    (0x0B, 0x7507, 19, 0x0B), (0x0D, 0x4086, 12, 0x0D),
    (0x0E, 0x4082, 6, 0x0E), (0x0E, 0x6D8D, 9, 0x0E),
    (0x01, 0x4BF6, None, 0x01),   # character profiles (pause menu -> Profile), code 0x3907
]
HARD = [(0x0B, 0x5754), (0x0B, 0x568A),
        # bank 15 = bomb-defusal minigame (hidden case D), set via 0F:441E/442A (bank 0F explicit)
        (0x0F, 0x4433), (0x0F, 0x4485), (0x0F, 0x4539), (0x0F, 0x453D), (0x0F, 0x4575), (0x0F, 0x45B3)]
# Data blocks that happen to parse as text right after a real message (found while translating). The chain stops there.
NOT_TEXT = {(0x08, 0x7C8F), (0x0A, 0x6ABB), (0x0B, 0x4945), (0x0B, 0x595F), (0x08, 0x7C38), (0x0B, 0x54E4)}
def good(t):
    ch = sum(1 for x in t if x[0] == 'ch')
    return ch >= 2 and all(char(x[1]) for x in t if x[0] == 'ch')
def read_table(tb, ta, n):
    out = []; p = off(tb, ta); first = 0x8000; i = 0
    while (n is None and p + 2*i < off(tb, first) and i < 128) or (n is not None and i < n):
        v = R[p + 2*i] | R[p + 2*i + 1] << 8
        if not 0x4000 <= v < 0x8000: break
        out.append(v); first = min(first, v); i += 1
    return out
def build():
    seeds = set(HARD)
    for tb, ta, n, xb in SEED_TABLES:
        for v in read_table(tb, ta, n): seeds.add((xb, v))
    msgs = {}
    for b, a in sorted(seeds):
        first = True
        while (b, a) not in msgs and (b, a) not in NOT_TEXT:
            try: t, e = tokenize(R, off(b, a), 0x4000)
            except Exception: break
            if e > off(b, 0x8000): break
            if not (good(t) or (first and all(char(x[1]) for x in t if x[0] == 'ch'))): break
            first = False
            msgs[(b, a)] = (e - off(b, a), t)
            a = a + (e - off(b, a))
    # entry points INSIDE another message (e.g. 0F:4485 inside 0F:4433): cut the outer message there. Its first part
    # has no FF and runs on into the next one; relocate keeps them adjacent, so this still works.
    for (b, a) in sorted(seeds):
        for (mb, ma), (l, t) in list(msgs.items()):
            if mb == b and ma < a < ma + l:
                n = 0; cut = []
                for x in t:
                    if ma + n >= a: break
                    cut.append(x); n += len(x) - 1
                assert ma + n == a, 'entry %02X:%04X is not on a token boundary' % (b, a)
                msgs[(mb, ma)] = (n, cut)
    return seeds, msgs

def is_split(t):
    return not (t and t[-1][0] == 'c' and t[-1][1] == 0xFF)
if __name__ == '__main__':
    seeds, msgs = build()
    bad = [s for s in seeds if s not in msgs]
    print('seeds', len(seeds), 'messages', len(msgs), 'bytes', sum(l for l, _ in msgs.values()))
    print('seeds that failed to parse:', [('%02X:%04X' % s) for s in sorted(bad)])
    from msgscan import scan
    extra = [(b, a) for b, a, l, t in scan() if (b, a) not in msgs]
    print('scanner candidates not in confirmed set:', len(extra))
    from script2 import render
    for b, a in extra: print('  %02X:%04X %s' % (b, a, render(tokenize(R, off(b, a), 1500)[0])[:90]))
