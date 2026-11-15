"""For every FF-delimited message start in text banks, find 16-bit LE references anywhere in ROM; cluster into tables."""
from script2 import tokenize
R = open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read()
import collections
TEXT_BANKS = (8, 9, 10, 11, 13, 14)
starts = {}
for bank in TEXT_BANKS:
    base = bank * 0x4000
    cands = [0] + [i + 1 for i in range(0x3FFF) if R[base + i] == 0xFF]
    for s in cands:
        try:
            t, e = tokenize(R, base + s, limit=1500)
        except Exception: continue
        if e - (base+s) >= 6 and e <= base + 0x4000 and sum(1 for x in t if x[0]=='ch') >= 4:
            starts.setdefault(0x4000 + s, []).append(bank)
idx = collections.defaultdict(list)
for i in range(len(R) - 1):
    v = R[i] | R[i + 1] << 8
    if v in starts: idx[i].append(v)
# cluster consecutive word hits (stride 2 or 3)
offs = sorted(idx)
clusters = []
for stride in (2, 3):
    used = set()
    for o in offs:
        if o in used: continue
        run = [o]
        while run[-1] + stride in idx: run.append(run[-1] + stride)
        if len(run) >= 4:
            used.update(run); clusters.append((o, stride, len(run)))
for o, st, n in sorted(clusters):
    print('table @%05x (bank %d:%04x) stride %d, %d entries, first ptrs %s' % (o, o//0x4000, 0x4000+o%0x4000 if o>=0x4000 else o, st, n, [hex(R[o+st*k]|R[o+st*k+1]<<8) for k in range(min(4,n))]))
