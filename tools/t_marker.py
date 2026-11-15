from msgset import build as msgbuild, R as ORIG
from relocate import build
def enc(s):
    out = []
    for ch in s:
        if ch == ' ': out.append(0xA4)
        elif ch == '/': out.append(0xFD)
        elif ch.isdigit(): out.append(0x78 + int(ch))
        else: out.append(0x82 + ord(ch) - ord('A'))
    return bytes(out)
seeds, msgs = msgbuild()
new = {(0x0B, 0x5754): bytes([0xFB, 0x00]) + enc('RELOCATED TEXT/IN BANK 16 PLUS/123456789012') + bytes([0xFE, 0xFF])}
R, placed, end = build(ORIG, msgs, new)
open('../build/marker.gb', 'wb').write(R)
print('placed at %02X:%04X' % placed[(0x0B, 0x5754)])
