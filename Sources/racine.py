"""M81. Une racine par jardin, sans duplication apres reprise."""
exec(open("jardin.py").read().split("for trial in range(2):")[0])
name+='-racine'
assert not ram()[63]
tap(16)
assert ram()[63]==1 and ram()[156]==before+3
save('prise')
tap(16);op(2,27);verify('prise');tap(16)
assert ram()[63]==1
tap(32);go(6)
row=''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+12),1)[0]) for x in range(16))
print('sac',row)
assert row=='SOL %d FEU %d RA 1'%(ram()[156],ram()[157])
snap('sac');tap(32)
walk(state()[23]);tap(16);tap(16)
assert state()[2]==3 and ram()[63]==1 and terrain()[garden]==1
print('OK racine',seed,frames,deltas,d.errors25())

