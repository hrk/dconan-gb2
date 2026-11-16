import sm83, collections
R=open('conan2.gb','rb').read()
g=sm83.GB(R)
g.wlog=[]; g.wlo=0xD000; g.whi=0xD167
for k in range(0,1203,10):
    g.buttons = 0x80 if (k>=850 and (k//10)%30==0) else 0
    g.run(min(k+10,1203))
c=collections.Counter((hex(pc),bk) for fr,pc,bk,a,v in g.wlog)
print(len(g.wlog), c.most_common(8))
last=[w for w in g.wlog if w[3]==0xD000+20*4+3]
print([(fr,hex(pc),bk,hex(v)) for fr,pc,bk,a,v in last][-5:])
