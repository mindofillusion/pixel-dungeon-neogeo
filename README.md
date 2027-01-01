# Pixel Dungeon sur Neo Geo · M207

**Français** · [English README](README.en.md) · [Guide en français](Jouer.md) · [English player guide](Playing.md)

## [M207 · Les égouts](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Sewers/Pixel-Dungeon-M207-Sewers.neo)

**[Télécharger la nouvelle préversion](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Sewers/Pixel-Dungeon-M207-Sewers.neo)** · [Trois parcours illustrés](Sewers.md) · [Bilan des essais locaux](Validation/M207-Sewers/README.md)

La campagne de 26 étages se poursuit avec de nouvelles salles dans les quatre premiers niveaux. Pour un essai rapide sous Geolith, choisis le guerrier en mode normal et saisis **01050** avec **D + haut** au titre. Commence la partie et donne sept impulsions vers la droite. Essaie aussi **01865** pour le pont et **00308** pour les écoulements animés.

![Un pont dans les égouts](Validation/M207-Sewers/aes/bridge.png) ![Hautes herbes en bandes](Validation/M207-Sewers/aes/stripes.png)

**Sauvegarde ta carte à part.** Les deux ROM de campagne partagent le même emplacement. Mets de côté ta partie 6/7 avant de créer une partie 6/8. La campagne précédente ne pourra pas lire cette dernière. Sans carte, tu disposes toujours des deux points de reprise en RAM.

## [M207-Campaign · Préversion précédente](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/Pixel-Dungeon-M207-Campaign.neo)

La [première campagne M207](Campaign.md) intègre les plans de l’Atlas aux combats, aux quêtes et à la sauvegarde. Pars du premier étage, affronte les cinq gardiens, prends l’Amulette au 26ᵉ puis remonte à la surface. Les vingt étages générés comprennent le marché. Les arènes et le temple conservent leurs plans M206.

**[Télécharger M207-Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/Pixel-Dungeon-M207-Campaign.neo)** · [Commandes et quatre graines à essayer](Campaign.md) · [Détails techniques](tools/parity/Campaign.md) · [Essais sous Geolith](Validation/M207-Campaign/README.md)

![Choix du héros en M207](Validation/M207-Campaign/aes/aes-depart.png) ![Utiliser le feu liquide](Validation/M207-Campaign/aes/aes-fire.png)

**Fais une copie de ta carte avant de jouer.** Commence une nouvelle partie pour voir les plans M207. Les sauvegardes M5 et M6 classiques gardent leurs anciens plans. Sans carte, utilise les deux points de reprise en RAM pendant la session. Les anciennes ROM ne relisent pas les nouvelles parties. Les salles, les objets et les créatures restent partiellement adaptés. Les essais sur console physique restent à faire.

**Pour un premier essai sous Geolith**, utilise ton BIOS AES ou MVS et la graine **00001**. Presse **A** au titre pour commencer. Pour voir une serrure et une barricade dès le premier étage, essaie **00011**. Le [guide de campagne](Campaign.md) explique aussi comment confirmer ou annuler une chute.

[Recompiler la campagne](BUILD.md) · [Rejouer les scénarios M207](GEOLITH.md) · [Écarts avec le jeu d’origine](Fidelity.md)

## Autres versions disponibles

**[Atlas M207](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M207-Atlas)** — Explore à la manette les plans de 20 étages pour une graine de ton choix. Cette ROM expérimentale permet d’explorer sans combat. [Commandes et graines à essayer](Atlas.md) · [Mesures](Validation/M207/README.md)

[Compiler sous Debian 13 sans kit privé](BUILD.md) · [Historique M200](Validation/Reconstruction-M200.md) · [Rejouer les 311 tests M206 avec ses BIOS](GEOLITH.md)

[Validation M206](Validation/M206/README.md) · [Suivre les mises à jour de Watabou](UPSTREAM.md)

**M206 est une préversion de développement jouable de bout en bout.** Cette adaptation non officielle de Pixel Dungeon pour Neo Geo AES et MVS est réalisée avec IR68. Choisis l’un des quatre héros, descends les 26 étages, combats les cinq gardiens, récupère l’Amulette et remonte à la surface.

