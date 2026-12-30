"""M144. Marque T après identification, prédiction sans dépense."""
exec(open("parchemins.py").read().split("for seed in")[0])
name+='-destination'
def targets():
 return [x for x in range(256) if struct.unpack('<H',C.string_at(d.vram()+2*(0x7047+32*(x%16)+x//16),2))[0]==0x5054]
tap(16)
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27);tap(16)
assert state()[2]==21 and state()[8]==1
choose(1);go(12)
print('avant',textline(),targets())
assert 'INCONNU' in textline() and not targets()
tap(16)
assert state()[9]==270 and ram()[167]==1
save('lecture')
for i in range(2):
 if i:op(2,27);verify('lecture')
 before=ram()
 choose(1);go(12)
 t=targets()
 print('identifie',textline(),t)
 assert len(t)==1 and 'T SUR LE PLAN' in textline()
 snap('destination')
 tap(4);go(12);assert not targets()
 tap(8);go(12);assert targets()==t and before==ram()
 tap(16)
 x=state()[1]
 assert t==[(x//64)*16+(x%32)//2] and state()[9]==270 and ram()[167]==2
print('OK deux sauts et prevision',frames,d.errors25())
