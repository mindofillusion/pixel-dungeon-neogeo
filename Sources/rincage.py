"""M115. D au bord de l'eau, sans mouvement ni fouille simultanée."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
name+='-rincage'
previous=1
for seed in (3,9,24):
 for _ in range(seed-previous):tap(1)
 previous=seed;tap(16);legacy_traps();tap(9);tap(9);tap(8);go(12)
 assert state()[1]==166 and meta(124)==3
 wet=any(terrain()[166+k]==9 for k in (-1,1,-32,32))
 assert wet==(seed!=3)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print('rive',seed,wet,line)
 assert ('SE RINCER' in line)==wet
 snap('berge'+str(seed))
 if 'ram' in sys.argv:op(4,28)
 else:save('feu')
 for i in range(2):
  if i:
   if 'ram' in sys.argv:op(8,29)
   else:op(2,27);verify('feu')
  s=state();tap(128)
  assert state()[1]==166 and state()[14]==s[14]+1
  assert meta(124)==(0 if wet else 2) and state()[3]==s[3]-(not wet)
  if wet:assert state()[9]==474 and s[17]==state()[17]
  print(seed,i,state()[3],meta(124),state()[9])
 tap(32);tap(128);tap(16)
print('OK eau et terrain sec',frames,d.errors25())
