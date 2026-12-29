"""M79. Visee, changement de distance, annulation et germination."""
exec(open("plantes.py").read().split("for _ in range(4):")[0])
name+='-lancer'
for _ in range(4):tap(1)
tap(16)
choose();tap(64)
assert state()[7]==0 and state()[9]==242 and not state()[14]
tap(9);tap(9);walk(195)
assert ram()[156]==1
s=state();old=ram()
choose();tap(64)
assert state()[58]==36 and not state()[7]
tap(16);assert not word(0x4482) and ram()==old
tap(8);go(6)
assert word(0x4482)==196
snap('mire')
tap(8);assert word(0x4486)==2
tap(8);assert word(0x4486)==3
tap(8);assert word(0x4482)==196
tap(32);assert state()[58]==24 and state()[7]==1 and ram()==old
tap(64);tap(8);tap(16)
print(state(),ram()[156:164])
assert state()[14]==s[14]+1 and state()[1]==195 and meta(162)==196 and ram()[156]==0 and ram()[159]==1
snap('germe')
save('semee');tap(8)
assert not meta(162) and state()[1]==196
op(2,27);verify('semee')
assert meta(162)==196 and state()[1]==195
tap(8);assert not meta(162)
print('OK lancer',frames,deltas,d.errors25())

