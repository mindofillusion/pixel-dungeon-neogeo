"""Menu, manette, persistance, reprise assistée. Aucune modification RAM."""
exec(open('checks.py').read().split("if __name__==")[0])
def menu():
 tap(32);tap(128)
 assert state()[58]==6
 tap(16)
 assert state()[7]==4
def character(k):
 tap(16)
 assert state()[7]==0 and meta(36)==k,(state(),meta(36))
 checkmap()
pins=63
tap(32);go(12);assert state()[7]==4 and state()[9]==31
pins=15
for k in range(4):
 if k:tap(8)
 if k==1:tap(1);tap(128)
 character(k)
 if k==1:assert state()[8]==2 and meta(38)==1
 if k==2:assert state()[4]==45
 if k==3:assert state()[6]==5
 snap('classe'+str(k))
 tap(32);tap(128);tap(32);tap(32)
 assert state()[7]==0
 menu()
tap(8);tap(2);tap(128);character(0)
assert state()[8]==1 and meta(38)==0
go(64,128);go(12)
assert state()[8]==1 and state()[14]==1,state()
tap(9);tap(9)
assert not state()[32]
tap(4);tap(8)
op(4,28);old=ram()
pins=63
op(2,31);assert old==ram()
op(8,29);assert old==ram()
pins=15
loadcard('retour')
op(2,27);verify('retour')
go(54,128);go(15)
assert state()[1]==228 and state()[2]==26,state()
tap(16)
assert state()[2]==25 and not state()[32]
go(130,128);go(14)
assert state()[1]==655 and state()[2]==25
snap('guidage')
loadcard('surface');op(2,27);verify('surface')
tap(16);assert state()[7]==3
tap(16);assert state()[7]==4
loadcard('cite');tap(32);go(28);verify('cite')
assert state()[2]==20 and not meta(40)
# Modifier uniquement la carte simulée pour le cas invalide.
img=bytearray(card())
offset=64*img[67]
assert img[offset:offset+4]==b'PIXE'
img[offset+40]^=1
C.memmove(ptr,bytes(img),2048)
op(2,37);verify('cite')
print('OK quatre classes, defi, graine, annulation, directions, D maintenu, CRC et reprise',frames)
