"""M158. Attaque à distance, brûlure au contact, reprise et extinction."""
exec(open("putride157.py").read().split("assert terrain()")[0])
name+='-brasier158'
advice(2,'ENFLAMME AU CONTACT')
for k in (9,9,1):
 tap(k)
 assert not meta(124),state()
assert state()[1]==529
tap(1)
print('approche',state()[1],terrain()[497],meta(124))
assert state()[1]==497 and meta(124)==(0 if terrain()[497]==9 else 2)
assert meta(124)==2
snap('feu')
save('brule')
for i in range(2):
 if i:op(2,27);verify('brule')
 tap(4)
 print('contact',state()[1],meta(124))
 assert state()[1]==496 and meta(124)==1
 tap(4)
 print('eau',state(),meta(124))
 assert state()[1]==495 and terrain()[495]==9 and meta(124)==0
 tap(128)
 assert state()[1]==495 and meta(124)==0
 snap('eau')
print('OK contact et reprise',frames,d.errors25())
