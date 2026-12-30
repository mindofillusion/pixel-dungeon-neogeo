# M200 · Rapport technique

[Accueil](README.md) · [English report](Report-M200.md) · [Guide illustré](Jouer.md) · [Carnet détaillé](Journal-M200.md) · [Protocole](Reconstruction.md)

**M200 est une candidate pour la version 1.0 de l’adaptation Neo Geo.** L’expédition va des égouts à la surface, avec quatre classes, 26 profondeurs et cinq gardiens. Les essais utilisent un cœur Geolith instrumenté sur le SER5. Le frontal Windows, le ressenti sur une manette physique et le comportement sur une vraie Neo Geo restent à contrôler. Les règles diffèrent du jeu Android, en particulier la taille des étages, les groupes d’ennemis et la gestion du matériel.

## Trois essais à faire en premier

1. **Tester les commandes.** Au titre, maintiens D seul une demi-seconde pour changer de langue. Une impulsion courte change la difficulté. Choisis le guerrier, graine 00001. Attaque deux fois en diagonale haut-droite. Fouille avec D. Recule d’une case à gauche et maintiens droite. Le héros s’arrête devant le piège révélé. Relâche le stick avant de décider de la suite.
2. **Comparer les trajets.** Appuie simultanément sur D et haut au titre. Entre 53584 en choisissant le pas avec gauche ou droite puis la valeur avec haut ou bas. A valide. Le premier étage a un trajet minimum de 94 cases, ramené à 46 en ouvrant le passage secret. Avec 00641, les douze liaisons sont présentes dès le départ.
3. **Reprendre sans lecteur.** Avec B puis gauche et A, enregistre un point manuel. Déplace-toi, puis presse B, droite et A. Sur une carte de test, B, haut et A écrit la partie, B, bas et A la recharge. Vérifie le message de relecture avant de fermer l’émulateur.

## Du stick à l’écran

Une blessure interrompt la marche continue. Une pression brève sur B pendant un pas peut ouvrir le sac à la fin de l’animation. Donner un autre ordre avant la fin annule cette demande. Dans le sac, le jeu ignore les directions ambiguës pour éviter de confondre carte et RAM. Les diagonales restent disponibles en exploration et au combat.

Le guide en jeu passe à vingt fiches par langue. L’affichage donne notamment les dégâts du tir, les résistances des gardiens et la durée de plusieurs effets. Les projectiles ont une orientation, la torche éclaire les cases voisines et les démos expliquent les commandes des quatre héros. Les 29 bruitages proviennent des ressources originales. Aucune musique n’est incluse.

## Une graine et 26 étages

La sauvegarde stocke une graine de 16 bits pour toute la partie. Le numéro de profondeur et la version du générateur permettent de retrouver la géométrie. Les nouvelles parties utilisent le plan 10. Les anciens plans gardent leur tracé. Un étage occupe une grille de 32 × 32 cases et jusqu’à quatre emplacements d’adversaires. Les salles ordinaires se répartissent autour de neuf centres. Les arènes et le temple sont plus contraints.

Le [contrôle sur PC](Sources/exhaustif.py) vérifie séparément les 65 536 graines à chacune des 26 profondeurs. Sur les **1 703 936 couples**, les cases franchissables sont reliées et les objectifs accessibles dans le modèle de référence. Sur les 1 244 160 passages secrets, 286 945 raccourcissent le chemin vers la sortie. Le meilleur gain est de 50 cases sur un étage. Les distances utilisent quatre directions et ignorent le coût des actions de jeu. Ces mesures concernent le modèle Python. Les tests de la ROM comparent des graines choisies avec la carte du 68000.

## Combat et progression

- Les deux premiers étages permettent de changer d’arme et d’armure. Les rangs sont communs aux objets d’une même catégorie. Une gravure reste liée à une arme. Les coffres ouverts prouvent la possession de l’équipement.
- Les graines peuvent neutraliser des pièges. Les adversaires au sol déclenchent les dalles révélées. Les chauves-souris volent et les scorpions reculent pour conserver leur portée.
- La quête du fantôme peut demander la chasse au rat fétide. Le joueur peut anticiper les bonds de Tengu, les mouvements des gardes et les protections de Yog.
- Dans les nouvelles parties en défi, l’Amulette réveille les survivants. Hors de vue, les combattants mobiles rejoignent l’escalier d’arrivée. Un champ de directions de 1 024 octets est reconstruit en RAM. Il ne modifie pas la sauvegarde.

## Budget et compatibilité

| Élément | Taille ou valeur |
|---|---:|
| Fichier .neo, chaque variante | 3 411 968 octets |
| Code Rust compilé | 8 160 octets |
| Moteur 68000, campagne / arcade | 43 822 / 43 850 octets |
| Textes courts, par langue | 595 × 80 octets |
| Guide, par langue | 4 480 octets |
| Données sonores avant remplissage | 251 904 octets |
| Partie PD68 M5 | 832 octets |
| Campagne active, point manuel, relecture et point automatique | 4 × 832 octets hors alignement |

Une sauvegarde occupe 13 des 27 blocs utiles d’une carte de 2 Kio. Les 896 octets restants sur une carte initialement vide permettent une nouvelle écriture avant remplacement. Les blocs peuvent être dispersés. Le jeu vérifie les deux tables d’allocation, leurs sommes, le répertoire, la longueur et les recouvrements. Une relecture compare la partie après écriture. Ces contrôles ne garantissent pas la récupération après coupure de courant.

Le numéro 684F de P1 et des cartes figure aussi dans le conteneur .neo. Il remplace l’ancienne valeur du gabarit d’emballage. La correction est locale au jeu. Les ROM publiées utilisent le kit d’origine. Les [travaux sur IR68 et leurs essais](Revue-IR68.md) sont indépendants de cette livraison.

## Périmètre des essais

Les [281 scénarios](Sources/scenarios.txt) couvrent entre autres la campagne, les trois variantes, les quatre héros, les deux langues, la borne payante, les 34 cartes témoins et les reprises avec lecteur retiré. Le [bilan](Validation/bilan.txt) donne les codes de sortie. Les tests de carte utilisent des copies temporaires. La [reconstruction indépendante](Reconstruction.md) a produit trois ROM identiques octet pour octet aux fichiers envoyés au banc.

La suite du travail porte sur les essais avec un stick physique, les contraintes d’affichage d’une borne, la validation de la carte sur matériel réel et l’équilibrage avec des joueurs qui ne connaissent pas les plans.
