"""M145. La fiole reste secrète avant usage, puis chiffre la vie manquante."""
exec(open("potions.py").read().split("tap(16)\ndrink(0)")[0])
name+='-soin'
tap(16)
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
select(0);assert 'INCONNU' in line(2)
tap(16)
assert ram()[106]==1
old=ram()
select(0);assert '+00 PV' in line(2),line(2)
cancel();assert ram()==old
while state()[2]<22:walk(state()[23]);tap(16)
for i in range(10):
 if state()[3]<word(0x448)-5:break
 tap(128)
missing=word(0x448)-state()[3]
assert missing>0
save('avant')
for trial in range(2):
 if trial:op(2,27);verify('avant')
 select(0);assert '+%02d PV'%missing in line(2),line(2)
 snap('soin')
 cancel();verify('avant')
 drink(0)
 assert ram()[106]==2 and state()[3]>=word(0x448)-7
print('OK prévision de guérison et reprise',frames,d.errors25())
