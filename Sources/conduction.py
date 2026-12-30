"""M117. La baguette lit la case de la cible, pas celle du tireur."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-conduction'
monitor=True
for seed,hero,damage in ((1,1,9),(11,1,11),(11,0,5)):
 while state()[8]<seed:tap(1)
 while state()[60]!=hero:tap(8)
 tap(16)
 assert state()[1]==165 and state()[32]==134 and (terrain()[134]==9)==(seed==11)
 old=ram()
 tap(32);tap(16);go(6)
 assert state()[58]==7 and not word(0x440)
 label=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(seed,hero,label)
 assert ('EAU +2' in label)==(damage==11) and 'DEGATS %02d'%damage in label
 snap('visee'+str(damage))
 tap(32);tap(32);assert ram()==old and not state()[14]
 tap(32);tap(16)
 powers=[]
 for i in range(25):
  go(1,16 if i<3 else 0)
  if word(0x442):powers.append(word(0x442))
 print('puissance',powers,'vie',state()[36])
 assert set(powers)=={damage} and state()[36]==max(8-damage,0) and state()[14]==1
 assert meta(80)==1
 tap(32);tap(128);tap(16)
print('OK deux terrains et deux classes',frames,d.errors25())
