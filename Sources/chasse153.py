"""M153. Journal et neutralisation du gaz par les fléchettes."""
exec(open("rat150.py").read().split("gas=0")[0])
name+='-tir'
def quest(label):
 before=ram()
 go(24,32);go(6);tap(128);go(10)
 line=''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+4),1)[0]) for x in range(16)).strip()
 assert line==label,(line,label)
 snap(str(state()[37]))
 tap(32);tap(32);tap(32)
 assert before==ram()
def aim():
 tap(32);tap(16)
 for i in range(4):
  if word(0x440)==2:break
  tap(8)
 assert state()[58]==7 and word(0x440)==2
def advice(label):
 aim();tap(64)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(line)
 assert label in line
 snap(label.split()[0])
 tap(32);tap(32)
quest('02 RAT FETIDE')
for _ in range(120):
 s=state()
 if C.c_ubyte.from_address(w+0x3400+s[33]).value and abs(s[1]//32-s[33]//32)<=5:break
 tap(paths(terrain(),s[1])[s[33]][0])
advice('TIR POUR EVITER')
for hp in (10,5,0):
 if hp==0:
  op(4,28);op(8,29)
  advice('PLUS DE GAZ')
 before=state()[14]
 aim();tap(16)
 print(state()[14],state()[37])
 assert state()[37]==hp and state()[14]==before+1
quest('02 AU FANTOME')
assert state()[19]&2 and state()[19]!=15
print('OK trois tirs sans paralysie',frames,d.errors25())
