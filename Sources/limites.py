"""M93. Tour du compteur de graine et reprise sur les deux bornes de 16 bits."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-limites'
monitor=True
def line93(row):
 return ''.join(chr(C.string_at(d.vram()+2*(0x7000+row+32*x),1)[0]) for x in range(40)).strip()
for seed in (0,65535):
 tap(2);tap(128)
 print(seed,line93(1))
 assert state()[8]==seed and '%05d'%seed in line93(1)
 snap('titre'+str(seed))
 tap(16);checkmap()
 assert state()[8]==seed and meta(38)==int(seed==0)
 if 'ram' in sys.argv:op(4,28)
 else:save(str(seed))
 original=ram()
 tap(128)
 op(8,29) if 'ram' in sys.argv else op(2,27)
 assert original==ram() and state()[8]==seed and state()[14]==0
 checkmap()
 if seed==0:
  for _ in range(500):
   if state()[7]==2:break
   go(3,128);go(3)
  go(12)
  print('defi',line93(2),line93(27))
  assert state()[7]==2 and 'GRAINE 00000' in line93(2)
  assert line93(27)=='GARDIENS 0/5   AMULETTE NON   DEFI'
  snap('defi');tap(32)
 else:
  tap(32);tap(128);tap(16)
 assert state()[7]==4
tap(1)
assert state()[8]==0 and not d.errors25()
print('OK deux bornes',frames,deltas)

