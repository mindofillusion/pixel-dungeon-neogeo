"""Relecture depuis le menu des quatre images Geolith, sans écriture sur la carte."""
exec(open("checks.py").read().split("if __name__==")[0])
for f in ['cite','avant','retour','surface']:
 loadcard(f)
 old=card()
 if state()[7]==4:
  tap(32);go(22)
 else:op(2,27)
 verify(f)
 assert card()==old
 snap('carte-'+f)
 logwhere('CARTE '+f)
tap(16);assert state()[7]==3
snap('victoire')
print('OK 4 cartes et sortie',frames)
