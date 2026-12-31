# PD68 M6 · Format compact / Compact layout

[Français](#sauvegarde) · [English](#compatibility) · [Codec 68000](Sources/compact203.inc) · [Python](Sources/compact203.py)

## Sauvegarde

Une nouvelle campagne utilise M6. La lecture puis la sauvegarde d’une partie M5 conservent M5. Les anciennes ROM M201 ne savent pas lire M6. Garder une copie de la carte avant de changer de ROM. L’identifiant 684F reste le même. Une nouvelle sauvegarde remplace celle du même jeu sur la carte.

La campagne active conserve les fiches de 20 octets, pour éviter de modifier tous les accès de jeu. Sa paire de versions vaut 6/5 en mémoire. Les copies manuelle, automatique et sur carte portent 6/6. Leur CRC IEEE sur 832 octets exclut le champ 56 à 59. Le lecteur vérifie le CRC avant toute expansion, décompacte la zone de lecture du dernier étage au premier et recalcule le CRC de travail. Les validateurs de jeu s’appliquent avant remplacement de la partie. Le titre occupe 20 octets, les versions sont deux mots en grand-boutiste aux décalages 24 et 26.

| Octets inclus | Fonction / Purpose | Taille |
|---|---|---:|
| 0–279 | En-tête et données de partie / Header and common state | 280 |
| 280–643 | 26 fiches / 26 records × 14 | 364 |
| 644–799 | Réserve nulle vérifiée / Checked zero padding | 156 |
| 800–831 | Mémoire du plan / Map history | 32 |

| Offset dans la fiche | Contenu / Contents |
|---|---|
| 0 | Masque de mort et visite / Dead and visited flags |
| 1 | Bits 0–2 coffres, 3–4 et 5–6 pièges, 7 nul / chests, two traps, reserved zero |
| 2–3 | Portes et sommeil / Doors and sleep |
| 4 | Phase propre à l’étage / Floor-specific phase |
| 5 | Deux bits hauts des PV par acteur, premier acteur en tête / HP high pairs, first actor in bits 7–6 |
| 6–13 | Quatre mots, 10 bits bas de position et 6 bits hauts pour le reste des PV / Four words, low ten bits position, top six bits remaining HP |

Les coordonnées occupent déjà 10 bits sur une grille de 32 × 32. Le codec conserve les huit bits de PV de M5. Les valeurs 256 à 300 demanderaient encore une extension avant de porter certains gardiens. Aucune hypothèse de compression moyenne, aucune perte selon le nombre d’ennemis blessés. Les 156 octets sont une réserve pour une prochaine version, pas un inventaire déjà implémenté. Le lecteur actuel les refuse s’ils ne sont pas nuls.

Sur une carte vide de 27 blocs utiles, deux images de 13 blocs tiennent simultanément. Le jeu exige 13 blocs libres avant écriture puis relit la carte. Cela ne garantit pas une transaction atomique du BIOS. La partie active et les trois zones de copie ou relecture restent à 4 × 832 octets hors alignement. La copie locale de fiche sur la pile du codec utilise au plus 20 octets de données. Le maximum de pile de l’ensemble du jeu reste à instrumenter.

## Compatibility

Fresh campaigns use PD68 M6. Existing M5 runs retain their original format on save. M201 cannot read M6. Back up your card first, as the same game identifier replaces the previous save. No card is required to play or to resume within the current session.

The game uses 20-byte expanded records internally (version pair 6/5), packing them into 14 bytes for both RAM snapshots and the optional card (6/6). The size remains 832 bytes with 156 bytes reserved. The on-card CRC is checked before decoding in the staging area. Gameplay validation is performed before the active session is replaced. Eight-bit HP is still a limit. Two full images fit an otherwise empty card. The BIOS does not guarantee atomic replacement.

## Vérification / Verification

```bash
python3 -B tools/test_storage.py
python3 -B Sources/lire_carte.py --en Cartes/Yog.mcr
```

[Tests hôte](tools/test_storage.py) · [Contrôles dans Geolith](Sources/storage203.py) · [Anciennes cartes et erreurs](Sources/persistence.py)

Le test hôte exerce les 262 144 couples position/PV dans les quatre emplacements, les combinaisons de drapeaux du codec, 256 parties synthétiques pleines, les cartes M5 du dépôt, chaque octet de la réserve avec CRC recalculé et un bit altéré dans chacun des 832 octets. Les contrôles Geolith comparent les copies réelles à l’encodeur Python indépendant. Les erreurs sont injectées uniquement sur le support simulé.

The host suite covers all position and HP pairs per slot, codec flags, full synthetic runs, legacy cards, reserved bytes and CRC rejection. Geolith tests compare the console output with the independent Python encoder. Corruption tests only alter simulated card data.
