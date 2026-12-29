"""M91. Mesurer le gain de rosee sans plafonnement, en situation de famine."""
base=open('rosee.py').read().split("save('goutte')")[0]
exec(base.replace("name+='-rosee'","name+='-dose';tap(4);tap(128)"))
assert meta(36)==3 and meta(38)==1 and ram()[158]==1
while state()[14]<260:
 t=state()[14];go(3,128);go(3)
 assert state()[14]==t+1 and state()[7]==0
before=state()
cap=word(0x448)
gain=math.ceil(cap/20)+1
print('avant',before[:15],cap,gain,meta(86))
assert meta(86)==36 and before[3]+gain<cap
open74();print(line());snap('prevision')
assert ('SOIN  %02d PV'%gain) in line()
tap(16)
assert state()[3]==before[3]+gain and not ram()[158] and state()[14]==261
snap('apres')
assert d.errors25()==0
print('OK dose',before[3],state()[3],frames,deltas)

