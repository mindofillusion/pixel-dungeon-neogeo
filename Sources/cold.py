"""Nouveau processus, reprise BIOS CARD. Lecture comparative de la NVRAM du banc."""
exec(open('checks.py').read().split("if __name__==")[0])
def nv():
 s=C.c_size_t()
 p=d.geo_mem_ptr(4,C.byref(s))
 assert s.value==65536
 return C.string_at(p,s.value)
nv0=nv()
assert d.geo_savedata_load(2,(name+'-M6.mcr').encode())==1
tap(64);assert state()[7]==4 and state()[9]==30
tap(32);go(18)
assert state()[2]==26 and state()[7]==0
verify('-M6')
snap('reprise-froide')
before=card()
go(70,128);go(12);tap(16);go(22)
assert state()[2]==25 and state()[32]==0
op(4,28);op(8,29)
assert card()==before
if not aes:
 n=nv()
 print('NVRAM octets',len(n),'modifications depuis le menu',sum(a!=b for a,b in zip(nv0,n)))
 print('PD68 present',b'PD68' in n,'campagne complete presente',ram() in n)
 assert ram() not in n
 assert d.geo_savedata_save(0,b'mvs-laboratoire.nv')==1
 assert Path('mvs-laboratoire.nv').stat().st_size==65536
print('OK reprise à froid, transition et RAM sans écriture sur carte',frames)
