# Plaques, flammes et dégâts différés dans les égouts

[Étude des salles](Sewers.md) · [Guide de la ROM](../../Jouer.md#désamorcer-un-piège) · [État de la fidélité](../../Fidelity.md) · [English summary](#english-summary)

**Lecture du source fourni, sans modification de M207-Campaign.** Ce document sépare le comportement actuellement jouable des règles à reproduire. Les exemples de fin de page sont des scénarios proposés. Ils ne constituent pas des résultats Geolith.

## Pourquoi le héros peut perdre des PV loin du danger

La [ROM publiée](../../Sources/pieges.inc) retire **1 PV sur la plaque de feu, puis 1 PV pendant trois actions** si la brûlure continue. Le compteur `burn19` suit le héros. S’éloigner de la plaque ne l’éteint pas. La routine vérifie l’eau avant les dégâts différés. Le sac indique la durée, le journal distingue la blessure initiale de la brûlure. Cette séquence est une cause possible de trois pertes successives. Elle ne permet pas à elle seule d’attribuer un incident passé à un piège.

Chez [Watabou](https://github.com/watabou/pixel-dungeon/tree/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon), trois événements ont des durées et des positions distinctes.

| Événement | Source et information affichée | Quand le supprimer |
|---|---|---|
| Déclenchement | `Level.press`, `FireTrap.trigger` et `GameScene.updateMap`. Clic si la plaque était cachée, son de piège, cinq particules à la case d’origine et interruption du héros. | La plaque devient inactive dès le déclenchement. |
| Feu sur le terrain | `actors/blobs/Fire`. Un émetteur de flammes reste à la position du foyer. Plusieurs cases peuvent brûler. | Quand le foyer local s’épuise. Les cases voisines peuvent continuer à brûler. |
| Personnage en feu | `Hero.add`, `Char.add`, `Burning.icon`. Avertissement à l’allumage du héros, état visuel sur le personnage et icône de brûlure. | Quand l’effet quitte le personnage. Le déplacement seul ne le retire pas. |

Pour la Neo Geo, rattacher l’effet bref à une position dans le donjon, l’état de brûlure au sprite et l’explication de la perte de PV à sa cause dans le journal. Recalculer les coordonnées écran après un déplacement de caméra. À la reprise, restituer les états actifs sans rejouer le clic, les particules initiales ni les dégâts du déclenchement. Un affichage compact peut remplacer les particules en cas de saturation. Il ne doit pas révéler une case cachée hors du champ de vision.

## Découverte et activation

- Dans `Hero.search`, la portée de base est d’une case dans les deux axes, modifiée par la détection. La recherche volontaire révèle les secrets visibles à portée. Le test aléatoire sur la découverte elle-même concerne la recherche passive. La recherche volontaire coûte deux unités de temps sans trouvaille et deux ou quatre en cas de succès. Une recherche peut aussi ouvrir un tas caché.
- `Terrain.discover` transforme la plaque secrète en plaque visible, toujours active. La [routine Neo Geo](../../Sources/chapter.inc) de fouille à deux cases puis désamorçage par une seconde pression de **D** est une adaptation. Une seconde recherche Java ne neutralise pas une plaque déjà visible.
- `Hero.move` appelle `Level.press` si le héros ne vole pas. Une plaque secrète signale le clic puis exécute la même règle que la plaque visible. Une chute du héros prend la priorité.
- `Mob.move` appelle `Level.mobPress` si le monstre ne vole pas. Cette routine traite les plaques **visibles**, pas les secrètes. Elle joue le son de piège si la case est visible. La branche Neo Geo `snare113` vérifie déjà le code de plaque révélée, puis inflige des dégâts immédiats.
- `Level.drop` peut appeler `press(cell, null)`. Un effet de terrain peut donc partir sans victime directe. Cette différence est importante quand un objet tombe sur une plaque d’alarme ou de feu.

## Huit familles à distinguer

Les noms renvoient à [levels/traps](https://github.com/watabou/pixel-dungeon/tree/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/traps). La profondeur est notée *d*. Les divisions entières positives sont arrondies vers le bas. Les valeurs d’ensemencement des gaz sont des concentrations initiales, pas des durées en tours.

| Classe | Action dans la référence | Point de vigilance pour le portage |
|---|---|---|
| `ToxicTrap` | Nuage toxique de valeur 300 + 20 × d. | À l’étage 1, même la valeur théorique 320 dépasse un octet. Éviter la saturation silencieuse. |
| `FireTrap` | Foyer de valeur 2, cinq particules. | Aucun retrait direct de PV dans cette méthode. La potion de feu liquide amorce le même type de foyer. |
| `ParalyticTrap` | Nuage paralysant de valeur 80 + 5 × d. | La durée de paralysie est prolongée pour les occupants exposés. |
| `PoisonTrap` | Durée de base 4 + ⌊d/2⌋ multipliée par la résistance applicable, trois particules même sans cible. | Dégâts de base ⌊durée restante/3⌋ + 1 avant décrément. Le compteur Neo Geo reproduit le cas entier sans résistance pour le héros. |
| `AlarmTrap` | Attire les monstres de l’étage vers la case sauf le déclencheur. | La visibilité conditionne le message et l’effet graphique. Le son d’alerte et l’appel aux monstres sont indépendants de ce contrôle. |
| `LightningTrap` | Dégâts tirés selon les PV courants, minimum 1. Deux arcs, étincelles, secousse pour le héros. Un héros survivant recharge son matériel via `charge(false)`. | Avec 12 PV, le tirage avant réduction donne 4 à 7. La ROM applique 4 au héros. |
| `GrippingTrap` | Saignement d’intensité initiale max(0, d + 3 − tirage de 0 à ⌊protection/2⌋ inclus), ralentissement et blessure visible. | Le ralentissement et le saignement ont chacun leur durée. |
| `SummoningTrap` | Hors gardien, demande 1, 2 ou 3 monstres avec probabilités 1/2, 1/4, 1/4. | Réserver des voisins distincts libres, praticables ou évitables, avant l’apparition. Le nombre réel dépend des places. |

La ROM propose trois types de plaques au héros. Leurs effets pour les monstres sont réduits à une table de dégâts. Les huit lignes décrivent la référence à suivre pour les futures révisions.

## Ordre des effets

**Feu.** `Fire.seed` ignore un nouvel amorçage sur une case déjà en feu. À chaque évolution, un foyer existant affecte l’occupant et le tas puis décroît de 1. Une case inflammable sans foyer au début de la passe s’allume à 4 si une voisine orthogonale brûlait. Le calcul lit la grille courante et écrit la suivante. Une diagonale seule ne suffit pas. À épuisement d’un foyer sur terrain inflammable, `Level.destroy` produit des braises ou, pour certains terrains jouxtant l’eau, une case d’eau. Le champ de vision est alors actualisé.

**Brûlure.** `Burning.reignite` repart de huit unités de temps, avec facteur de résistance. À chaque activation sur une cible vivante, le tirage brut vaut 1 à 4 avec la [bibliothèque épinglée](../../UPSTREAM.md). Des objets peuvent brûler ou cuire. Le personnage peut amorcer un foyer de valeur 4 sur un terrain inflammable. Après dépense du temps et décrément, l’effet cesse si le compteur est épuisé, si un tirage uniforme dépasse (2 + PV/PV maximum) / 3 ou si le personnage est dans l’eau sans voler. L’ordre dans cette méthode place les dégâts **avant** le contrôle d’eau. L’ordre effectif entre mouvement et activation dépend de l’ordonnanceur.

**Gaz.** `Blob.evolve` calcule, pour chaque case non solide, la moyenne entière de la case et de ses voisines orthogonales non solides, moins 1, avec plancher à zéro. Les sous-classes lisent encore la grille courante pour les occupants avant l’échange des tableaux. `ToxicGas` confronte aussi les concentrations courantes des deux gaz. Ne pas fusionner leurs compteurs en un seul statut du héros.

## Conséquences pour la reprise

Une plaque devenue inactive ne suffit pas à décrire le feu. `Blob.storeInBundle` conserve une tranche du champ actif. `Burning.storeInBundle` sauvegarde séparément le temps restant de la cible. Pour une première estimation, une grille dense de concentrations de feu de 0 à 4 sur 32 × 32 cases demande **384 octets à trois bits par case**. Les deux grilles de calcul prendraient 768 octets de RAM sous cette forme. Ce calcul ne couvre ni les gaz ni les états des personnages. Les [14 octets réservés](../../Storage.md) ne permettent pas cette représentation persistante.

Avant de choisir une compression, observer le nombre maximal de foyers actifs, la chronologie des changements de terrain et les temps d’action des occupants. Une position et un âge ne suffisent à rejouer la propagation que si toutes les interactions intermédiaires sont connues. Toute simplification doit rester explicite dans le guide et dans la version de sauvegarde.

### Piste de travail en RAM 68000

**Attention, proposition antérieure à M207-Sewers.** Les adresses du tableau sont désormais en partie occupées par le [plan graphique et les masques](SewerCampaign.md). Ne pas installer les grilles de feu sur ces adresses. The proposed fire buffers below overlap live sewer graphics in M207-Sewers.

Dans cette archive, les appels d’amorçage trouvés pour `Fire` utilisent 1 pour la baguette, 2 pour le piège, la potion, la plante et Yog, 4 pour la fléchette et la brûlure. La propagation réinitialise à 4 et l’amorçage sur un foyer actif n’additionne pas les valeurs. Il est donc possible d’étudier deux grilles de demi-octets. Ce raisonnement ne vaut pas pour les gaz. Le reprendre si une mise à jour introduit un autre producteur de feu.

Les [adresses de campagne](../../Sources/anchors207.inc) et le [diagnostic](../../Sources/matrix207.inc) laissent un intervalle de 2 032 octets entre la fin de `fuel207` et le compteur de diagnostic. Le tableau propose un usage de cet intervalle. **Il ne s’agit pas d’une allocation validée.** Il reste à examiner les accès indirects, la pile, les interruptions et les autres variantes de ROM.

| Intervalle inclus | Octets | Usage proposé |
|---|---:|---|
| `$10A800–$10A9FF` | 512 | Feu, grille de lecture au départ |
| `$10AA00–$10ABFF` | 512 | Feu, grille d’écriture au départ |
| `$10AC00–$10AC7F` | 128 | Masque de départ des nappes |
| `$10AC80–$10ACFF` | 128 | Masque de destination des nappes |
| `$10AD00–$10AD7F` | 128 | Variante graphique des murs et sols |
| `$10AD80–$10AFEF` | 624 | Marge théorique avant le compteur |

Les deux champs de feu occupent 256 octets de plus que la représentation à trois bits, mais une valeur ne traverse jamais deux octets. L’indice d’une case divisé par deux donne son octet. Sa parité choisit le demi-octet. Échanger les pointeurs après la passe. Les deux masques temporaires de génération peuvent être réutilisés après la peinture, sous réserve de définir explicitement leur durée de vie.

Conserver les adresses de `holes207` et `fuel207` pendant cette étude. [Le rendu](../../Sources/video.inc) distingue la potion, les bibliothèques et les autres obstacles. [Le pilote](../geolith/route207.py) lit directement ces deux tableaux et [le diagnostic](../geolith/matrix207.py) vérifie leurs valeurs. Réduire `fuel207` à un bit ferait perdre la distinction entre les codes 2, 10 et 11. Une grille de travail en RAM n’ajoute aucune capacité aux copies de sauvegarde.

## Cas proposés pour la suite

1. Sur la même plaque cachée, faire passer un monstre puis le héros. Reprendre la scène avec la plaque révélée. Comparer les personnes affectées et le changement de tuile.
2. Déposer un objet sur une plaque de feu, puis sur une plaque de poison. Distinguer les effets qui existent sans cible.
3. Déclencher le feu, déplacer la caméra, quitter la case et sauvegarder pendant la brûlure. À la reprise, vérifier séparément la plaque, le foyer, le sprite, l’inventaire et le prochain événement du journal.
4. Mettre une herbe en diagonale du foyer puis à côté, avec et sans terrain inflammable intermédiaire. Contrôler une passe à la fois, puis la ligne de vue.
5. Placer un héros volant puis au sol au-dessus de l’eau juste avant une activation. Distinguer le tour d’entrée, la dernière perte et l’extinction.
6. Sur un même tour, faire coïncider poison et brûlure. Conserver les causes distinctes, y compris si la première perte entraîne la mort.

## English summary

The published cartridge applies one immediate point of fire damage followed by up to three one-point ticks. Watabou models the spent plate, the fire field and the burning character separately. A monster can activate an exposed plate while walking past a hidden one. A dropped item can trigger an area effect without a direct victim. Detecting a trap does not disarm it in the upstream search method. Future work should preserve these distinctions in the renderer, event order and save format. This review and its proposed cases do not change the ROM or extend the recorded test results.
