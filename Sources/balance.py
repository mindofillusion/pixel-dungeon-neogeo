"""Parcours autonome. Arguments BIOS, graine, classe et défi de départ."""
exec(open("checks.py").read().split("if __name__==")[0])
seed,job,hard=map(int,sys.argv[2:5])
name+=f'-s{seed}-j{job}-h{hard}'+('-sans' if 'sans' in sys.argv else '')
assert 0<=seed<=65535 and 0<=job<=3 and 0<=hard<=1
if 1<=seed<=32:
 for _ in range(seed-1):tap(1)
else:
 tap(129)
 delta=(seed-1)%65536
 for i in range(5):
  for _ in range(delta%10):tap(1)
  delta//=10
  if i<4:tap(4)
 tap(16)
 assert state()[7]==4 and state()[8]==seed
for _ in range(job):tap(8)
if hard:tap(128)
tap(16)
assert (state()[8],meta(36),meta(38))==(seed,job,hard)
monitor=True
# M190. Mesures nettes entre deux impulsions, sans lecture des commandes internes.
from collections import defaultdict
samples=defaultdict(list)
push=tap
def tap(key):
 before=state()
 push(key)
 after=state()
 if before[2]==after[2] and before[7] in (0,1) and after[7]!=4:
  samples[(bool(meta(40)),before[2])].append((after[3],max(0,before[3]-after[3]),
       max(0,after[3]-before[3]),max(0,before[6]-after[6]),max(0,after[6]-before[6])))
def report():
 print('phase floor samples minHP hpDown hpUp potionsUsed potionsGained')
 for (back,floor),rows in samples.items():
  values=list(zip(*rows))
  print('UP' if back else 'DOWN',floor,len(rows),min(values[0]),*[sum(col) for col in values[1:]])
 for back in (False,True):
  rows=[entry for (phase,_),data in samples.items() if phase==back for entry in data]
  if rows:
   values=list(zip(*rows))
   print('TOTAL',int(back),len(rows),min(values[0]),*[sum(col) for col in values[1:]])
print('depart',seed,job,hard)
tap(16)
try:descend();ascend()
finally:report()
print('OK scenario',seed,job,hard,'pv,or,potions',state()[3:5],state()[6],'niveau',word(0x44a),frames,deltas,d.errors25())
