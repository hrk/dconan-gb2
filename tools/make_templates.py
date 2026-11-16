#!/usr/bin/env python3
"""Generate translation/bNN.txt templates (one per original text bank). Never overwrites an existing file."""
import os, sys
from msgset import build, read_table, SEED_TABLES, HARD, R, off
from translate2 import to_lines
from relocate import prefix_len

TABLE_NAMES = {
    (0x0B, 0x74C9): 'COM', (0x0A, 0x4000): 'CASE_A', (0x0D, 0x4000): 'CASE_B', (0x0E, 0x4000): 'CASE_C',
    (0x0E, 0x6D85): 'CASE_D', (0x01, 0x4BF6): 'PROFILE', (0x08, 0x6A8C): 'NOTE', (0x08, 0x7C3C): 'NOTE2', (0x09, 0x5B16): 'FINALE_C',
    (0x0A, 0x6B05): 'FINALE_A', (0x0B, 0x59A9): 'FINALE_B',
}
BANK_TITLES = {0x01: 'character profiles (pause menu)', 0x08: 'deduction notebook texts', 0x09: 'accusation scene (bytecode table 09:5B16)',
               0x0A: 'case table 0A:4000 + accusation scene 0A:6B05', 0x0B: 'common texts, first dialogue, endings',
               0x0D: 'case table 0D:4000', 0x0E: 'case tables 0E:4000 and 0E:6D85 (hidden case?)', 0x0F: 'bomb-defusal minigame (hidden case D)'}

def labels():
    lab = {}
    for tb, ta, n, xb in SEED_TABLES:
        name = TABLE_NAMES.get((tb, ta), 'T%02X_%04X' % (tb, ta))
        for i, v in enumerate(read_table(tb, ta, n)):
            lab.setdefault((xb, v), []).append('%s.%03d' % (name, i))
    for k in HARD: lab.setdefault(k, []).append('HARDCODED')
    return lab

def main(outdir='../translation'):
    os.makedirs(outdir, exist_ok=True)
    seeds, msgs = build(); lab = labels()
    banks = sorted(set(b for b, a in msgs))
    for bank in banks:
        path = os.path.join(outdir, 'b%02X.txt' % bank)
        if os.path.exists(path): print('exists, skipped:', path); continue
        out = ['# GB2 translation file: bank %02X - %s' % (bank, BANK_TITLES.get(bank, '')),
               '# Format: see translate2.py. Replace TODO with English lines; keep every {..} control code.', '']
        for (b, a) in sorted(k for k in msgs if k[0] == bank):
            l, t = msgs[(b, a)]
            tag = ' '.join(lab.get((b, a), ['(continuation)']))
            out.append('--- %02X:%04X ---  %s' % (b, a, tag))
            for line in to_lines(t): out.append('# JP | ' + line)
            if l < prefix_len(t) + 4: out.append('# (too short to relocate: leave TODO)')
            out.append('TODO'); out.append('')
        open(path, 'w', encoding='utf-8').write('\n'.join(out))
        print('wrote', path, sum(1 for k in msgs if k[0] == bank), 'messages')

if __name__ == '__main__':
    main(*sys.argv[1:])
