# Geolith · Résultats par version / Results by release

[Préversion M206 / Development preview](M206/README.md) · [Version candidate M201 / Release candidate](M201/README.md)

[M207-Sewers · Égouts, campagne 6/8, Geolith local / Sewers, 6/8 campaign, local Geolith](M207-Sewers/README.md)

[M207 · Campagne et sauvegarde 6/7 / Campaign and 6/7 saves](M207-Campaign/README.md)

[Atlas M207 · Cartouche d’exploration et diagnostics / Exploration cartridge and diagnostics](M207/README.md)

## M200 · Archives

[Rejouer les 281 tests](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md) · [Run all tests](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md#english-instructions) · [Banc public sur SER5 / Public bench results](Geolith-public.md)

[Compilation sans kit privé et 281 essais sur SER5 / Standalone build and 281 tests](../BUILD.md)

[Reconstruction et nouveaux essais du 31 décembre / Public rebuild and retest](Reconstruction-M200.md)

[Accueil](../README.md) · [English home](../README.en.md) · [Guide FR](../Jouer.md) · [Guide EN](../Playing.md) · [Reconstruction](../Reconstruction.md)

## Résultats du 30 décembre 2026

**281 scénarios réussis sur le cœur Geolith instrumenté, dont 145 en AES et 136 en MVS.** Chaque ligne du [bilan](bilan.txt) reprend une commande de la [liste des scénarios](../Sources/scenarios.txt) suivie du code de sortie. La valeur 0 indique que les contrôles du script ont réussi. Les essais utilisent des copies temporaires des cartes. Les tests des réglages MVS modifient les options par défaut dans une copie de la ROM Arcade.

Les [empreintes des trois ROM](ROM-SHA256.txt) correspondent aux cartouches de départ. Le contrôle des journaux de démarrage tient compte des variantes de réglage. Les 1834 captures sont des images du cœur 320 × 224. La galerie ci-dessous donne accès à quelques repères. Les captures n'ont pas toutes fait l'objet d'une inspection visuelle.

- Les [relevés de 16 parcours complets](Runs.tsv) suivent les descentes du 1 au 25 puis les remontées du 26 au 1 avec les cinq clés et l’Amulette. Le [pilote](../Sources/checks.py) vérifie ensuite l’écran de victoire. Plusieurs parcours utilisent la même graine. Les numéros d’image incluent les écrans et les pauses du pilote.
- Les [fiches des cartes](Cartes.txt) décrivent les parties témoins. Utiliser une copie des [cartes](../Cartes/README.md) pour les essais.
- Le [contrôle de géométrie](Geometry.txt) traite les 65 536 graines sur 26 étages dans le [modèle Python](../Sources/exhaustif.py). Les 1 703 936 couples graine et étage couvrent la connectivité du plan. La difficulté et la possibilité de gagner avec chaque graine restent à évaluer en jeu.
- Le frontal Windows, la prise en main au stick, l'écoute sur borne, le lecteur de carte réel et la résistance aux coupures de courant restent à tester.

## Test results for 30 December 2026

**All 281 scenarios passed on the instrumented Geolith core, 145 in AES mode and 136 in MVS mode.** Each [result](bilan.txt) lists the [scenario](../Sources/scenarios.txt) followed by its exit code. Zero means the script's checks passed. Memory card tests use disposable copies. MVS option tests change the defaults on a copy of the Arcade ROM.

The [SHA-256 checksums](ROM-SHA256.txt) identify the three base ROMs. Boot log checks account for the modified option settings. This directory contains 1834 captures at 320 × 224 from the core. The gallery below highlights a few examples. Only a subset was reviewed visually.

- The [traces of 16 complete runs](Runs.tsv) record floors 1 through 25 on descent and floors 26 through 1 on ascent with all five keys and the Amulet. The [test driver](../Sources/checks.py) then checks the victory screen. Several runs share a seed. Frame numbers include menus and driver pauses.
- The [card summaries](Cards.txt) describe the [sample saves](../Cartes/README.md). Work with copies.
- The [geometry audit](Geometry.txt) covers all 65,536 seeds across 26 floors in the [Python model](../Sources/exhaustif.py). These 1,703,936 checks of floor connectivity cannot establish difficulty or prove every seed is winnable.
- The Windows frontend, physical controls, cabinet audio, real card hardware and recovery from power loss still need testing.

## Galerie / Gallery

| Titre / Title | Départ / First floor |
|---|---|
| ![Titre](aes-titre-0.png) | ![Départ](aes-niveau1.png) |
| **Graine / Seed** | **Aide / Help** |
| ![Seed](aes-guide-lang170-digits187-edit.png) | ![Help](aes-guide-lang170-help174-19.png) |
| **Retour en défi** | **Challenge ascent** |
| ![Retour](aes-s36402-j0-h1-appelfr-pursuit.png) | ![Ascent](aes-s36402-j0-h1-appelen-pursuit.png) |
| **Défaite / Defeat** | **Victoire / Victory** |
| ![Défaite](aes-bilan-mort.png) | ![Victory](aes-bilan-victoire.png) |
