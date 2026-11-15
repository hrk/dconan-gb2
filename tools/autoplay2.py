"""Random-input play from a save state; saves a contact sheet of distinct screens that show the text box.
usage: autoplay2.py rom state frames seed out.png"""
import sys, random
from pyboy import PyBoy
from PIL import Image
rom, st, frames, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
pb = PyBoy(rom, window="null", sound_emulated=False)
with open(st, 'rb') as f: pb.load_state(f)
rnd = random.Random(seed); keys = ['a','a','a','a','up','down','left','right','b','start']
seen = {}; order = []
for i in range(frames):
    if i % 10 == 0: pb.button(rnd.choice(keys), 4)
    pb.tick()
    if i % 20 == 0:
        im = pb.screen.image.convert('RGB')
        box = im.crop((0, 88, 160, 144)).tobytes()
        if box not in seen:
            seen[box] = im; order.append(im)
cols = 6; n = min(len(order), 48)
sheet = Image.new('RGB', (cols * 164, ((n + cols - 1) // cols) * 148), 'white')
for k, im in enumerate(order[:n]): sheet.paste(im, ((k % cols) * 164, (k // cols) * 148))
sheet.save(out); print(len(order), 'distinct text-box states, sheet of', n)
