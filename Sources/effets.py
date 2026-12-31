"""M75. Durees de poison dans le journal et l'equipement."""
exec(open("journal.py").read().split("def journal(")[0])
name+='-effets'
tap(1);tap(16);legacy_traps();tap(9);tap(9)
assert state()[32]==0
def inspect75(k,label):
 s=state();old=ram();c=card()
 go(24,32);go(6);tap(128)
 if k:tap(8)
 q=state()[58];tap(64);go(6)
 p=rows()
 print(label,p)
 assert state()[58]==q+90 and p[0]=='EFFETS EN TOURS'
 assert p[1]=='VUE %02d  GAZ %02d'%(meta(110),meta(112))
 assert [int(r[-2:]) for r in p[2:]]==[meta(i) for i in [122,124,182,116,118]]
 snap(label)
 tap(32 if k else 64);assert state()[58]==q
 tap(32);tap(32);tap(32)
 assert state()[7]==0 and state()[14]==s[14] and old==ram() and card()==c
inspect75(0,'vide')
tap(8);assert meta(122)==4
inspect75(1,'poison')
save('poison');tap(128)
assert meta(122)==3
inspect75(0,'tour')
op(2,27);verify('poison')
assert meta(122)==4
inspect75(1,'retour')
print('OK durees',frames,deltas,d.errors25())

