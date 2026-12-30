"""M148. Le chaudron affiche le manque sans dépenser les graines."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
name+='-cuve'
tap(16)
for floor in (1,2):walk(state()[23]);tap(16)
walk(197)
before=ram()
print('graines',list(before[156:158]))
assert min(before[156:158])<3
tap(16)
for n in range(2):
 k=state()[58]-26
 assert k in (0,1)
 t=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(k,t)
 missing=3-before[156+k]
 assert (('MANQUE '+str(missing)) if missing>0 else 'A BRASSER') in t
 snap(str(k));tap(8)
tap(32)
assert before==ram()
print('OK deux stocks et annulation',frames,d.errors25())
