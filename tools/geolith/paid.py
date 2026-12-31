"""Confirm the two B gestures on a paid MVS cabinet without a memory card."""
exec(open("borne.py").read().split("descend();ascend()")[0])
assert state()[7]==0 and pins==63
walk(493)
op(4,28)
def slots():
 return tuple(C.string_at(w+off,832) for off in (0x2000,0x5000,0x5b00))
before=slots()
log=C.string_at(w+0x7010,24)
turn=state()[14]
assert any(log) and all(any(x) for x in before)
go(30,32);go(6)
assert state()[58]==30
tap(128);go(6)
assert 50<=state()[58]<58
tap(16);go(8)
assert 220<=state()[58]<228
snap("paid-history")
for _ in range(4):tap(32)
assert (state()[7],slots(),state()[14],C.string_at(w+0x7010,24))==(0,before,turn,log)
tap(32);tap(128)
snap("paid-exit")
tap(16);go(10)
assert state()[7]==4 and not word(0x404) and not any(C.string_at(w+0x7010,24))
assert all(not any(x) for x in slots()) and not d.errors25()
print("OK long B keeps credit, short B confirms exit, cleared history and RAM",frames)
