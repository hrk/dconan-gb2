"""Log every call of the graphics decompressor (0x087B): source (bank:addr, found by matching ROM bytes), dest, tiles."""
import sys, random
from pyboy import PyBoy
R = open('conan2.gb', 'rb').read()
found = {}
def run(st, frames, seed, boot=False):
    pb = PyBoy('conan2.gb', window="null", sound_emulated=False)
    if not boot:
        with open(st, 'rb') as f: pb.load_state(f)
    m = pb.memory
    def cb(_):
        r = pb.register_file; hl = r.HL; de = (r.D << 8) | r.E
        if hl < 0x4000: bank = 0
        else:
            sig = bytes(m[hl:hl + 24]); hits = [b for b in range(1, 16) if R[b * 0x4000 + hl - 0x4000: b * 0x4000 + hl - 0x4000 + 24] == sig]
            bank = hits[0] if len(hits) == 1 else ('?' if not hits else hits)
        key = (bank, hl, de)
        if key not in found: found[key] = (m[hl] + 1, st or 'boot', pb.frame_count)
    pb.hook_register(0, 0x087B, cb, None)
    rnd = random.Random(seed); keys = ['a', 'a', 'a', 'start', 'up', 'down', 'left', 'right', 'b', 'select']
    for i in range(frames):
        if i % 12 == 0: pb.button(rnd.choice(keys), 4)
        pb.tick()
    pb.stop(save=False)
run(None, 3000, 1, boot=True)
for st in ['/home/claude/states/cgb2_01_after_title.state', '/home/claude/states/cgb2_04_game_start.state',
           '/home/claude/states2/tut_left.state']:
    for sd in (1, 2): run(st, 8000, sd)
for k, v in sorted(found.items(), key=lambda kv: str(kv[0])):
    b, hl, de = k
    print('src %s:%04X -> %04X  tiles %3d  first seen %s f%d' % (b if isinstance(b, str) else ('%02X' % b if isinstance(b, int) else b), hl, de, v[0], v[1].split('/')[-1], v[2]))
