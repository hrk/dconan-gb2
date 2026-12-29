"""Scan the JP script for honorifics (name + さん/くん/ちゃん/さま/...). Used to build honorifics.md."""
import re, collections, msgset
from script2 import tokenize, render
seeds, msgs = msgset.build()
JP = {}
for (b, a), (l, t) in msgs.items():
    JP['%02X:%04X' % (b, a)] = render(t).replace('/', '').replace('{W}', '').replace('{PAGE}', '')
HON = ['せんせい', 'ちゃん', 'くん', 'さん', 'さま', 'どの', 'はん', 'けいぶ', 'チャン', 'クン', 'サン']
pat = re.compile('([ぁ-ゖァ-ヺー]{1,6}?)(' + '|'.join(HON) + ')')
if __name__ == '__main__':
    c = collections.Counter()
    for k, s in JP.items():
        for h in HON:
            for m in re.finditer(h, s):
                c[(s[max(0, m.start()-5):m.start()], h)] += 1
    for (pre, h), n in sorted(c.items(), key=lambda x: (x[0][1], x[0][0][::-1])):
        print('%3d %8s|%s' % (n, pre, h))
