"""M78. Separer le raccourci de la session RAM et celui de la carte."""
exec(open("journal.py").read().split("def journal(")[0])
name+='-memoire'
arcade='arcade' in sys.argv
coin=63
@cb
def piece():return coin
if arcade:
 assert not aes and pins==63
 d.geo_input_sys_set_callback(0,piece)
 coin=62;go(5);coin=63;go(5)
 assert word(0x404)==1
for i in range(4):tap(1)
tap(16)
for _ in range(12):
 if state()[3]<=word(0x448)-4:break
 tap(128)
tap(9);tap(9);walk(195)
assert ram()[158]==1 and state()[3]<word(0x448)
tap(32);tap(64);tap(1);tap(64);tap(16)
assert ram()[62]==130 and not ram()[158]
if arcade:op(4,28)
else:save('rosee')
session=ram()
def recall(k):
 t=state()[14];old=ram()
 go(24,32);go(6);tap(1);go(6)
 assert state()[58]==k and ram()==old and state()[14]==t
 snap('rappel'+str(k))
recall(130);tap(16)
assert state()[9]==419 and state()[14]==int.from_bytes(session[72:74],'big')
walk(state()[40]);tap(16)
tap(32);tap(64);tap(1);tap(16)
assert ram()[62]==16 and ram()[106]
if arcade:op(8,29)
else:
 op(4,28);couleur=ram()
 op(2,27);verify('rosee')
assert ram()==session and ram()[62]==130 and not ram()[106]
recall(130);tap(16)
if not arcade:
 op(8,29);assert ram()==couleur
 assert ram()[62]==16 and ram()[106]
 recall(16);tap(16);assert state()[9]==180
else:assert pins==63 and not word(0x404)
go(24,32);go(6);tap(128);tap(64);tap(16);go(6)
print(rows())
assert ('INCONNU' in rows()[1])==arcade
snap('carnet')
print('OK deux memoires',arcade,frames,deltas,d.errors25())

