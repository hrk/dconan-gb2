"""Confirmed message set: seeds (pointer tables + hardcoded) chained forward through consecutive FF-terminated
messages that parse cleanly and are mostly glyph codes."""
from script2 import tokenize
from chartab2 import char
R = open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read()
def off(b, a): return b * 0x4000 + a - 0x4000
# (bank of table, table addr, n entries, text bank) ; n=None -> read until first pointer target
SEED_TABLES = [
    (0x0B, 0x74C9, None, 0x0B), (0x0A, 0x4000, None, 0x0A), (0x0D, 0x4000, None, 0x0D),
    (0x0E, 0x4000, None, 0x0E), (0x0E, 0x6D85, None, 0x0E),
    (0x08, 0x6A8C, 67, 0x08), (0x08, 0x7C3C, 5, 0x08), (0x09, 0x5B16, None, 0x09), (0x0A, 0x6B05, None, 0x0A), (0x0B, 0x59A9, None, 0x0B),
    (0x0B, 0x4000, None, 0x0B), (0x0B, 0x4945, None, 0x0B), (0x0B, 0x505E, None, 0x0B), (0x0B, 0x54E4, None, 0x0B),
    (0x0B, 0x74ED, 5, 0x0B),
    (0x0B, 0x7507, 19, 0x0B), (0x0D, 0x4086, 12, 0x0D),
    (0x0E, 0x4082, 6, 0x0E), (0x0E, 0x6D8D, 9, 0x0E),
]
HARD = [(0x0B, 0x5754), (0x0B, 0x568A)]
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
    return seeds, msgs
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
