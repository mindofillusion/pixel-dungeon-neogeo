"""M140. Un exemplaire dépensé sans révéler l'effet de lecture."""
exec(open("parchemins.py").read().split("for seed in")[0])
name+='-gravure'
def bottom():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
def rune(k,label):
 before=ram()
 choose(k);tap(64)
 print(k,state()[58],textline(),bottom())
 header=''.join(chr(C.string_at(d.vram()+2*(0x7002+32*x),1)[0]) for x in range(40))
 print(header)
 assert 'STOCK' in header and ('ARME INITIALE','DAGUE','MASSE')[ram()[276]] in header
 assert state()[58]==208+k and label in bottom() and before==ram()
 snap(label.split()[0]+str(k))
def back():
 for _ in range(5):tap(32)
 assert state()[7]==0
tap(16)
rune(0,'MANQUANTE');tap(16);back()
assert state()[14]==0
walk(state()[41]);tap(16)
walk(state()[23])
save('palier')
rune(0,'DEFINITIF');back();verify('palier')
rune(0,'DEFINITIF')
s=state()
tap(16)
assert state()[14]==s[14]+1 and ram()[278]==1 and ram()[166]==0 and state()[9]==526,state()
op(4,28);op(8,29)
assert ram()[278]==1
rune(0,'DEJA');tap(16);back()
choose();assert 'INCONNU' in textline()
tap(16);assert state()[9]==268
tap(16);assert state()[2]==2
walk(state()[41]);tap(16)
tap(32);tap(64);tap(4);tap(64);tap(4);tap(16)
assert ram()[276]==2
rune(1,'DEFINITIF');tap(16)
print(state(),ram()[278])
assert ram()[278]==33 and ram()[167]==0
save('double');op(2,27);verify('double')
print('OK deux armes deux gravures',frames,d.errors25())
