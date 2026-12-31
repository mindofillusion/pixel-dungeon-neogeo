"""M58. Missions dans le volet du sac et retour exact aux raccourcis."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-journal'
monitor=True
def rows():
 return [''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+2*y),1)[0]) for x in range(16)).strip() for y in range(7)]
def journal(label,first):
 initial=ram();c=card();t=state()[14]
 go(24,32);go(6)
 tap(8);tap(8)
 q=state()[58]
 assert q==32
 tap(128);go(6)
 book=rows()
 print(label,book)
 assert book[0]=='MISSIONS' and book[2]==first and book[3:6]==['.'*14]*3
 snap(label)
 tap(16);assert state()[58]==q+190
 tap(32);assert state()[58]==q+20 and rows()==book
 tap(4);assert state()[58]==q+30
 tap(8);assert state()[58]==q+20 and rows()==book
 tap(128);assert state()[58]==q
 tap(128);tap(32);assert state()[58]==q
 tap(32);tap(32)
 assert state()[14]==t and state()[7]==0 and ram()==initial and card()==c
tap(16)
journal('vide','.'*14)
walk(state()[23]);tap(16)
walk(824);tap(16)
assert ram()[127]==1
journal('rose','02 ROSE CENTRE')
walk(528);tap(16)
assert ram()[127]==2
save('rose');op(2,27);verify('rose')
journal('retour','02 AU FANTOME')
walk(824);tap(16);tap(16)
assert ram()[127]==3
journal('fait','02 ARME +1')
print('OK quatre etats et retour',frames,deltas,d.errors25())
