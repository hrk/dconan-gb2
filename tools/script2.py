"""GB2 text tokenizer (lossless). Message = bytes up to and including FF.
Control codes (bank0 0x0AC8 dispatcher):
  FF end | FE wait | FD newline (3 rows/page, auto-scroll) | FA clear page | F7 (choice/flag)
  FB xx portrait | FC xx | F8 xx | F9 nn [args] script sub-command (args per F9_ARGS)"""
from chartab2 import char
F9_ARGS = {0x00:0,0x01:2,0x02:0,0x03:1,0x04:0,0x05:0,0x06:0,0x07:1,0x08:2,0x09:2,0x0A:0,0x0B:1,0x0C:1,
           0x0D:1,0x0E:0,0x0F:0,0x10:0,0x11:2,0x12:1,0x13:0,0x14:2,0x15:2,0x16:0,0x17:2,0x18:2,0x19:1,
           0x1A:2,0x1B:0,0x1C:0}
ONE_ARG = {0xFB, 0xFC, 0xF8}
CTRL0 = {0xFE: 'W', 0xFD: 'NL', 0xFA: 'CLR', 0xF7: 'F7'}

def tokenize(R, p, limit=4096):
    """Return (tokens, end_offset). token = ('ch', code) | ('c', code, args...) ."""
    toks = []; start = p
    while p - start < limit:
        c = R[p]; p += 1
        if c == 0xFF: toks.append(('c', 0xFF)); return toks, p
        if c in CTRL0: toks.append(('c', c)); continue
        if c in ONE_ARG: toks.append(('c', c, R[p])); p += 1; continue
        if c == 0xF9:
            sub = R[p]; p += 1
            if sub not in F9_ARGS: raise ValueError('bad F9 %02X at %x' % (sub, p - 1))
            n = F9_ARGS[sub]; toks.append(('c', 0xF9, sub) + tuple(R[p:p+n])); p += n; continue
        if c >= 0xF7: raise ValueError('unknown control %02X at %x' % (c, p - 1))
        toks.append(('ch', c))
    raise ValueError('no terminator from %x' % start)

def detokenize(toks):
    out = bytearray()
    for t in toks:
        out.append(t[1]) if t[0] == 'ch' else out.extend(t[1:])
    return bytes(out)

def render(toks):
    s = []
    for t in toks:
        if t[0] == 'ch':
            ch = char(t[1]); s.append(ch if ch else '<%02X>' % t[1])
        elif t[1] == 0xFD: s.append('/')
        elif t[1] == 0xFF: s.append('{END}')
        elif t[1] in CTRL0: s.append('{%s}' % CTRL0[t[1]])
        else: s.append('{' + ' '.join('%02X' % x for x in t[1:]) + '}')
    return ''.join(s)
