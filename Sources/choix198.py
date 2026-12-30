"""M198. Entrées simultanées au titre puis choix d'un support dans le sac."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-choix198'
en='ram' in sys.argv
if en:change(1)
initial=card()
for combo in (48,80,96,112):
 go(12,combo)
 assert state()[7]==4 and ('ONE BUTTON' if en else 'UN SEUL BOUTON') in line(),line()
 go(6,16);go(6)
 assert state()[7]==4 and initial==card()
if 'arcade' in sys.argv:assert word(0x404)==1
tap(16);go(22);tap(32)
before=ram()
for key in (5,6,9,10,3,12):
 go(10,key)
 assert state()[7]==1 and state()[58]==0 and ('DIRECTION' in line()),line()
 if key==5:snap('diagonal')
 go(6,17);go(10)
 assert state()[58]==0 and ram()==before and initial==card()
tap(1)
assert state()[58]==1
go(10,25);go(10,16);go(10)
assert state()[58]==1 and ram()==before and card()==initial
tap(32);tap(32)
assert state()[7]==0
op(4,28);op(8,29)
assert state()[14]==0 and card()==initial
tap(9)
assert state()[14]==1 and state()[36]<8
print('OK titre et directions',frames,d.errors25())
