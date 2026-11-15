from script2 import tokenize, detokenize, render
from msgdump import TABLES, table, off, R
bad = 0; n = 0; unk = 0
for name, bank, a in TABLES:
    for i, v in enumerate(table(name, bank, a)):
        n += 1
        try:
            toks, end = tokenize(R, off(bank, v))
        except ValueError as e:
            bad += 1; print(name, i, e); continue
        assert detokenize(toks) == R[off(bank, v):end]
        if end > off(bank, 0x8000): print('crosses bank', name, i)
        r = render(toks)
        if '<' in r: unk += 1; print(name, i, r[:120])
print(n, 'messages', bad, 'parse errors', unk, 'with unknown glyph codes')
