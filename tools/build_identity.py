import sys
from msgset import build as msgbuild, R as ORIG
from relocate import build
seeds, msgs = msgbuild()
R, placed, end = build(ORIG, msgs)
open('../build/identity.gb', 'wb').write(R)
print('messages', len(msgs), 'relocated; last bank %02X pos %04X' % end)
