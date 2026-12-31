# M200 · Reconstruction depuis les dépôts publics

[Version actuelle · M201 / Current release](M201/README.md)

[Rejouer les 281 tests](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md) · [Run all tests](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md#english-instructions) · [Banc public sur SER5 / Public bench results](Geolith-public.md)

[Accueil](../README.md) · [English overview](#english-overview) · [Construction](../Reconstruction.md) · [Script](../rebuild-public.sh) · [Validation initiale](README.md)

## Résultat du 31 décembre 2026

**Les trois cartouches de la [publication M200](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M200) sont reproductibles à l’octet près avec le pilote audio d’origine.** Avec la révision plus récente d’IR68, deux octets changent dans chaque fichier de 3 411 968 octets. La publication M200 reste inchangée.

Les deux clones publics étaient propres avant la construction. Le jeu provient du [commit 647a4af](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/647a4afe35f484bf7345142e41b7658201618830). Trois constructions permettent d’isoler l’effet du pilote.

| Mode | Sources IR68 | Résultat par rapport à M200 |
|---|---|---|
| `release` | [73d962b](https://github.com/mindofillusion/ir68/tree/73d962b97e67491394afe46ae8df6d2de7923fad/neogeo), avant la modification de la file Z80 | 3 fichiers identiques |
| `current` | [4eab496](https://github.com/mindofillusion/ir68/tree/4eab496abd760865fb0e67a4e91391c100b44c4e/neogeo), révision publique du 31 décembre | 2 octets différents dans chacun des 3 fichiers |
| `control` | 4eab496 avec uniquement ym2610.asm de 73d962b | 3 fichiers identiques |

Sur le SER5, la comparaison a porté sur tous les octets des fichiers finaux, après vérification des trois téléchargements avec SHA256SUMS.txt et des [empreintes du dépôt](ROM-SHA256.txt). Aux offsets absolus `0x12108B` et `0x1211F5` du fichier .neo, les deux masques d’index de la file Z80 passent de `0x07` à `0x1F`. Le [changement du pilote](https://github.com/mindofillusion/ir68/pull/9) porte la capacité utile de 7 à 31 commandes en attente. Le catalogue reste à 29 bruitages. La reconstruction de contrôle avec le nouveau compilateur et l’ancien pilote élimine les deux écarts.

Pendant les essais, [IR68 7ea45fa](https://github.com/mindofillusion/ir68/commit/7ea45fa44e6a3498849db7a33590f82d9e41353f) a ajouté un module d’éclairage 3D. Une compilation supplémentaire de cette révision a donné les trois mêmes SHA-256 que le mode `current`. Les deux séries Geolith ci-dessous concernent les révisions épinglées au lancement.

### SHA-256 des fichiers reconstruits

| Variante | release et control | current |
|---|---|---|
| Campagne | `6fc8aac56ae2e11d7fe1b3dc0af64afc10e47ad237713c3505d1a382c0e1c325` | `a685c09096556d977b8839f026e8ac20679b085d94bb8a39ad347b1c2fd03dfd` |
| Finale | `efeb28f9abc906f26fddae25a007cb3d54acb876136282f6799d7423a5c83a24` | `3a85e390c1160bc4ee9e3a1977a2bbe8b230983124f9b6d95beedf21180c1cc4` |
| Arcade | `05c67a8692cd0f37de37bff9dea64bea139a3bc77cc7a11ae26b85a351df626e` | `2470c7e4dbb20eaa950bdd7d9eb48cda4d97ec710732ed08b9b2a12ecbdba359` |

## Reproduire la comparaison

La première comparaison avait utilisé le kit externe. La [procédure autonome sous Debian 13](../BUILD.md) remplace maintenant ce kit par les paquets publics et VASM. Après installation des dépendances et clonage complet des deux dépôts, exécuter depuis la racine du jeu les commandes suivantes.

```bash
bash rebuild-public.sh ../ir68 release
bash rebuild-public.sh ../ir68 current
bash rebuild-public.sh ../ir68 control
```

Chaque appel indique un répertoire distinct. Les fichiers dans son dossier `game/` se nomment demo.neo, duel.neo et arcade.neo pour Campagne, Finale et Arcade. Le script est disponible sur la branche principale après M200. Il utilise les sources épinglées du jeu et n’écrit pas dans les clones.

## Essais sous Geolith sur le SER5

**281 scénarios sur 281 réussis dans chaque série**, soit 562 exécutions sans reprise. Les deux séries ont été exécutées successivement le 31 décembre 2026. Le mode de contrôle, identique au premier jeu de ROM, a servi à la comparaison binaire.

| Construction | Début et fin UTC | AES | MVS | Parcours complets |
|---|---|---:|---:|---:|
| release | 08 h 56 min 48 s – 09 h 27 min 12 s | 145/145 | 136/136 | 16 |
| current | 09 h 27 min 12 s – 09 h 57 min 42 s | 145/145 | 136/136 | 16 |

Pour chaque série, 261 scénarios utilisent la campagne, 19 la variante Arcade et un la variante Finale. Les empreintes de démarrage ont été vérifiées dans les journaux, en tenant compte des deux copies paramétrées pour les options MVS. Les parcours complets montrent chacun 25 repères à la descente et 26 au retour, les cinq clés et l’Amulette à chaque étage de la remontée, puis la victoire.

Les deux bilans et les relevés des parcours correspondent aux fichiers déjà publiés. Les 1 834 images PNG de chaque série ont les mêmes noms et les mêmes SHA-256 que les captures de M200. Pour vérifier l’ensemble des captures, trier les noms de fichier par ordre ordinal sensible à la casse. Pour chaque nom, écrire le SHA-256 minuscule, deux espaces, le nom sans répertoire et un saut de ligne LF. Calculer le SHA-256 du texte UTF-8 ainsi obtenu.

| Élément contrôlé | SHA-256 commun |
|---|---|
| [Codes de sortie](bilan.txt) | `4660ffe90fc4115dcec4db355f13559890ec53acc85aa236449370b77b5dad9d` |
| [816 points de passage](Runs.tsv) | `379933ff7b3534337854acdc0b0fe8b6dc376aceb22a70a42eddcf0ab96b59e3` |
| Manifeste des 1 834 captures | `232bada61bf4b80848009890328e3fdc9dec110051f1fda9c31ccf0051d18146` |
| Cœur Geolith instrumenté | `df7ceb9bf65dfe38f1c2d63d83e4b0d55f0de870048e40ef093bc3792ace29a4` |

Les deux séries utilisent le même [catalogue](../Sources/scenarios.txt) et le [lanceur public](../Sources/qualifier.py), dans l’ordre prévu. Chaque série démarre dans un dossier jetable distinct avec les 34 images .mcr et les 21 références .ref du dépôt. Les 55 empreintes sont contrôlées avant le lancement. Ces deux séries historiques ont utilisé le cœur instrumenté geo28.so, des BIOS AES et MVS fournis séparément et un verrou partagé sur le SSD du SER5. Le [banc actuel](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md) reconstruit Geolith depuis les sources publiques. Les sauvegardes personnelles sont exclues.

Le contrôle porte sur les scripts automatisés du cœur. Il ne valide pas le frontal Windows, une carte physique, le confort sur manette ou la fidélité acoustique sur borne.

## English overview

All three published M200 ROMs were reproduced byte for byte from the pinned public game and IR68 sources using the original workshop. The [standalone build](../BUILD.md#english-instructions) now reproduces these results without the private kit. IR68 at 4eab496 changes exactly two Z80 queue masks in each ROM. Restoring only the older audio driver with the newer compiler restores the published hashes. Use `release` for the published bytes, `current` for the newer driver and `control` to isolate the driver change. The existing release assets have not been replaced.

Both builds passed all 281 Geolith scenarios on SER5, including 145 AES and 136 MVS scenarios per build. All 16 complete runs per build matched the original 816 route records. The 1,834 screenshot hashes also matched the published set in both runs. These historical tests used disposable cards and an instrumented emulator core. See the [public replacement](https://github.com/mindofillusion/pixel-dungeon-neogeo/blob/ff73b0c53583022f345529a99050a2f646ee583d/GEOLITH.md#english-instructions). They do not establish physical hardware compatibility or identical audio output.
