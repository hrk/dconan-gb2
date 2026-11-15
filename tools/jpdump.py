"""Compact JP reading dump: one message per line, rows joined by ' ', speaker names for {FB xx}."""
import sys
from msgset import build
from make_templates import labels
from translate2 import to_lines
SPK = {}
for r, n in [((0,4),'Conan'),((4,5),'ITEM'),((5,8),'Ran'),((8,10),'Ayumi'),((10,12),'Genta'),((12,16),'Kogoro'),((16,18),'Mitsuhiko'),
             ((18,21),'P12-14'),((21,23),'P15-16'),((23,26),'P17-19'),((26,29),'P1A-1C'),((29,32),'P1D-1F'),((32,35),'P20-22'),
             ((35,38),'P23-25'),((38,40),'P26-27'),((40,43),'P28-2A'),((43,45),'P2B-2C'),((45,48),'Heiji'),((48,49),'P30'),((49,51),'Haibara')]:
    for i in range(*r): SPK[i] = n
def main(bank):
    s, m = build(); lab = labels()
    for (b, a), (l, t) in sorted(m.items()):
        if b != bank: continue
        txt = ' '.join(to_lines(t))
        import re
        txt = re.sub(r'\{FB ([0-9A-F]{2})\}', lambda mm: '<%s:%s>' % (SPK.get(int(mm.group(1),16),'?'), mm.group(1)), txt)
        txt = txt.replace('{PAGE}', ' ‖ ').replace('　', '_')
        print('%02X:%04X %s | %s' % (b, a, ','.join(lab.get((b, a), ['cont'])), txt))
main(int(sys.argv[1], 16))
