"""M35. Deux variantes de la mission et comparaison des recompenses au meme tour."""
exec(open("checks.py").read().split("if __name__==")[0].replace('range(state()[2],26)','range(state()[2],7)').split(" logwhere('TEMPLE')")[0])
name+='-fabricant'
monitor=True
seed=int(sys.argv[2])
if seed==2:tap(1)
tap(16)
descend()
assert state()[2]==7 and not ram()[186]
checkmap()
snap('prison')
walk(164);tap(16)
assert ram()[186]==1 and state()[9]==299+(seed&1),state()
snap('mission')
save('mission')
walk(527);tap(16)
assert ram()[186]==2 and terrain()[527]==1
snap('objet')
op(2,27);verify('mission')
assert terrain()[527]==34+(seed&1)
walk(527);tap(16);walk(164)
save('choix')
outcomes=[]
for j in range(2):
 if j:op(2,27);verify('choix')
 t=state()[14]
 tap(16);tap(8);tap(32)
 assert state()[14]==t and state()[58]==0 and ram()[186]==2
 tap(16)
 if j:tap(8)
 assert state()[58]==22+j
 snap('choix'+str(j))
 tap(16)
 assert state()[14]==t+1 and ram()[186]==3+j and terrain()[164]==1
 op(4,28);op(8,29)
 assert ram()[186]==3+j and terrain()[164]==terrain()[527]==1
 walk(state()[23]);tap(16)
 assert state()[2]==8
 s=state();tap(32);tap(16);tap(16)
 assert state()[14]==s[14]+1 and s[36]-state()[36]==7-j*2,(s,state())
 outcomes.append((s[3],state()[3],word(0x448)))
 print('effet',j,outcomes[-1],s[36],state()[36])
assert outcomes[0][0]==outcomes[1][0]
assert outcomes[1][1]-outcomes[0][1] in (0,1,2)
print('OK mission',seed,frames,deltas,d.errors25())

