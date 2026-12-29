"""M56. Deux recompenses apres trois jetons et une reprise."""
exec(open("diablotin.py").read().split("for late in (0,1):")[0])
tap(16);hunt(3);walk(164)
save('choix')
def gauge():return 10*meta(86)+meta(88)
for sale in (0,1):
 if sale:loadcard('choix');op(2,27);verify('choix')
 gold=state()[4]
 tap(16);assert state()[58]==30
 tap(8);tap(32);assert ram()[191]==3 and not state()[58]
 tap(16)
 if sale:tap(8)
 snap('offre'+str(sale))
 tap(16)
 assert state()[4]==gold+sale*40 and ram()[191]==131 and terrain()[164]==1
 assert ram()[189]==(0 if sale else 3)
 save('pacte'+str(sale));op(2,27);verify('pacte'+str(sale))
 assert terrain()[164]==1
 q=gauge()
 for _ in range(5):tap(128)
 print('vente',sale,'faim',q,gauge())
 assert gauge()-q==(5 if sale else 10)
 walk(state()[23]);tap(16)
 assert state()[2]==18
 before=state()
 tap(32);tap(16);assert state()[58]==7 and not word(0x440)
 tap(16)
 print('portee',before[36],state()[36],state()[9])
 assert before[36]-state()[36]==(5 if sale else 8)
 snap('tir'+str(sale))
print('OK deux recompenses',frames,deltas,d.errors25())
