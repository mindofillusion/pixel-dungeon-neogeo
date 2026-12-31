# M200 · Geolith public sur SER5

[Version actuelle · M201 / Current release](M201/README.md)

[Reproduire les essais](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md) · [English instructions](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md#english-instructions) · [Mesures par scénario / Per-case timings](Geolith-SER5.tsv)

**31 décembre 2026 · 281 réussites et aucun échec en 28 min 56 s**, de 11 h 03 min 09 s à 11 h 32 min 05 s UTC. Cette durée inclut le contrôle final et exclut le téléchargement, la compilation et le transfert. Le [relevé du SER5](Geolith-SER5.tsv) donne le code de sortie et le temps en secondes de chaque processus, arrondi au centième.

| ROM de départ | AES | MVS | Total |
| --- | ---: | ---: | ---: |
| M200 | 144 | 117 | 261 |
| Finale | 1 | 0 | 1 |
| Arcade | 0 | 19 | 19 |
| **Total** | **145** | **136** | **281** |

## Méthode

- [Révision du banc](https://github.com/mindofillusion/pixel-dungeon-neogeo/commit/b2719cf61a88842b19df3cedcbabd8b3a35169d0). Préparation avec `bash test-geolith.sh --prepare` sous Debian 13 x86-64 dans WSL, GCC 14.2.0. Le SER5 ne disposait pas de GCC. Les [ROM publiées](ROM-SHA256.txt) ont été téléchargées et vérifiées. La préparation avec cache local puis celle depuis une extraction Git propre sous un compte sans privilèges ont reproduit le même banc.
- [Geolith de Rupert Carmichael](https://github.com/libretro/geolith-libretro/tree/b165a0dfbfcb3b048f6da3f61cbeab2cc57f9a43), [licence](https://github.com/libretro/geolith-libretro/blob/b165a0dfbfcb3b048f6da3f61cbeab2cc57f9a43/LICENSE). Aucune modification du cœur. Le [frontal C](../tools/geolith/bridge.c) expose les entrées, la RAM, la VRAM, les pixels et les échantillons stéréo. Il fixe l’horloge au 1er janvier 2026 UTC, la région US et la limite de 96 sprites par ligne. Le compteur signale les erreurs Geolith et les messages contenant `Unknown` ou `invalid`, y compris au niveau de débogage.
- Exécution intégrale sur SER5 Linux x86-64, Python 3.13.5 et zlib 1.3.1, avec `python3 -IB run.py bios` sous verrou d’exclusion. Le répertoire d’entrée contenait 261 fichiers. Le banc a vérifié les 34 cartes et 21 références avant les essais. Les BIOS ont été fournis séparément. Chaque scénario a démarré dans un processus neuf, avec un dossier commun à la série pour les transmissions de sauvegardes.
- L’[audit](../tools/geolith/audit.py) a vérifié les empreintes des démarrages, y compris les deux variantes de réglages Arcade. Les 16 parcours complets correspondent à 25 relevés de descente et 26 de remontée chacun, avec cinq clés et l’Amulette au retour. Les 816 lignes et les 1 834 fichiers PNG correspondent exactement aux références publiées. Les contrôles portent sur l’émulation, sans validation du frontal Windows, de la manette physique ou d’une console réelle.

## Empreintes SHA-256

| Élément | SHA-256 |
| --- | --- |
| Archive Geolith | `1abc89ed277bd4b6307edf9987b9dcce5c6cea407859ff549ac21863d881c743` |
| bench.so, GCC Debian 14.2.0-19 | `b056f76089ba3760e15ce7113fbd97610b33d1cc560aa248b582023ec6f84b01` |
| Banc transféré hors BIOS | `ef6478a4835485dd64d6a2b4a4e21401b2b1e84e39bfc3799533553d625669af` |
| [Scénarios](../Sources/scenarios.txt) | `197c2e52e1942c175e8040c9f6aded1a389c2766093c0fdfe6f387694d4c4210` |
| [Bilan](bilan.txt) | `4660ffe90fc4115dcec4db355f13559890ec53acc85aa236449370b77b5dad9d` |
| [Parcours](Runs.tsv) | `379933ff7b3534337854acdc0b0fe8b6dc376aceb22a70a42eddcf0ab96b59e3` |
| captures.sha256 | `232bada61bf4b80848009890328e3fdc9dec110051f1fda9c31ccf0051d18146` |
| [Mesures SER5](Geolith-SER5.tsv) | `ae9b52633a1983a96bd7724fe6e750b22e7bc02653273b5f71d78771df513aab` |

Dans le dossier préparé, la commande suivante reproduit l’empreinte du banc. Elle peut varier avec le compilateur. Les temps d’exécution sont propres à cette série.

```bash
export LC_ALL=C
sha256sum input/* run.py audit.py | sha256sum
```

Les essais négatifs sur la machine de préparation ont confirmé le refus d’une archive source, d’une carte ou d’une ROM altérée, d’un BIOS manquant, du mode Python optimisé et d’un lancement direct des pilotes hors du dossier isolé.

## English summary

All 281 scenarios passed on SER5 in 28 minutes 56 seconds using the public Geolith sources and a new headless frontend. GCC was unavailable on SER5, so the bench was built on Debian 13 x86-64 under WSL and its digest verified on both hosts. SER5 ran all tests and the final audit with Python 3.13.5 and zlib 1.3.1. Boot hashes, exit codes, all 816 records from 16 full runs and all 1,834 PNG files matched the M200 reference. The [timings](Geolith-SER5.tsv) exclude setup and may vary. Physical hardware and Windows frontend behavior remain unverified.
