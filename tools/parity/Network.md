# Atlas M207 · Du graphe au plan praticable

[Guide](../../Atlas.md) · [English overview](#english-overview) · [Mesures](../../Validation/M207/README.md) · [Référence](../../UPSTREAM.md) · [Premier prototype](Rooms.md)

L’Atlas teste une question précise. Peut-on produire sur 68000 des connexions et des couloirs conformes à des méthodes identifiées du jeu, puis y marcher et les retrouver après un aller-retour ? La campagne M206 continue d’utiliser son propre générateur. Aucun chargement M5 ou M6 ne passe par le nouveau code.

## Origine et conventions

Les modèles [Network](../Network.java.in), [Atlas](../Atlas.java.in) et [Access](../Access.java.in) désignent par `@@classe:signature@@` les extraits lus dans le ZIP de Watabou. [oracle.py](../oracle.py) refuse les archives non vérifiées. Les champs et corps entourant ces marqueurs adaptent le contexte de test. [network.py](network.py) ajoute Rect, Graph et Random de [PD-classes](https://github.com/watabou/PD-classes/tree/c0b690a4163020963e70a58a7d4f27965dc8f134), contrôle les trois empreintes, instrumente les connexions et remplace les appels à Math.random. Le test s’exécute sous Java sur l’hôte. La ROM ne charge aucun code Java.

- Les collections parcourent les éléments dans l’ordre d’insertion. Le hachage d’objets Android ne définit pas un ordre portable. Une connexion figure une seule fois dans la trace, même si les deux salles la référencent.
- Une graine de 16 bits initialise le mélange des 14 priorités de salles. Chaque étage repart de `(graine + 40503 × profondeur) mod 65536`. Un rejet poursuit le même flux. Chaque tirage fait `s = (25173 × s + 13849) mod 65536`. La fraction vaut s/65536, avec 2⁻³² pour zéro afin de conserver le test de découpage strictement positif.
- Le profil moteur consomme un tirage même si les bornes inclusives de Random.Int sont égales. Le prototype de [découpage](Rooms.md) avait une autre convention. Ses propres traces restent testées. Ses statistiques ne caractérisent pas ce nouveau profil.
- La graine détermine la géométrie avec l’historique des priorités et des fosses. Aucun tirage de combat ou de butin n’intervient. Un numéro identique sur Android ne garantit pas la même carte.

## Génération

| Étape | Référence et transposition |
|---|---|
| Partition | `RegularLevel.split/initRooms`, `Room.addNeigbour` et Rect. Grille de 32 × 32. Minimum de 7 jusqu’au 21 inclus puis 6. Les contacts suivent l’ordre des rectangles. |
| Connexions | `RegularLevel.build`, Graph et `Room.connect`. Deux recherches de chemin. Le second calcul pénalise les sommets du premier chemin sauf l’entrée. Le choix du prochain voisin conserve la première distance minimale, sans ajouter deux fois le coût. |
| Échecs | Respect du post-incrément du compteur de sélection. Une douzième tentative de choix des escaliers peut invalider le plan. L’essai suivant reprend après les tirages déjà consommés. Le compteur affiché compte les plans proposés, pas les tirages. |
| Boutiques | Voisin en impasse de l’entrée aux étages 6, 11 et 16. `LastShopLevel.build` au 21 avec la quête de l’Imp supposée réussie. Le cas de boutique ordinaire avec taille minimale 6 est uniquement un test de contrainte. |
| Rôles | `assignRoomType`, `randomRoom`, `Room.shuffleTypes/useType`, priorité du laboratoire et demande de fosse. Les variantes Prison et City changent des tunnels en passages. La quête du forgeron et les autres interventions de PNJ restent exclues. |
| Portes | `placeDoors` choisit les coordonnées sur les arêtes. Les tirages de toutes les portes précèdent la décoration, alors que le jeu peut les entrelacer avec les peintres. |
| Sol | `TunnelPainter` et `PassagePainter` tracent les couloirs. Les autres salles actives ont un intérieur rectangulaire vide. Les escaliers utilisent `Room.random(1)`. Deux couloirs adjacents communiquent directement. |
| Exploration | Le héros passe sur une porte, l’ouvre puis la referme à son départ. Aucun tas d’objets ne la maintient ouverte. La marche est interpolée sur huit mises à jour. La vue générale regroupe quatre cases par tuile FIX. |

Les cinq gardiens interrompent la transmission d’une chute et ne consomment aucun tirage. Ils sont sautés, comme l’étage 26. Les 20 profondeurs couvertes donnent **65 536 × 20 = 1 310 720** observations. Le test de graphe seul traite deux tailles par état initial, soit 131 072 cas avant les rejets.

## Deux expériences à partir des mêmes portes

La géométrie [map.inc](map.inc) produit un tableau de 1 024 cases. Les codes 1, 4, 5, 6, 7 et 8 indiquent sol, mur, porte fermée, porte ouverte, entrée et sortie. [reach.c](reach.c) contrôle la bordure, les escaliers et la connexité par parcours en largeur à quatre voisins. C’est cette version qui sert à la marche.

Le diagnostic [gates.inc](gates.inc) repart du même état après `placeDoors`. Il applique une table de demandes par rôle et la priorité de `Room.Door.set`. Les méthodes `paintDoors` et `joinRooms` travaillent depuis les deux extrémités. Les tirages positifs de secret ne comptent donc pas les portes finales. Dans **cette trace uniquement**, 6 signifie secret, 9 serrure, 10 barricade, 11 bibliothèque, 12 fusion et 13 liaison entre couloirs.

[Access](../Access.java.in) demande des emplacements avec `randomDropCell` pour une clé de fer par serrure ordinaire et une potion de feu par réserve. La clé interne d’une fosse est exclue des dépôts. Les clés d’or des coffres, la disponibilité réelle des consommables et les conflits avec le butin ne sont pas simulés. Pour les chutes, `pitCell` utilise une fosse disponible ou le repli de `randomRespawnCell` avec masques de visibilité et d’acteurs vides.

[gates.c](gates.c) superpose les seuils finaux et les fusions au plan. Il cherche la sortie avant puis après révélation de **tous** les secrets, en interdisant toujours les serrures et les barricades. Il vérifie ensuite chaque dépôt et chaque destination de chute. L’essai mesure la possibilité géométrique de sortir. Il ne garantit ni la découverte par le joueur ni la survie. [Budget de sauvegarde](../../Storage.md).

## Implantation sur Neo Geo

[walk.py](walk.py) vérifie la ROM M206, les signatures des deux appels d’initialisation et de boucle, la taille et l’alignement du bloc ajouté à `$080000`. Le code 68000 et les panneaux occupent 26 652 octets. L’Atlas réemploie le démarrage IR68, les graphismes et les sons existants. La logique de campagne n’est pas exécutée. Les cartouches de mesure utilisent séparément la base M201. Aucun changement de compilateur ou de bibliothèque n’est requis.

| Adresse en RAM | Emploi dans cette expérience |
|---|---|
| `$100600` | État du navigateur et de la manette |
| `$103000 / $103400 / $103800` | Cases, salles propriétaires et contour visible |
| `$104000` | Historique volatil de 16 octets par indice de profondeur. Dernière fiche à l’indice 24, fin exclusive à +400 |
| `$107000` | Synchronisation, résultat du découpage et contacts |
| `$107B00` | 100 sommets, au plus 294 arêtes et file circulaire de 128 entrées |
| `$108800` | Graine, profondeur, relances et état transmis. Coordonnées des portes à `$108900` |
| `$109000–$109FFF` | Deux pages alternées de diagnostic. Hors sauvegarde |

L’historique conserve seulement l’ordre des 14 types et deux indicateurs. Au retour, le navigateur recharge l’état précédant l’étage visé, régénère puis place le héros sur sa sortie. La réutilisation de cette RAM dans une campagne avec acteurs demandera une nouvelle vérification des chevauchements.

## Reproduire et isoler un écart

Voir [construction](../../BUILD.md), [Java](../../UPSTREAM.md) et [Geolith](../../GEOLITH.md). Les traces de référence sont en grand-boutiste. Les quatre flux sont `networks.bin`, `atlas.bin`, `fullmap.bin` et `policy.bin`. La trace des rôles inclut les états aléatoires, les rectangles typés, les priorités et chaque lien avec sa porte. La carte contient trois mots (graine, étage, état aléatoire) puis les 1 024 cases. Le profil d’accès ajoute les codes, dépôts et destination de chute.

Pour une comparaison octet par octet, utiliser les répertoires annoncés par les scripts. Les variables B, P et R désignent respectivement Atlas, Bench et Reference. BIOS désigne le répertoire personnel des BIOS.

```bash
python3 -B tools/parity/network.py run aes "$B/network.neo" "$BIOS" "$P/input/bench.so" --trace "$R/networks.bin"
python3 -B tools/parity/atlas.py run aes "$B/roles.neo" "$BIOS" "$P/input/bench.so" --trace "$R/atlas.bin"
python3 -B tools/parity/atlas.py run aes "$B/maps.neo" "$BIOS" "$P/input/bench.so" --geometry --trace "$R/fullmap.bin"
python3 -B tools/parity/atlas.py run aes "$B/policy.neo" "$BIOS" "$P/input/bench.so" --policy --trace "$R/policy.bin"
```

Remplacer `aes` par `mvs` pour l’autre système. Pour restreindre le diagnostic à une graine, utiliser le même intervalle semi-ouvert sur les trois commandes `reference`, `build` et `run` de [atlas.py](atlas.py). Fournir la trace correspondante, jamais une tranche dont les paramètres diffèrent. Sans trace, seules les séries disposant d’une empreinte vérifiée sont acceptées.

## English overview

The lab runs a 68000 generator against extracted Watabou methods and three pinned engine classes. The deterministic profile fixes insertion order, a 16-bit stream per depth, special-room rotation and pit requests. A rejected plan continues the same stream. The shop on floor 21 assumes the Imp quest succeeded. Door locations precede painting. The walkable ROM implements tunnel and passage shapes with empty room interiors. It skips boss floors and the Amulet. This is a comparison of selected rules under controlled inputs, not an Android seed converter.

The independent access experiment checks final doors, merges, projected item drops and fall destinations after placing doors. It tests reachability with locks and barricades blocked, before and after revealing secrets. It omits enemies, decorative obstacles, loot collisions and actual quest progress. The walkable cartridge does not enforce these locks. No campaign save is read or written.

Use the [build](../../BUILD.md), [Java reference](../../UPSTREAM.md) and [Geolith](../../GEOLITH.md) guides. The four commands above compare full traces byte by byte. B, P and R are the Atlas, Bench and Reference output directories. Switch aes to mvs for the other BIOS. For a smaller interval use matching start and exclusive stop arguments throughout reference generation, assembly and execution.
