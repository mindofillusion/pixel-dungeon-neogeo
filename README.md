# Pixel Dungeon sur Neo Geo · M93

**Français** · [English README](README.en.md) · [Guide en français](Jouer.md) · [English player guide](Playing.md)

**M93 est une version de développement jouable de bout en bout.** Cette adaptation non officielle de Pixel Dungeon pour Neo Geo AES et MVS est réalisée avec IR68. Choisis l’un des quatre héros, descends les 26 étages, combats les cinq gardiens, récupère l’Amulette et remonte à la surface.

**Pour commencer, télécharge [Pixel-Dungeon-M93.neo](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93.neo)** et consulte le [guide illustré](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/main/Jouer.md). Les archives « Source code » servent à la construction du jeu.

## Ce qui fonctionne et ce qui reste à tester

- La campagne, la génération par graine, les équipements évolutifs, les quêtes, les techniques de classe et les reprises avec ou sans carte sont jouables.
- Le cœur Geolith instrumenté sur SER5 a réussi les 107 scénarios de M93, dont 13 traversées complètes depuis le premier étage. Le frontal Windows, le confort sur manette physique et le fonctionnement sur Neo Geo réelle restent à vérifier.
- Les combats, objets, quêtes et déplacements sont adaptés au stick et aux quatre boutons. Les règles diffèrent par endroits de la version Android. Ses sauvegardes sont incompatibles. Les bruitages sont inclus, la musique et les BIOS sont absents.

![Sélection du héros](Validation/aes-titre-0.png)

## Lancer le jeu sous Geolith

1. Configure Geolith avec ton propre BIOS AES ou MVS. Affecte le stick et les quatre boutons du joueur 1. Pour jouer avec crédits, affecte aussi Coin 1 et Start 1.
2. Choisis une ROM ci-dessous et ouvre directement le fichier .neo dans Geolith. Le kit IR68 est nécessaire uniquement pour recompiler le jeu.
3. En jeu libre, garde le guerrier, la graine 00001 et le mode normal pour découvrir la campagne. Appuie sur **A**. Si la démonstration a commencé, appuie une fois, relâche, puis valide au titre.

| ROM | Usage |
|---|---|
| [Campagne](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93.neo) | Jeu libre sur AES ou MVS, depuis le premier étage. |
| [Arcade](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93-Arcade.neo) | En MVS, insère un crédit puis presse Start ou A. En AES, le jeu reste libre. |
| [Finale](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93-Finale.neo) | Départ devant Yog au niveau 25, puis accès à l’Amulette et à la remontée. Aucune carte requise. |

Les [empreintes SHA-256](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/SHA256SUMS.txt) permettent de vérifier les téléchargements.

- [Commandes, progression et reprise](Jouer.md)
- [Changements et limites du jalon M93](Rapport-M93.md)
- [Feuille de route](ROADMAP.md)
- [Reconstruction et protocole de test](Reconstruction.md)

## Commandes essentielles

Au titre, gauche et droite changent de héros, haut et bas changent la graine et **D** active ou désactive le défi. **A** commence une nouvelle partie. **B** charge la carte. En jeu libre, **C** reprend le point automatique en RAM.

| Dans le donjon | Action |
|---|---|
| Stick, diagonales comprises | Marcher ou frapper en avançant vers un ennemi. Relâche le stick entre deux tours. |
| A | Ouvrir le coffre ou emprunter l’escalier sous tes pieds. |
| B | Ouvrir le plan et le sac. B annule aussi un choix. |
| C | Boire une potion de soin. |
| D | Fouiller et passer un tour. Avec l’Amulette, suivre le chemin de remontée. |
| B puis A | Choisir une cible au stick, puis tirer avec A. |
| B puis C | Manger avec A ou se reposer avec D. |
| Maintenir B, relâcher, puis C | Ouvrir les 18 pages d’aide. Utiliser le stick pour les feuilleter. |

## Sauvegarde et reprise

Presse brièvement **B**, relâche, puis donne la direction indiquée et confirme avec **A**. **B** annule.

| Support | Sauvegarder | Reprendre |
|---|---|---|
| RAM de session | B ← A | B → A |
| Carte mémoire | B ↑ A | B ↓ A |

Une partie occupe **832 octets**, soit 13 blocs de carte. L’écriture sur carte actualise également le point manuel en RAM. Attends **CARTE VERIFIEE / RAM OK** avant de quitter. Si seule la RAM est confirmée, garde la session ouverte. Le point automatique de début d’étage et le point manuel disparaissent à la fermeture ou à la réinitialisation.

**Sur borne payante**, B puis D puis A termine le crédit et efface les points RAM. Après environ 90 secondes d’inactivité, la session est également effacée. À la mort, tu disposes d’environ dix secondes pour continuer avec un crédit et Start ou C. La reprise par C au titre est désactivée. Le chargement réussi d’une carte au titre coûte un crédit.

**Anciennes parties et cartes de test.** M93 lit les sauvegardes Neo Geo M5 à M93. Conserve une copie avant de réécrire une ancienne carte. Pour essayer les fichiers .mcr fournis, utilise un nom de ROM distinct et une copie de la carte. Voir les [instructions de reprise et les messages d’erreur](Jouer.md#sauvegarde-et-reprise).

## Signaler un problème

Dans les [issues du projet](https://github.com/mindofillusion/pixel-dungeon-neogeo/issues), indique la variante de ROM, la version de Geolith ou le matériel utilisé, le mode AES ou MVS, la présence de la carte, le héros, la graine, la difficulté, l’étage et les commandes permettant de reproduire le problème. Une capture du bandeau peut aider. N’envoie pas de BIOS.

## Validation

Le cœur Geolith instrumenté sur SER5 a exécuté 107 scénarios distincts pour cette version. Le [bilan brut](Validation/bilan.txt) conserve les reprises éventuelles. Le dernier résultat de chaque scénario vaut zéro en cas de succès. Les [empreintes des trois ROM](Validation/ROM-SHA256.txt) correspondent à celles du banc. Le confort sur manette physique et le matériel Neo Geo réel restent à vérifier.

## Explorer le dépôt

[Code du jeu](Sources/README.md) · [Ressources](Sources/assets/README.md) · [Cartes de test](Cartes/README.md) · [Captures et résultats](Validation/README.md)

## Sources et attribution

Le dossier Sources contient le jeu, ses scripts de construction, ses tests et les ressources adaptées de l’archive de [Pixel Dungeon](https://github.com/watabou/pixel-dungeon) de Watabou, © Oleg Dolya. Licence [GPL version 3 ou ultérieure](LICENSE.txt). Le kit IR68 et les BIOS sont externes. Le dossier Cartes contient uniquement des parties de test.
