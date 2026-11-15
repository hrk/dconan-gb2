"""Contact sheet of all portrait ids: opening message = one page per {FB xx}. -> ../build/portraits.png"""
import os
from msgset import build as mb, R as ORIG
from relocate import build, fix_header
from fonttool2 import encode, apply_font
seeds, msgs = mb()
body = bytearray()
N = 0x33
for i in range(N):
    body += bytes([0xFB, i]) + encode('ID %02X' % i) + bytes([0xFE, 0xFA])
body[-1] = 0xFF
R, *_ = build(ORIG, msgs, {(0x0B, 0x5754): bytes(body)})
apply_font(R); fix_header(R)
open('../build/portraits.gb', 'wb').write(R)
from pyboy import PyBoy
from PIL import Image
pb = PyBoy('../build/portraits.gb', window="null", sound_emulated=False)
with open('/home/claude/states/cgb2_01_after_title.state', 'rb') as f: pb.load_state(f)
pb.tick(); pb.button('a')
cells = []
for i in range(N):
    for _ in range(150): pb.tick()
    im = pb.screen.image.convert('RGB')
    cells.append(im.crop((0, 88, 160, 144)))
    pb.button('a', 4)
cols = 6; W, H = 160, 56
sheet = Image.new('RGB', (cols * (W + 4), ((N + cols - 1) // cols) * (H + 4)), 'white')
for i, c in enumerate(cells): sheet.paste(c, ((i % cols) * (W + 4), (i // cols) * (H + 4)))
sheet.resize((sheet.width * 2 // 2, sheet.height * 2 // 2)).save('../build/portraits.png')
