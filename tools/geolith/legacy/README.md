# Cartes de compatibilité M200 · M200 compatibility fixtures

Ces neuf cartes de test de 2 048 octets ont été créées sur le SER5 avec la ROM Campagne M200 en AES, par les commandes du jeu. Elles commencent au tour zéro avec le guerrier en difficulté normale. Le chiffre du nom indique la graine. Les deux pièges de l’ancien premier étage sont encore actifs. La liste de contrôle est [legacy.sha256](legacy.sha256).

La suite M201 démarre la ROM neuve, charge la carte par le lecteur Geolith puis rétablit les broches du lecteur prévues pour le scénario. Pour les essais sans carte, le retrait s’effectue après cette préparation. Les actions suivantes utilisent les commandes normales du jeu. Les tests de parties neuves démarrent sans cet import. Les neuf cartes sont des données de banc distinctes des 34 cartes proposées aux joueurs.

Pour régénérer les données, préparer le [banc M200](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md) dans une copie jetable. Dans le dossier de travail M200 contenant les scripts, bench.so et la ROM Campagne sous le nom demo.neo, enregistrer le pilote suivant dans un nouveau fichier `fixtures.py`. Utiliser les variables PD_BIOS et PD_BENCH du banc et lancer `python3 -Bu fixtures.py aes`. Les fichiers .ref temporaires ne sont pas requis par M201.

```python
exec(open("checks.py").read().split("if __name__==")[0])
for i in range(1,25):
 if i>1:tap(1)
 if i not in (1,2,3,4,5,7,9,11,24):continue
 tap(16)
 assert state()[8]==i and state()[14]==0
 save('legacy'+str(i))
 tap(32);tap(128);tap(16)
print('OK')
```

These turn-zero AES warrior saves preserve first-floor traps from M200. The runner imports them through Geolith before specific compatibility tests. It restores the requested card pins before testing gameplay. Fresh M201 runs require no import. Use only disposable bench copies.
