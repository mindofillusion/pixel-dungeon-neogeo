"""Illustrated fresh M6 run, gamepad only. Copy into the prepared bench."""
exec(open("checks.py").read().split("if __name__==")[0])

def line(y):
 return ''.join(chr(C.string_at(d.vram()+2*(0x7000+y+32*x),1)[0]) for x in range(40))

def log_page(label):
 before=ram(),card(),state()[14]
 go(24,32);go(6);tap(128);go(6);tap(16);go(8)
 assert state()[7]==1 and 220<=state()[58]<228
 rows=[line(7+y*2)[21:37].strip() for y in range(7)]
 print(label,rows)
 snap(label)
 tap(32);tap(32);tap(32);tap(32)
 assert state()[7]==0 and before==(ram(),card(),state()[14])
 return rows

name+="-field206"
if not aes:go(48,128);go(12)
tap(16)
assert meta(24)==6 and state()[8]==1
walk(493)
lines=log_page("rat")
assert any("RAT" in row for row in lines)
walk(state()[23]);tap(16)
assert state()[2]==2 and terrain()[826]==24
for _ in range(8):
 if not state()[32]:break
 tap(9)
assert not state()[32] and state()[1]==825
tap(8)
assert meta(122)==5
snap('trigger')
for i,key in enumerate((4,128,128,128,128)):
 tap(key)
 assert meta(122)==4-i
 if i==1:snap('tick')
lines=log_page('poison')
for row,n in zip(lines[1:6],(1,1,2,2,2)):
 assert row.startswith('02 POISON') and row.endswith('-0'+str(n)),row
assert not d.errors25()
print('OK M6 rat, poison and history',frames)
