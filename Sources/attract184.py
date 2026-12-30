"""M184. Quatre démonstrations, aucun bouton injecté durant les combats."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-attract184'
monitor=True
tap(8);tap(1);tap(128)
chosen=(state()[60:62],state()[8])
slots=lambda:[C.string_at(w+x,832) for x in (0x5000,0x5b00)]
old=slots();initial=card()
for j in range(4):
 go(740)
 assert word(0x40c) and meta(36)==j,(j,state())
 shots=0;last=0;opened=False;dead=False
 for i in range(1000):
  go(1)
  if not word(0x40c):break
  if word(0x462) and not last:
   shots+=1;snap('shot%d-%d'%(j,shots))
  last=word(0x462)
  if not state()[32]:dead=True
  if state()[18]&1:opened=True
 print(j,shots,opened,dead,i)
 assert i<999 and dead and opened and shots==(0,1,2,4)[j]
 assert state()[7]==4 and chosen==(state()[60:62],state()[8])
 assert old==slots() and card()==initial
 go(12)
print('OK quatre demonstrations',frames,d.errors25())
