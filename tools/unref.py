from script2 import tokenize
from msgdump import TABLES, table, off, R
import collections
cov = {}
for name, bank, a in TABLES:
    for v in table(name, bank, a): cov[(bank, v)] = name
cov[(0x0B, 0x5754)] = 'hard'
# all messages = chain: walk each text bank from known starts forward through consecutive messages
TEXT_BANKS = (8, 9, 10, 11, 13, 14)
msgs = {}
for bank in TEXT_BANKS:
    base = bank*0x4000
    for i in range(0x4000):
        if i == 0 or R[base+i-1] == 0xFF:
            try: t, e = tokenize(R, base+i, 1500)
            except Exception: continue
            if e <= base+0x4000 and sum(x[0]=='ch' for x in t) >= 4 and any(x[0]=='c' and x[1] in (0xFB,0xFD) for x in t):
                msgs[(bank, 0x4000+i)] = e-(base+i)
refs = collections.defaultdict(list)
for i in range(len(R)-1):
    v = R[i] | R[i+1] << 8
    for bank in TEXT_BANKS:
        if (bank, v) in msgs: refs[(bank, v)].append(i)
nore = [k for k in msgs if k not in cov and not refs[k]]
print('messages found', len(msgs), 'bytes', sum(msgs.values()))
print('in known tables', sum(1 for k in msgs if k in cov))
print('referenced somewhere', sum(1 for k in msgs if refs[k]))
print('no reference at all', len(nore), sum(msgs[k] for k in nore), 'bytes')
for k in nore[:15]: print('  %02X:%04X len %d' % (k[0], k[1], msgs[k]))
# where do references live?
regions = collections.Counter()
for k in msgs:
    for o in refs[k]: regions[(o//0x4000, k[0])] += 1
print('ref locations (ref bank, text bank): count', sorted(regions.items()))
