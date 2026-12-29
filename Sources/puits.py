"""M20. Puits intact, utilisation, retour par l'escalier et reprise."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-puits'
monitor=True
for i in range(2):
 if i:tap(1)
 tap(16);tap(16)
 walk(state()[40]);tap(16)
 walk(state()[23]);tap(16)
 assert state()[2]==2 and state()[8]==i+1
 checkmap()
 pos=terrain().index(15)
 assert pos==[452,472][i]
 walk(pos)
 assert terrain()[pos]==15 and not ram()[126]
 snap('source'+str(i))
 save('avant')
 t=state()[14]
 assert meta(86)>0
 tap(16)
 assert state()[14]==t+1 and ram()[126]==1 and terrain()[pos]==1
 assert meta(86)==0 and not meta(88) and not meta(90) and meta(170)==99
 assert not meta(122) and not meta(124) and not meta(182)
 print('soin',pos,state()[3],word(0x448),state()[9])
 assert state()[3]==word(0x448)
 snap('bu'+str(i))
 save('apres')
 op(2,27);verify('apres')
 assert terrain()[pos]==1
 walk(state()[22]);tap(16)
 assert state()[2]==1
 tap(16)
 assert state()[2]==2 and terrain()[pos]==1
 save('retour')
 assert d.geo_savedata_load(2,(name+'avant.mcr').encode())==1
 op(2,27);verify('avant')
 assert terrain()[pos]==15 and state()[1]==pos
 print('OK puits',i+1,pos,frames)
 tap(32);tap(128);tap(16)
 assert state()[7]==4
print('OK deux graines, aller retour et carte',deltas,d.errors25())

