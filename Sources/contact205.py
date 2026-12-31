"""One physical attack and a rat counter. Four outcomes, projections and reload."""
exec(open("checks.py").read().split("if __name__==")[0])
def step(x):return (x*25173+13849)&65535
seed=int(sys.argv[2])
name+=f"-rolls{seed}"
for _ in range(seed-1):tap(1)
tap(16)
assert state()[8]==seed and state()[32]==134
initial=0x9ab4^seed
a=step(initial);b=step(a);c=step(b);e=step(c)
hero=10*(a>>8)>=3*(b>>8)
rat=8*(c>>8)>=5*(e>>8)
assert (hero,rat)=={1:(1,1),3:(1,0),7:(0,1),12:(0,0)}[seed]
assert word(0x2a4)==initial and meta(76)==initial
tap(32);tap(32);go(12)
assert word(0x2a4)==initial and state()[14]==0
save("start")
for i in range(3):
 if i:op(8 if i==1 else 2,29 if i==1 else 27)
 assert word(0x2a4)==initial and word(0x7004)==b
 assert bool(word(0x7006)&1)==(not hero)
 tap(9)
 s=state()
 print(seed,i,hero,rat,s[36],s[3],word(0x2a4))
 assert word(0x2a4)==e and s[14]==1
 assert s[36]==(3 if hero else 8) and s[3]==(28 if rat else 30)
 assert word(0x2a6)==(step(step(0x2017)) if rat else 0x2017)
 assert word(0x7010)==int(rat)
 if rat:assert word(0x7012)==19*256+2
 assert not d.errors25()
snap('result')
print('OK projected word and combat state',frames)
