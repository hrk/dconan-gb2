import sys
from pyboy import PyBoy
rom, st, frames = sys.argv[1], sys.argv[2], int(sys.argv[3])
pb = PyBoy(rom, window="null", sound_emulated=False)
with open(st,'rb') as f: pb.load_state(f)
m = pb.memory
last = [None]
def cb(_):
    p = (m[0xFFB7], m[0xFFB8] | m[0xFFB9] << 8)
    if last[0] is None or p[0] != last[0][0] or not (0 <= p[1] - last[0][1] <= 4):
        print('f%d jump %s -> %02X:%04X' % (pb.frame_count, '%02X:%04X' % last[0] if last[0] else '-', *p))
    last[0] = p
pb.hook_register(0, 0x0F3E, cb, None)
print('start ptr %02X:%04X' % (m[0xFFB7], m[0xFFB8] | m[0xFFB9] << 8))
for i in range(frames):
    if i % 40 == 0: pb.button('a', 4)
    pb.tick()
