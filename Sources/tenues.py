"""M91. La colonne 22 suit le renforcement, le chargement et la tenue royale."""
exec(open("upgrade.py").read().split("tap(16)\napply(0,166)")[0])
name+='-tenues'
def pose(tier):
 go(24)
 j=meta(36)
 tile,attrs=struct.unpack('<HH',C.string_at(d.vram()+2*1408,4))
 first=3231+50*j+10*(tier-1) if tier else (1,121,129,137)[j]
 print(j,tier,tile,attrs>>8,state()[:4])
 assert tile in (first,first+1) and attrs>>8==(16,224,232,240)[j]+tier
 snap(str(j)+'-'+str(tier))
tap(16)
pose(0)
assert d.geo_savedata_load(2,b'20-Roi.mcr')==1
op(2,27);assert meta(180)==3;pose(0)
for k in range(1,4):
 # Le roi peut remplacer le message de reussite par celui de sa riposte.
 before=state()[14];select(1);tap(16)
 assert meta(104)==k and state()[14]==before+1 and state()[7]==0,(k,state())
 pose(k)
save('metal');op(2,27);verify('metal');pose(3)
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27);assert meta(104)==0 and meta(180)==4;pose(5)
for j in range(4):
 assert d.geo_savedata_load(2,('Roi%d.mcr'%j).encode())==1
 op(2,27)
 assert meta(36)==j and meta(180)==4
 pose(5)
assert d.errors25()==0
print('OK tenues',frames,deltas)

