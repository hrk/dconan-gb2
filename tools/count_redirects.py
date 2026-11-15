import sys, random
from pyboy import PyBoy
pb = PyBoy(sys.argv[1], window="null", sound_emulated=False)
with open(sys.argv[2], 'rb') as f: pb.load_state(f)
hits = {}
def cb(_):
    m = pb.memory; r = pb.register_file
    hl = r.HL
    key = (m[0xFFB7], hl - 1)      # stub location (bank, addr of B8)
    hits[key] = hits.get(key, 0) + 1
pb.hook_register(0, 0x0072, cb, None)
rnd = random.Random(1); keys = ['a','a','a','a','up','down','left','right','b','start','select']
for f in range(int(sys.argv[3])):
    if f % 10 == 0: pb.button(rnd.choice(keys), 4)
    pb.tick()
print(len(hits), 'distinct stubs followed:', ', '.join('%02X:%04X' % k for k in sorted(hits))[:400])
