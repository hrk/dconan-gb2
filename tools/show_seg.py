import sys, re, honor
JP = honor.jp_texts(); TL = {}
for f,t in honor.load_tl().items(): TL.update(t)
for arg in sys.argv[1:]:
    k, _, seg = arg.partition('@')
    js, es = honor.segments(JP[k]), honor.segments(TL[k])
    for j, e in zip(js, es):
        if seg and seg not in j: continue
        print('==', k); print('JP', honor.clean(j)); print('EN', e); print()
