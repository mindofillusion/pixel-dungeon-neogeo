# Pixel Dungeon sur Neo Geo · M93

Adaptation pour Neo Geo AES et MVS à la manette avec IR68. Le but est de descendre les 26 étages, récupérer l’Amulette puis revenir à la surface.

![Sélection du héros](Validation/aes-titre-0.png)

## Essayer la version

Les [trois ROM et leurs empreintes SHA-256](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M93) sont jointes à la version. Dans Geolith, charge **Pixel-Dungeon-M93.neo** pour la campagne. La variante **Arcade** utilise les crédits MVS. La variante **Finale** commence devant Yog. Utilise ton propre BIOS. Les cartes de test doivent être essayées sur des copies.

- [Commandes, progression et reprise](Jouer.md)
- [Changements et limites du jalon M93](Rapport-M93.md)
- [Feuille de route](ROADMAP.md)
- [Reconstruction et protocole de test](Reconstruction.md)

## Première partie

Au titre, change de héros avec gauche ou droite, choisis la graine avec haut ou bas et lance avec **A**. Pour commencer, garde le guerrier et la graine 00001. Avance vers un ennemi pour le frapper. Sur un coffre ou un escalier, presse **A**. Dans le donjon, **B** ouvre le sac, **C** utilise une potion et **D** fouille. Maintiens **B**, relâche, puis presse **C** pour consulter l’aide.

| Support | Sauvegarder | Reprendre |
|---|---|---|
| RAM de session | B ← A | B → A |
| Carte mémoire | B ↑ A | B ↓ A |

Une partie occupe 832 octets. Sans carte, les points de reprise en RAM disparaissent lors d’une réinitialisation ou à la fermeture de Geolith.

## Validation

Le cœur Geolith instrumenté sur SER5 a exécuté 107 scénarios distincts pour cette version. Le [bilan brut](Validation/bilan.txt) conserve les reprises éventuelles. Le dernier résultat de chaque scénario vaut zéro en cas de succès. Les [empreintes des trois ROM](Validation/ROM-SHA256.txt) correspondent à celles du banc. Le confort sur manette physique et le matériel Neo Geo réel restent à vérifier.

## Sources et attribution

Le dossier Sources contient le jeu, ses scripts de construction, ses tests et les ressources adaptées de l’archive de [Pixel Dungeon](https://github.com/watabou/pixel-dungeon) de Watabou, © Oleg Dolya. Licence [GPL version 3 ou ultérieure](LICENSE.txt). Le kit IR68 et les BIOS sont externes. Le dossier Cartes contient uniquement des parties de test.
