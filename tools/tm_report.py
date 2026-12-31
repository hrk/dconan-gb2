#!/usr/bin/env python3
"""Translation memory report for GB2: find Japanese text that occurs more than once, so the English can be kept
consistent (or deliberately different).

Unit = TURN: the text between two of the control codes the build forces to match between JP and English
({FB xx} portrait, {F9 ..}, {F7}, {FC xx}, {F8 xx}) - in practice one speaker's line. Every turn pairs 1:1 with its
English (build_patch2 refuses a translation whose control codes differ), unlike pages: the English re-wraps, so
English page N is not JP page N.

Sections
  1 SHOULD MATCH   identical JP text (control codes, line and page breaks ignored) but different English.
                   If the JP differs only in control codes (speaker, breaks), that is noted: keep each one's codes.
  2 CONSISTENT     identical JP text, identical English (for reference; console shows counts only).
  3 SHARED PAGES   one JP page found inside different turns that are not identical (repeated explanations, etc.).
  4 FUZZY          turns whose JP is >= THRESHOLD similar (default 75%), grouped into families, each member shown
                   against the family's reference with the JP difference next to the English difference.
English is compared without line breaks, {PAGE}/{W}/{NL} and hyphenation, so re-wrapping is never a difference.
Each member is marked [R] if listed in translation-revised.txt: a group with some members revised and some not is
flagged "PARTLY REVISED" - those are the twins left behind after an edit.

    python3 tm_report.py                     # console report + tm_report.html (in the current directory)
    python3 tm_report.py --partial           # only groups that are partly revised
    python3 tm_report.py --id 0A:5D4D        # only groups containing this message
    python3 tm_report.py --threshold 0.8 --sections 1,4
Options: --revised FILE (default translation-revised.txt in the current directory), --html FILE ('' = none),
         --tdir DIR (default translation/ next to tools/), --min-chars N (default 4), --fuzzy-min-chars N (default 10)
"""
import argparse, os, re, glob, difflib, html, collections

HDR = re.compile(r'^--- ([0-9A-F]{2}:[0-9A-F]{4}) ---')
TURN_CODE = re.compile(r'\{(?:FB|F9|F7|FC|F8)\b[^}]*\}')
ANY_CODE = re.compile(r'\{[^}]*\}')
PAGE_BREAK = re.compile(r'\{PAGE\}|\{W\}')
# portrait id -> speaker (claude/glossary.md)
SPEAKERS = [((0x00, 0x02), 'Conan'), ((0x03, 0x03), 'Conan as Kogoro'), ((0x04, 0x04), 'wristwatch'),
            ((0x05, 0x07), 'Ran'), ((0x08, 0x09), 'Ayumi'), ((0x0A, 0x0B), 'Genta'), ((0x0C, 0x0F), 'Kogoro'),
            ((0x10, 0x11), 'Mitsuhiko'), ((0x12, 0x14), 'Takashi'), ((0x15, 0x16), 'Junko'), ((0x17, 0x19), 'Hikari'),
            ((0x1A, 0x1C), 'Kodama'), ((0x1D, 0x1F), 'Kosaka'), ((0x20, 0x22), 'Saeki'), ((0x23, 0x25), 'Yamate'),
            ((0x26, 0x27), 'Keiko'), ((0x28, 0x2A), 'Nakao'), ((0x2B, 0x2C), 'Sakai'), ((0x2D, 0x2F), 'Heiji'),
            ((0x30, 0x30), 'Kid'), ((0x31, 0x32), 'Haibara')]

def speaker(code):
    m = re.match(r'\{FB ([0-9A-F]{2})\}', code or '')
    if not m: return ''
    v = int(m.group(1), 16)
    for (a, b), n in SPEAKERS:
        if a <= v <= b: return n
    return 'FB %02X' % v

class Turn:
    def __init__(self, mid, n, f, line):
        self.mid, self.n, self.file, self.line = mid, n, f, line   # message id, turn number (1-based), file, line no.
        self.jp_raw, self.en_raw, self.code = '', '', ''
    @property
    def label(self): return '%s t%d' % (self.mid, self.n)
    @property
    def where(self): return '%s:%d' % (self.file, self.line)

