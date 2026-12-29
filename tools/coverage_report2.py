#!/usr/bin/env python3
"""Coverage report for GB2: which messages were seen in play (translation-coverage.txt, written by dualPyBoy2.py),
which are translated (translation/bNN.txt) and which were re-read after playing (translation-revised.txt).

    python3 coverage_report2.py                   # per-file summary
    python3 coverage_report2.py --missing         # seen in play but still TODO
    python3 coverage_report2.py --pending         # seen + translated but not yet revised
    python3 coverage_report2.py --show 0A:40D3    # print the block of one message
Options: --coverage FILE  --revised FILE (default: in the current directory)
         --tdir DIR (default: translation/ next to tools/, wherever you run it from)"""
import argparse, os, re, glob
HDR = re.compile(r'^--- ([0-9A-F]{2}:[0-9A-F]{4}) ---')

def ids_in(path):
    out = set()
    if os.path.exists(path):
        for line in open(path, encoding='utf-8'):
            line = line.split('#')[0].strip()
            if line: out.add(line.upper())
    return out

def blocks(tdir):
    """-> {id: (file, text_lines, translated?)}"""
    res = {}
    for p in sorted(glob.glob(os.path.join(tdir, '*.txt'))):
        cur = None
        for line in open(p, encoding='utf-8').read().split('\n'):
            m = HDR.match(line)
            if m: cur = m.group(1); res[cur] = [os.path.basename(p), [line]]; continue
            if cur: res[cur][1].append(line)
    for k, (f, lines) in res.items():
        body = [l for l in lines[1:] if l.strip() and not l.startswith('#')]
        res[k] = (f, lines, not (len(body) == 1 and body[0].strip() == 'TODO'))
    return res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--coverage', default='translation-coverage.txt')
    ap.add_argument('--revised', default='translation-revised.txt')
    # translation/ sits next to tools/: find it from the script's own location, not from the current directory
    ap.add_argument('--tdir', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'translation'))
    ap.add_argument('--missing', action='store_true'); ap.add_argument('--pending', action='store_true')
    ap.add_argument('--show')
    a = ap.parse_args()
    B = blocks(a.tdir)
    if not B:
        raise SystemExit('no translation files (bNN.txt) found in %s: use --tdir' % os.path.abspath(a.tdir))
    seen = ids_in(a.coverage); rev = ids_in(a.revised)
    if a.show:
        print('\n'.join(B[a.show.upper()][1]).rstrip()); return
    if a.missing or a.pending:
        for k in sorted(seen):
            if k not in B: continue
            f, _, tr = B[k]
            if (a.missing and not tr) or (a.pending and tr and k not in rev): print(k, f)
        return
    print('%-8s %6s %6s %6s %8s %8s' % ('file', 'msgs', 'transl', 'seen', 'seen-TODO', 'to-revise'))
    tot = [0] * 5
    for f in sorted(set(v[0] for v in B.values())):
        ks = [k for k, v in B.items() if v[0] == f]
        row = [len(ks), sum(B[k][2] for k in ks), sum(k in seen for k in ks),
               sum(k in seen and not B[k][2] for k in ks), sum(k in seen and B[k][2] and k not in rev for k in ks)]
        tot = [x + y for x, y in zip(tot, row)]
        print('%-8s %6d %6d %6d %8d %8d' % (f, *row))
    print('%-8s %6d %6d %6d %8d %8d' % ('TOTAL', *tot))
    bad = [k for k in seen | rev if not re.match(r'^[0-9A-F]{2}:[0-9A-F]{4}$', k)]
    if bad: print('WARNING: ids not in GB2 format BB:AAAA (a GB1 SnnMnnn file?):', ' '.join(sorted(bad)[:10]))
    unknown = seen - set(B)
    if unknown: print('ids in coverage log without a block:', ' '.join(sorted(unknown)))

if __name__ == '__main__':
    main()
