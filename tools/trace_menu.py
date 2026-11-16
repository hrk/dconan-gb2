import sm83, collections, time
R=open('conan2.gb','rb').read()
g=sm83.GB(R)
g.run(850)
g.vlog=[]
for k in range(850,2400,10):
    g.buttons = 0x80 if (k//10)%30==0 else 0
    g.run(k+10)
maps=[(fr,pc,bk,a,v) for fr,pc,bk,a,v in g.vlog if 0x9800<=a<0x9C00]
print('map writes',len(maps))
# find the frame when tile 0x50 written at row4 col4
hits=[(fr,hex(pc),bk) for fr,pc,bk,a,v in maps if a==0x9800+32*4+4 and v==0x50]
print('row4col4=0x50:',hits[:3])
if hits:
    fr0=hits[0][0]
    c=collections.Counter((hex(pc),bk) for fr,pc,bk,a,v in maps if abs(fr-fr0)<3)
    print(c.most_common(8))
