"""M114. Un X rouge uniquement sur les pièges révélés."""
exec(open("plan.py").read().split("tap(16);walk(state()[40])")[0])
name+='-danger'
def row():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40)).strip()
for seed,kind in enumerate(('FOUDRE','VENIN','FEU'),1):
 if seed>1:tap(1)
 tap(16);legacy_traps();tap(9);tap(9)
 tap(32);assert mark(166)!=0x3058;tap(32)
 tap(128);go(100)
 print(seed,row())
 assert kind in row() and 'DESARMER' in row()
 snap('indice'+str(seed))
 check(166,0x3058,'dalle'+str(seed))
 assert terrain()[166]==25
 if 'ram' in sys.argv:op(4,28);tap(128);op(8,29)
 else:save('dalle');tap(128);op(2,27);verify('dalle')
 check(166,0x3058,'reprise'+str(seed))
 tap(128);go(14);assert terrain()[166]==1 and 'DESARMER' not in row()
 tap(32);assert mark(166)!=0x3058;tap(32)
 tap(32);tap(128);tap(16)
print('OK trois alertes et reprise',frames,d.errors25())
