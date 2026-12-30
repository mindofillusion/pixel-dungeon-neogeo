"""M159. Les conseils suivent la distance, le tour et la protection."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-tactique159'
monitor=True
tap(16)
def load(f):
 assert d.geo_savedata_load(2,(f+'.mcr').encode())==1
 op(2,27)
def advice(txt,i=0):
 before=ram();s=state()
 tap(32);tap(16)
 if i:tap(8)
 tap(64);go(10)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(txt,line,s[1:4],s[32:35])
 assert txt in line and word(0x440)==2*i
 snap(str(s[2])+'-'+str(s[14])+'-'+str(i))
 tap(32);tap(32)
 assert before==ram() and state()[14]==s[14]
load('20-Roi')
advice('ARMURE -2')
advice('AU CONTACT',1)
tap(2);tap(2)
advice('POURSUITE',1)
load('15-DM300')
advice('PURETE CONTRE GAZ')
tap(32);tap(64);tap(1);tap(8);tap(8);tap(16)
advice('PROTEGE DU GAZ')
load('05-Goo')
advice('RECUPERE' if terrain()[state()[32]]==9 else 'GARDEZ GOO')
print('OK tactique de trois gardiens',frames,d.errors25())
