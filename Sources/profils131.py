"""M131. Comparer les trois armes face au même ennemi."""
exec(open("arsenal.py").read().split("before=ram()")[0])
name+='-armes'
for i in (40,41):
 walk(state()[i]);tap(16)
walk(state()[23])
save('palier')
def row(y):
 return ''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+2*y),1)[0]) for x in range(16)).strip()
for index,title in enumerate(('ARME','DAGUE','MASSE')):
 if index:op(2,27);verify('palier')
 if index:
  enter();tap(8 if index==1 else 4);equip(index)
 tap(32);go(12)
 print(title,row(0))
 assert row(0).startswith(title)
 tap(32)
 go(24,32);go(6);tap(128);tap(8);go(12)
 assert row(1).startswith(title),row(1)
 snap(title)
 tap(32);tap(32);tap(32)
 tap(16)
 s=state()
 assert s[2]==2 and ram()[276]==index and s[32]==794
 dmg=5+(s[14]&1)+3*int(bool(meta(174)))+meta(102)+meta(114)
 if index:dmg+=2 if (index==1)==(s[36]<=6) else -1
 tap(9)
 print('degats',index,dmg,s[36],state()[36],meta(174))
 assert state()[36]==max(0,s[36]-dmg),state()
print('OK profils de contact',frames,d.errors25())
