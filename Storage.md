# PD68 · Sauvegardes M207 et M206 / Campaign saves

[Français](#sauvegarde) · [English](#compatibility) · [Codec 68000](Sources/compact203.inc) · [Python](Sources/compact203.py)

## Campagne M207 · PD68 6/7 et 6/8

**Copie ta carte avant de changer de ROM.** Le même identifiant de jeu et le même emplacement servent aux deux versions. Les octets 24–27 contiennent la version sur carte, point manuel et point automatique. L’octet 169 sélectionne le plan. Les anciennes parties conservent leur générateur et leur encodage.

**Back up your memory card before switching ROMs.** Both releases use the same game ID and slot. Bytes 24–27 hold the saved version on card and in both RAM slots. Byte 169 selects the generator. Loading preserves the original map and save format.

| Partie / Run | Plan / Layout | M207-Campaign | M207-Sewers |
|---|---|---|---|
| M5 et 6/6 classiques / Classic | < 11 | Reprise / Load | Reprise / Load |
| PD68 6/7 | 11 | Nouvelle partie et reprise / Start and load | Reprise / Load |
| PD68 6/8 | 12 | Refus / Rejected | Nouvelle partie et reprise / Start and load |

Le plan 12 régénère les nappes, les bandes et les ponts à partir de la graine. Aucune tuile de décor supplémentaire n’est enregistrée. Le code de la version change pour empêcher une reprise du plan 12 avec l’ancienne distribution d’eau et d’herbe. Les 14 octets de réserve restent nuls. Le [contrôle entre versions](Validation/M207-Sewers/migration.txt) recharge les cartes 6/7 aux 26 profondeurs, les réécrit depuis M207-Sewers puis les relit avec M207-Campaign. La [compression des seuils](tools/parity/DoorStorage.md) reste une étude.

Layout 12 regenerates water, grass, stripes and bridges from the seed. No extra decoration data is stored. The version prevents loading layout 12 with the previous water and grass distribution. The 14 reserved bytes stay zero. The [cross-version checks](Validation/M207-Sewers/migration.txt) load, save and reopen 6/7 cards at all 26 depths. Door compression is still experimental.

| Octets inclus / Inclusive offsets | PD68 6/7 et 6/8 | Taille / Size |
|---|---|---:|
| 0–279 | En-tête et campagne / Header and common state | 280 |
| 280–643 | 26 fiches compactes / 26 packed records | 364 |
| 644–783 | 20 × 7 octets pour les portes / Door states | 140 |
| 784–785 | Tours de ralentissement restants, 0 à 10 / Remaining slow turns, big endian | 2 |
| 786–799 | Réserve vérifiée à zéro / Checked zero padding | 14 |
| 800–831 | Exploration de l’étage courant / Current floor exploration | 32 |
| **Total** | **13 blocs de 64 octets / 13 blocks of 64 bytes** | **832** |

Pour les vingt étages procéduraux, en ordre croissant, chaque seuil utilise deux bits. Les 28 premiers occupent sept octets, en commençant par les bits de poids faible. Les seuils suivants utilisent les bits bas du mot de drapeaux de la fiche existante. Le maximum mesuré est de 29. Pour une porte ordinaire, le premier bit signale une porte ouverte et le second une porte visible et fermée. Zéro conserve un passage secret non découvert. Pour une serrure ou un obstacle inflammable, le premier bit indique que le passage est libre et le second que l’objet a été pris. Le nombre d’objets en main est recalculé par famille et par étage.

Each of the twenty generated floors gets seven bytes in increasing depth order. Two bits per threshold cover the first 28, low bits first. Further pairs use the low bits of the existing floor flag word. The observed maximum is 29. Ordinary thresholds record open or visible-and-closed state, with zero retaining an undiscovered secret. Access barriers record removal and pickup separately. Held iron keys and liquid flame are derived per floor.

La structure active en RAM reste en 6/5. Elle doit être accompagnée des 140 octets et du compteur de chute pour être complète. Le CRC des copies inclut l’extension. Le chargement passe par un tampon et vérifie le CRC, la version, les bornes, la réserve et les données de partie avant publication. Le cache des plans se reconstruit au chargement.

Live 6/5 RAM requires the door extension and the slow counter alongside it. The saved CRC covers both. Loading validates the staged block before replacing live state. The map cache is reconstructed on load. See [compact203.py](Sources/compact203.py) for `pack_campaign` and `unpack_campaign`.

```bash
python3 -B Sources/lire_carte.py save.mcr
python3 -B Sources/lire_carte.py --en save.mcr
python3 -B tools/test_storage.py
```

**Étude complémentaire / Design study.** La [compression par préfixes](tools/parity/DoorStorage.md) pourrait libérer 43 octets supplémentaires sous certaines conditions. La ROM publiée conserve 14 octets réservés. The proposed codec has not been implemented. Published 6/7 saves still require 14 zero bytes.

## Format historique M206 · Classic M206 format

### Sauvegarde M206

Une nouvelle campagne M206 utilise M6. La lecture puis la sauvegarde d’une partie M5 conservent M5. Les anciennes ROM M201 ne savent pas lire M6. Garder une copie de la carte avant de changer de ROM. L’identifiant 684F reste le même. Une nouvelle sauvegarde remplace celle du même jeu sur la carte.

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

### M206 compatibility

Fresh M206 campaigns use PD68 M6. Existing M5 runs retain their original format on save. M201 cannot read M6. Back up your card first, as the same game identifier replaces the previous save. No card is required to play or to resume within the current session.

The game uses 20-byte expanded records internally (version pair 6/5), packing them into 14 bytes for both RAM snapshots and the optional card (6/6). The size remains 832 bytes with 156 bytes reserved. The on-card CRC is checked before decoding in the staging area. Gameplay validation is performed before the active session is replaced. Eight-bit HP is still a limit. Two full images fit an otherwise empty card. The BIOS does not guarantee atomic replacement.

## Vérification / Verification

```bash
python3 -B tools/test_storage.py
python3 -B Sources/lire_carte.py --en Cartes/Yog.mcr
```

[Tests hôte](tools/test_storage.py) · [Contrôles dans Geolith](Sources/storage203.py) · [Anciennes cartes et erreurs](Sources/persistence.py)

Le test hôte exerce les 262 144 couples position/PV dans les quatre emplacements, les combinaisons de drapeaux du codec, 256 parties synthétiques pleines, les cartes M5 du dépôt, chaque octet de la réserve avec CRC recalculé et un bit altéré dans chacun des 832 octets. Les contrôles Geolith comparent les copies réelles à l’encodeur Python indépendant. Les erreurs sont injectées uniquement sur le support simulé.

The host suite covers all position and HP pairs per slot, codec flags, full synthetic runs, legacy cards, reserved bytes and CRC rejection. Geolith tests compare the console output with the independent Python encoder. Corruption tests only alter simulated card data.

## Atlas M207 · Budget expérimental des accès / Door state experiment

Cette expérience précède l’intégration jouable. La [campagne publiée](Campaign.md) utilise vingt fiches de sept octets, un débordement dans les drapeaux et un compteur de chute. L’expérience ci-dessous emploie d’autres champs et d’autres longueurs.

This experiment predates the playable campaign. Its simulated records differ from the published 6/7 format described at the top of this page.

La [simulation Python](tools/parity/access_budget.py) rejoue les liens dans l’ordre de génération. Deux bits décrivent une porte ordinaire, secrète ou verrouillée (état initial, fermée après découverte ou déverrouillage, ouverte, détruite). Une barricade ou une bibliothèque prend un bit. Un bit supplémentaire par serrure ou barricade représente le ramassage de l’objet d’accès, clé de fosse comprise. Les liens fusionnés ou libres ne prennent aucun bit. Une partie ne contient ici que les 20 étages étudiés par l’Atlas.

| Organisation | Pire cas sur 65 536 graines | Limite |
|---|---:|---|
| Flux continu | 645 bits, soit 81 octets | Reconstruire les longueurs pour se déplacer dans le flux |
| Fiches de taille fixe par étage | 140 octets | Chaque étage paie son maximum séparément |
| Fiches alignées avec index | 89 + 10 = **99 octets** | Relire 20 longueurs sur quatre bits chacune |

L’index commence par le premier étage dans le demi-octet haut. Une longueur vaut de 0 à 8 octets. L’ordre suit les profondeurs de l’Atlas, sans les arènes. La somme des longueurs précédentes donne la position de la fiche. Pour interpréter ses bits, il reste nécessaire de régénérer les liens, avec la bonne version du générateur et l’ordre des salles spéciales. La simulation vérifie la relecture en sens inverse, les tailles et le remplissage nul. Elle ne mesure ni le temps de régénération ni la place nécessaire aux états intermédiaires.

Il resterait **57 octets sur 156** pour d’autres besoins. La mesure exclut inventaire, clés transportées, objets déplacés, terrain, acteurs et étages absents. Aucune ROM ne lit ces données expérimentales. Le format 6/6 de M206 continue à exiger 156 octets nuls. Toute intégration demandera un format versionné et des essais de migration.

The [host experiment](Validation/M207/access_budget.txt) models door states and pickup flags across the 20 Atlas floors. Fixed slots take 140 bytes. A ten-byte length index and at most 89 payload bytes leave 57 bytes of the M6 reserve. This excludes carried items, actor changes, terrain and generator checkpoints. Both layouts round-trip in reverse floor order for every seed. The M206 6/6 format still requires 156 zero bytes. Neither layout is written to RAM snapshots or cards.
