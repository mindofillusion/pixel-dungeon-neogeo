"""M76. Les informations visibles suivent les consommations, meme si le stock est vide."""
exec(open("journal.py").read().split("def journal(")[0])
import itertools
name+='-carnet'
def book(label,gear=False):
 old=ram();c=card();s=state()
 go(24,32);go(6);tap(128)
 if gear:tap(8)
 q=state()[58];tap(64);tap(16);go(7)
 seed=s[8]
 effects=list(itertools.permutations(range(4)))[(seed^(seed>>8))%24]
 known=['IDENTIFICATION']
 for k,col in enumerate(('OR','RUBIS','JADE','AZUR')):
  e=effects[k]
  ok=old[106+k] or (e==1 and meta(36)==0) or (e==0 and old[164]) or (e==3 and old[165])
  known.append(col.ljust(7)+(['GUERISON','FORCE','VISION','PURETE'][e] if ok else 'INCONNU'))
 for k,letter in enumerate(('KA','YR')):
  known.append(letter.ljust(7)+(['TELEPORT','PLAN'][(seed^k)&1] if old[166+k] or (meta(36)==2 and ((seed^k)&1)) else 'INCONNU'))
 print(label,rows())
 assert state()[58]==q+110 and rows()==known
 snap(label);tap(64 if gear else 32);assert state()[58]==q+90
 tap(32);assert state()[58]==q
 tap(32);tap(32);tap(32)
 assert state()[7]==0 and state()[14]==s[14] and old==ram() and card()==c
tap(16)
book('depart')
tap(9);tap(9);walk(state()[40]);tap(16)
tap(32);tap(64);tap(1);tap(16)
assert ram()[106]
book('or',True)
walk(state()[41]);tap(16)
tap(32);tap(64);tap(4);tap(128);tap(16)
assert ram()[166]
book('rune')
save('identite');op(2,27);verify('identite')
book('retour',True)
assert d.geo_savedata_load(2,b'Roi1.mcr')==1
op(2,27);book('mage')
assert d.geo_savedata_load(2,b'Roi2.mcr')==1
op(2,27);book('voleur')
print('OK carnet',frames,deltas,d.errors25())

