"""M22. Choix exclusif et reprise des deux voies après le combat de Tengu."""
src=open('checks.py').read().split("if __name__==")[0].split("   if level==20:save('cite')")[0]
exec(src+'   if level==10:return\n  tap(16)\n')
job=int(sys.argv[2])
name+='-tome'+str(job)
monitor=True
for i in range(job):tap(8)
tap(16)
def book():
 tap(32);tap(64);tap(2)
 assert state()[58]==22
book();tap(16);assert not meta(128) and state()[9]==211 and state()[14]==0
tap(16);descend()
assert state()[2]==10 and meta(180)==2
save('tengu')
for side in range(2):
 if side:
  loadcard('tengu');op(2,27);verify('tengu')
 old=state()[14]
 book();tap(8);tap(32);tap(32);tap(32)
 assert state()[14]==old and not meta(128)
 book()
 if side:tap(8)
 snap('choix'+str(side))
 tap(16);rank=job*2+1+side
 assert meta(128)==rank and state()[14]==old+1 and state()[7]==0
 book();tap(16)
 assert state()[14]==old+1 and meta(128)==rank and state()[9]==212
 save('classe');op(2,27);verify('classe')
 tap(32);snap('voie'+str(rank));tap(32)
 tap(16);assert state()[2]==11
 walk(state()[40]);tap(16)
 save('apres');op(2,27);verify('apres')
 print('OK classe',job,rank,state()[3],state()[32:40],meta(130),meta(86),d.errors25())
print('OK deux voies',frames,deltas)

