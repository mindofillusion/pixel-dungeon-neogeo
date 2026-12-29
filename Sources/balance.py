"""Parcours autonome. Arguments BIOS, graine, classe et défi de départ."""
exec(open("checks.py").read().split("if __name__==")[0])
seed,job,hard=map(int,sys.argv[2:5])
name+=f'-s{seed}-j{job}-h{hard}'+('-sans' if 'sans' in sys.argv else '')
assert 1<=seed<=32 and 0<=job<=3 and 0<=hard<=1
for _ in range(seed-1):tap(1)
for _ in range(job):tap(8)
if hard:tap(128)
tap(16)
assert (state()[8],meta(36),meta(38))==(seed,job,hard)
monitor=True
tap(16)
descend();ascend()
print('OK scenario',seed,job,hard,'pv,or,potions',state()[3:5],state()[6],'niveau',word(0x44a),frames,deltas,d.errors25())
