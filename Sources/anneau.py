"""M41. Deux effets depuis la meme situation puis remplacement dans la prison."""
exec(open("coffre.py").read().split("tap(16);assert state()[58]==24")[0])
name+='-anneau'
save('avant')
def gauge():return 10*meta(86)+meta(88)
for kind in (1,2):
 if kind==2:loadcard('avant');op(2,27);verify('avant')
 old=ram();t=state()[14]
 tap(16);tap(8);tap(32)
 assert state()[14]==t and old==ram()
 tap(16)
 if kind==2:tap(8)
 snap('offre'+str(kind))
 tap(16)
 assert ram()[189]==kind and ram()[188]==1 and state()[4]==gold+15
 save('porte'+str(kind));op(2,27);verify('porte'+str(kind))
 q=gauge()
 for _ in range(10):tap(128)
 print(kind,'faim',q,gauge())
 assert gauge()-q==(10 if kind==1 else 5)
 walk(state()[23])
 while state()[3]<29 and state()[6]:tap(64)
 tap(16);fight();walk(state()[23]);tap(16)
 assert state()[2]==6
 tap(4);tap(16)
 assert state()[58]==10
 cash=state()[4]
 snap('prix'+str(kind))
 tap(16)
 assert cash-state()[4]==(8 if kind==1 else 10)
 print('prix',cash-state()[4])
 if kind==2:
  for level in range(6,9):
   if meta(86)>=26 and ram()[85]:tap(32);tap(64);tap(16)
   walk(state()[40]);tap(16);walk(state()[23]);tap(16)
  assert state()[2]==9
  walk(837 if seed&2 else 153);tap(16);walk(431);tap(16);tap(16)
  assert ram()[189]==1 and ram()[188]==3 and ram()[187]==3
  op(4,28);op(8,29)
  assert ram()[189]==1
print('OK anneaux',seed,frames,deltas,d.errors25())

