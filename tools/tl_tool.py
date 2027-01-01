#!/usr/bin/env python3
"""Write translation/bNN.txt from a dict of English prose (tl_bNN.py).

Source string per message: English sentences with the original control codes in place, e.g.
    '{FB 19}Hello, everyone! I\\'m the actress Kyoko Hikari.{F9 01 00 10}{F9 02}'
* text is word-wrapped: 12 glyphs per row, 11 on the 3rd row of a page (that cell is under the blinking arrow);
  a 4th row starts a new page automatically, as in the game.
* {PAGE} = wait + clear (FE FA), {W} = wait (FE), '\\n' = forced new row (choice lists), '\\f' = forced page.
* other {..} codes are copied verbatim (zero width) and must match the JP (the build checks).
* a value of None or missing key = TODO (keeps the JP)."""
import re, os
from make_templates import labels
from msgset import build as msgbuild
from translate2 import to_lines
from relocate import prefix_len

def split_word(word, room):
    """Split a word that does not fit in `room` glyphs: prefer an existing hyphen, then a dictionary
    hyphenation point (pyphen, en_US), else a hard break. Returns (head incl. '-', tail)."""
    best = None
    for i, ch in enumerate(word):                       # existing hyphen: 'N-nonsense'
        if ch == '-' and 0 < i + 1 <= room and i + 1 < len(word): best = (word[:i + 1], word[i + 1:])
    if best: return best
    try:
        import pyphen
        core = re.match(r"^(\W*)([A-Za-z']+)(.*)$", word)
        if core:
            pre, w, post = core.groups()
            pos = [p for p in pyphen.Pyphen(lang='en_US').positions(w)
                   if len(pre) + p + 1 <= room and p >= 3 and len(w) - p >= 3]
            if pos:
                p = max(pos); return pre + w[:p] + '-', w[p:] + post
    except ImportError:
        pass
    return word[:room - 1] + '-', word[room - 1:]

TOK = re.compile(r'(\{[^}]*\}|\n|\f| )')

PAGE_END = re.compile(r'\{PAGE\}|\{W\}|\{CLR\}|\{F7\}')

def fix_choices(lines):
    """The choice cursor is drawn at rows 2 and 3 of the box: the two option rows before {F7} must be rows 2-3 of
    one box. If the question wrapped to several rows (or follows other rows on its page), end the row before the
    question's last row with {PAGE}, so the last box is: question (1 row) / option 1 / option 2."""
    out = list(lines)
    for i, l in enumerate(out):
        if '{F7}' not in l or i < 2: continue
        head = l.split('{F7}')[0]
        row = 0                                   # row of line i inside its box
        for j in range(i - 1, -1, -1):
            if PAGE_END.search(out[j]): break
            row += 1
        if '{F7}' in head: continue
        if row % 3 != 2 and i >= 3 and not PAGE_END.search(out[i - 3]):
            out[i - 3] += '{PAGE}'
    return out

def wrap(src):
    items = [x for x in TOK.split(src) if x != '']
    lines = ['']; width = [0]; row = [0]           # row index inside the page
    def cap(): return 11 if row[0] % 3 == 2 else 12
    def newline():
        lines.append(''); width[0] = 0; row[0] += 1
    def newpage(tok):
        lines[-1] += tok; lines.append(''); width[0] = 0; row[0] = 0
    pending_space = False; forced = False
    for it in items:
        if it == ' ':
            if forced: lines[-1] += ' '; width[0] += 1      # leading spaces of a forced row (choice cursor column)
            else: pending_space = width[0] > 0
            continue
        if it == '\n': newline(); pending_space = False; forced = True; continue
        forced = False
        if it in ('{F7}', '{CLR}'):                         # box restarts after a choice / clear
            lines[-1] += it; width[0] = 0; row[0] = 0; pending_space = False; continue
        if it == '\f' or it == '{PAGE}': newpage('{PAGE}'); pending_space = False; forced = True; continue
        if it == '{W}': newpage('{W}'); pending_space = False; forced = True; continue
        if it.startswith('{'):
            lines[-1] += it; continue
        w = len(it)
        need = w + (1 if pending_space else 0)
        if width[0] + need <= cap():
            lines[-1] += (' ' if pending_space else '') + it; width[0] += need
        else:
            if width[0] > 0: newline()
            while len(it) > cap():                  # word longer than a whole row: hyphenate
                head, tail = split_word(it, cap())
                lines[-1] += head; newline(); it = tail
            lines[-1] += it; width[0] = len(it)
        pending_space = False
    trailing_nl = src.endswith('\n')
    while len(lines) > 1 and lines[-1] == '': lines.pop()
    if trailing_nl: lines[-1] += '{NL}'          # keep a trailing newline (FD before FF) as in the JP
    return fix_choices(lines)

BANK_TITLE = {}
def write_bank(bank, tl, outdir='../translation'):
    from make_templates import BANK_TITLES
    seeds, msgs = msgbuild(); lab = labels()
    out = ['# GB2 translation file: bank %02X - %s' % (bank, BANK_TITLES.get(bank, '')),
           '# Generated from tools/tl_b%02X.py by tl_tool.py: edit here OR there, not both (re-running overwrites).' % bank,
           '# Format: see translate2.py.', '']
    done = 0
    for (b, a) in sorted(k for k in msgs if k[0] == bank):
        l, t = msgs[(b, a)]
        key = '%02X:%04X' % (b, a)
        out.append('--- %s ---  %s' % (key, ' '.join(lab.get((b, a), ['(continuation)']))))
        for line in to_lines(t): out.append('# JP | ' + line)
        if l < prefix_len(t) + 4: out.append('# (too short to relocate: leave TODO)')
        src = tl.get(key)
        if src is None: out.append('TODO')
        else: out.extend(wrap(src)); done += 1
        out.append('')
    unknown = set(tl) - {'%02X:%04X' % k for k in msgs if k[0] == bank}
    if unknown: raise SystemExit('unknown ids in tl_b%02X: %s' % (bank, sorted(unknown)))
    path = os.path.join(outdir, 'b%02X.txt' % bank)
    open(path, 'w', encoding='utf-8').write('\n'.join(out))
    print('wrote %s: %d / %d translated' % (path, done, sum(1 for k in msgs if k[0] == bank)))

if __name__ == '__main__':
    for l in wrap("{FB 19}Hello, everyone! I'm the actress Kyoko Hikari. I'm so happy to be on such a wonderful tour.{F9 01 00 10}{F9 02}"): print(repr(l))
    for l in wrap("{FB 00}Investigate more?\n Yes\n No{F9 06}{F7}{FB 00}Back to the weapons room, then.{F9 0D 1D}"): print(repr(l))
