"""M155. Examiner Tengu au fil du combat, comparer seuils et réceptions."""
src=open('checks.py').read().split("if __name__==")[0]
exec(src)
if 'route' in sys.argv:
 name+='-route'
 monitor=True
 tap(16)
 class Stairs(Exception):pass
 def stop(n):
  if n==9:raise Stairs
 try:descend(gear=stop)
 except Stairs:pass
 while state()[3]<29 and state()[6]:tap(64)
 tap(16)
 assert state()[2]==10 and ram()[96]==0
else:
 tap(16)
 assert d.geo_savedata_load(2,b'10-Tengu.mcr')==1
 op(2,27)
 assert ram()[96]==1
exec('def fight():'+src.split('def fight():')[1].split('def descend')[0].replace('  if not s[32]:break','  if not s[32]:break\n  examine(s)'))
name+='-bonds155'
monitor=True
seen=set()
last=ram()[96]
print('debut',state(),last)
def examine(s):
 global last
 j=ram()[96]
 if j!=last:
  print('bond',j,s[36],s[32])
  assert j==last+1 and s[36]<=(58,28)[last]
  assert s[32]==(500 if s[1]%32<=15 else 490)
  last=j
 if j in seen or not C.c_ubyte.from_address(w+0x3400+s[32]).value:return
 before=ram()
 tap(32);tap(16);tap(64);go(10)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(j,line)
 expected='PLUS DE BOND' if j==2 else 'BOND %s A %d PV'%('EST' if s[1]%32<=15 else 'OUEST',(58,28)[j])
 assert expected in line,state()
 snap(str(j))
 tap(32);tap(32)
 assert before==ram() and s[14]==state()[14]
 seen.add(j)
fight()
assert seen==({0,1,2} if 'route' in sys.argv else {1,2}),seen
print('OK phases de Tengu',sorted(seen),frames,d.errors25())
