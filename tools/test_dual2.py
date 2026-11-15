"""Headless smoke test for dualPyBoy2: coverage ids from both ROMs, hook survives load_state."""
import os, sys, time
os.environ['SDL_AUDIODRIVER'] = 'dummy'
sys.path.insert(0, '.')
import dualPyBoy2 as D
orig = os.environ.get('CONAN2_ROM', 'conan2.gb'); new = sys.argv[1] if len(sys.argv) > 1 else '../build/conan2_en.gb'
print('known messages', D.load_message_starts(orig))
cov = '/tmp/test-cov2.txt'
if os.path.exists(cov): os.remove(cov)
log = []
r = D.DualRunner(orig, new, cov, 'both', audio=False)
r._on_message = lambda who, sid, is_new: log.append((who, sid))
for e in (r.left, r.right) if hasattr(r, 'left') else r.emus:
    e.on_message = r._on_message
btn = ['a', 'a', 'a', 'start', 'a', 'a', 'b', 'a']
t = time.time()
for f in range(2500):
    if f % 12 == 0: r.press(btn[(f // 12) % 8])
    if f % 12 == 3: r.release(btn[(f // 12) % 8])
    r.step(1)
print('2500 frames in %.1fs' % (time.time() - t))
print('left :', sorted(set(s for w, s in log if w == 'left')))
print('right:', sorted(set(s for w, s in log if w == 'right')))
for e in (r.left, r.right) if hasattr(r, 'left') else r.emus:
    with open('/home/claude/states/cgb2_04_game_start.state', 'rb') as f: e.pb.load_state(f)
n = len(log)
import random; rnd = random.Random(2)
for f in range(4000):
    if f % 10 == 0: k = rnd.choice(['a','a','up','down','left','right','b']); r.press(k)
    if f % 10 == 4: r.release(k)
    r.step(1)
print('after load_state, new events:', len(log) - n, sorted(set(s for w, s in log[n:])))
r.close()
print('file:', open(cov).read().split())
