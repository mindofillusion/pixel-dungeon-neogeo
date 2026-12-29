"""M10. Stock marchand du 21 depuis une carte M5, puis escalier et reprise."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-boutique'
monitor=True
def stock():return ram()[95]
def open10(n):
 assert terrain()[state()[1]]==27
 tap(16)
 for i in range(n):tap(8)
 assert state()[58]==10+n,state()
def buy(n,result):
 before=state()
 open10(n);tap(16)
 assert state()[9]==result and state()[58]==0,state()
 if result>=140:
  assert state()[14]==before[14]+1 and state()[4]==before[4]-[10,6,35,12][n]
 else:
  assert state()[14]==before[14] and state()[4]==before[4]
assert d.geo_savedata_load(2,b'Cite.mcr')==1
tap(32);go(22)
print('depart',state()[:10],meta(172),stock())
assert state()[2]==20 and not stock()
tap(16);go(14);assert state()[2]==21
tap(4)
old=state()
open10(0);snap('menu');tap(4);assert state()[58]==13;tap(32)
assert state()[4]==old[4] and state()[14]==old[14] and not stock()
buy(0,140);buy(0,140);assert stock()==2
buy(0,137);snap('rupture')
buy(1,141);buy(1,141);buy(1,137)
assert stock()==10 and (meta(84)&255)==3
if meta(172):buy(2,139)
else:buy(2,142);buy(2,137)
open10(3);snap('plan');tap(16)
assert state()[9]==143 and ram()[800:]==bytes([255])*32
tap(32);snap('carte');tap(32)
buy(3,137)
spent=stock()
save('achats')
tap(8);tap(16);go(16);assert state()[2]==20
tap(16);go(16);assert state()[2]==21 and stock()==spent and ram()[800:]==bytes([255])*32
tap(4);buy(0,137)
op(2,27);verify('achats');assert stock()==spent
buy(1,137)
print('OK achats, refus, carte M5, revisite et relecture',spent,frames,deltas,d.errors25())
