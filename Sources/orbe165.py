"""M165. Neuf phases du projectile magique et du choc."""
exec(open("projectile.py").read().split("for j in range(4):")[0])
name+='-orbe165'
tap(8);tap(16)
tap(32);tap(16)
s=state();sequence=[];counters=[]
for i in range(27):
 go(1,16 if i<3 else 0)
 counters.append(word(0x462))
 if vr(0x8217)&63:
  phase=vr(1472)-3451
  if phase not in sequence:snap(str(phase))
  assert vr(1473)>>8==3
  sequence.append(phase)
print('orbe',sequence)
print('compteur',counters)
assert list(dict.fromkeys(sequence))==list(range(9)) and sequence==sorted(sequence)
assert counters[0]==18 and counters[-1]==0 and all(0<=a-b<=2 for a,b in zip(counters,counters[1:]))
assert 17<=len(sequence)<=21
assert state()[14]==s[14]+1 and not state()[32] and meta(80)==1 and not vr(0x8217)&63
print('OK orbe',frames,d.errors25())
