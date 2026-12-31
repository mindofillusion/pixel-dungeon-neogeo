"""Event order and journal navigation on the retail cartridge."""
exec(open("journal.py").read().split("def journal(")[0])
name+="-history205"

def entries():
 return [struct.unpack(">HBB",C.string_at(w+0x7010+k*4,4)) for k in range(6)]

def show(label):
 before=ram(),card(),state()[14],entries()
 go(24,32);go(6);tap(128);go(6)
 q=state()[58]
 assert 50<=q<58
 tap(16);go(8)
 assert state()[58]==q+170 and state()[7]==1
 lines=rows()
 print(label,lines,entries())
 assert lines[0]==('ET DEGATS     PV' if aes else 'FL DAMAGE     HP')
 for text,(floor,source,loss) in zip(lines[1:],entries()):
  if not floor:assert not text
  else:
   assert text.startswith(f'{floor:02} ') and text.endswith(f'-{loss:02}')
 snap(label)
 tap(32)
 assert state()[58]==q
 tap(32);tap(32);tap(32)
 assert state()[7]==0 and before==(ram(),card(),state()[14],entries())
 return lines

if "duel" in sys.argv:
 tap(1);tap(1)
 assert entries()[0]==(25,11,2)
 assert "TIR POING" in show("fist")[1]
else:
 if not aes:go(48,128);go(12)
 tap(16)
 assert not any(show('empty')[1:])
 legacy_traps()
 walk(493);tap(8)
 assert meta(122)==4
 for key in [4,4,8,4]:tap(key)
 assert entries()[:4]==[(1,0,1)]*4
 assert all('POISON' in line for line in show('poison')[1:5])
 op(4,28);op(8,29)
 assert entries()==[(0,0,0)]*6
 assert not any(show('resumed')[1:])
assert d.errors25()==0
print("OK history",frames)
