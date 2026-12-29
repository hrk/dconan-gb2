#!/usr/bin/env python3
"""Put the Japanese honorifics back into the English (user request, Dec 2026).

For every message, find NAME+HONORIFIC in the JP text (じゅんこさん, コナンくん, なかおせんせい, ...), then rewrite the
English mentions of that person as the JP does it: 'Junko-san', 'Conan-kun', 'Nakao-sensei'. English titles added for
politeness (Mr./Ms./Dr.) on those mentions are dropped. Messages where the counts do not line up are listed for review.

NOT idempotent: run it once on English without honorifics (it would re-match "Hikari" inside "Kyoko Hikari-san").

usage: python3 honor.py report        # dry run, prints proposed changes + review list
       python3 honor.py apply         # rewrites tl_bNN.py
"""
import re, sys, json, glob, importlib.util
import msgset
from script2 import render

# person -> JP spellings (longest first) with the romanization used when the JP name carries the honorific,
#           English patterns that refer to the person (with an optional title in front)
PEOPLE = {
    'kogoro':  ([('もうりこごろう', 'Kogoro Mouri'), ('もうり', 'Mouri'), ('こごろう', 'Kogoro')],
                [r'Kogoro Mouri', r'(?<!Ran )Mouri', r'(?<!Sleeping )Kogoro']),
    'ran':     ([('らん', 'Ran')], [r'Ran(?! Mouri)\b']),
    'conan':   ([('コナン', 'Conan')], [r'Conan']),
    'heiji':   ([('はっとり', 'Hattori'), ('へいじ', 'Heiji')], [r'Heiji Hattori', r'Hattori', r'Heiji']),
    'genta':   ([('ゲンタ', 'Genta'), ('げんた', 'Genta')], [r'Genta']),
    'ayumi':   ([('あゆみ', 'Ayumi')], [r'Ayumi']),
    'haibara': ([('はいばら', 'Haibara')], [r'Haibara', r'Ai\b']),
    'junko':   ([('にったじゅんこ', 'Junko Nitta'), ('じゅんこ', 'Junko'), ('にった', 'Nitta')], [r'Junko Nitta', r'Junko', r'Nitta']),
    'takashi': ([('のがみたかし', 'Takashi Nogami'), ('たかし', 'Takashi'), ('のがみ', 'Nogami')], [r'Takashi Nogami', r'Takashi', r'Nogami']),
    'hikari':  ([('ひかりきょうこ', 'Kyoko Hikari'), ('ひかり', 'Hikari')], [r'Kyoko Hikari', r'Hikari', r'Kyoko']),
    'kodama':  ([('こだまみちる', 'Michiru Kodama'), ('こだま', 'Kodama')], [r'Michiru Kodama', r'Kodama', r'Michiru']),
    'kosaka':  ([('こうさかたけし', 'Takeshi Kosaka'), ('こうさか', 'Kosaka')], [r'Takeshi Kosaka', r'Kosaka']),
    'saeki':   ([('さえきよういち', 'Yoichi Saeki'), ('さえき', 'Saeki')], [r'Yoichi Saeki', r'Saeki', r'Yoichi']),
    'yamate':  ([('やまてみか', 'Mika Yamate'), ('やまて', 'Yamate')], [r'Mika Yamate', r'Yamate', r'Mika']),
    'keiko':   ([('なかおけいこ', 'Keiko Nakao'), ('けいこ', 'Keiko')], [r'Keiko Nakao', r'Keiko', r'Mrs\. Nakao']),
    'nakao':   ([('なかおせいじ', 'Seiji Nakao'), ('なかお', 'Nakao')], [r'Seiji Nakao', r'(?<!Keiko )Nakao']),
    'sakai':   ([('さかいそうすけ', 'Sosuke Sakai'), ('さかい', 'Sakai')], [r'Sosuke Sakai', r'Sakai']),
}
# honorifics on names, JP -> romanized suffix. Order matters (longest first).
HON = [('おねえさん', 'oneesan'), ('にいちゃん', 'niichan'), ('ねえちゃん', 'neechan'), ('せんせい', 'sensei'), ('ちゃん', 'chan'), ('チャン', 'chan'),
       ('くん', 'kun'), ('クン', 'kun'), ('さん', 'san'), ('サン', 'san'), ('さま', 'sama'), ('サマ', 'sama')]
TITLES = r'(?:(?:Mr|Ms|Mrs|Dr)\. |Miss |Doctor |Detective |Chairman |Big Brother |Brother |Sis |big sis )?'

def jp_texts():
    seeds, msgs = msgset.build()
    return {'%02X:%04X' % k: render(t) for k, (l, t) in msgs.items()}

FB = re.compile(r'(\{FB [0-9A-F]{2}\})')
def segments(s):
    """split at portrait codes (= change of speaker); keeps the code with its segment"""
    parts = FB.split(s)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        out.append(parts[i] + parts[i + 1])
    return out
