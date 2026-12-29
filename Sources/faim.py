"""M9. Faim, repas, dépôt de potion et persistance depuis la manette."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-faim'
monitor=True
def waitto(n):
 while state()[14]<n:
  t=state()[14];go(3,128);go(3)
  assert state()[14]==t+1 and state()[7]==0,state()
def bag():
 tap(32);tap(64)
 assert state()[58]==9
def meal():
 bag();tap(16)
def quote():
 print('tour',state()[14],'HP',state()[3],'ration',meta(84)&255,'faim',meta(86),meta(88),'douleur',meta(90))
tap(16)
assert meta(84)==0x901 and not meta(86)
bag();snap('debut');tap(32);tap(32)
meal()
assert state()[9]==125 and state()[14]==0 and meta(84)==0x901
bag();tap(64);assert state()[6]==0 and state()[9]==39
bag();tap(64);assert state()[6]==1 and state()[9]==40
tap(9);tap(9)
assert not state()[32]
oldhp=state()[3]
waitto(10);assert state()[3]==min(30,oldhp+1)
print('OK regeneration',oldhp,state()[3]);waitto(259);assert meta(86)==25
waitto(260);quote();assert meta(86)==26
bag();snap('faim');tap(32);tap(32)
save('faim')
waitto(360);quote();assert meta(86)==36
old=state()[3];waitto(400);quote()
assert state()[3]==old-1
bag();snap('famine');tap(16)
quote()
assert state()[14]==403 and state()[3]==min(30,old+4) and meta(86)==10 and meta(84)==0x900
meal();assert state()[9]==124 and state()[14]==403
op(2,27);verify('faim')
assert meta(86)==26 and meta(84)==0x901
meal();assert state()[14]==263 and meta(86)==0 and meta(84)==0x900
walk(state()[40]);tap(16);assert meta(84)==0x901
tap(16);assert meta(84)==0x901
print('OK guerrier, faim, famine, repas, refus, carte, coffre et depot',frames)
tap(32);tap(128);tap(16);tap(8);tap(8);tap(128);tap(16)
assert meta(36)==2 and meta(38)==1
tap(9);tap(9);waitto(155)
assert meta(86)==25
waitto(156);quote();assert meta(86)==26
print('OK voleur defi',frames,deltas,d.errors25())
