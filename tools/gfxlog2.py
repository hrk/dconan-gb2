import sys
from pyboy import PyBoy
R=open('conan2.gb','rb').read()
def run(rom, st, seq):
    pb=PyBoy(rom,window="null",sound_emulated=False)
    with open(st,'rb') as f: pb.load_state(f)
    m=pb.memory; log=[]
    def cb(_):
        r=pb.register_file; hl=r.HL; de=(r.D<<8)|r.E
        sig=bytes(m[hl:hl+24])
        hits=[b for b in range(1,16) if R[b*0x4000+hl-0x4000:b*0x4000+hl-0x4000+24]==sig] if hl>=0x4000 else [0]
        log.append((pb.frame_count,hits,'%04X'%hl,'%04X'%de,m[hl]+1))
    pb.hook_register(0,0x087B,cb,None)
    for k,n in seq:
        if k: pb.button(k,4)
        for i in range(n): pb.tick()
    pb.screen.image.save('../build/last_%s.png'%sys.argv[1])
    return log
if sys.argv[1]=='password':
    log=run('conan2.gb','/home/claude/states/cgb2_01_after_title.state',[('down',40),('a',120)])
else:
    log=run('conan2.gb','/home/claude/states/cgb2_04_game_start.state',[(None,10)])
for l in log: print(l)