**Pour la campagne précédente, télécharge [Pixel-Dungeon-M206.neo](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206.neo)** et consulte le [guide illustré](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/main/Jouer.md). Pour recompiler le jeu, utiliser les deux clones Git complets.

**Nouveautés M206** · En partie neuve, les coups au contact peuvent rater, l’armure peut absorber le coup entier et le poison dépend de la profondeur. Les crabes et les chauves-souris se déplacent par demi-tours. Le moine peut frapper deux fois. Pour consulter les six dernières pertes de PV, maintiens **B**, relâche, puis appuie sur **D** et sur **A**. Sur borne payante, confirme uniquement depuis les missions. Si tu vois « FIN DU CREDIT », annule avec **B**. Consulte [les correspondances avec Watabou et les écarts restants](Fidelity.md).

La [version candidate M201](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M201) reste disponible. Copie ta carte avant de changer de version.

## Ce qui fonctionne et ce qui reste à tester

- Les nouvelles parties proposent des couloirs coudés, des salles annexes et des réserves secrètes. Tu peux lancer une graine sur un piège révélé, y attirer un monstre ou le désarmer avec D.
- Les deux premiers étages donnent accès à des armes et armures. Tu peux graver une arme avec une rune. En défi, l’Amulette réveille les ennemis survivants.
- Au titre, maintiens **D seul** une demi-seconde pour passer en anglais ou revenir en français. Une pression courte change la difficulté.
- Le [banc public Geolith](Validation/M206/README.md) a été testé sur le SER5. Le frontal Windows, le confort sur manette physique et le fonctionnement sur Neo Geo réelle restent à vérifier.
- Les combats, objets, quêtes et déplacements sont adaptés au stick et aux quatre boutons. Les règles diffèrent par endroits de la version Android. Ses sauvegardes sont incompatibles. Les 29 bruitages sont inclus, la musique et les BIOS sont absents.

![Sélection du héros](Validation/M206/aes-titre-0.png)

## Lancer le jeu sous Geolith

1. Configure Geolith avec ton propre BIOS AES ou MVS. Affecte le stick et les quatre boutons du joueur 1. Pour jouer avec crédits, affecte aussi Coin 1 et Start 1.
2. Choisis une ROM ci-dessous et ouvre directement le fichier .neo dans Geolith.
3. En jeu libre, garde le guerrier, la graine 00001 et le mode normal pour découvrir la campagne. Appuie sur **A**. Si la démonstration a commencé, appuie une fois, relâche, puis valide au titre.

| ROM | Usage |
|---|---|
| [Campagne](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206.neo) | Jeu libre sur AES ou MVS, depuis le premier étage. |
| [Arcade](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206-Arcade.neo) | En MVS, insère un crédit puis presse Start ou A. En AES, le jeu reste libre. |
| [Finale](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206-Finale.neo) | Départ devant Yog au niveau 25, puis accès à l’Amulette et à la remontée. Aucune carte requise. |

Les [empreintes SHA-256](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/SHA256SUMS.txt) permettent de vérifier les téléchargements.

- [Commandes, progression et reprise](Jouer.md)
- [Changements et limites du jalon M200](Rapport-M200.md)
- [Feuille de route](ROADMAP.md)
- [Revue du portage et du compilateur IR68](Revue-IR68.md)
- [Reconstruction et protocole de test](Reconstruction.md)

## Commandes essentielles

Au titre, gauche et droite changent de héros, haut et bas changent la graine. Pour saisir un nombre précis, appuie sur **D et haut ensemble**. Gauche et droite changent le pas, haut et bas modifient la valeur. A valide, B annule. Relâche, puis presse A pour commencer. B charge la carte. En jeu libre, C reprend le point automatique en RAM.

