# Sources du portage · Port source code

[Accueil](../README.md) · [English home](../README.en.md) · [Guide FR](../Jouer.md) · [Guide EN](../Playing.md)

[Campagne M207 / M207 campaign](../tools/parity/Campaign.md) · [Moteur 68000](integration207.inc) · [Constantes et emplacements](anchors207.inc) · [Diagnostic](matrix207.inc) · [Reconstruction](../rebuild-campaign.sh)

Le jeu associe Rust et assembleur Motorola 68000. Pour reconstruire M201 sans kit privé, suivre le [guide Debian 13](../BUILD.md). Pour jouer, télécharge directement une ROM.

The game combines Rust and Motorola 68000 assembly. Follow the [Debian 13 build guide](../BUILD.md#english-instructions) to reproduce M201 without a private SDK. To play, download a ROM directly.

| Entrée / Entry point | Rôle | Purpose |
|---|---|---|
| [game.rs](game.rs) · [engine.s](engine.s) | Boucle logique, moteur et modules .inc | Game loop, engine and assembly modules |
| [world.inc](world.inc) · [campaign.inc](campaign.inc) | Étages et progression | Floors and campaign progression |
| [save.inc](save.inc) · [persist.inc](persist.inc) | Sauvegarde et reprise | Saving and checkpoints |
| [video.inc](video.inc) · [art.py](art.py) · [atlas.rs](atlas.rs) | Affichage et conversion des tuiles | Display and tile conversion |
| [assets](assets/README.md) · [fx.py](fx.py) | Ressources et bruitages | Assets and sound effects |
| [rebuild-public.sh](../rebuild-public.sh) · [pack.py](pack.py) | Construction publique et assemblage des ROM | Public build and ROM packaging |
| [build.sh](build.sh) | Ancien banc de développement uniquement | Legacy workshop only |
| [english.py](english.py) · [art.py](art.py) | Textes et écrans bilingues | Bilingual messages and screens |
| [arsenal.inc](arsenal.inc) · [gravure.inc](gravure.inc) | Armes, armures et runes | Weapons, armor and runes |
| [exhaustif.py](exhaustif.py) | Géométrie des 65 536 graines | Map checks for all 65,536 seeds |
| [qualifier.py](qualifier.py) · [scenarios.txt](scenarios.txt) | Ordre des essais SER5 | SER5 test sequence |
| [audit194.py](audit194.py) | Vérification des trois ROM | Cartridge and resource checks |
| [feedback201.inc](feedback201.inc) · [regression201.py](regression201.py) | Blessures, pièges, projectile et palettes | Damage, traps, projectile and palette checks |
| [reference.py](reference.py) · [passages.py](passages.py) | Contrôles sur hôte | Host-side map checks |
| [checks.py](checks.py) · [probe.py](probe.py) | [Banc public Geolith](../GEOLITH.md) | [Public Geolith tests](../GEOLITH.md#english-instructions) |
| [lire_carte.py](lire_carte.py) | Lecture seule des cartes | Offline read-only card inspection |

[Construction / Build](../BUILD.md) · [Essais / Tests](../GEOLITH.md) · [ROM M201](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M201)
