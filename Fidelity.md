# M202 à M207 · Rapprochement de Pixel Dungeon

[Accueil](README.md) · [English summary](#english-summary) · [Plan de travail](ROADMAP.md) · [Contrats Java](tools/parity/README.md) · [Validation M207](Validation/M207-Campaign/README.md) · [Validation M206](Validation/M206/README.md)

**M206 est une préversion de développement.** Elle conserve la campagne complète de la M201. Les numéros M202 à M206 indiquent les sujets abordés. Les conditions de sortie de ces cinq jalons restent partiellement ouvertes. Pour comparer le comportement à la M201, choisir la même graine et démarrer une partie neuve dans chaque ROM. Charger une carte M5 dans M206 réactive les anciennes règles de cette campagne.

## Périmètre du portage

La référence est l’archive originale de Watabou à la révision [ca458a2](https://github.com/watabou/pixel-dungeon/tree/ca458a28f053612973d5d6059dae5f6f2ca4fcb7). Le dépôt ne contient pas l’application Android complète. La graine détermine les plans de cette adaptation. Elle ne permet pas de retrouver un plan Android ni de convertir une sauvegarde mobile.

| Sujet | Ce qui fonctionne dans la ROM | Ce qui reste à faire |
|---|---|---|
| M202 · Référence | Les nouvelles règles scalaires sont regroupées dans [rules202.inc](Sources/rules202.inc). Les tables et les points d’appel sont identifiables. | Étendre les traces aux combats complets et aux décisions des acteurs. Le test de trajectoire isolé ne remplace pas encore le système de tir en jeu. |
| M203 · Mémoire | [M6](Storage.md) conserve les 26 étages sur 13 blocs, y compris les quatre emplacements ennemis par étage. Reprise RAM manuelle et automatique, carte facultative. | Définir les bornes des objets individuels et du terrain évolutif. Ne pas attribuer les 156 octets réservés à plusieurs fonctions. |
| M204 · Temps | [Ordonnancement](Sources/clock204.inc) par demi-tour pour les déplacements du crabe et de la chauve-souris et les attaques du moine. Échéance sauvegardée par emplacement. | Généraliser à tous les coûts, aux effets, aux égalités de temps et aux durées fractionnaires. Les objets n’ont pas encore tous une identité propre. |
| M205 · Combat | [Contact](Sources/contact205.inc) avec jet opposé, esquive, absorption totale possible, [historique](Sources/history205.inc) des pertes. | Revoir en bloc les dégâts bruts, la progression, les points de vie, les objets, les projectiles et les gardiens. |
| M206 · Terrain | [Piège à poison](Sources/pieges.inc) à durée variable, dégâts dégressifs, interaction eau et brûlure, retour visuel en deux langues. | Résistances, immunités et effets sur tous les acteurs, huit types de pièges, diffusion du feu et des gaz, faim et repos. |
| M207 · [Égouts](tools/parity/SewerCampaign.md) | Plans de campagne, nappes lissées, bandes d’herbe, ponts sur l’eau, murs et sols décorés, écoulements, reprise 6/8 | Coupe individuelle, vision, feu, ambiances, objets, salles à gouffre et ordre des tirages |

## Où modifier une règle

1. **Entrée et simulation**. [game.rs](Sources/game.rs) lit les commandes, les menus et le choix de cible. [engine.s](Sources/engine.s) relie les appels avant et après le code Rust. [chapter.inc](Sources/chapter.inc) résout notamment la faim, les dégâts différés et les dalles. [turn.inc](Sources/turn.inc) traite les acteurs ordinaires. Les arènes ont encore un chemin séparé.
2. **Effets visibles**. [feedback201.inc](Sources/feedback201.inc) et [history205.inc](Sources/history205.inc) lisent les événements. L’ouverture du journal ne consomme ni tirage ni tour. Les textes viennent de [art.py](Sources/art.py) et [english.py](Sources/english.py). Une information d’action comme le brassage conserve sa priorité quand un ennemi rate son coup.
3. **MVS**. Les crédits et réglages restent dans [arcade.inc](Sources/arcade.inc). Le joueur suivant ne doit pas hériter du journal. Les contrôles MVS utilisent aussi la cartouche Arcade, distincte de la campagne libre.
4. **Reprise**. [world.inc](Sources/world.inc) archive les étages. [save.inc](Sources/save.inc) lit le support et [compact203.inc](Sources/compact203.inc) adapte la représentation des copies. Conserver les anciens lecteurs et validateurs tant qu’un changement de génération ou d’entité modifierait le sens des données existantes.

### Ce que calcule la M206

- Chaque monstre ordinaire conserve sa place dans une liste de quatre. À disponibilité égale, le moteur parcourt les emplacements 0 à 3. Un déplacement rapide coûte une demi-unité. Une attaque du moine coûte aussi une demi-unité. Un acteur qui se déplace en une demi-unité puis attaque pour une unité entière devient disponible au milieu du tour suivant. Les tests de reprise contrôlent cette alternance. Les arènes utilisent le même champ pour leur phase historique.
- En combat ordinaire, l’attaque du héros part de 10 et la défense de 5, plus un par niveau acquis, avant modificateurs. Les deux tirages sur huit bits sont comparés après multiplication par les compétences. Une égalité touche. Les valeurs de base par espèce sont dans `stats205`. Les jets de précision et les dégâts consomment chacun un mot distinct, sauvegardés aux offsets 76 et 78. La projection nécessaire à Rust ne devient définitive qu’en cas d’attaque. Une lecture alignée de 32 bits contient l’état suivant et le masque d’échec. La [sonde IR68](tools/parity/bits.py) explique pourquoi le code évite une lecture volatile de mot suivie d’un test de bit variable.
- Contre les coups ordinaires reçus, la protection de base tire un entier de 0 au maximum inclus. Le maximum se calcule avec la formule `rang × (2 + grade)`. Pour les objets disponibles, le rang vaut 1 pour le tissu, 2 pour le cuir, 3 pour la maille et 5 pour la plaque. La carte et l’équipement du portage déterminent ce qui est disponible. La formule Java avec glyphe est également testée hors jeu. L’armure végétale absorbe ensuite le reliquat. Les reliques, bonus de classe et particularités de la mimique restent adaptés. Les dégâts bruts conservent les valeurs régionales de la version Neo Geo. Tirer directement les dégâts Java d’un moine sans sa chaîne complète d’équipement et de progression déformerait la difficulté.
- Les dards et les gardiens utilisent encore leurs défenses spécifiques. Le filtre de mêlée peut annuler entièrement un coup. Le journal conserve les six dernières pertes de PV, écrêtées aux PV encore disponibles. Il ne contient pas les attaques à zéro dégât. Il est effacé au chargement, au début d’une nouvelle partie et à la fin du crédit. Aucun octet de carte ne lui est consacré.
- Le piège à poison pose `4 + profondeur // 2` tours. Chaque tour suivant retire `1 + tours_avant_décrément // 3` PV. À l’étage 2, cela donne 2, 2, 2, 1, 1. Le compteur peut atteindre 16 dans le format. L’essai à 16 utilise une carte synthétique avec CRC valide. Si une brûlure agit en même temps, le panneau cumule les dégâts et le journal conserve les événements séparés. D près de l’eau éteint le feu. L’ancienne formule M5 reste à quatre fois un PV.
- La faim avance par dizaines, avec la cadence du voleur et les modificateurs Neo Geo. La famine reste déterministe. Le [test d’endurance](Sources/endurance206.py) compare les 832 octets après chacune des 1 000 attentes, y compris après deux retours sur carte. Le CRC est normalisé avant comparaison car une copie recalcule ce champ. Ce test ne couvre pas toutes les combinaisons de vitesse et de statuts.

## M207 · De l’Atlas à la campagne

L’[Atlas M207](Atlas.md) permet de parcourir les 20 plans ordinaires d’une graine. Le [premier prototype](tools/parity/Rooms.md) reste reproductible. La suite s’appuie sur les classes utilitaires de Watabou pour choisir les deux chemins, les boutiques et les salles spéciales. Une cartouche distincte contrôle les portes verrouillées ou cachées et les points de chute. Les [mesures](Validation/M207/README.md) séparent les essais de géométrie des parcours à la manette.

La [campagne M207](Campaign.md) applique la projection aux nouvelles parties, avec portes, chutes et placement des acteurs. Les cartes M5 et M6 classiques gardent l’ancien plan. Les [contrôles](Validation/M207-Campaign/README.md) distinguent la géométrie des parties jouées. Les peintres de salles, l’ordre des tirages et la densité de population restent des écarts importants.

## Prochaine mise à jour de Watabou

Suivre [UPSTREAM.md](UPSTREAM.md) depuis une copie propre. Examiner d’abord les changements classés et les nouvelles dépendances. Les 505 sources Java et les 131 ressources connues ont une règle de suivi, dix autres fichiers sont à examiner manuellement. Le routage indique où commencer la revue. Il ne déduit pas le comportement d’un fichier nouveau.

Conserver l’ancienne référence et faire valider les nouvelles signatures avant d’autoriser un autre ZIP dans [oracle.py](tools/oracle.py). Comparer les lignes de trace qui changent puis reproduire chaque changement sur le 68000 et dans une partie jouable. La ROM de diagnostic et les ROM de diffusion sont séparées. Toute modification du format ou de la génération doit être testée à partir des cartes antérieures, avec relecture et réécriture, et à partir d’une partie neuve.

## M207-Sewers · Ce qui a changé depuis M207-Campaign

La [campagne des égouts](Sewers.md) ajoute le plan 12 pour les nouvelles parties. Les [résultats locaux](Validation/M207-Sewers/README.md) séparent les fonctions jouables des mesures de capacité.

- [Salles standard des égouts](tools/parity/Sewers.md). Le plan 11 conserve la distribution d’eau par colonnes. Le plan 12 construit des nappes, protège les planchers et reprend les variantes à bandes et à pont sur eau.
- [Pièges et brûlures](tools/parity/Traps.md). Une plaque inactive, un foyer qui se propage et un personnage en feu ont des états distincts. La campagne utilise un compteur simplifié.
- [Capacité des sauvegardes](tools/parity/DoorStorage.md). Les formats 6/7 et 6/8 gardent 14 octets réservés. Le modèle sans compression des portes peut conserver 133 coupes, pour 125 observées au maximum dans les égouts. La simulation des portes par préfixes laisserait 57 octets en conservant une marge de trois octets.

## English summary

[M207-Sewers](Sewers.en.md) integrates smoothed water and grass, striped rooms, water bridges and sewer decoration. Grass cutting still affects groups. The [technical note](tools/parity/SewerCampaign.md) distinguishes Java experiments from the playable subset.

**M206 is a development preview.** The 26-floor campaign is playable. The first five fidelity milestones are in progress. Start a fresh run for M6 rules. Loading an M5 card keeps its old rules and its on-disk version. Keep a backup before saving since both formats use the same game identifier. M201 cannot read M6.

The port now tracks half-turn movement for crabs and bats and half-turn attacks for monks. Normal melee uses opposed accuracy rolls and a separate damage stream. A defensive roll can fully absorb a hit. For ordinary incoming melee the armor cap is `tier × (2 + upgrade)`. Cloth, leather, mail and plate use tiers 1, 2, 3 and 5. Bosses, ranged combat, base damage, equipment progression, hunger and some class effects still differ from Watabou. The six-entry HP loss log is session-only. Poison duration and damage now depend on depth and remaining time. Fire and poison are logged separately.

The [comparison bench](tools/parity/README.md) covers individual rules with controlled inputs. It does not simulate the entire Android application. Changes to the [upstream archive](UPSTREAM.md) must be reviewed before updating the independently pinned Java fixture. The next steps are a more general scheduler, object identities, terrain effects and constrained procedural generation. See [save compatibility](Storage.md), [controls](Playing.md) and [validation](Validation/M206/README.md).

The separate [M207 Atlas](Atlas.en.md) covers 20 walkable layouts per seed. [M207 Campaign](Campaign.en.md) integrates these layouts for new runs. Classic saves retain the old maps. See the [campaign tests](Validation/M207-Campaign/README.md) for what was compared. [Diagnostics](tools/parity/Network.md) also measure access policies and persistence costs on otherwise empty floors.

Post-release source reviews cover [standard sewer rooms](tools/parity/Sewers.md#english-summary), [traps and fire](tools/parity/Traps.md#english-summary) and [a possible save format](tools/parity/DoorStorage.md#english-summary). The published ROM still uses 6/7 with 14 reserved bytes. The larger capacity is a design estimate.
