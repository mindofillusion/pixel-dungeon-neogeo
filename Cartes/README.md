# Cartes mémoire · Sample memory cards

[Accueil](../README.md) · [English home](../README.en.md) · [Guide FR](../Jouer.md) · [Guide EN](../Playing.md)

Ces 34 images de test Geolith permettent de reprendre une partie à un endroit précis. Ferme Geolith, copie la ROM de campagne sous un nom distinct et donne le même nom à une copie du fichier .mcr dans le dossier des sauvegardes. Active le lecteur et presse **B** au titre. Préserve ta carte personnelle.

These 34 Geolith test images let you start at specific points. Close Geolith, make a separately named copy of the campaign ROM and give a copy of the .mcr file the same base name in the save directory. Enable the reader and press **B** at the title. Keep your personal card separate.

| Fichier ou dossier | Point de départ | Starting point |
|---|---|---|
| [Cite.mcr](Cite.mcr) | Sortie du niveau 20, roi vaincu | Floor 20 exit after the King |
| [Yog.mcr](Yog.mcr) | Entrée du niveau 25 | Floor 25 entrance |
| [Amulette.mcr](Amulette.mcr) | Amulette en main, niveau 26 | Floor 26 after taking the Amulet |
| [Surface.mcr](Surface.mcr) | Une action avant la victoire | One action before victory |
| [Armures](Armures/README.md) | Quatre héros après le roi | Four heroes after the King |
| [Gardiens](Gardiens/README.md) | Cinq combats en cours | Five boss battles in progress |
| [Import](Import/README.md) | Compatibilité M18 à M23 | M18–M23 compatibility |
| [Reprise](Reprise/README.md) | Régressions M49 à M53 | M49–M53 regression tests |
| [Plans](Plans/README.md) | Dix témoins des plans 5 et 6 | Ten fixtures for layouts 5 and 6 |

`python3 Sources/lire_carte.py Cartes/Surface.mcr` · [Lecture hors ligne](../Jouer.md#identifier-une-carte-hors-du-jeu) · [Offline inspection](../Playing.md#sample-cards-and-compatibility)

Pour comparer les cartes à celles du banc, consulte les [empreintes](../Sources/CARDS-SHA256.txt). Les fichiers .ref sont les 832 octets de partie utilisés par les tests. Geolith charge les fichiers .mcr.

For English output, run `python3 Sources/lire_carte.py --en Cartes/Surface.mcr`. The [checksums](../Sources/CARDS-SHA256.txt) cover all sample cards and their available 832-byte .ref records. Load the .mcr files in Geolith.