| Dans le donjon | Action |
|---|---|
| Stick, diagonales comprises | Marcher ou frapper en avançant vers un ennemi. Relâche le stick entre deux tours. |
| A | Ouvrir le coffre ou emprunter l’escalier sous tes pieds. |
| B | Ouvrir le plan et le sac. B annule aussi un choix. |
| C | Boire une potion de soin. |
| D | Fouiller et passer un tour. Avec l’Amulette, suivre le chemin de remontée. |
| B puis A | Choisir une cible au stick, puis tirer avec A. |
| B puis C | Manger avec A ou se reposer avec D. |
| Maintenir B, relâcher, puis C | Ouvrir les 20 pages d’aide. Utiliser le stick pour les feuilleter. |

## Sauvegarde et reprise

Presse brièvement **B**, relâche, puis donne la direction indiquée et confirme avec **A**. **B** annule.

| Support | Sauvegarder | Reprendre |
|---|---|---|
| RAM de session | B ← A | B → A |
| Carte mémoire | B ↑ A | B ↓ A |

Une partie occupe **832 octets**, soit 13 blocs de carte. Il faut 13 blocs libres pour écrire, même dispersés. L’écriture sur carte actualise également le point manuel en RAM. Attends **CARTE VERIFIEE / RAM OK** avant de quitter. Si seule la RAM est confirmée, garde la session ouverte. Le point automatique de début d’étage et le point manuel disparaissent à la fermeture ou à la réinitialisation.

**Sur borne payante**, B puis D puis A termine le crédit et efface les points RAM. Après environ 80 secondes d’inactivité, appuie sur Start pendant le décompte de dix secondes pour rester en jeu. À expiration, la borne efface la session. À la mort, tu disposes d’environ dix secondes pour continuer avec un crédit et Start ou C. La reprise par C au titre est désactivée. Le chargement réussi d’une carte au titre coûte un crédit.

**Anciennes parties et cartes de test.** La [sauvegarde M6](Storage.md) utilise toujours 832 octets. La reprise d’une carte M5 conserve son format, ses règles et son tracé. M201 ne lit pas M6. Les 34 cartes témoins couvrent quatre versions de plan. Conserve une copie avant de réécrire une ancienne carte. Pour essayer les fichiers .mcr fournis, utilise un nom de ROM distinct et une copie de la carte. Voir les [instructions de reprise et les messages d’erreur](Jouer.md#sauvegarde-et-reprise).

## Signaler un problème

Dans les [issues du projet](https://github.com/mindofillusion/pixel-dungeon-neogeo/issues), indique la variante de ROM, la version de Geolith ou le matériel utilisé, le mode AES ou MVS, la présence de la carte, le héros, la graine, la difficulté, l’étage et les commandes permettant de reproduire le problème. Une capture du bandeau peut aider. N’envoie pas de BIOS.

## Validation

Sur le SER5, la [campagne M207](Validation/M207-Campaign/README.md) a passé 92 scénarios et 16 reprises sur la 29ᵉ porte sous Geolith, avec 88 retours à la surface. Les diagnostics de génération ont contrôlé les 65 536 graines sur les deux BIOS. Ils portent sur les états initiaux des étages.

La [suite de tests M206](Sources/scenarios.txt) regroupe 311 scénarios. Le [bilan brut](Validation/M206/bilan.txt) conserve les reprises éventuelles. Le dernier résultat de chaque scénario vaut zéro en cas de succès. Consulte les [empreintes des trois ROM](Validation/M206/ROM-SHA256.txt), le [rapport technique](Rapport-M200.md) et le [carnet de développement](Journal-M200.md).

## Explorer le dépôt

[Code du jeu](Sources/README.md) · [Ressources](Sources/assets/README.md) · [Cartes de test](Cartes/README.md) · [Captures et résultats](Validation/README.md)

## Sources et attribution

Le dossier Sources contient le jeu, ses scripts de construction, ses tests et les ressources adaptées de l’archive de [Pixel Dungeon](https://github.com/watabou/pixel-dungeon) de Watabou, © Oleg Dolya. Licence [GPL version 3 ou ultérieure](LICENSE.txt). Les BIOS ne sont pas inclus. Le dossier Cartes contient uniquement des parties de test.
