"""M89. Lire le bilan du FIX pour une mort et un retour a la surface."""
exec(open("persistence.py").read().split("blank=card()")[0])
name+='-bilan'
monitor=True
def read89(row):
 return ''.join(chr(C.string_at(d.vram()+2*(0x7000+row+32*x),1)[0]) for x in range(40)).strip()
def score89(label):
 go(8)
 s=state()
 line=read89(2)
 hero=['GUERRIER','MAGE','VOLEUR','CHASSEUSE'][meta(36)]
 print(label,line,read89(27),read89(28))
 expected='GARDIENS %d/5   AMULETTE %s   %s'%(meta(180),('NON','OUI')[meta(40)],('NORMAL','DEFI')[meta(38)])
 assert read89(27)==expected,(read89(27),expected)
 assert line==hero.ljust(10)+'TOURS %05d   GRAINE %05d'%(s[14],s[8])
 snap(label)
tap(16)
mount('Yog');op(2,27);base=core();before=card()
for _ in range(5):tap(1)
for _ in range(80):
 if state()[7]==2:break
 tap(16)
assert state()[7]==2
score89('mort')
assert 'REPRISE RAM' in read89(28) and card()==before
resume();check(base)
mount('Surface');op(2,27);before=card()
tap(16);assert state()[7]==3
score89('victoire')
assert 'MENU PRINCIPAL' in read89(28) and card()==before
tap(32);assert state()[7]==4 and not d.errors25()
print('OK bilan',frames,deltas)

