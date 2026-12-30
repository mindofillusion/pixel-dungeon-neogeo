"""M141. Comparer le soin de KA à une attente de même durée."""
exec(open("gravure.py").read().split("rune(0,'MANQUANTE')")[0])
name+='-vampirisme'
walk(state()[41]);tap(16)
walk(state()[23]);save('palier')
result=[]
for active in (False,True):
 if active:
  op(2,27);verify('palier')
  rune(0,'DEFINITIF');tap(16)
  tap(32);tap(64);tap(4);tap(64)
  assert 'VAMPIRE' in bottom()
  tap(32);tap(32);tap(32);tap(32)
 else:tap(128)
 tap(16)
 assert state()[2]==2
 while state()[3]>word(0x448)-5:tap(128)
 for n in range(4):
  if not state()[32]:break
  tap(9)
 assert not state()[32]
 result.append((state()[14],state()[3]))
 print(active,result[-1],state()[9])
 snap('vie'+str(int(active)))
assert result[0][0]==result[1][0] and result[1][1]==result[0][1]+2,result
print('OK vampire contre temoin',frames,d.errors25())