def norm_jp(s):            # matching key: no codes, no row/page separators, no spaces
    return re.sub(r'[\s　/]', '', ANY_CODE.sub('', s))

def norm_en(s):            # comparison form: no codes, hyphenation and row breaks undone, spaces collapsed
    s = re.sub(r'(?<=[a-z])-\n(?=[a-z])', '', s)
    s = ANY_CODE.sub(' ', s.replace('\n', ' '))
    return re.sub(r'\s+', ' ', s).strip()

def codes_of(s):           # every control code in order, incl. breaks (for the "differs only in codes" note)
    return re.findall(r'\{[^}]*\}|\n', s)

def has_words(key):        # skip turns that are only punctuation (……, ！？)
    return re.search(r'[ぁ-ゖァ-ヺ一-龯A-Za-z0-9]', key) is not None

def split_turns(text, first_line):
    """text: lines joined with \\n. -> [(code, body, line offset)] cut before every turn code"""
    out, pos = [], 0
    starts = [m.start() for m in TURN_CODE.finditer(text)]
    cuts = sorted(set([0] + starts))
    for i, c in enumerate(cuts):
        end = cuts[i + 1] if i + 1 < len(cuts) else len(text)
        chunk = text[c:end]
        m = TURN_CODE.match(chunk)
        code = m.group(0) if m else ''
        if chunk.strip() or code:
            out.append((code, chunk, first_line + text[:c].count('\n')))
    # a turn made only of codes (e.g. a lone {F9 06}{F7}) is glued to the previous one
    merged = []
    for code, chunk, ln in out:
        if merged and not norm_jp(TURN_CODE.sub('', chunk)) and not re.sub(r'\s', '', ANY_CODE.sub('', chunk)):
            merged[-1] = (merged[-1][0], merged[-1][1] + chunk, merged[-1][2])
        else:
            merged.append((code, chunk, ln))
    return merged

def load(tdir):
    turns = []
    for p in sorted(glob.glob(os.path.join(tdir, 'b*.txt'))):
        f = os.path.basename(p)
        lines = open(p, encoding='utf-8').read().split('\n')
        i = 0
        while i < len(lines):
            m = HDR.match(lines[i])
            if not m: i += 1; continue
            mid, jp, en, en_line = m.group(1), [], [], None
            i += 1
            while i < len(lines) and not HDR.match(lines[i]):
                l = lines[i]
                if l.startswith('# JP | '): jp.append(l[7:])
                elif l.strip() and not l.startswith('#'):
                    if en_line is None: en_line = i + 1
                    en.append(l)
                i += 1
            js = split_turns('\n'.join(jp), 0)
            translated = not (len(en) == 1 and en[0].strip() == 'TODO')
            es = split_turns('\n'.join(en), en_line or 0) if translated else []
            if translated and len(js) != len(es):
                print('WARNING %s: %d JP turns vs %d English turns (control codes differ?) - skipped' % (mid, len(js), len(es)))
                continue
            for n, (code, body, _) in enumerate(js):
                t = Turn(mid, n + 1, f, es[n][2] if es else (en_line or 0))
                t.code, t.jp_raw = code, body
                t.en_raw = es[n][1] if es else 'TODO'
                t.key = norm_jp(body)
                t.en = norm_en(t.en_raw) if es else 'TODO'
                t.pages = [norm_jp(p) for p in PAGE_BREAK.split(body) if norm_jp(p)]
                turns.append(t)
    return turns

def ids_in(path):
    out = set()
    if path and os.path.exists(path):
        for line in open(path, encoding='utf-8'):
            line = line.split('#')[0].strip()
            if line: out.add(line.upper())
    return out

