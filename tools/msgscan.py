"""Enumerate all dialogue messages (FF-delimited, tokenizable) in text banks."""
from script2 import tokenize
R = open(__import__('os').environ.get('CONAN2_ROM', 'conan2.gb'), 'rb').read()
TEXT_BANKS = (8, 9, 10, 11, 13, 14)
def scan():
    msgs = []
    for bank in TEXT_BANKS:
        base = bank * 0x4000
        for i in range(0x4000):
            if i == 0 or R[base + i - 1] == 0xFF:
                try: t, e = tokenize(R, base + i, 1500)
                except Exception: continue
                if e <= base + 0x4000 and sum(x[0] == 'ch' for x in t) >= 4 and any(x[0] == 'c' and x[1] in (0xFB, 0xFD) for x in t):
                    msgs.append((bank, 0x4000 + i, e - (base + i), t))
    return msgs
