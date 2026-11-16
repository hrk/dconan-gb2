import sm83
R=open('conan2.gb','rb').read()
g=sm83.GB(R)
log=[]
def hk(s):
    r=s.R  # order B,C,D,E,H,L,?,A
    log.append((s.frame, s.rombank, '%02X%02X'%(r[4],r[5]), '%02X%02X'%(r[2],r[3]), r[0], r[1],
                [hex(s.rb(s.sp+2*k)|s.rb(s.sp+2*k+1)<<8) for k in range(3)]))
g.hooks[0x0809]=hk
g.run(850)
for k in range(850,1260,10):
    g.buttons = 0x80 if (k//10)%30==0 else 0
    g.run(k+10)
for l in log: print(l)
