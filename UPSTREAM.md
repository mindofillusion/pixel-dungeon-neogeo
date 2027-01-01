# Suivre Pixel Dungeon · Tracking upstream

[Accueil](README.md) · [English workflow](#english-workflow) · [Banc de test](GEOLITH.md)

## M207-Sewers

Pour une nouvelle archive, examine le groupe **M207 Sewers** de [la table de correspondance](tools/upstream-map.json). Vérifie les conditions et l’ordre des appels à `StandardPainter`, la gestion des bordures de `Patch`, les codes de terrain et la chronologie de `SewerLevel.decorate`. Compare les deux [projections](tools/parity/SewerCampaign.md) avant de toucher aux empreintes. Un nouveau tirage peut déplacer une plante ou modifier la case que désigne une sauvegarde. Conserve les témoins 6/7 et 6/8.

For new sources, start with the **M207 Sewers** mapping. Review painter dispatch, patch borders, terrain IDs and decoration order. Compare both Java projections and the Geolith witnesses before accepting new digests. Keep the 6/7 and 6/8 save fixtures.

## Campagne M207 · Campaign

Pour une nouvelle archive, examine le groupe **M207 Campaign** dans [la table de correspondance](tools/upstream-map.json). Une modification de `RegularLevel`, des peintres de salles, des clés, des chutes ou des effets de feu peut changer l’ordre des tirages ou l’interprétation des deux bits par seuil. Conserve les témoins 6/7 avant de modifier cette convention. Si une graine change de sens, garde le générateur du format existant pour les reprises ou introduis une migration testée.

Régénère les traces avec le ZIP de référence et les classes épinglées, puis compare les plans de campagne avec [la procédure complète](tools/parity/Campaign.md). Pour une mise à jour, examine les écarts avant de renouveler les empreintes. Vérifie aussi `--boundary` pour les huit graines où la sauvegarde dépasse 28 portes.

Use the **M207 Campaign** group to route a new upstream archive to the relevant files. Changes to room painters, keys, falls or fire may alter random draw order or saved threshold semantics. Preserve 6/7 fixtures. Keep existing layouts readable or ship a tested migration. Regenerate reference traces, review differences before replacing expected hashes and rerun the boundary cases.

### Relire les écarts connus après remplacement du ZIP

Ces points d’entrée complètent les groupes du rapport. Les études décrivent le code de référence et les limites observées dans le portage. Elles ne modifient pas les fichiers attendus par le banc.

| Si le rapport mentionne… | Examiner en priorité | Question de compatibilité |
|---|---|---|
| M207 Campaign, M207 Atlas, Terrain and fog | [Ordre des peintres, nappes et sols spéciaux](tools/parity/Sewers.md) | La modification change-t-elle les appels aléatoires, les cases admissibles ou la visibilité, même à géométrie normalisée identique ? |
| Pressure plates, Character, Enemies | [Découverte, déplacement et activation](tools/parity/Traps.md) | Un monstre, un héros en vol ou un objet déposé déclenche-t-il encore les mêmes plaques ? |
| Environment, Actor scheduling | [Feu, brûlure et gaz](tools/parity/Traps.md#ordre-des-effets) | La durée d’un foyer, le moment des dégâts ou les valeurs d’amorçage ont-ils changé ? |
| M207 Campaign, modifications de liens ou de clés | [Budget des portes](tools/parity/DoorStorage.md) | Chaque seuil conserve-t-il sa position dans le flux et les deux bits ont-ils toujours le même sens ? |

When reviewing a new ZIP, follow the groups above to the [sewer](tools/parity/Sewers.md#english-summary), [hazard](tools/parity/Traps.md#english-summary) and [save capacity](tools/parity/DoorStorage.md#english-summary) notes. A matching normalized map does not prove that draw order, visibility, trap activation or save fields are unchanged. Revisit these assumptions only where the change and its dependencies warrant it.

## Atlas M207 · Dépendance séparée / Separate dependency

Le moteur externe [PD-classes](https://github.com/watabou/PD-classes/tree/c0b690a4163020963e70a58a7d4f27965dc8f134) n’est pas contenu dans le ZIP du jeu. Les trois fichiers Graph, Rect et Random sont contrôlés par leur SHA-256 dans [network.py](tools/parity/network.py). Conserver les fins de ligne LF. La révision décrit le profil de référence retenu, sans garantie qu’il s’agisse du moteur exact de chaque APK.

```bash
git -c core.autocrlf=false clone https://github.com/watabou/PD-classes.git ../PD-classes
git -C ../PD-classes -c core.autocrlf=false checkout --detach c0b690a4163020963e70a58a7d4f27965dc8f134
bash verify-atlas-reference.sh /chemin/pixel-dungeon-master.zip ../PD-classes
```

Prérequis supplémentaires pour la référence hors émulateur : JDK 21, Python 3.11 ou ultérieur, GCC, libc de développement, diffutils et 3 Gio libres. Lancer sans optimisation Python. Le script ne télécharge rien. Il reconstruit les traces temporaires, compare les témoins, teste l’accès aux sorties et mesure les tailles des fiches. Le ZIP lui-même est épinglé par [oracle.py](tools/oracle.py).

En cas de modification des salles, des peintres, de Dungeon ou des quêtes associées, `upstream.py` indique également les modèles Java, modules 68000 et scripts de l’Atlas. Lors d’une mise à jour du moteur, comparer séparément les trois classes, y compris les bornes aléatoires et l’ordre des voisins. Conserver les traces précédentes jusqu’à explication du premier écart. Relire les [conventions du profil](tools/parity/Network.md) avant de modifier les empreintes.

**English.** The game ZIP does not pin the external engine. Use the reviewed engine checkout above with LF endings. The offline checks require JDK 21, Python 3.11+, GCC, development headers, diffutils and 3 GiB free. Review engine changes separately from the ZIP. Investigate the first differing record before replacing any hashes.

La référence du port est l’archive de Watabou fournie pour le projet, dont le commentaire ZIP identifie la révision [ca458a2](https://github.com/watabou/pixel-dungeon/tree/ca458a28f053612973d5d6059dae5f6f2ca4fcb7). L’archive reçue a pour SHA-256 `fb9acac2c3d94f8cbec2bde628c588cfdea85e5a5c36df2fcbdeda43aebc96fa`. Le [manifeste](tools/upstream.json) relève les 646 fichiers par chemin relatif et par empreinte. Les dates, l’ordre des entrées, la compression et le nom du dossier racine sont ignorés.

## Recevoir une nouvelle archive

Depuis la racine du dépôt, avec Python 3.11 ou plus récent, lancer la première commande si on ne dispose que de la nouvelle archive. La deuxième ajoute les différences de texte si l’ancienne archive est également disponible.

```bash
python3 tools/upstream.py nouveau.zip
python3 tools/upstream.py nouveau.zip --previous pixel-dungeon-master.zip > revue.txt
python3 -B tools/test_upstream.py
```

Le script lit les ZIP sans les extraire ni exécuter leur contenu. Il vérifie l’ancienne archive avant de produire un diff. Les lignes A, M et D indiquent les ajouts, modifications et suppressions. Un renommage apparaît comme une suppression et un ajout. Un fichier inchangé reste hors du rapport. Les fichiers binaires sont comparés par empreinte. Une nouvelle organisation des sources sans Dungeon.java au chemin attendu nécessite une revue de l’import.

La [table de correspondance](tools/upstream-map.json) propose les modules à examiner et les familles de scénarios à rejouer. Plusieurs règles peuvent s’appliquer. Les chemins sans règle portent la mention `REVIEW: unmapped`. Un rapprochement par chemin ne garantit pas la couverture des dépendances indirectes. Les différences Java exigent une lecture humaine avant transposition. Les ressources nouvelles exigent aussi une vérification des droits et des budgets de la cartouche.

## M202 · Routage et comparaisons / Change routing and differential tests

Les 505 chemins Java et les 131 ressources du dossier assets ont au moins une règle de suivi. Dix fichiers extérieurs à la simulation exigent une revue manuelle motivée. Toute nouvelle source héritant d’une règle de dossier demande une vérification de ses dépendances. Les règles indiquent les premiers fichiers à examiner, sans garantir l’équivalence. Le [banc de comparaison](tools/parity/README.md) exécute 1 593 cas sur le 68000 et les compare à des méthodes Java extraites uniquement de l’archive vérifiée.

All 505 Java paths and 131 asset files have review rules. Ten other files have explicit manual review reasons. New files inferred from directory rules still require dependency review. The [differential bench](tools/parity/README.md) compares 1,593 isolated 68000 cases with pinned Java methods. Routing is not proof of parity.

## Contrats de comportement suivis en M201

| Source d’origine | Règle reprise | Adaptation Neo Geo à préserver | Contrôle |
| --- | --- | --- | --- |
| [RegularLevel.nTraps](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/RegularLevel.java#L333) | Aucun piège aléatoire au premier étage | Dans une partie neuve, les deux marqueurs PD68 existants sont neutralisés dès la création. Une sauvegarde antérieure garde ses marqueurs. | regression201 sewers et legacy |
| [Level.press](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/Level.java#L713), [Terrain](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/Terrain.java#L59), [PoisonTrap](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/traps/PoisonTrap.java), [Poison](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/actors/buffs/Poison.java) | Trois particules de poison et une plaque inactive après déclenchement | La tuile 23 est dessinée sur le sol visible des étages piégés. Le port conserve la durée fixe de quatre actions et 1 PV par action. Java fait varier durée et dégâts. La ligne FIX indique le temps restant. | regression201 sewers, pieges, effets, rincage |
| [BurningFistSprite](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/sprites/BurningFistSprite.java#L60), [Yog.BurningFist](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/actors/mobs/Yog.java#L281) | Le poing lance un projectile d’ombre vers sa cible | Le sprite 24 joue le trajet sans bloquer la manette. Les dégâts sont résolus au tour de tir. Le port conserve 2 PV, quatre cases et un tour sur deux à distance. Java attend la fin de l’animation et utilise une autre balistique. | regression201 yog, brasier158, renforts156 |
| [DungeonTilemap](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/DungeonTilemap.java), [HallsBossLevel](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/HallsBossLevel.java) | Conserver le décor propre à la région | Murs, sols courants, végétation et portes mémorisés emploient des palettes assombries. Le contenu inconnu reste masqué. | regression201 yog, halo161 |
| [Heap](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/items/Heap.java) | Un coffre fermé a un état distinct | Le bandeau d’action contextuel est propre à la manette. Le terrain 37 est le seul à annoncer une serrure. | coffre, regression201 sewers |

Les messages et les animations sont regroupés dans [feedback201.inc](Sources/feedback201.inc). Les points d’entrée de la logique sont [world.inc](Sources/world.inc), [chapter.inc](Sources/chapter.inc), [pieges.inc](Sources/pieges.inc) et [guardians.inc](Sources/guardians.inc). Les graphismes proviennent de [art.py](Sources/art.py) et le rendu de [video.inc](Sources/video.inc). La correspondance avec Java reste partielle. L’inventaire atteste la version examinée, pas la parité de toutes les mécaniques.

## Valider une mise à jour

1. Pour chaque changement, noter la décision de portage et les éventuelles conséquences sur les sauvegardes. Compléter la table pour les nouveaux modules. Garder les adaptations de commandes, de mémoire et de rendu isolées des règles de jeu.
2. Actualiser les tests ciblés, construire les trois ROM et rejouer le catalogue complet sur Geolith. Examiner chaque variation des parcours et captures avant de renouveler leurs empreintes.
3. Après revue seulement, produire un manifeste candidat avec `python3 tools/upstream.py nouveau.zip --snapshot > candidat.json`. Vérifier les changements avant de remplacer `tools/upstream.json`. Versionner le manifeste avec les décisions et les tests. Conserver la référence précédente dans Git.

## English workflow

Run `python3 tools/upstream.py new.zip` from the checkout. The report lists only added, modified and deleted files. Supply `--previous old.zip` for line-level text diffs against a verified baseline. The ZIP is never extracted or executed. The [mapping](tools/upstream-map.json) suggests port files and scenarios for review. Unknown paths remain visible. Review indirect dependencies, gameplay, asset rights and compatibility before porting changes. Run `python3 -B tools/test_upstream.py`, rebuild and replay the Geolith suite. Use `--snapshot` to print a candidate manifest only after reviewing the delta. Commit it alongside decisions and tests.

The first-floor exemption applies to new games. Existing PD68 saves retain their old traps. M201 follows the original visual cues for poison, spent plates and shadow shots. Timing, fixed poison damage and ranged attack balance remain those of the Neo Geo adaptation. The inventory does not imply full Java parity.
