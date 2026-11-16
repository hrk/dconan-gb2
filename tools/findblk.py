import sys
from pyboy import PyBoy
from gfxcodec import decode
R=open('conan2.gb','rb').read()
pb=PyBoy('conan2.gb',window="null",sound_emulated=False)
with open('/home/claude/states/cgb2_03_unknown_diary-like.state','rb') as f: pb.load_state(f)
pb.tick(); m=pb.memory
targets={t:bytes(m[0x9000+16*t:0x9010+16*t]) for t in (0x08,0x0a,0x24,0x27)}
hits=[]
for o in range(0, len(R)-4):
    n=R[o]+1
    if n<4: continue
    mlen=((R[o]>>2)&0x3F)+1
    try:
        d,size=decode(R,o)
    except IndexError: continue
    if size>4096: continue
    for t,b in targets.items():
        i=d.find(b)
        if i>=0 and i%16==0: hits.append((o,t,i//16,n,size))
    if len(hits)>40: break
seen=set()
for h in hits:
    if (h[0],h[1]) in seen: continue
    seen.add((h[0],h[1])); print('block @%05X (bank %02X:%04X) tile %02x at #%d n=%d size=%d'%(h[0],h[0]//0x4000,0x4000+h[0]%0x4000 if h[0]>=0x4000 else h[0],h[1],h[2],h[3],h[4]))
