# M207 · Les salles standard des égouts

[Feuille de route](../../ROADMAP.md) · [Campagne publiée](Campaign.md) · [Sauvegarde](../../Storage.md) · [English summary](#english-summary)

**Suite de l’étude / Follow-up** · [M207-Sewers](SewerCampaign.md) intègre les nappes, la décoration, les bandes et les ponts sur l’eau. Les constats ci-dessous décrivent M207-Campaign. The analysis below predates the new playable preview.

**Analyse du code, après la publication de [M207-Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M207-Campaign).** L’[analyse des huit familles de pièges](Traps.md) complète cette étude. Les décisions proposées ici ne changent ni la ROM ni les cartes. Le périmètre couvre les étages 1 à 4, avant Goo. Les chiffres de stockage sont des calculs de capacité. Aucune fréquence de salle décorée ne se déduit des [mesures de géométrie](../../Validation/M207-Campaign/README.md).

## Pourquoi deux plans identiques peuvent donner des parties différentes

Le [comparateur](compare_campaign.py) normalise le terrain praticable avant de comparer les grilles. Cela permet de repérer une paroi mal placée. Une case d’eau, d’herbe ou de sol peut cependant donner le même résultat après normalisation. Dans le jeu fourni, traverser une case de haute herbe la transforme et peut libérer une ligne de vue. Une plate-forme de pont peut empêcher une chute. Une salle brûlée peut cacher plusieurs pièges. Un contrôle de connexité ne distingue pas ces situations.

Dans la [campagne actuelle](../../Sources/integration207.inc), la routine `populate207` réserve les emplacements des acteurs et objets avant de peindre la nature. La boucle `.water` saute les cases réservées et l’étage 21. Elle peint le rôle 12 en eau, traite le rôle 13 comme herbe dans la zone de récolte et utilise, pour le rôle 4, l’égalité des quatre bits faibles de la position et de `post207`. Sur une grille de largeur 32, ces quatre bits dépendent de la colonne seule. Cela explique des alignements verticaux possibles. Ce mécanisme ne produit pas les nappes de la version Java.

## Ordre des opérations à préserver

Référence fournie par le joueur, [révision ca458a2](https://github.com/watabou/pixel-dungeon/tree/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels). Pour une nouvelle archive, repartir du [suivi des sources](../../UPSTREAM.md), groupe M207 Campaign. Relire aussi les classes de la bibliothèque PD-classes si les bornes des tirages ou des rectangles changent.

1. `Level.create` choisit l’ambiance à partir du deuxième étage. L’ambiance gouffre est exclue juste avant un gardien. Un échec de construction relance la génération, ce qui compte pour l’ordre des tirages.
2. `RegularLevel.paint` place les portes et appelle le peintre de chaque salle. La seconde passe traite les jonctions et les portes. Deux salles standard peuvent alors perdre une partie de leur mur commun. Un pont doit connaître les deux connexions avant cette fusion.
3. `RegularLevel.build` applique l’eau, puis l’herbe, puis les pièges. Seul le terrain `EMPTY` est admissible à ces trois opérations. Transformer prématurément `EMPTY_SP` en sol ordinaire peut inonder le tablier d’un pont.
4. `SewerLevel.decorate` traite les murs, les sols et le panneau. `Level` construit ensuite les propriétés du terrain, nettoie les murs et crée les habitants et les objets. Les garanties d’accès du portage doivent être contrôlées après ces opérations. Un objet déplacé doit retrouver la même position lors d’une reprise, même si un autre objet a déjà été pris.

## Les six variantes de StandardPainter

Dans `levels/painters/StandardPainter.java`, une salle standard hors gardien tente une variante une fois sur cinq, puis tire un numéro parmi six. **Ce n’est pas une garantie de 20 % de salles décorées.** Les conditions peuvent rendre la salle ordinaire. Les dimensions ci-dessous sont les différences droite moins gauche et bas moins haut. L’intérieur fait une case de moins sur chaque axe.

| Tirage | Conditions et résultat | Effet à prendre en compte |
|---|---|---|
| 0 · Cimetière | Hors ambiance herbe, petit côté ≥ 4 et grand côté ≥ 6. En ambiance herbe, passer au cas 1. | Sol herbeux et tombes espacées de deux cases. Une tombe reçoit un objet aléatoire, les autres de l’or. Conserver les ouvertures et les objets restants. |
| 1 · Salle brûlée | Dès l’étage 2. Chaque case intérieure tire une possibilité sur cinq parmi sol, piège de feu visible, caché, inactif et braises. | Distinguer une plaque révélée d’une plaque déclenchée. Un occupant peut la déclencher avant le héros. |
| 2 · Bandes | Grand côté ≥ 4. Colonnes de hautes herbes si la largeur dépasse la hauteur, lignes sinon, sur sol spécial. | Le cas carré donne des lignes. Le piétinement change la visibilité et peut produire du butin. |
| 3 · Cabinet | Deux côtés ≥ 6. Bibliothèques sur le pourtour intérieur, passages devant les portes, sol spécial et piédestal central. | `Room.center()` peut consommer un tirage par axe impair. Les rayonnages intérieurs sont distincts des obstacles de seuil. |
| 4 · Pont | Hors ambiance eau, exactement deux connexions et deux côtés ≥ 4. En ambiance eau, passer au cas 5. | Le fond peut être un gouffre une fois sur trois si l’étage suivant n’est pas un gardien. À l’étage 4 le fond est toujours de l’eau. |
| 5 · Fissure | Petit côté ≥ 5, hors gardien et hors veille de gardien. | À deux cases du mur, tirage une fois sur deux. Plus loin, gouffre systématique. Garder la bordure intérieure praticable. |

Quand le test de dimensions du cimetière ou du pont échoue en ambiance ordinaire, le peintre revient au sol simple. Seules les deux ambiances indiquées provoquent le passage au cas suivant. Pour les ponts, distinguer les accès opposés, sur le même mur ou en angle. Leurs tracés diffèrent.

## Nappes et décoration

- `Patch.generate` initialise les 1 024 cases par tirage. `SewerLevel` demande cinq passes pour l’eau avec une densité initiale de 45 %, quatre passes pour l’herbe avec 40 %. L’ambiance correspondante porte la densité initiale à 60 %. Ces taux décrivent le masque de départ, pas la couverture finale.
- Chaque passe lit les huit voisines dans le masque précédent. Il faut au moins cinq voisines actives pour créer une case et quatre pour la maintenir. Une mise à jour sur place changerait la figure. Deux masques de 32 × 32 bits occupent **256 octets temporaires** hors compteurs. Leur emplacement et le temps 68000 restent à mesurer.
- Les deux tableaux statiques de `Patch` échangent leurs rôles. L’initialisation remplit le tableau de lecture, puis les passes ne réécrivent que l’intérieur. Lors de la première passe, le bord du tableau de destination peut donc conserver des valeurs d’un appel antérieur. Pour comparer à Java, relever les bords en entrée et en sortie des appels eau puis herbe. Pour une régénération indépendante, spécifier les bords à reconstruire et documenter toute divergence.
- En ambiance herbe, la méthode force les angles intérieurs des salles hors types `NULL`, `PASSAGE` et `TUNNEL` dans le masque. Sur sol admissible, la probabilité d’herbe haute vaut (1 + nombre de voisines actives du masque) / 12. L’eau déjà posée reste en place.
- `placeTraps` ne tente aucun piège au premier étage. Ensuite, il tire des positions sur toute la grille. Une tentative sur une case inadmissible est perdue. Remplacer ce procédé par un tirage parmi les cases libres modifierait la densité.
- Pour un mur au-dessus de l’eau, la première ligne a une chance sur quatre de recevoir un écoulement. Plus bas, il faut aussi un mur juste au-dessus et le tirage vaut une chance sur deux. Pour le sol vide, la probabilité de décoration vaut le carré du nombre de voisins orthogonaux de type `WALL`, divisé par 16. Un mur déjà décoré ne compte plus dans ce calcul. Le panneau occupe une case de la salle d’entrée différente de l’escalier.

## Que faut-il vraiment enregistrer ?

La [carte PD68 6/7](../../Storage.md) utilise 832 octets. Les 14 octets aux positions 786 à 799 doivent actuellement rester nuls. Ils représentent **112 bits potentiels dans un futur format**, aucun bit librement inscriptible dans le format publié. Les 140 octets des seuils, le débordement du 29ᵉ seuil et le compteur de ralentissement ont déjà une fonction. Une [étude séparée](DoorStorage.md) chiffre la compression des portes avant toute modification du format.

| État | Modèle de coût additionnel | Limite |
|---|---:|---|
| Mur orné ou dalle décorée déterministe | 0 octet persistant | La variante doit dépendre du terrain initial reconstruit, sans décaler le flux de jeu. |
| Herbe haute déjà piétinée | 1 bit par case initiale si l’on ne suit que la coupe | Les objets produits et les autres transformations sont séparés. |
| Piège initialement caché | 2 bits par plaque pour cachée, révélée, désarmée ou déclenchée | Un état de feu actif exige d’autres données. Deux emplacements de pièges par fiche classique ne couvrent pas les salles brûlées. |
| Tombe ouverte | 1 bit par tombe si le contenu est régénérable | Un objet laissé au sol ou un ennemi invoqué peut nécessiter un enregistrement supplémentaire. |
| Case modifiée quelconque | 10 bits de position, 5 de profondeur et 2 de nouvel état pour une famille unique | Six entrées de 17 bits occupent 102 bits, hors décompte et type. Le journal seul ne garantit pas la reprise. |

Exemple de dimensionnement, sans prétendre avoir rencontré cette configuration. Une salle de dimensions 9 × 9 a 64 cases intérieures. Mémoriser deux bits pour chacune de ces cases prendrait 16 octets. Un masque d’un bit par case de toute la grille prendrait 128 octets par étage, soit 512 pour les quatre étages des égouts. Il faut donc commencer par dénombrer les cases réellement susceptibles de changer, et vérifier le cumul sur une même graine.

Aujourd’hui, [herbe.inc](../../Sources/herbe.inc) gère neuf groupes par étage admissible. Dans `cut26`, une coupe efface les cases d’herbe du groupe. Les bandes ont des largeurs et hauteurs de 10, 10 et 12 cases. Le marché et les scènes fixes sont exclus. Chez Watabou, `features/HighGrass.trample` transforme la seule case touchée en herbe basse. Réutiliser directement les neuf bits pourrait couper plusieurs touffes distinctes d’un seul pas.

### Décision proposée

1. **Commencer par les murs et les dalles.** `Terrain` donne les mêmes propriétés à `WALL_DECO` et `WALL`, de même pour `EMPTY_DECO` et `EMPTY`. Conserver les codes de collision et calculer la variante graphique à partir de la grille initiale. Un masque binaire partagé mur ou sol coûte 128 octets de RAM pour l’étage courant si le terrain permet déjà de distinguer les deux. Ne pas inclure le panneau, qui est inflammable, ni l’eau, qui affecte le jeu.
2. **Comparer les étapes intermédiaires avant d’étendre le moteur.** Dans le banc hôte, relever la salle, l’ambiance, les portes avant fusion, les tirages consommés, les grilles après chaque passe et les coordonnées après placement. Cumuler sur les étages 1 à 4 le nombre de cases modifiables par famille. Conserver la graine du maximum cumulé. La somme des maxima d’étages observés sur des graines différentes surévalue le besoin.
3. **Numéroter les états sur la carte initiale.** Choisir l’ordre croissant des profondeurs et des positions, avant toute coupe ou découverte. Les types initiaux déterminent la largeur de chaque champ. Un objet pris ou une plaque déclenchée ne doit jamais décaler les suivants. Si le plafond calculé dépasse la réserve, revoir le format ou préciser une concession de jeu. Ne jamais ignorer une modification en cas de saturation.
4. **Préserver la lecture des anciennes parties.** Garder le générateur du plan 11 pour les sauvegardes 6/7. Si la géométrie, les consommations aléatoires ou le classement des seuils changent, identifier séparément le nouveau plan. Si les octets réservés changent de sens, versionner aussi le format, le validateur et le lecteur hors ligne.

### Cas à confronter à la prochaine itération

| Situation | Résultat attendu dans la référence |
|---|---|
| Étage 1, tirage salle brûlée | Salle simple et aucune tentative générale de piège |
| Étage 2, ambiance herbe et tirage 0 | Salle brûlée par passage au cas 1 |
| Étage 4, ambiance eau et tirage 4 | Retour au sol simple, car la fissure est interdite avant Goo |
| Étage 4, ambiance ordinaire, pont admissible | Fond d’eau, sans tirage de gouffre |
| Salle carrée à bandes, deux cases hautes voisines | Lignes horizontales, une seule case abaissée après piétinement |
| Révélation puis déclenchement d’une plaque | Sauvegarder après chaque étape. Après reprise, conserver la plaque visible, puis la plaque inactive |
| Ancienne carte avec 29ᵉ seuil | Même terrain, même case du héros et mêmes drapeaux après chargement |

Ces cas sont des objectifs pour la prochaine campagne de validation. Ils ne sont pas inclus dans les 108 scénarios SER5 de la préversion.

## English summary

This is a source review of the first four sewer floors, written after the playable release. It does not change the ROM. Existing comparisons normalize walkable decorations. The current water pattern for role 4 depends on the column. Watabou instead smooths water and grass masks, then applies them to eligible floor cells in order. The original room painter has six conditional variants and two intentional switch fall-throughs. Tall grass affects sight, and individual fire plates can change state independently.

Start with wall and floor artwork that preserves collision flags. Keep the entrance sign, water, tall grass, traps and objects separate. The published 832-byte save requires 14 padding bytes to be zero. A new format could reclaim 112 bits. Count mutable cells across all four floors of the same seed before assigning offsets. Preserve layout 11 and the existing 6/7 reader. The capacity examples and proposed cases above are design work, not new emulator results.
