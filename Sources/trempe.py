"""M47. Calcul indépendant des dégâts sur la première chauve-souris du 13."""
import sys
sys.argv.append("sans")
exec(open("forge.py").read().split("for k in range(2):")[0])
results=[]
for k in range(2):
 if k:loadcard('choix');op(2,27);verify('choix')
 tap(16)
 if k:tap(8)
 tap(16)
 assert ram()[190]==31+k*16
 if meta(86)>=26 and ram()[85]:tap(32);tap(64);tap(16)
 walk(state()[23])
 while state()[3]<20 and state()[6]:tap(64)
 tap(16)
 assert state()[2]==13 and meta(174) and meta(176) and not meta(214)
 assert not meta(102) and not meta(104) and not meta(114)
 save('test'+str(k));op(2,27);verify('test'+str(k))
 s=state()
 raw=2+(((meta(78)*25173+13849)>>8)&1)
 bite=max(1,raw-2*k)
 hit=8+(s[14]&1)+2*(1-k)
 health=s[3]+int((s[14]+1)%10==0 and s[3]<word(0x448) and meta(86)<36)
 tap(9);snap('frappe'+str(k))
 print('essai',k,'tour',s[14],'attaque',hit,'morsure',bite,'pv',s[3],state()[3],'bat',s[36],state()[36])
 assert state()[36]==12-hit+bite and state()[3]==health-bite,(s,state(),meta(86),raw)
 results.append((hit,bite))
assert results[0][0]-results[1][0]==2 and results[0][1]>results[1][1]==1,results
print('OK deux effets apres reprise',frames,deltas,d.errors25())

