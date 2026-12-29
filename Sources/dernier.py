"""M77. Rappel direct sans depense et retour sur carte."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-dernier'
monitor=True
def recall(k,label):
 s=state();old=ram();c=card()
 go(24,32);go(6)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print('rappel',k,line)
 assert label in line and state()[58]==30+old[168]
 snap('choix'+str(k))
 tap(1);go(6)
 assert state()[58]==k and state()[14]==s[14] and old==ram() and card()==c
 snap('ouvert'+str(k))
tap(16)
recall(37,'C AIDE');tap(32);tap(32)
tap(9);tap(9);walk(state()[40]);tap(16)
tap(32);tap(64);tap(1);tap(16)
assert ram()[62]==16
save('or')
recall(16,'FIOLE OR')
t=state()[14];tap(16)
assert state()[9]==180 and state()[14]==t and ram()[62]==16
walk(state()[41]);tap(16)
tap(32);tap(64);tap(4);tap(128);tap(16)
assert ram()[62]==28
save('ka')
recall(28,'RUNE KA');tap(16)
assert state()[9]==268 and ram()[62]==28
op(2,27);verify('ka')
recall(28,'RUNE KA');tap(32);tap(32);tap(32);tap(32)
assert d.geo_savedata_load(2,b'Cite.mcr')==1
op(2,27);assert not ram()[62]
tap(32);tap(64);tap(1);tap(4);tap(16)
assert ram()[62]==19
recall(19,'FIOLE AZUR')
print('OK rappel',frames,deltas,d.errors25())

