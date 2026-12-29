"""M59. Bonus permanents et equipement dans le journal."""
exec(open("journal.py").read().split("def journal(")[0])
name+='-bonus'
def gear(label,arm,forge,magic,ring,power):
 old=ram();c=card();t=state()[14]
 go(24,32);go(6)
 q=state()[58];tap(128);tap(8);go(5)
 page=rows()
 print(label,page)
 assert page[0]=='EQUIPEMENT' and arm in page[1] and forge in page[2] and magic in page[3] and ring in page[4] and power in page[5]
 snap(label)
 tap(32);assert state()[58]==q
 tap(32);tap(32)
 assert state()[14]==t and state()[7]==0 and ram()==old and card()==c
tap(16)
gear('debut','ARME +0 ARMURE+0','AUCUNE','NON','AUCUN','BONUS +0')
assert d.geo_savedata_load(2,b'M51.mcr')==1
op(2,27)
gear('ancien','ARME +0 ARMURE+0','AUCUNE','NON','AUCUN','BONUS +0')
print('OK deux equipements',frames,deltas,d.errors25())
