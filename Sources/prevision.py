"""M119. Lectures du FIX, absence de dépense et dégâts réels."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-prevision'
monitor=True
def line():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40)).strip()
def predict(j,power):
 s=state();old=ram()
 tap(32);tap(16);go(12)
 txt=line();target=word(0x440)//2
 print(j,txt,target,s[36+target])
 assert 'DEGATS %02d'%power in txt
 snap('tir'+str(j))
 tap(32);tap(32)
 assert ram()==old and state()[14]==s[14] and state()[3]==s[3]
 tap(32);tap(16);tap(16);go(22)
 assert state()[14]==s[14]+1 and state()[36+target]==max(0,s[36+target]-power)
for j,power in enumerate((5,9,7,2)):
 if j:tap(8)
 tap(16)
 assert meta(36)==j
 predict(j,power)
 tap(32);tap(128);tap(16)
if 'ram' not in sys.argv:
 assert d.geo_savedata_load(2,b'M49.mcr')==1
 tap(32);go(18)
 assert ram()==Path('M49.ref').read_bytes() and state()[17]&0x4000
 predict(4,7)
print('OK quatre classes et prevision',frames,d.errors25())