# ---- grouping ---------------------------------------------------------------------------------------------------
def exact_groups(turns, min_chars):
    g = collections.defaultdict(list)
    for t in turns:
        if len(t.key) >= min_chars and has_words(t.key): g[t.key].append(t)
    return [v for v in g.values() if len(v) > 1]

def shared_pages(turns, min_chars):
    """-> [(pages, [(turn, [page numbers])])]: JP pages found in 2+ turns whose whole text differs, one entry per set
    of turns (all the pages they share listed together)"""
    g = collections.defaultdict(list)
    for t in turns:
        for i, p in enumerate(t.pages):
            if len(p) >= min_chars and has_words(p): g[p].append((t, i + 1))
    sets = collections.OrderedDict()
    for p, v in g.items():
        if len({t.key for t, _ in v}) < 2: continue           # identical turns: already in section 1/2
        k = tuple(sorted({(t.mid, t.n) for t, _ in v}))
        e = sets.setdefault(k, ([], {}))
        e[0].append(p)
        for t, n in v: e[1].setdefault(id(t), (t, []))[1].append(n)
    return [(ps, list(m.values())) for ps, m in sets.values()]

def fuzzy_families(turns, threshold, min_chars, cap=200):
    cand = {}
    for t in turns:
        if len(t.key) >= min_chars and has_words(t.key): cand.setdefault(t.key, []).append(t)
    keys = sorted(cand, key=len)
    parent = {k: k for k in keys}
    def find(k):
        while parent[k] != k: parent[k] = parent[parent[k]]; k = parent[k]
        return k
    ratio = {}
    for i, a in enumerate(keys):
        sm = difflib.SequenceMatcher(None, a, autojunk=False)
        for b in keys[i + 1:]:
            if len(a) / len(b) < threshold: break          # sorted by length: the rest are even longer
            sm.set_seq2(b)
            if sm.real_quick_ratio() < threshold or sm.quick_ratio() < threshold: continue
            r = sm.ratio()
            if r >= threshold:
                ratio[(a, b)] = ratio[(b, a)] = r
                parent[find(a)] = find(b)
    fam = collections.defaultdict(list)
    for k in keys:
        if any((k, o) in ratio for o in keys if o != k): fam[find(k)].append(k)
    out = []
    for ks in fam.values():
        ref = max(ks, key=lambda k: (len(cand[k]), len(k)))     # most frequent, then longest
        to_ref = {k: (1.0 if k == ref else difflib.SequenceMatcher(None, ref, k, autojunk=False).ratio()) for k in ks}
        out.append((ref, sorted(ks, key=lambda k: -to_ref[k]), cand, to_ref))
    return sorted(out, key=lambda x: -len(x[1]))

# ---- diffs ------------------------------------------------------------------------------------------------------
def diff_ops(a, b, words):
    A, B = (a.split(' '), b.split(' ')) if words else (list(a), list(b))
    sep = ' ' if words else ''
    ops = [(op, A[i1:i2], B[j1:j2]) for op, i1, i2, j1, j2 in
           difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes()]
    if not words:   # kana: swallow 1-2 character 'equal' islands between changes (かいちょう -> さかい, not 3 edits)
        merged = []
        for i, (op, x, y) in enumerate(ops):
            if (op == 'equal' and len(x) <= 2 and 0 < i < len(ops) - 1) or (op != 'equal' and merged and merged[-1][0] == 'replace'):
                if merged and merged[-1][0] != 'equal':
                    merged[-1] = ('replace', merged[-1][1] + x, merged[-1][2] + y); continue
            if op != 'equal':
                op = 'replace'
                if merged and merged[-1][0] == 'replace':
                    merged[-1] = ('replace', merged[-1][1] + x, merged[-1][2] + y); continue
            merged.append((op, x, y))
        ops = merged
    return [(op, sep.join(x), sep.join(y)) for op, x, y in ops], sep

def diff_console(a, b, words):
    ops, sep = diff_ops(a, b, words)
    parts = []
    for op, x, y in ops:
        if op == 'equal': parts.append(y)
        else:
            if x: parts.append('[-%s-]' % x)
            if y: parts.append('{+%s+}' % y)
    return sep.join(parts)

