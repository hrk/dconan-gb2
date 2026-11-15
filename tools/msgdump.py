import sys
from chartab2 import char
R = open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read()
def off(bank, a): return bank * 0x4000 + (a - 0x4000)
TABLES = [('COM', 0x0B, 0x74C9), ('T0', 0x0A, 0x4000), ('T1', 0x0D, 0x4000), ('T2', 0x0E, 0x4000), ('T3', 0x0E, 0x6D85)]
ARGS = {0xFB: 1, 0xFC: 1, 0xF9: 1, 0xF8: 1}
def decode(bank, a, maxlen=600):
    p = off(bank, a); out = []; n = 0
    while n < maxlen:
        c = R[p]; p += 1; n += 1
        if c == 0xFF: out.append('{END}'); break
        if c == 0xFD: out.append('/'); continue
        if c == 0xFE: out.append('{W}'); continue
        if c == 0xFA: out.append('{CLR}'); continue
        if c == 0xF7: out.append('{F7}'); continue
        if c in ARGS: out.append('{%02X:%02X}' % (c, R[p])); p += 1; n += 1; continue
        ch = char(c)
        out.append(ch if ch else '<%02X>' % c)
    return ''.join(out), p
def table(name, bank, a):
    ptrs = []; t = off(bank, a); first = 0x8000
    i = 0
    while t + 2 * i < off(bank, first) and i < 128:
        v = R[t + 2 * i] | R[t + 2 * i + 1] << 8
        if not 0x4000 <= v < 0x8000: break
        ptrs.append(v); first = min(first, v); i += 1
    return ptrs
if __name__ == '__main__':
    for name, bank, a in TABLES:
        ptrs = table(name, bank, a)
        print('##', name, 'bank %02X' % bank, hex(a), len(ptrs), 'entries, range %04x-%04x' % (min(ptrs), max(ptrs)))
        for i, v in enumerate(ptrs):
            s, end = decode(bank, v)
            print('%s.%03d %02X:%04X %s' % (name, i, bank, v, s))
