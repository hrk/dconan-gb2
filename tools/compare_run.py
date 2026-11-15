"""Run original and patched ROM in lockstep from a save state with the same pseudo-random input; compare screens.
usage: compare_run.py orig.gb patched.gb state frames seed"""
import sys, random
from pyboy import PyBoy
def mk(rom, st):
    pb = PyBoy(rom, window="null", sound_emulated=False)
    with open(st, 'rb') as f: pb.load_state(f)
    return pb
def main(orig, new, st, frames, seed):
    a, b = mk(orig, st), mk(new, st)
    rnd = random.Random(seed)
    keys = ['a', 'a', 'a', 'a', 'up', 'down', 'left', 'right', 'b', 'start', 'select']
    diffs = 0; distinct = set()
    for f in range(frames):
        if f % 10 == 0:
            k = rnd.choice(keys); a.button(k, 4); b.button(k, 4)
        a.tick(); b.tick()
        if f % 15 == 0:
            sa, sb = a.screen.ndarray.tobytes(), b.screen.ndarray.tobytes()
            distinct.add(hash(sa))
            if sa != sb:
                diffs += 1
                if diffs == 1:
                    a.screen.image.save('../build/diff_orig.png'); b.screen.image.save('../build/diff_new.png')
                    print('  first difference at frame', f)
    print('%s seed %d: %d frames, %d distinct screens, %d differing samples' % (st.split('/')[-1], seed, frames, len(distinct), diffs))
    return diffs
if __name__ == '__main__':
    o, n, st, fr, sd = sys.argv[1:6]
    sys.exit(1 if main(o, n, st, int(fr), int(sd)) else 0)
