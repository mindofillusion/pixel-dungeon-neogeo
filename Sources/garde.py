"""M72. Le quatrieme sceau reduit le contact sur une carte M7 sans armure +N."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-garde'
monitor=True
tap(16)
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27)
while state()[2]<22:
 walk(state()[23]);tap(16)
s=state()
print(s,meta(104),meta(176),meta(180),meta(214))
assert s[32]==s[1]-31 and meta(104)==0 and meta(176)==1 and meta(180)==4
assert not meta(214) and word(0x2d4)==4
for i in range(3):
 s=state()
 roll=(word(0x2a6)*25173+13849)&65535
 tap(128)
 a=state()
 base=3+((roll>>8)&1)
 regen=int(a[14]%10==0 and s[3]<word(0x448) and meta(86)<36)
 print('contact',base,s[3],a[3],regen,a[9])
 assert word(0x2a6)==roll and a[3]==s[3]+regen-base+1
snap('contact')
print('OK garde',frames,deltas,d.errors25())

