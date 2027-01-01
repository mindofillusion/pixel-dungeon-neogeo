# M207 · Découpage et voisinage des salles

[Suivi des règles](../../Fidelity.md) · [Contrôles 68000](README.md) · [English summary](#english-summary)

[Suite M207 · Profil du moteur et Atlas / Engine profile and Atlas](Network.md)

**Prototype de diagnostic, indépendant des ROM jouables M206.** Cette expérience répond à deux questions. Le 68000 peut-il reproduire le découpage récursif de Watabou et la liste des voisins avec un espace borné ? Un découpage valide admet-il toujours une entrée et une sortie assez éloignées ?

## Référence et hypothèses

[Partition.java.in](../Partition.java.in) reçoit les méthodes originales [RegularLevel.split et initRooms](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/RegularLevel.java) et [Room.addNeigbour](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/Room.java). Les méthodes sont extraites uniquement de l’archive vérifiée par [oracle.py](../oracle.py). Les deux variantes utilisent une grille de 32 × 32 et un seuil supérieur de 9. Le minimum de 7 passe à 6 dans HallsLevel.

Les utilitaires externes Rect et Random sont absents du ZIP. Les conventions suivantes font partie de l’expérience. Le test ne promet aucune correspondance entre une graine mobile et une graine Neo Geo.

- Les dimensions sont les différences des coordonnées et la surface est un entier. Deux salles peuvent partager leur mur. Une intersection de longueur au moins trois autorise une porte.
- Le tirage de travail est `s = (25173 × s + 13849) modulo 65536`. Random.Int utilise une borne supérieure exclusive et ne consomme rien lorsque les bornes coïncident. Random.Float vaut `s / 65536`. Le substitut de Math.random vaut `(s + 0,5) / 65536`. Il conserve un tirage strictement entre zéro et un. Il avance même si le quotient entier de la condition d’arrêt vaut déjà zéro ou un.
- L’ordre d’insertion fixe les numéros de salle. Le graphe est sérialisé par paires croissantes. L’ordre d’itération du HashSet Java n’intervient donc pas dans la trace.
- Le modèle ne sélectionne encore aucune salle spéciale. Les voisinages sont des **possibilités de passage**. Une porte ouverte est une décision ultérieure.

## Mémoire et comparaison

[partition.s](partition.s) remplace la récursion par une pile explicite. À chaque coupe, le côté concerné diminue d’au moins trois. Sur deux axes de portée 31, une branche comporte au plus 18 coupes et la pile a besoin d’au plus 19 rectangles de huit octets, soit 152 octets. L’aire utile de 961 et le minimum de neuf unités par feuille donnent une borne simple de 106 feuilles. Une borne de 100 s’obtient en majorant le produit `(largeur // 3) × (hauteur // 3)` à chaque coupe. Les enfants se partagent ce budget sans l’augmenter. Le graphe de contact positif est planaire simple et possède au plus 294 arêtes pour 100 sommets.

Une page de 1 280 octets contient un en-tête de dix octets, au plus 400 octets de rectangles et 588 octets de paires. Le banc alterne deux pages pour que le lecteur ne voie jamais le résultat suivant en cours d’écriture. L’en-tête contient le seuil inférieur, l’état initial, l’état final et les nombres de rectangles et de paires. La pile et les deux pages ne sont présentes que dans la ROM de diagnostic. Une intégration dans le jeu doit réserver sa propre zone temporaire et grouper le calcul avec la génération de l’étage.

Sur le SER5, le flux du 68000 correspond à la référence pour les 131 072 cas sur chaque BIOS, en 131 083 images AES et 131 357 images MVS. Les deux pages sont nécessaires car le calcul suivant peut commencer au cours de l’image qui termine le précédent. Le compteur ne progresse qu’après écriture de la dernière paire.

Le flux Java complet occupe 38 192 136 octets et son empreinte SHA-256 est `416e1e3f9a94d76f523faa9ae19e6a17e48e42fd074f95fdc0caa4b117d54ab8`. En local, le banc confronte chaque résultat du 68000 aux octets Java. Le mode sans fichier Java compare l’empreinte du flux complet.

| Minimum | États initiaux | Salles min / moyenne / max | Arêtes min / moyenne / max | Graphes disjoints |
|---|---:|---|---|---:|
| 7 | 65 536 | 23 / 34,57 / 48 | 35 / 62,26 / 91 | 0 |
| 6 | 65 536 | 29 / 39,35 / 53 | 48 / 71,28 / 98 | 0 |

## Condition d’accès

[access.py](access.py) teste chaque paire ordonnée de salles dont les deux dimensions valent au moins quatre et dont la distance minimale dans le graphe non pondéré atteint la partie entière de la racine carrée du nombre de salles. Le prix initial d’une salle vaut un. Pour une boutique, une salle voisine de l’entrée de dimensions au moins 5 × 5 doit pouvoir rester une feuille sans empêcher le trajet vers la sortie. Le contrôle retire cette salle et vérifie que la sortie reste accessible. C’est une condition nécessaire. Le second chemin pondéré et l’extension aléatoire du graphe peuvent ensuite invalider ce choix.

| Minimum | Aucune paire possible | Premier état témoin | Aucune paire compatible avec une boutique | Premier état témoin |
|---|---:|---:|---:|---:|
| 7 | 1 | 21 339 | 4 | 3 125 |
| 6 | 40 | 395 | 222 | 71 |

La colonne boutique inclut les cas sans paire. Dans l’original, Dungeon.shopOnLevel concerne les étages 6, 11 et 16. La ligne à 6 pour la boutique est donc un essai de contrainte supplémentaire. La campagne Neo Geo conserve aussi un magasin au 21. Les états du tableau sont des entrées du banc. Ils ne désignent pas des parties M206 bloquées.

### Relancer le découpage sans changer la graine de partie

[Level.create](https://github.com/watabou/pixel-dungeon/blob/ca458a28f053612973d5d6059dae5f6f2ca4fcb7/src/com/watabou/pixeldungeon/levels/Level.java) relance la construction quand elle échoue. Pour évaluer le coût de ce choix sur Neo Geo, le mode `--retry` de [l’outil d’analyse](access.py) lit l’état final de chaque découpage refusé et l’utilise comme état initial de la tentative suivante. Il n’ajoute aucun tirage. Le graphe des rejets permet de détecter un cycle avant de conclure à une borne finie. Le [test automatisé](test_access.py) inclut une boucle sur place, un cycle à deux états, une boutique qui couperait le trajet et un raccourci qui rend les escaliers trop proches.

| Minimum et condition | Un essai | Deux essais | Trois essais | Exemple du cas le plus long |
|---|---:|---:|---:|---|
| 7, escaliers | 65 535 | 1 | 0 | 21 339 → 40 918 |
| 7, avec boutique | 65 532 | 4 | 0 | 3 125 → 2 110 |
| 6, escaliers | 65 496 | 40 | 0 | 395 → 61 110 |
| 6, avec boutique | 65 314 | 221 | 1 | 28 149 → 23 413 → 35 929 |

[Résultats de l’analyse sur SER5](../../Validation/M206/diagnostics/retry207.log) · [Contrôle des cartouches](../../Validation/M206/diagnostics/proof206.txt)

Chaque ligne porte sur les mêmes 65 536 états pour son minimum. On compte la tentative initiale. La quatrième ligne est un essai de contrainte supplémentaire. Le nombre d’essais n’a pas à être sauvegardé si l’étage se régénère depuis le même état local avec la même version des règles. Les 156 octets réservés de M6 restent libres. Aucun de ces compteurs n’est encore utilisé dans la ROM jouable.

Cette simulation sur ordinateur rejette seulement les impossibilités géométriques avant de tirer des salles. Dans le jeu Java, le choix des salles et les essais infructueux peuvent déjà avoir consommé des nombres aléatoires. Le nombre maximal de trois ne s’applique donc ni au jeu Java ni à la future génération complète.

### Prochaine étape

Conserver le rejet de plans de RegularLevel.build. Alimenter une nouvelle tentative depuis le flux de génération indépendant du combat et du butin. Mesurer le pire nombre de tentatives avec les chemins, les boutiques et les salles spéciales en place avant de fixer une borne. Vérifier ensuite les 65 536 graines à chacune des 26 profondeurs du nouveau générateur. L’audit de [la campagne existante](../../Sources/exhaustif.py) porte sur un autre générateur.

## Reproduction

Reprendre les variables B, P et T de la [procédure principale](README.md). Utiliser un répertoire T neuf pour les fichiers produits. Un JDK 21 est nécessaire pour produire la trace. Les essais du 68000 acceptent également le mode sans Java en retirant l’option --trace et son chemin.

```bash
Q=tools/parity/partition.py
python3 -B "$Q" reference /path/to/pixel-dungeon-master.zip "$T/rooms.bin"
python3 -B "$Q" stats "$T/rooms.bin"
python3 -B tools/parity/test_access.py
python3 -B tools/parity/access.py "$T/rooms.bin" --retry
python3 -B "$Q" build "$B/sdk/vasmm68k_mot" "$B/rom/Pixel-Dungeon-M201.neo" "$T/rooms.neo"
for system in aes mvs; do
  python3 -B "$Q" run "$system" "$T/rooms.neo" "$HOME/bios" "$P/input/bench.so" --trace "$T/rooms.bin"
done
```

## English summary

This is a separate diagnostic for the first stage of M207. It exercises the original split, room initialization and adjacency methods against a bounded 68000 implementation. The external Rect and Random helpers use the explicit conventions above. Both size profiles cover every 16-bit initial state. The trace compares coordinates, final random state and all potential neighbors. Android seeds are not interchangeable with test seeds.

Every contact graph was connected. However, one partition with minimum size 7 and forty with minimum 6 had no eligible entrance and exit far enough apart. The host-side retry experiment resumes at the final random state of each rejected partition. All impossible stair layouts found a feasible pair on the second attempt. With an additional shop constraint and minimum size 6, one case required three attempts (28149 → 23413 → 35929). This is only a geometry precheck. Room selection itself can consume random draws in Java. No bound has been established for the complete generator. Actual door selection, weighted paths, decoration, special rooms and save integration remain future work. M206 still uses the established campaign generator.
