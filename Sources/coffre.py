"""M40. Indice, retour d'etage, usage unique et relecture des deux masques."""
exec(open("checks.py").read().split("if __name__==")[0])
seed=int(sys.argv[2])
name+='-fer'+str(seed)
monitor=True
if seed==2:tap(1)
tap(16)
for i in range(1,4):
 checkmap()
 walk(state()[40]);tap(16)
 walk(state()[23]);tap(16)
checkmap()
key=837 if seed&1 else 153
assert terrain()[431]==37 and terrain()[key]==36
walk(state()[40]);tap(16)
walk(431);t=state()[14];tap(16)
assert state()[14]==t and state()[9]==324+(seed&1) and not ram()[188]
snap('indice')
walk(key);save('avant');t=state()[14];tap(16)
assert state()[14]==t+1 and ram()[187]==1 and terrain()[key]==1
op(2,27);verify('avant')
assert terrain()[key]==36
tap(16)
walk(state()[22]);tap(16);assert state()[2]==3
tap(16);assert state()[2]==4 and terrain()[key]==1 and terrain()[431]==37
walk(431);go(120);snap('serrure');gold=state()[4]
line=''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
assert 'COFFRE A SERRURE' in line,line
tap(16);assert state()[58]==24
tap(16)
assert ram()[187:189]==bytes([1,1]) and terrain()[431]==11 and state()[4]==gold+15,state()
snap('tresor')
save('vide');op(2,27);verify('vide')
tap(16);assert state()[4]==gold+15 and terrain()[431]==11
op(4,28);op(8,29)
assert terrain()[431]==11 and terrain()[key]==1 and state()[4]==gold+15
print('OK serrure unique',seed,frames,deltas,d.errors25())

