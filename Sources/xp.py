"""M11. Oracle de calcul indépendant et parcours du guerrier."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-xp'
values=[1,1,2,3,10,5,5,5,5,20,7,7,7,7,30,11,11,11,11,40,0,12,12,12,50,0]
def check():
 total=sum((ram()[284+20*i]&15).bit_count()*v for i,v in enumerate(values))
 n=1
 while total>=5*n+5:
  total-=5*n+5;n+=1
 actual=struct.unpack('>4H',C.string_at(w+0x448,8))
 assert actual==(min(95,25+5*n),n,total,5*n+5),actual
 assert 0<state()[3]<=actual[0]
 return actual
tap(16)
assert check()==(30,1,0,10)
tap(32);tap(16);tap(16);tap(9)
assert check()==(30,1,1,10)
for level in range(1,6):
 logwhere('niveau')
 if level==5:fight()
 else:
  walk(state()[40]);tap(16)
 walk(state()[23])
 print('progression',level,check(),state()[3])
 if level==4:
  while state()[3]<29 and state()[6]:tap(64)
 if level<5:tap(16)
assert check()[1]>=2
snap('niveau')
tap(32);snap('sac');tap(32)
save('experience')
saved=check();hp=state()[3]
for _ in range(3):
 tap(16);go(12);assert state()[2]==6
 tap(16);go(12);assert state()[2]==5
 assert check()==saved and state()[3]==hp
op(2,27);verify('experience')
assert check()==saved and state()[3]==hp
print('OK XP, carte et marches sans gain repete',frames,d.errors25())
