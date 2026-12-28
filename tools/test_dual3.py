"""Headless lockstep run of dualPyBoy2: same random input to both ROMs, prints [MSG] and [DIVERGENCE] lines."""
import os, sys, random
os.environ['SDL_AUDIODRIVER'] = 'dummy'
import dualPyBoy2 as D
orig, new, st, frames, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
D.load_message_starts(orig); D.load_copy_map(new)
r = D.DualRunner(orig, new, '/tmp/cov-test.txt', 'both', audio=False)
for e in r.emus:
    with open(st, 'rb') as f: e.pb.load_state(f)
rnd = random.Random(seed); keys = ['a', 'a', 'a', 'up', 'down', 'left', 'right', 'b', 'start']
for f in range(frames):
    if f % 12 == 0: k = rnd.choice(keys); r.press(k)
    if f % 12 == 4: r.release(k)
    r.step(1)
r.close()
