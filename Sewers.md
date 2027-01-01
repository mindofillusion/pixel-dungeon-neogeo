# M207 · Les égouts

[Accueil](README.md) · [English](Sewers.en.md) · [Guide de campagne](Campaign.md) · [Résultats locaux](Validation/M207-Sewers/README.md)

**[Télécharger Pixel-Dungeon-M207-Sewers.neo](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Sewers/Pixel-Dungeon-M207-Sewers.neo)** · Préversion de la campagne complète en jeu libre, AES et MVS. Fournis ton BIOS à Geolith. Le titre reste M207. Vérifie le nom du fichier, car l’Atlas et la première campagne M207 sont deux autres cartouches.

**Copie ta carte avant de jouer.** Les trois générations de campagne utilisent le même emplacement. Si tu veux garder ta partie actuelle, lance le jeu sans carte ou emploie une autre image de carte. Choisis une **nouvelle partie** pour voir les nappes d’eau et d’herbe du nouveau générateur.

## Un premier essai en quinze pressions de direction

1. Au titre, choisis le guerrier en difficulté normale. Maintiens **D** et pousse le stick vers le haut pour ouvrir la saisie de la graine.
2. Règle **00308**. Gauche multiplie le pas par dix, droite le divise par dix. Haut et bas ajustent la valeur. Valide avec **A**, relâche, puis presse **A** pour commencer.
3. Depuis l’entrée, donne ces impulsions en laissant chaque action se terminer. Les coups au contact font partie de la séquence.

| Départ | Franchir la porte | Combat et approche | Bord de l’eau |
|---|---|---|---|
| ↓ → | ↓ ↓ ↓ → → | ↑ ↑ ↑ → | ↓ ↓ → → |

![Point de départ, graine 00308](Validation/M207-Sewers/aes/start308.png) ![Trois écoulements, graine 00308](Validation/M207-Sewers/aes/pool308.png)

La séquence a été rejouée sous Geolith avec les deux BIOS. Si tu as déjà dépensé un tour, suis plutôt le décor. Sors par la porte du bas puis traverse la salle de droite jusqu’aux trois bouches d’évacuation. Le petit nombre du bandeau en partie ne montre que les derniers chiffres de la graine. Les gouttes et les rides s’animent quand tu restes immobile, sans coûter de tour.

## Deux salles à essayer au premier étage

Repars au titre avec le même héros, en mode normal. Chaque flèche correspond à une pression depuis l’escalier initial.

| Graine | Trajet | À observer |
|---|---|---|
| **01865** | → → → → → puis ↑ ↑ ↑ puis ← ← puis ↑ ↑ → | Un pont coudé entre les deux portes. Le bois est sec. Tu peux aussi marcher dans l’eau. |
| **01050** | → → → → → → → | Des bandes de plancher et de hautes herbes. Certaines cases restent libres pour les occupants de la salle. |

![Pont en bois, graine 01865](Validation/M207-Sewers/aes/bridge.png) ![Bandes d’herbe, graine 01050](Validation/M207-Sewers/aes/stripes.png)

Pour vérifier la reprise, fais **B**, haut, **A** sur le plancher avec une carte de test. Relance la ROM avec cette carte et appuie sur **B** au titre. Le héros doit retrouver la même case et les mêmes motifs.

## Ce qui change

- **Étages 1 à 4.** L’eau se rassemble en nappes. L’herbe basse et les hautes touffes se répartissent autour des zones sèches. Les dalles décorées se concentrent près des murs. Les écoulements se trouvent au-dessus de l’eau.
- **En jeu.** L’eau reste traversable et peut éteindre une brûlure. Les hautes herbes restent soumises aux règles de récolte du portage. La coupe concerne une zone. L’herbe basse est un décor. Les cases réservées aux objets, monstres et accès sont protégées lors de la génération.
- **Jardins.** Aux étages 3, 8, 13, 18 et 23, une clé ramassée ou un piège neutralisé près du jardin ne doit plus laisser place à une touffe d’herbe après une reprise.
- **Après les égouts.** Affronte Goo au cinquième étage puis poursuis jusqu’à l’Amulette et au retour à la surface. Les [commandes de campagne](Campaign.md) restent valables pour les clés, la recherche, les obstacles et les chutes.

![Souvenir de l’eau au deuxième étage](Validation/M207-Sewers/aes/exit2.png) ![Avant Goo au quatrième étage](Validation/M207-Sewers/aes/exit4.png)

## Sauvegarder et reprendre

| Support | Sauver | Reprendre |
|---|---|---|
| RAM manuelle | **B** puis gauche puis **A** | **B** puis droite puis **A** |
| RAM automatique | À l’arrivée ou après chargement | **C** au titre |
| Carte | **B** puis haut puis **A** | **B** au titre ou **B** puis bas puis **A** |

Sans carte, les deux points de reprise sont temporaires. Fermer Geolith ou couper l’alimentation peut les effacer.

Les nouvelles parties utilisent **PD68 6/8**, plan 12, toujours 832 octets. Les parties classiques et les cartes M207 **6/7**, plan 11, gardent leurs anciens plans et leur format. Une partie 6/7 chargée ici bénéficie des dalles et murs décorés sans déplacement de l’eau. La ROM M207-Campaign précédente refuse les cartes 6/8. [Détails du format](Storage.md).

## Limites de cette préversion

Les six variantes spéciales de salle standard ont été étudiées dans le [modèle Java](tools/parity/SewerCampaign.md). La ROM en reprend deux, les bandes d’herbe et les ponts sur l’eau. Quand le tirage demanderait un pont sur un gouffre, la salle reste ordinaire. Les salles brûlées, cimetières, cabinets et fissures restent à intégrer. La visibilité des hautes herbes, les objets, les monstres et la propagation du feu restent simplifiés. Le panneau inflammable d’entrée n’est pas reproduit. Les contrôles ont été réalisés en local sous Geolith. Le SER5 et les consoles physiques restent à qualifier pour cette version.
