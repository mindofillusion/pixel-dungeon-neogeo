"""M87. La chasseuse boit et lance, a equipement constant."""
dew=open('rosee.py').read().split("op(2,27);verify('goutte')")[0]
exec(dew.replace("name+='-rosee'","name+='-chasse';tap(4)").replace("math.ceil(cap/20)","1+math.ceil(cap/20)"))
assert meta(36)==3 and gain==3 and s[3]<word(0x448) and d.errors25()==0
src=open('potions.py').read()
import itertools
exec(src[src.index('def line(i)'):src.index('tap(16)\ndrink(0)')])
powers=[]
for bonus in (0,1):
 assert d.geo_savedata_load(2,b'Roi3.mcr')==1
 op(2,27)
 assert meta(36)==3 and not meta(114)
 if bonus:drink(colours(state()[8]).index(1))
 assert meta(114)==bonus
 while state()[2]<22:
  walk(state()[23]);tap(16)
 src=open('lames.py').read()
 exec(src[src.index('for i in range(120)'):src.index("print('avant'")])
 tap(32);tap(16)
 assert state()[58]==7
 i=word(0x440)//2
 print('visee',s[1],s[32+i],s[36+i],bonus)
 tap(16);go(18)
 powers.append(s[36+i]-state()[36+i])
 print('puissance',powers,'vie',state()[36+i])
 assert s[32+i]==794 and s[1]==825 and powers[-1]==2+bonus
 snap('force'+str(bonus))
assert powers[1]==powers[0]+1 and d.errors25()==0
print('OK chasse',powers,frames,deltas)

