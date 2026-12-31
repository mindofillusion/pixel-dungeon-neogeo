"""M182. Décharges, incendie, fumée. Ne pas rejouer le son à chaque tour."""
exec(open("effects180.py").read().split("for seed in (1,2)")[0])
name+='-danger182'
for seed,cmd in ((1,58),(3,57)):
 if seed==3:tap(1);tap(1)
 tap(16);legacy_traps();tap(9);tap(9);tap(128)
 assert terrain()[166]==25
 use(cmd,8)
 assert state()[9]==196+seed and ram()[285]==2
 tap(32);tap(128);tap(16)
if 'ram' not in sys.argv:
 tap(16)
 assert d.geo_savedata_load(2,b'Roi2.mcr')==1
 op(2,27)
 go(24,32);go(6);tap(128);tap(8);tap(16);tap(4);go(6)
 assert state()[58]==11*10
 use(60)
 assert state()[1]==332
print('OK pièges et effets',frames,d.errors25())
