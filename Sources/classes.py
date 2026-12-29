"""M90. Reprises manuelles des quatre classes depuis une seule session."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-classes'
monitor=True
for j in range(4):
 if j:tap(8)
 tap(1)
 if j&1:tap(128)
 job=state()[60];seed=state()[8];hard=state()[61]
 assert job==j and seed==2+j,(j,state())
 tap(16)
 assert meta(36)==job and meta(38)==hard and state()[8]==seed
 checkmap()
 if 'ram' in sys.argv:op(4,28)
 else:save('classe'+str(j))
 original=ram()
 tap(128)
 assert state()[14]==1
 if 'ram' in sys.argv:op(8,29)
 else:op(2,27)
 assert original==ram() and meta(36)==j and state()[14]==0
 checkmap();snap('retour'+str(j))
 tap(32);tap(128);tap(16)
 assert state()[7]==4
 print('OK',job,seed,hard)
assert d.errors25()==0
print('OK classes',frames,deltas)