def diff_html(a, b, words):
    ops, sep = diff_ops(a, b, words)
    parts = []
    for op, x, y in ops:
        if op == 'equal': parts.append(html.escape(y))
        else:
            if x: parts.append('<del>%s</del>' % html.escape(x))
            if y: parts.append('<ins>%s</ins>' % html.escape(y))
    return sep.join(parts)

def jp_show(t):            # rows joined with ' / ', pages with ' ‖ ', no codes
    s = PAGE_BREAK.sub(' ‖ ', ANY_CODE.sub(lambda m: m.group(0) if PAGE_BREAK.match(m.group(0)) else '', t.jp_raw))
    return re.sub(r'\s*\n\s*', ' / ', s).strip(' /‖')

# ---- report -----------------------------------------------------------------------------------------------------
class Report:
    def __init__(self, revised):
        self.rev = revised; self.con = []; self.htm = []
    def mark(self, t): return '[R]' if t.mid in self.rev else '[ ]'
    def status(self, ts):
        r = {t.mid in self.rev for t in ts}
        return 'PARTLY REVISED' if r == {True, False} else ('revised' if r == {True} else '')
    def member(self, t, en_html=None, jp_html=None, note=''):
        sp = speaker(t.code) or ('(notebook)' if t.file == 'b08.txt' else '(no portrait)')
        self.con.append('  %s %-12s %-15s %-12s %s' % (self.mark(t), t.label, t.where, sp, note))
        self.htm.append('<tr class="%s"><td>%s</td><td>%s<br><small>%s</small></td><td>%s</td><td class="jp">%s</td>'
                        '<td>%s</td></tr>' % ('rev' if t.mid in self.rev else '', 'R' if t.mid in self.rev else '',
                                              t.label, t.where, html.escape(sp),
                                              jp_html if jp_html is not None else html.escape(jp_show(t)),
                                              en_html if en_html is not None else html.escape(t.en)))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--tdir', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'translation'))
    ap.add_argument('--revised', default='translation-revised.txt')
    ap.add_argument('--html', default='tm_report.html')
    ap.add_argument('--threshold', type=float, default=0.75)
    ap.add_argument('--min-chars', type=int, default=4)
    ap.add_argument('--fuzzy-min-chars', type=int, default=10)
    ap.add_argument('--sections', default='1,2,3,4')
    ap.add_argument('--partial', action='store_true', help='only groups that are partly revised')
    ap.add_argument('--id', help='only groups containing this message id')
    a = ap.parse_args()
    turns = load(a.tdir)
    if not turns:
        raise SystemExit('no translation files (bNN.txt) found in %s: use --tdir' % os.path.abspath(a.tdir))
    rev = ids_in(a.revised)
    secs = {int(x) for x in a.sections.split(',')}
    R = Report(rev)
    def keep(ts):
        if a.partial and R.status(ts) != 'PARTLY REVISED': return False
        if a.id and a.id.upper() not in {t.mid for t in ts}: return False
        return True

    groups = exact_groups(turns, a.min_chars)
    diff_en = [g for g in groups if len({t.en for t in g}) > 1]
    same_en = [g for g in groups if len({t.en for t in g}) == 1]
    summary = []

    # 1 should match
    sel = [g for g in diff_en if keep(g)]
    summary.append('1 should match: %d groups' % len(sel))
    if 1 in secs:
        R.con.append('=' * 100 + '\n1. SHOULD MATCH - identical Japanese, different English (%d groups)\n' % len(sel) + '=' * 100)
        R.htm.append('<h2>1. Should match <small>identical Japanese, different English (%d groups)</small></h2>' % len(sel))
        for g in sorted(sel, key=lambda g: (-len(g), g[0].mid)):
            g = sorted(g, key=lambda t: (t.mid, t.n))
            codes = {tuple(codes_of(t.jp_raw)) for t in g}
            st = R.status(g)
            note = ('  (JP differs only in control codes: keep each one\'s codes)' if len(codes) > 1 else '')
            R.con.append('\n%s  x%d%s%s' % (jp_show(g[0]), len(g), '  ** ' + st + ' **' if st else '', note))
            R.htm.append('<details open><summary><span class="jp">%s</span> &times;%d %s %s</summary><table>' % (
                html.escape(jp_show(g[0])), len(g), '<b class="partial">%s</b>' % st if st else '', html.escape(note)))
            variants = collections.OrderedDict()
            for t in g: variants.setdefault(t.en, []).append(t)
            ref = max(variants, key=lambda e: len(variants[e]))
            for e, ts in variants.items():
                R.con.append('    EN: %s' % (e if e == ref else diff_console(ref, e, True)))
                for t in ts:
                    R.member(t, en_html=html.escape(e) if e == ref else diff_html(ref, e, True),
                             note='JP codes: %s' % ''.join(c for c in codes_of(t.jp_raw) if c != '\n') if len(codes) > 1 else '')
            R.htm.append('</table></details>')

    # 2 consistent
    sel = [g for g in same_en if keep(g)]
    summary.append('2 consistent: %d groups' % len(sel))
    if 2 in secs:
        R.con.append('\n' + '=' * 100 + '\n2. CONSISTENT - identical Japanese, identical English: %d groups (%d turns), listed in the HTML\n' % (
            len(sel), sum(len(g) for g in sel)) + '=' * 100)
        R.htm.append('<h2>2. Consistent <small>identical Japanese, identical English (%d groups)</small></h2>' % len(sel))
        for g in sorted(sel, key=lambda g: (-len(g), g[0].mid)):
            st = R.status(g)
            if st == 'PARTLY REVISED':
                R.con.append('  %s x%d  ** PARTLY REVISED **  %s' % (jp_show(g[0])[:60], len(g), ' '.join(t.label for t in g)))
            R.htm.append('<details><summary><span class="jp">%s</span> &times;%d %s</summary><table>' % (
                html.escape(jp_show(g[0])), len(g), '<b class="partial">%s</b>' % st if st else ''))
            for t in sorted(g, key=lambda t: (t.mid, t.n)): R.member(t)
            R.htm.append('</table></details>')

    # 4 is computed first: section 3 leaves out turns that are already in one fuzzy family together
    fam = fuzzy_families(turns, a.threshold, a.fuzzy_min_chars)
    family_of = {}
    for i, (ref, keys, cand, ratio) in enumerate(fam):
        for k in keys:
            for t in cand[k]: family_of[(t.mid, t.n)] = i
    # 3 shared pages
    sp = []
    for ps, members in shared_pages(turns, a.min_chars):
        fams = {family_of.get((t.mid, t.n)) for t, _ in members}
        if len(fams) == 1 and None not in fams: continue
        if keep([t for t, _ in members]): sp.append((ps, members))
    summary.append('3 shared pages: %d' % len(sp))
    if 3 in secs:
        R.con.append('\n' + '=' * 100 + '\n3. SHARED PAGES - Japanese pages found inside different turns (%d sets of turns)\n' % len(sp) + '=' * 100)
        R.htm.append('<h2>3. Shared pages <small>Japanese pages found inside different turns (%d sets of turns)</small></h2>' % len(sp))
        for ps, members in sorted(sp, key=lambda x: (-len(x[1]), x[1][0][0].mid)):
            ts = [t for t, _ in members]; st = R.status(ts)
            R.con.append('\nSHARED: %s  (%d turns)%s' % (' ‖ '.join(ps), len(members), '  ** ' + st + ' **' if st else ''))
            R.htm.append('<details open><summary>shared <span class="jp">%s</span> in %d turns %s</summary><table>' % (
                html.escape(' ‖ '.join(ps)), len(members), '<b class="partial">%s</b>' % st if st else ''))
            for t, pgs in sorted(members, key=lambda x: (x[0].mid, x[0].n)):
                R.con.append('    EN: %s' % t.en)
                hj = ' ‖ '.join(('<mark>%s</mark>' if p in ps else '%s') % html.escape(p) for p in t.pages)
                R.member(t, jp_html=hj, note='page %s of %d' % (','.join(map(str, pgs)), len(t.pages)))
            R.htm.append('</table></details>')

    # 4 fuzzy
    fam = [f for f in fam if keep([t for k in f[1] for t in f[2][k]])]
    summary.append('4 fuzzy (>= %d%%): %d families' % (a.threshold * 100, len(fam)))
    if 4 in secs:
        R.con.append('\n' + '=' * 100 + '\n4. FUZZY - Japanese >= %d%% similar (%d families); JP and EN shown as differences from the first member\n' % (
            a.threshold * 100, len(fam)) + '=' * 100)
        R.htm.append('<h2>4. Fuzzy <small>Japanese &ge; %d%% similar (%d families); differences from the first member</small></h2>' % (
            a.threshold * 100, len(fam)))
        for ref, keys, cand, ratio in fam:
            ts = [t for k in keys for t in cand[k]]; st = R.status(ts)
            rt = cand[ref][0]
            R.con.append('\nFAMILY of %d turns%s' % (len(ts), '  ** ' + st + ' **' if st else ''))
            R.htm.append('<details open><summary>family of %d turns %s</summary><table>' % (
                len(ts), '<b class="partial">%s</b>' % st if st else ''))
            for k in keys:
                for t in sorted(cand[k], key=lambda t: (t.mid, t.n)):
                    if k == ref and t is rt:
                        R.con.append('  ref JP: %s\n      EN: %s' % (t.key, t.en))
                        R.member(t, jp_html=html.escape(t.key), note='reference')
                    else:
                        r = ratio[k]
                        R.con.append('  %4s JP: %s\n      EN: %s' % ('same' if k == ref else '%d%%' % int(r * 100), diff_console(rt.key, t.key, False),
                                                                     diff_console(rt.en, t.en, True)))
                        R.member(t, jp_html=diff_html(rt.key, t.key, False),
                                 en_html=diff_html(rt.en, t.en, True), note='same JP as reference' if k == ref else '%d%% similar' % int(r * 100))
            R.htm.append('</table></details>')

    head = 'tm_report: %d turns in %d messages | revised list: %s (%d ids) | %s' % (
        len(turns), len({t.mid for t in turns}), a.revised, len(rev), ' | '.join(summary))
    print(head); print('\n'.join(R.con))
    print('\nConsole diffs: [-removed-] {+added+} relative to the first variant / the family reference. [R] = revised.')
    if a.html:
        css = ('body{font-family:sans-serif;font-size:14px;margin:1.5em} table{border-collapse:collapse;width:100%;margin:.3em 0 1em}'
               'td{border-top:1px solid #ddd;padding:3px 6px;vertical-align:top} td:first-child{width:1.5em;color:#080;font-weight:bold}'
               'td:nth-child(2){white-space:nowrap;width:9em} td:nth-child(3){width:7em;color:#555}'
               '.jp{font-family:"Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif} tr.rev{background:#f2fbf2}'
               'del{background:#fdd;text-decoration:line-through} ins{background:#cfc;text-decoration:none} mark{background:#ff9}'
               '.partial{color:#b00} summary{cursor:pointer;margin-top:.4em} h2 small{font-weight:normal;color:#666}')
        open(a.html, 'w', encoding='utf-8').write(
            '<!DOCTYPE html><html><head><meta charset="utf-8"><title>GB2 translation memory</title><style>%s</style></head>'
            '<body><h1>GB2 translation memory</h1><p>%s</p><p>Diffs: <del>removed</del> <ins>added</ins> relative to the '
            'first variant / the family reference. R = in the revised list. JP rows are separated by /, pages by ‖.</p>%s'
            '</body></html>' % (css, html.escape(head), '\n'.join(R.htm)))
        print('HTML: %s' % os.path.abspath(a.html))

if __name__ == '__main__':
    main()
