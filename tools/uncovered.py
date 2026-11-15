from script2 import tokenize, render
from msgdump import TABLES, table, off, R
cov = set()
for name, bank, a in TABLES:
    for v in table(name, bank, a):
        t, e = tokenize(R, off(bank, v)); cov.update(range(off(bank, v), e))
cov.update(range(off(0x0B,0x5754), tokenize(R, off(0x0B,0x5754))[1]))
import textmap
for bank in (1, 8, 9, 10, 11, 13, 14):
    unc = [(s, e) for s, e in textmap.res[bank] if not any((bank*0x4000+x) in cov for x in range(s, e))]
    print('bank %d: %d text-like blocks not covered, %d bytes' % (bank, len(unc), sum(e - s for s, e in unc)))
    for s, e in unc[:4]:
        try: r = render(tokenize(R, bank*0x4000+s)[0])
        except Exception as ex: r = str(ex)
        print('   %02X:%04X %s' % (bank, 0x4000+s, r[:100]))
