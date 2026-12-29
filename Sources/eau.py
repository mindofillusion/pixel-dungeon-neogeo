"""M44. Suivre huit phases, les menus et le declenchement d'une charge."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-eau'
monitor=True
def vr(n):return struct.unpack('<H',C.string_at(d.vram()+2*n,2))[0]
def sample():
 n=word(0x478)
 assert 0<n<=48
 addrs=[word(0x47a+2*i) for i in range(n)]
 assert len(set(addrs))==n
 s=state();prev=ram()
 phases=set()
 for _ in range(75):
  go()
  for addr in addrs:
   p=word(0x2b2)+addr//64-1+32*(word(0x2b4)+addr%64//2)
   assert terrain()[p]==9 and C.c_ubyte.from_address(w+0x3400+p).value
   assert 232<=vr(addr)<240,(addr,p,vr(addr))
   phases.add(vr(addr))
 print('eau',n,sorted(phases))
 assert len(phases)==8 and ram()==prev and s[14]==state()[14]
tap(16);go(12);sample();snap('courant')
tap(32);assert word(0x478)==0
tap(32);sample()
assert d.geo_savedata_load(2,b'05-Goo.mcr')==1
op(2,27)
assert meta(178)==2 and not word(0x478)
snap('charge')
tap(128);assert not word(0x478)
tap(128);assert not meta(178)
sample()
print('OK eau',frames,deltas,d.errors25())

