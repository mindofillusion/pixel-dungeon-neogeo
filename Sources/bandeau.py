"""M37. Case par case, verifier la jauge et les icones dans le FIX."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-bandeau'
monitor=True
def row():
 return [struct.unpack('<H',C.string_at(d.vram()+2*(0x7002+x*32),2))[0] for x in range(40)]
def check(label):
 go(4)
 s=state()
 high=word(0x448)
 n=(s[3]*56+high-1)//high
 r=row()
 exp=[(0x2000 if n>28 else 0 if n>14 else 0x3000)+153+max(0,min(8,n-8*i)) for i in range(7)]
 assert r[1:8]==exp,(s[3],high,n,r,exp)
 if s[2]%5:
  assert r[25]==147 and r[28]==0x2094,r
 if meta(214):assert r[9:11]==[0x2095,0x2030+meta(214)]
 print(label,s[3],high,n,r[1:8])
 snap(label)
tap(16);check('depart')
tap(9);check('morsure')
tap(9);walk(state()[40]);tap(16);check('sceau')
assert meta(214)==3
for _ in range(1200):
 if state()[3]<=7:break
 tap(128)
assert state()[3]<=7 and state()[7]==0
check('alerte')
tap(64);check('soin')
assert d.geo_savedata_load(2,b'Yog.mcr')==1
op(2,27);check('gardien')
assert ''.join(chr(c&255) for c in row()[25:28])=='YOG'
print('OK jauge',frames,deltas,d.errors25())

