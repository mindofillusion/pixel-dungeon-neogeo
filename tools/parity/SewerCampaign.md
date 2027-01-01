# M207-Sewers · Les salles des quatre premiers étages

[Guide de jeu](../../Sewers.md) · [Résultats](../../Validation/M207-Sewers/README.md) · [Étude initiale](Sewers.md) · [English summary](#english-summary)

Le plan 12 conserve les vingt étages procéduraux de [M207-Campaign](Campaign.md), dont le marché. Il modifie le sol des étages 1 à 4. Le cinquième reste l’arène de Goo. Les parties du plan 11 conservent leurs collisions. La nouvelle cartouche peut y dessiner les dalles décorées et les écoulements.

## Ordre des opérations

1. [integration207.inc](../../Sources/integration207.inc) établit le plan, les seuils et les emplacements. La réservation intervient même quand un objet a déjà été pris. L’entrée, la sortie, le butin, les acteurs et les obstacles restent prioritaires. Le jeu original place une partie de ces éléments après la peinture. Cette différence protège les accès et explique les interruptions visibles dans certaines bandes.
2. [rooms207.inc](../../Sources/rooms207.inc) parcourt les rectangles standard. Le flux local commence à `graine + 40503 × profondeur + 32749 × numéro_de_salle`, modulo 65 536. Chaque tirage remplace `s` par `(25173 × s + 13849) mod 65536`. Le premier doit être inférieur à 13 108. Le deuxième sélectionne `(6 × s) >> 16`. La comparaison Java applique le même générateur sur les rectangles de l’Atlas. Cette convention permet de régénérer un étage isolé. Elle diffère du flux global de l’application Android.
3. [nature207.inc](../../Sources/nature207.inc) calcule l’eau puis l’herbe avec un seul flux démarrant à `graine + 40503 × profondeur`. Les probabilités de départ en ambiance ordinaire valent 45 % et 40 % (seuils entiers 29 492 et 26 215). Cinq passes pour l’eau puis quatre pour l’herbe. Chaque passe compte les neuf cases, centre inclus. Le 68000 traite les 32 colonnes d’une ligne simultanément avec des opérations binaires. Les bordures des deux tableaux alternés suivent celles du code Java. Les tableaux sont réinitialisés à chaque étage.
4. Seules les cellules disponibles des salles standard reçoivent les nappes ordinaires. L’eau prime. Les salles de type piscine et jardin conservent leurs règles propres. La densité du voisinage détermine les hautes herbes. Le plan graphique garde l’herbe basse, traversable comme le sol. La routine du jardin M62 peut encore ajouter des touffes près de sa plante à l’étage 3, sans recouvrir le bois. Sur les cinq étages à jardin, les anciens emplacements des plaques et des clés restent réservés même après utilisation. Les rôles sont encore disponibles dans `vision` à cet instant. La protection intervient avant la reconstruction de la visibilité.
5. [sewers207.inc](../../Sources/sewers207.inc) copie le terrain avant la reprise des modifications de jeu. Les seuils et les positions de clés sont normalisés pour que le nombre de tirages reste stable après ouverture ou collecte. Le flux de décoration démarre à `graine XOR (40503 × profondeur)`. Les murs au-dessus de l’eau deviennent des écoulements avec une chance sur quatre sur la première ligne, une sur deux ailleurs s’il y a aussi un mur au-dessus. La probabilité d’une dalle décorée vaut le carré du nombre de murs orthogonaux voisins divisé par seize. Le panneau inflammable demanderait un état de jeu supplémentaire.
6. [video.inc](../../Sources/video.inc) et [eau.inc](../../Sources/eau.inc) lisent le décor et les états de jeu. Les objets et acteurs gardent la priorité. La génération n’effectue aucune écriture de sauvegarde supplémentaire.

### Deux variantes de StandardPainter

Les dimensions sont les écarts entre les limites de la salle. Le tirage 2 place les bandes quand la plus grande dimension atteint 4. Les bandes sont horizontales quand la salle est au moins aussi haute que large. Le tirage 4 exige deux connexions et deux dimensions d’au moins 4. Le tracé d’un pont dépend des parois des portes et du centre tiré par `Room.center`. Les cas sur un même côté, en angle ou sur côtés opposés sont traités. Aux étages 1 à 3, un tirage sur trois demande un gouffre. Cette demande laisse la salle ordinaire. À l’étage 4 le pont repose sur l’eau.

| Rôle de diagnostic | Interprétation | Collision en début de génération |
|---|---|---|
| 0 | Case réservée ou hors salle | Inchangée |
| 4 | Sol standard admissible aux nappes | Selon le masque |
| 12, 13 | Piscine, jardin | Eau 9, herbe haute 2 |
| 142 | 128 + EMPTY_SP | Sol 1, tuile de bois 6541 |
| 143 | 128 + HIGH_GRASS | Herbe haute 2 |
| 191 | 128 + WATER | Eau 9 |

## Coût sur Neo Geo

| RAM 68000 incluse | Octets | Durée de vie |
|---|---:|---|
| `$10A800–$10ABFF` | 1 024 | Plan graphique de l’étage courant |
| `$10AC00–$10ACFF` | 256 | Deux masques de lissage |
| `$10AD00–$10AD7F` | 128 | Herbe avant copie sur le plan graphique |
| `$10AD80–$10ADFF` | 128 | Plancher protégé |
| `$10AE00–$10AE15` | 22 | Limites, portes et centre de la salle |

Cette plage de 1 558 octets ne fait partie d’aucune des deux reprises RAM. Le [format de sauvegarde](../../Storage.md) est toujours de 832 octets par copie. La version 6/8 identifie le plan 12 et laisse les 14 derniers octets de la réserve à zéro. Le couple 6/5 reste le format actif décompacté. Les tampons de traces à partir de `$10D000` sont réservés au diagnostic.

La [construction](../campaign207.py) vérifie que les emplacements des nouvelles tuiles sont libres. Les tuiles 6521–6530 représentent dix phases de gouttes. Les dix suivantes montrent les rides sur la surface. La boucle dure 30 trames, avec trois trames par phase. Les 48 adresses d’eau visibles restent le plafond partagé. Deux bits de chaque adresse identifient le mur et la ride associée. Les tuiles hors budget restent statiques. La cartouche réutilise les sprites de terrain et les palettes du jeu. L’animation est une approximation discrète des particules de Watabou. Le plancher provient de la tuile 14 du jeu fourni.

## Trois comparaisons distinctes

- **Géométrie.** [compare_campaign.py](compare_campaign.py) normalise le sol franchissable. Il compare vingt plans par graine à la référence Atlas. Ce contrôle seul ne verrait pas une mauvaise distribution d’eau.
- **Salles réellement intégrées.** [SewerRooms.java.in](../SewerRooms.java.in) en mode `--live` régénère les rectangles et appelle le code de peinture de Watabou. Les rôles à zéro, fournis par la ROM, sont exclus et comptés séparément. Les positions des acteurs ne sont donc pas validées contre Android. [SewerNature.java.in](../SewerNature.java.in) et [sewer_reference.py](sewer_reference.py) confrontent les masques, la grille de collision et les deux boucles de décoration au Java extrait de l’archive. Chaque enregistrement de 16 404 octets contient quatre fois quatre plans de 1 024 octets (avant décoration, après, rôles, terrain de jeu), le nombre de portes de chacun de ces quatre étages et seize autres nombres de portes. Le banc exige les mêmes octets AES et MVS.
- **Étude des six variantes.** Sans `--live`, le modèle Java applique les six peintres aux intérieurs standard, une ambiance et un flux distinct initialisé par étage. Les dépôts de butin sont simulés. Le [rapport](../../Validation/M207-Sewers/rooms.txt) compte les possibilités de modification, dont un maximum cumulé de 235 bits à la graine 47003. Cette estimation compte une unité par touffe, plaque visible, bibliothèque ou tombe et deux par plaque cachée. Elle exclut le contenu des tombes, le feu actif et les gaz. Les fréquences de cette expérience ne prédisent pas celles de la ROM.

## Reproduire

Les [tests Geolith](../../GEOLITH.md) de base ne demandent que les BIOS comme données privées. Les comparaisons ci-dessous ajoutent un JDK 21, [le ZIP du jeu et PD-classes](../../UPSTREAM.md). Le dossier du moteur doit contenir `com/watabou/utils` avec les sources à la révision `c0b690a4163020963e70a58a7d4f27965dc8f134`. Utiliser des chemins absolus pour les variables. Les commandes s’exécutent depuis la racine du dépôt.

```bash
export SEWER_ZIP=/path/to/pixel-dungeon-master.zip
export SEWER_ENGINE=/path/to/PD-classes
python3 -IB tools/parity/sewer_rooms.py "$SEWER_ZIP" "$SEWER_ENGINE"
bash test-campaign.sh --nature /path/to/bios --sewer
bash verify-atlas-reference.sh "$SEWER_ZIP" "$SEWER_ENGINE"
```

Reprendre le dossier imprimé par la dernière commande à la ligne `Reference`.

```bash
CAMPAIGN_REFERENCE=/path/to/reference CAMPAIGN_JOBS=4 \
  bash test-campaign.sh --nature /path/to/bios --exhaustive
```

Dans le dossier `Validation` imprimé par le banc, les sommes de contrôle concernent la génération. Les essais à la manette exécutent la ROM jouable. Le mode `--sample` utilise `64 × i + ((55 × i + 1) mod 64)` pour `i` de 0 à 1 023, avec alternance des quatre héros. Les quatre sauvegardes par partie sont rechargées dans des processus séparés. Le mode `--gardens` parcourt la campagne entière, avec une graine par tranche de 512 selon `512 × i + ((131 × i + 7) mod 512)`, puis vérifie les cartes des étages 3, 8, 13, 18 et 23.

### Isoler les changements de terrain

Pour la comparaison entre campagnes, lancer aussi la [commande exhaustive](../../GEOLITH.md) sans `--nature`, avec le même répertoire `Reference`. Passer les deux répertoires `Validation` dans l’ordre suivant. Le script contrôle les empreintes des traces avant toute comparaison. Il accepte les changements entre les codes 1, 2 et 9 aux étages 1 à 4 et les seuls changements 2 vers 1 aux huit positions du jardin sur les autres profondeurs concernées. Les comparaisons portent sur le terrain de collision initial. Le plan de décoration est vérifié séparément.

```bash
CAMPAIGN_REFERENCE=/path/to/reference CAMPAIGN_JOBS=4 \
  bash test-campaign.sh /path/to/bios --exhaustive
python3 -IB tools/parity/compare_sewers.py /path/to/classic-validation /path/to/sewers-validation
python3 -B tools/parity/test_compare_sewers.py
```

Le parcours des jardins alterne les héros avec une exception documentée. Le guerrier a perdu la partie au 19ᵉ sur 13653. La chasseuse atteint les cinq jardins avec la même graine.

### Vérifier les cartes entre versions

Le mode `--migration` construit les deux ROM jouables vérifiées. Sur chaque BIOS et chacune des graines 1 à 16, la première ROM joue la campagne et écrit une carte à chaque sortie puis après la prise de l’Amulette. Pour chacune de ces 26 cartes, M207-Sewers charge l’image, vérifie le plan 11 et réécrit la carte. M207-Campaign relit ensuite la même sauvegarde. Le banc compare les données PD68 extraites, le terrain, la RAM de campagne, les états des portes, les clés, les charges et le ralentissement. Il exclut uniquement les marques décoratives absentes de la première ROM. Un test inverse sur la graine 00308 vérifie que l’ancienne ROM refuse une nouvelle carte 6/8 et préserve l’image insérée.

## English summary

Layout 12 keeps the campaign geometry and adds water, grass, stripes, bridges over water and decoration to floors one through four. Protected cells keep their occupants. The 68000 uses 1,558 bytes of floor and scratch space outside the two RAM checkpoints. Ten drain and ripple phases share the 48 existing water update slots. No extra save bytes are required. Layout 11 keeps its gameplay terrain.

Run the commands above from the repository root. Supply your own BIOS files. The Java checks additionally require the original game ZIP, pinned PD-classes sources and JDK 21. Geometry checks normalize walkable ground. Live room checks independently rebuild the Java rooms but trust the ROM’s reserved positions. The six-variant study uses a separate random stream and simulated drops. Its counts do not measure playable content. The [validation report](../../Validation/M207-Sewers/README.md) separates generated floors, controller runs, cold boots and host projections.
