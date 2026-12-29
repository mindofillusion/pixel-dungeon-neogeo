"""M27. Attirer un rat sur la case plantée à la manette."""
exec(open("plantes.py").read().split("for _ in range(4):tap(1)")[0])
name+='-appat'
tap(1);tap(16);tap(9);tap(9)
walk(132)
assert ram()[157]==1
for t in range(90):
 s=state();m=terrain()
 ways=paths(m,s[1])
 target=min([p for p in s[32:36] if p],key=lambda p:len(ways[p]))
 delta=target-s[1]
 if delta in (-32,32,1,-1) and m[s[1]]==1 and m[s[1]-delta] in (1,2,6,9,7,8) and s[1]-delta not in s[32:36]:
  print('approche',s[1],target,m[s[1]-delta])
  break
 if abs(delta) in (31,33):tap(128)
 else:tap(ways[target][0])
else:raise AssertionError(state())
idx=s[32:36].index(target)
choose(1);tap(16)
assert meta(162)==s[1]
save('piege')
key={32:1,-32:2,1:4,-1:8}[delta]
for i in range(2):
 tap(key)
 assert not state()[32+idx] and state()[19]&(1<<idx) and not ram()[159],state()
 snap('declenche')
 if i==0:op(2,27);verify('piege')
print('OK activation par ennemi, carte et seconde tentative',frames,d.errors25())

