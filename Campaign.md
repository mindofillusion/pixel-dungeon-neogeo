# M207 · Jouer la campagne sur les nouveaux plans

[Accueil](README.md) · [English](Campaign.en.md) · [Commandes générales](Jouer.md) · [Résultats Geolith](Validation/M207-Campaign/README.md)

**[M207-Sewers · Nouvelle préversion](Sewers.md)** · Pour les ponts, les bandes d’herbe, les écoulements et la sauvegarde 6/8, commence par le guide des égouts. Les commandes de campagne ci-dessous restent les mêmes. Copie ta carte avant de changer de ROM.

**[Télécharger Pixel-Dungeon-M207-Campaign.neo](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/Pixel-Dungeon-M207-Campaign.neo)** · Préversion de développement, jeu libre sur AES et MVS. Fournis ton BIOS à Geolith. Le titre doit indiquer **M207**. L'[Atlas](Atlas.md) reste une cartouche séparée pour explorer les plans sans combat.

**Copie ta carte mémoire avant l'essai.** La cartouche utilise le même emplacement que M206. Sauvegarder une nouvelle partie peut remplacer l'ancienne. Pour essayer sans risque pour ta carte, retire-la et utilise les deux points de reprise en RAM.

![Sélection du guerrier en M207](Validation/M207-Campaign/aes/aes-depart.png) ![Première sortie, graine 1](Validation/M207-Campaign/aes/aes-exit1.png)

## Première expédition

1. Au titre, choisis ton héros avec gauche et droite. Haut et bas changent la graine. Maintiens **D** seul environ une demi-seconde pour changer de langue. Une pression courte change la difficulté.
2. Pour commencer, garde le guerrier, la graine **00001** et la difficulté normale. Appuie sur **A**. Après douze secondes d'inactivité, une démonstration peut démarrer. Presse puis relâche un bouton pour revenir au titre.
3. Déplace-toi au stick, diagonales comprises. Avance vers un ennemi pour le frapper. Sur un coffre, un objet ou un escalier, presse **A**. **B** ouvre le sac, **C** boit un soin. Pour manger, utilise **B**, puis **C**, puis **A**.
4. Si la sortie semble inaccessible, longe les murs et presse **D** à proximité d'un passage suspect. La fouille consomme un tour. Elle fonctionne aussi au marché du 21ᵉ étage. Sur les autres plans générés, le parchemin de cartographie révèle aussi les passages secrets. Au marché, utilise **D**.
5. Affronte Goo, Tengu, DM-300, le Roi et Yog aux étages 5, 10, 15, 20 et 25. Prends l'Amulette au 26ᵉ avec **A**. Maintiens **D** pour rejoindre l'escalier de retour, puis presse **A**. Répète jusqu'à la sortie du premier étage.

![Goo à l'étage 5](Validation/M207-Campaign/aes/aes-charge5.png) ![Marché au 21](Validation/M207-Campaign/aes/aes-exit21.png)

## Quatre essais rapides

Au titre, **D + haut** ouvre la saisie de la graine. Gauche multiplie le pas par dix, droite le divise par dix. Haut et bas ajustent la valeur. Valide avec **A**, relâche et presse **A** pour démarrer.

| Graine | À observer dès le premier étage |
|---|---|
| **00011** | Il y a une porte à clé et une barricade. Ramasse la clé de fer avec **A** et pousse le stick vers la serrure. Le déverrouillage coûte un tour. Avance à nouveau pour passer. |
| **00017** | Une bibliothèque bloque le passage. Ramasse le feu liquide avec **A**, approche-toi et pousse le stick vers l'obstacle. **A** lance la potion, **B** annule. Essaie d'abord l'annulation pour conserver la potion. |
| **00018** | Approche-toi d'un gouffre sur le sol fragile. **B** annule sans dépense. **A** confirme une chute vers la fosse de l'étage 2. Cherche sa clé à l'intérieur pour ressortir. |
| **00065** | Confirme la chute. Faute de fosse dédiée, tu arrives dans une salle ordinaire de l'étage 2. |

![Porte fermée sans clé](Validation/M207-Campaign/aes/aes-missingFalse.png) ![Confirmation du lancer de feu liquide](Validation/M207-Campaign/aes/aes-fire.png)

Les clés de fer et les potions de feu liquide destinées aux obstacles restent liées à leur étage. La clé du coffre à serrure garde sa propre fonction. Une porte ordinaire s'ouvre au passage et se referme lorsque rien ne l'occupe. Un objet déposé peut la maintenir ouverte.

![Confirmation avant le saut](Validation/M207-Campaign/aes/aes-chasm.png) ![Arrivée dans la fosse et clé](Validation/M207-Campaign/aes/aes-landing.png)

**La chute peut tuer.** Elle retire entre un tiers et la moitié des PV maximum, avec arrondi entier. Le ralentissement dure dix tours. Les déplacements coûtent alors du temps supplémentaire. Pour vérifier une perte de vie, consulte le [journal des dégâts](Jouer.md).

## Sauvegarder et reprendre

| Support | Sauver | Reprendre |
|---|---|---|
| Point manuel en RAM | **B**, gauche, **A** | **B**, droite, **A** |
| Point automatique en RAM | À l'arrivée sur un étage ou après chargement | **C** au titre |
| Carte Neo Geo | **B**, haut, **A** | **B** au titre ou **B**, bas, **A** en partie |

Les commandes d'une ligne se font successivement. Un redémarrage peut effacer les deux points RAM. Pour quitter Geolith et reprendre plus tard, conserve l'image de carte enregistrée par ton émulateur.

Une nouvelle partie utilise le format **PD68 6/7**, soit **832 octets**. M207 relit les cartes M5 et M6 classiques sur les anciens plans. Pour voir les nouveaux plans, commence une partie neuve. Garde une copie séparée pour les anciennes ROM, qui ne lisent pas le format 6/7. Le [lecteur hors ligne](Storage.md) accepte aussi les nouvelles cartes.

![Amulette au 26](Validation/M207-Campaign/aes/aes-amulet.png) ![Retour à la surface](Validation/M207-Campaign/aes/aes-victory.png)

## Ce qui reste en chantier

Une seule graine Neo Geo détermine les vingt plans ordinaires, marché compris. Les cinq arènes et le temple final restent ceux de M206. Les quatre démonstrations du titre rejouent leurs commandes sur l'ancien plan. Les itinéraires et coordonnées indiqués dans le guide M206 ne valent donc que pour les parties classiques.

Le modèle reprend une sélection des méthodes du jeu fourni. Il utilise un générateur 16 bits et un ordre de tirage propre au portage. La même graine sur Android peut donner un autre donjon. Les décors de nombreuses salles, la population et les objets restent simplifiés. Le feu liquide agit au contact sur un obstacle, sans simulation générale de la propagation. Les modes payant et Finale restent proposés en M206. Les essais ont été effectués sous Geolith. La qualification sur matériel Neo Geo reste à faire.

[Architecture et comparaisons](tools/parity/Campaign.md) · [Reconstruction](BUILD.md) · [Feuille de route](ROADMAP.md)