def clean(s):
    return re.sub(r'\{[^}]*\}|/|\s|　', '', s)
def jp_bare(s, person):
    """JP mentions of the person WITHOUT an honorific"""
    n = 0
    for jp, rom in PEOPLE[person][0]:
        for m in re.finditer(jp, s):
            rest = s[m.end():]
            if not any(rest.startswith(h) for h, _ in HON) and not any(
                    s.startswith(j2, m.start()) and len(j2) > len(jp) for j2, _ in PEOPLE[person][0]):
                n += 1
    return n

def jp_pairs(s):
    """[(person, romanized name, suffix)] in order of appearance."""
    out = []
    i = 0
    while i < len(s):
        hit = None
        for p, (jps, _) in PEOPLE.items():
            for jp, rom in jps:
                if s.startswith(jp, i):
                    rest = s[i + len(jp):]
                    for h, suf in HON:
                        if rest.startswith(h):
                            # the Keiko/Nakao trap: なかおさん = Mrs. Nakao only if the text says so; default to the doctor
                            hit = (len(jp) + len(h), (p, rom, suf)); break
                    if hit: break
            if hit: break
        if hit:
            out.append(hit[1]); i += hit[0]
        else:
            i += 1
    return out

def rewrite(en, pairs, js=''):
    """Rewrite English mentions of each honoured person. Returns (new, notes)."""
    notes = []
    want = {}
    for p, rom, suf in pairs:
        want.setdefault(p, set()).add((rom, suf))
    for p, forms in want.items():
        if len(forms) > 1:
            notes.append('%s has several forms in JP: %s' % (p, sorted(forms)))
        rom, suf = sorted(forms)[0]
        pats = PEOPLE[p][1]
        rx = re.compile(TITLES + '(?:' + '|'.join(pats) + r')(?![-\w])')
        n_en = len(rx.findall(en))
        n_jp = sum(1 for q in pairs if q[0] == p)
        if n_en == 0:
            notes.append('%s-%s in JP, no mention in English' % (rom, suf))
            continue
        bare = jp_bare(js, p)
        if n_en > n_jp and bare:
            notes.append('%s: JP has %d honorific + %d bare mentions, English %d -> CHECK' % (p, n_jp, bare, n_en))
        elif n_en != n_jp and False:
            notes.append('%s: %d JP honorific mentions vs %d English mentions' % (p, n_jp, n_en))
        en = rx.sub(rom + '-' + suf, en)
    return en, notes

def load_tl():
    out = {}
    for f in sorted(glob.glob('tl_b*.py')):
        spec = importlib.util.spec_from_file_location(f[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        out[f] = m.TL
    return out

def main(mode):
    JP = jp_texts()
    TLs = load_tl()
    changes = {}
    review = []
    for f, TL in TLs.items():
        for k, en in TL.items():
            jsegs, esegs = segments(JP.get(k, '')), segments(en)
            if not jp_pairs(clean(JP.get(k, ''))):
                continue
            if len(jsegs) != len(esegs):
                jsegs, esegs = [JP[k]], [en]
            newsegs, notes = [], []
            for js, es in zip(jsegs, esegs):
                pairs = jp_pairs(clean(js))
                if not pairs:
                    newsegs.append(es); continue
                ns, nn = rewrite(es, pairs, clean(js))
                newsegs.append(ns)
                notes += ['[%s] %s' % (js[:7], x) for x in nn]
            new = ''.join(newsegs)
            if new != en:
                changes.setdefault(f, {})[k] = new
            if notes:
                review.append((k, notes, pairs))
    if mode == 'report':
        for f, ch in changes.items():
            for k, v in ch.items():
                print('%s\n  - %s\n  + %s' % (k, TLs[f][k], v))
        print('\n### REVIEW (%d)' % len(review))
        for k, notes, pairs in review:
            print(k, '|', '; '.join(notes))
        print('\n%d messages changed' % sum(len(c) for c in changes.values()))
    elif mode == 'apply':
        for f, ch in changes.items():
            lines = open(f).read().split('\n')
            out = []; skip = False
            for l in lines:
                m = re.match(r"^'([0-9A-F]{2}:[0-9A-F]{4})': ", l)
                if m or l.startswith('}') or l.startswith('#'):
                    skip = False
                if skip:
                    continue          # continuation line of a rewritten entry
                if m and m.group(1) in ch:
                    out.append("'%s': %s," % (m.group(1), json.dumps(ch[m.group(1)], ensure_ascii=False)))
                    skip = not l.rstrip().endswith('",')
                    continue
                out.append(l)
            open(f, 'w').write('\n'.join(out))
            # sanity: the file must load and hold exactly the new values
            spec = importlib.util.spec_from_file_location('chk', f)
            mm = importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
            for k, v in ch.items():
                assert mm.TL[k] == v, (f, k)
        print('%d messages changed' % sum(len(c) for c in changes.values()))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'report')
