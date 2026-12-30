"""M38. Lire le FIX, verifier la navigation sans depense et la fermeture du guide."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-guide'
monitor=True
coin=63
@cb
def piece():return coin
if 'arcade' in sys.argv:
 assert not aes and pins==63
 d.geo_input_sys_set_callback(0,piece)
 coin=62;go(5);coin=63;go(5)
 assert word(0x404)==1
tap(16)
initial=ram();c=card()
def readrow():
 return ''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x),1)[0]) for x in range(16)).strip()
go(24,32);go(6)
assert state()[58]==30
tap(64)
for j,title in enumerate(['FIOLES','RUNES','PLANTATION','AMELIORATION','MAITRISE','VISEE','REPOS','PROVISIONS','SAUVEGARDE','EXPLORATION','JARDIN','BIBLIOTHEQUE','PENOMBRE','JOURNAL','ARMURE ROYALE','TECHNIQUES','EFFETS','RAPPEL','EQUIPEMENT','PIEGES']):
 assert state()[58]==(40+j if j<10 else 60+j) and readrow()==title,(j,state(),readrow())
 if j==3:
  line=''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+8),1)[0]) for x in range(16))
  assert 'C EQUIPEMENT' in line,line
 caption=''.join(chr(C.string_at(d.vram()+2*(0x701b+32*x),1)[0]) for x in range(40))
 assert str(j+1)+'/20' in caption,caption
 snap('page'+str(j))
 tap(16)
 assert state()[58]==(40+j if j<10 else 60+j) and ram()==initial and card()==c
 tap(8)
assert state()[58]==40
tap(4);assert state()[58]==79 and readrow()=='PIEGES'
tap(32);assert state()[58]==30 and readrow().startswith('ARME')
tap(8);tap(64);assert state()[58]==41
tap(64);assert state()[58]==31
tap(32);tap(32)
assert state()[14]==0 and state()[7]==0 and ram()==initial and card()==c
tap(9)
assert state()[14]==1
print('OK aide',frames,deltas,d.errors25())

