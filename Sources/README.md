# Sources du portage · Port source code

[Accueil](../README.md) · [English home](../README.en.md) · [Guide FR](../Jouer.md) · [Guide EN](../Playing.md)

Le jeu associe Rust et assembleur Motorola 68000. Travaille dans une copie de ce dossier. Le script de construction écrit ses intermédiaires sur place et dépend du kit IR68. Pour jouer, télécharge directement une ROM.

The game combines Rust and Motorola 68000 assembly. Work in a copy of this directory. The build writes intermediate files here and requires an external IR68 kit. To play, download a ROM directly.

| Entrée / Entry point | Rôle | Purpose |
|---|---|---|
| [game.rs](game.rs) · [engine.s](engine.s) | Boucle logique, moteur et modules .inc | Game loop, engine and assembly modules |
| [world.inc](world.inc) · [campaign.inc](campaign.inc) | Étages et progression | Floors and campaign progression |
| [save.inc](save.inc) · [persist.inc](persist.inc) | Sauvegarde et reprise | Saving and checkpoints |
| [video.inc](video.inc) · [art.py](art.py) · [atlas.rs](atlas.rs) | Affichage et conversion des tuiles | Display and tile conversion |
| [assets](assets/README.md) · [fx.py](fx.py) | Ressources et bruitages | Assets and sound effects |
| [build.sh](build.sh) · [pack.py](pack.py) | Construction et assemblage des ROM | Build and ROM packaging |
| [english.py](english.py) · [art.py](art.py) | Textes et écrans bilingues | Bilingual messages and screens |
| [arsenal.inc](arsenal.inc) · [gravure.inc](gravure.inc) | Armes, armures et runes | Weapons, armor and runes |
| [exhaustif.py](exhaustif.py) | Géométrie des 65 536 graines | Map checks for all 65,536 seeds |
| [qualifier.py](qualifier.py) · [scenarios.txt](scenarios.txt) | Ordre des essais SER5 | SER5 test sequence |
| [audit194.py](audit194.py) | Vérification des trois ROM | Cartridge and resource checks |
| [reference.py](reference.py) · [passages.py](passages.py) | Contrôles sur hôte | Host-side map checks |
| [checks.py](checks.py) · [probe.py](probe.py) | Banc Geolith instrumenté | Instrumented Geolith tests |
| [lire_carte.py](lire_carte.py) | Lecture seule des cartes | Offline read-only card inspection |

[Construction et essais / Build and test setup](../Reconstruction.md) · [ROM M200](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M200)
