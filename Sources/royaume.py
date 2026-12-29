"""M72. Campagne depuis le titre, geste royal, point de reprise et remontee."""
exec(open("checks.py").read().split("if __name__==")[0])
j=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 0
assert 0<=j<4
arcade='arcade' in sys.argv
name+='-royaume'+str(j)+('-borne' if arcade else '')
monitor=True
coin=63
@cb
def piece():return coin
if arcade:
 assert not aes and pins==63
 d.geo_input_sys_set_callback(0,piece)
 coin=62;go(5);coin=63;go(5)
 assert word(0x404)==1
 def save(f):
  op(4,28)
  assert not word(0x404) and pins==63
for _ in range(j):tap(8)
tap(16);checkmap();tap(16)
assert meta(36)==j
used=False
def power(level):
 global used
 jump=j in (0,2)
 if jump!=(level==20):return
 if not jump:
  for _ in range(120):
   s=state();v=C.string_at(w+0x3400,1024)
   if any(p and v[p] for p in s[32:36]):break
   tap(paths(terrain(),s[1])[s[32]][0])
  else:raise AssertionError('sans ennemi')
 while state()[3]<36 and state()[6]:tap(64)
 s=state()
 go(24,32);go(6);tap(128);tap(8);tap(16)
 if jump:tap(4)
 go(6)
 assert state()[58]>=80
 snap('pouvoir')
 tap(16)
 a=state()
 print('TECHNIQUE',j,level,s[1],a[1],s[3],a[3],a[9],a[14]-s[14])
 assert not a[7] and a[14]==s[14]+1 and a[3]>0 and a[3]<s[3]
 if jump:assert a[1]==(333 if j==0 else 332)
 else:assert sum(a[36:40])<sum(s[36:40])
 used=True
 snap('action')
 save('technique')
 old=ram();tap(128)
 if arcade:op(8,29)
 else:op(2,27);verify('technique')
 assert old==ram() and state()[1]==a[1]
 if jump:walk(state()[23])
descend(power);ascend()
assert used and state()[7]==3 and not d.errors25()
if arcade:
 assert not word(0x404)
 tap(16)
 assert state()[7]==4
 for off in [0x2000,0x5000,0x5700,0x5b00]:assert C.string_at(w+off,832)==bytes(832)
print('OK royaume',j,arcade,frames,deltas,d.errors25())

