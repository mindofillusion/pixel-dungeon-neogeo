# Geolith · Campagne M207, Atlas et 311 scénarios M206

[English instructions](#english-instructions) · [SER5 · M207](Validation/M207-Campaign/README.md) · [SER5 · M206](Validation/M206/README.md) · [Accueil](README.md)

## M207-Sewers · Tests locaux / Local tests

Reprends les prérequis de campagne ci-dessous. Ajoute **`--nature` avant le dossier BIOS** pour sélectionner les égouts. Le banc contrôle la ROM reconstruite, les cartes entre versions, les écoulements, le pont et les bandes d’herbe puis la suite demandée. Utilise un disque avec plusieurs Go disponibles pour les séries longues. Chaque commande crée un nouveau dossier temporaire annoncé par `Validation`.

Use the campaign dependencies below. **Put `--nature` before the BIOS path**. Every mode rebuilds both playable cartridges, checks save compatibility, animation and two rooms, then runs the selected routes and generation checks. Keep several GB free for longer runs. Each run prints a new temporary directory.

```bash
bash test-campaign.sh --nature /path/to/bios --quick
CAMPAIGN_JOBS=2 bash test-campaign.sh --nature /path/to/bios --sewer
CAMPAIGN_JOBS=2 bash test-campaign.sh --nature /path/to/bios --sample
CAMPAIGN_JOBS=2 bash test-campaign.sh --nature /path/to/bios --gardens
CAMPAIGN_JOBS=3 bash test-campaign.sh --nature /path/to/bios --migration
CAMPAIGN_JOBS=2 bash test-campaign.sh --nature /path/to/bios --survey
CAMPAIGN_JOBS=2 bash test-campaign.sh --nature /path/to/bios --boundary
CAMPAIGN_JOBS=4 bash test-campaign.sh --nature /path/to/bios --exhaustive
```

| Mode | Parcours à la manette / Controller routes | Graines de diagnostic par BIOS / Diagnostic seeds per BIOS |
|---|---|---:|
| `--quick` | 10 contrôles courts / Short checks | 16 |
| `--sewer` | 20 graines × 2 BIOS, 4 reprises par parcours / Four cold loads per route | 64 |
| `--migration` | 16 graines × 2 BIOS, aller-retour des cartes 6/7 aux 26 étages / Legacy card round trips on every floor | 16 |
| `--gardens` | 128 campagnes × 2 BIOS, 5 reprises aux jardins / Five garden loads per full run | 128 |
| `--sample` | 1 024 graines espacées × 2 BIOS, 4 reprises chacune / Stratified sample with four cold loads | 1 024 |
| `--full` | 28 parcours dont les quatre classes / Includes all four classes | 256 |
| `--survey` | 92 parcours dont 64 campagnes supplémentaires / Adds 64 campaigns | 1 024 |
| `--boundary` | 16 parcours au 29ᵉ seuil / Door 29 and cold loads | 16 |
| `--exhaustive` | Même sélection que `--full` / Same routes as full | 65 536 |

Les graines de diagnostic sont consécutives à partir de zéro. Les parcours utilisent leur propre sélection. Le mode exhaustif mesure la génération, les reprises sont échantillonnées. Les [comparaisons Java facultatives](tools/parity/SewerCampaign.md) demandent les sources originales et un JDK.

Diagnostic seeds start at zero and run consecutively. Controller routes have separate seed sets. Exhaustive coverage applies to generation. Cold loads use samples. [Additional Java checks](tools/parity/SewerCampaign.md) require the original sources and a JDK. [Résultats / Results](Validation/M207-Sewers/README.md)

## Campagne M207 · Campaign

Installe les dépendances du banc public M206 ci-dessous et **python3-pil**. Le dossier BIOS doit contenir `aes.zip` et `neogeo.zip`. Les scripts isolent chaque partie dans un dossier temporaire. Tes cartes existantes restent hors du banc.

Use the M206 bench dependencies below plus **python3-pil**. Supply your own `aes.zip` and `neogeo.zip` in the same directory. The scripts build the public core and the game and use temporary test cards.

```bash
bash test-campaign.sh /path/to/bios --quick
bash test-campaign.sh /path/to/bios --full
CAMPAIGN_JOBS=2 bash test-campaign.sh /path/to/bios --survey
CAMPAIGN_JOBS=2 bash test-campaign.sh /path/to/bios --boundary
CAMPAIGN_JOBS=4 bash test-campaign.sh /path/to/bios --exhaustive
```

| Mode | Scénarios / Cases | Plans examinés par BIOS / Floors per BIOS |
|---|---|---|
| `--quick` | 10 contrôles ciblés / focused checks | 16 × 26 |
| `--full` | 28 dont les quatre classes / includes all four classes | 256 × 26 |
| `--survey` | 92 dont 72 victoires / includes 72 victories | 1 024 × 26 |
| `--boundary` | 16 sauvegardes et reprises sur la 29ᵉ porte / saves and cold boots on door 29 | 16 × 26 |
| `--exhaustive` | Les 28 cas complets et toute la matrice / full suite and entire matrix | 65 536 × 26 |

Les 16 comparaisons d’écran au titre sont comptées séparément. Chaque mode contrôle aussi la géométrie avec une ROM de diagnostic. Seuls les scénarios jouent à la manette. Les 311 tests historiques ciblent M206. Les variables de cache du banc M206 et `VASM_ARCHIVE` restent disponibles. `CAMPAIGN_JOBS` accepte 1 à 12 processus.

The 16 title comparisons are separate. The playable ROM is driven by controller input. A diagnostic ROM generates fresh floors for structural checks. The 311 historical cases still target M206. The M206 cache variables and `VASM_ARCHIVE` are supported. Set `CAMPAIGN_JOBS` from 1 to 12.

Pour ajouter la [comparaison avec Java](tools/parity/Campaign.md), passe le dossier `Reference` issu de `verify-atlas-reference.sh`. Prévois environ 1,75 Go supplémentaires pour les traces de la campagne. The optional Java comparison uses an existing reference directory and writes about 1.75 GB of extra traces.

```bash
CAMPAIGN_REFERENCE=/path/to/reference CAMPAIGN_JOBS=4 bash test-campaign.sh /path/to/bios --exhaustive
```

[Rapport de validation / Validation report](Validation/M207-Campaign/README.md)

## M207 · Atlas

Utiliser les mêmes dépendances et BIOS que pour M206. Le script prépare le cœur public, reconstruit l’Atlas et lance les deux BIOS. Les fichiers restent dans le dossier temporaire annoncé. Chaque commande crée un nouveau dossier.

```bash
bash test-atlas.sh /chemin/bios --quick
bash test-atlas.sh /chemin/bios --full
bash test-atlas.sh /chemin/bios --survey
bash test-atlas.sh /chemin/bios --exhaustive
```

| Mode | Couverture par BIOS / Per BIOS |
|---|---|
| `--quick` | Graines 1 et 37857 / Two seeds |
| `--full` (défaut / default) | 18 graines, descente, retour, carte, sons et téléportations de test / 18 routes, reverse checks, card, sounds and shortcuts |
| `--survey` | Chaque case accessible de 80 étages, dans les deux sens sur un arbre de parcours / All walkable cells on 80 floors, traversing each tree edge both ways |
| `--exhaustive` | `--full`, `--survey` et six diagnostics, dont trois séries de 1 310 720 plans / Full routes, survey and six diagnostics including three sets of 1,310,720 floors |

Prévoir plusieurs heures pour le dernier mode. Le mode exhaustif inclut le parcours de chaque case. Pour accélérer les diagnostics, utiliser par exemple `ATLAS_JOBS=8 bash test-atlas.sh /chemin/bios --exhaustive` avec GNU xargs. Le défaut est un processus. Valeurs admises de 1 à 12. Chaque diagnostic écrit son propre journal. La suite historique M206 reste disponible ci-dessous. [Protocole technique](tools/parity/Network.md) · [Résultats et périmètre exact des essais](Validation/M207/README.md)

**English.** Use the M206 prerequisites and BIOS files below. Each invocation prepares the public core, builds Atlas and tests both systems in a new temporary directory. Replace the BIOS path above. Allow several hours for exhaustive tests. The exhaustive run includes survey. With GNU xargs, set `ATLAS_JOBS` to 1–12 to run independent diagnostics in parallel (default 1). Each writes a separate log.

Sur Debian 13 x86-64, fournir uniquement **aes.zip et neogeo.zip** provenant d’une source autorisée. Garder les deux archives hors du dépôt. Le banc fonctionne en ligne de commande, sans écran, sans manette et sans installation de RetroArch ou d’IR68.

Installer les outils une fois avec les droits d’administration.

```bash
apt-get update
apt-get install git ca-certificates curl gcc make libc6-dev zlib1g-dev python3
```

Avec un compte ordinaire, remplacer le dernier argument par le dossier des BIOS.

```bash
git clone https://github.com/mindofillusion/pixel-dungeon-neogeo.git
cd pixel-dungeon-neogeo
bash test-geolith.sh "$HOME/bios"
```

Le [script](test-geolith.sh) télécharge les sources de [Geolith à la révision retenue](https://github.com/libretro/geolith-libretro/tree/b165a0dfbfcb3b048f6da3f61cbeab2cc57f9a43) et les trois [cartouches M206](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M206). Il vérifie les SHA-256 avant extraction ou utilisation. La [compilation](tools/geolith/Makefile) reprend la liste de fichiers de Geolith et remplace le frontal libretro par [bridge.c](tools/geolith/bridge.c). Les sources du cœur restent intactes. Aucune bibliothèque privée ni aucun BIOS ne sont distribués.

Les [neuf cartes de compatibilité](tools/geolith/legacy) proviennent de M200, au tour zéro. Elles permettent encore de tester les pièges du premier étage dans les parties existantes. Pour rejouer la suite historique, utiliser [le dépôt à la révision ff73b0c](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/ff73b0c53583022f345529a99050a2f646ee583d).

## BIOS

Les noms suivants doivent figurer une seule fois à la racine des ZIP. Chaque fichier mesure 131 072 octets. Les empreintes portent sur le contenu décompressé, ce qui permet des ZIP différents. Le [lanceur](tools/geolith/run.py) contrôle les noms et les tailles et affiche les empreintes pour comparaison. Pour retrouver les résultats de référence, utiliser les mêmes révisions de BIOS.

| ZIP | Fichier / Member | SHA-256 de référence / Reference SHA-256 |
| --- | --- | --- |
| aes.zip | neo-epo.bin | `70f7906d68acbc3630b6e7792ebb485288b05ca72c6d4c243e07e230aae8d1e4` |
| aes.zip et neogeo.zip | 000-lo.lo | `2a76f023dc578804c6bcd58ed514ffc04fcb433b3bd75d4452575ffda57a0707` |
| neogeo.zip | sp-u2.sp1 | `01ff1db85c5b209d4f5879ea8348e3b39a237532c37232f14c2b48945e9aa7d8` |
| neogeo.zip | sfix.sfix | `fcf51e688c006408be92c5adaf37d4302d05e7e681193dd0623072e53915c90e` |
| neogeo.zip | sm1.sm1 | `fdc811988098d008d1aa6aed6fdc4e5c9ba034c5505ceb6808eef3af66fc95ab` |

## Résultats et diagnostic

Attendre le message `M206 OK: 311 scenarios, 16 routes, 1884 PNG` et le code de sortie 0. La ligne `Failures 0` précède la comparaison des références. Le [contrôle final](tools/geolith/audit.py) vérifie aussi les ROM réellement démarrées, y compris les réglages MVS modifiés en mémoire, et les retours avec les cinq clés et l’Amulette.

- `Bench` indique le dossier temporaire. Utiliser un `TMPDIR` absolu autorisant le chargement de bibliothèques si /tmp est monté avec noexec. Consulter `build.log` si la compilation échoue.
- `Results` indique le nouveau dossier de chaque série. Les BIOS sont lus directement. Les cartes sont jetables. Garder l’[ordre des scénarios](Sources/scenarios.txt), car certains préparent les données du suivant.
- Dans ce dossier, `grep -v ' 0$' bilan.txt` liste les échecs. Lire par exemple `limites-mvs-ram.log`. Comparer `Runs.tsv` avec [la référence](Validation/M206/Runs.tsv). Pour les images, comparer `captures.sha256` à la sortie de `cat Validation/M206/captures.sha256` depuis le dépôt. Une différence de compression peut modifier un PNG sans changer ses pixels.
- Après consultation, supprimer le dossier temporaire indiqué par `Bench`. Les fichiers restent disponibles pour le diagnostic même si un test échoue.

## Préparation séparée et mode hors ligne

```bash
bash test-geolith.sh --prepare
# Utiliser le chemin affiché / Use the path printed above
python3 -IB /tmp/m206.XXXXXXXX/run.py "$HOME/bios"
```

Ce mode prépare le banc sans BIOS. Pour une autre machine Linux x86-64 compatible, transférer en privé `input/`, `run.py`, `audit.py` et `expected.sha256` ensemble avant le premier essai. Python 3, coreutils, glibc et libz suffisent sur la cible. Chaque appel à run.py crée un nouveau dossier. Ne jamais placer de sauvegardes personnelles dans le banc.

Pour préparer le banc sans réseau, définir les deux variables ci-dessous. Le script accepte exclusivement les [trois empreintes M206](Validation/M206/ROM-SHA256.txt), dont celles du mode m201 de la [construction publique](BUILD.md). Conserver l’[archive source exacte](https://codeload.github.com/libretro/geolith-libretro/tar.gz/b165a0dfbfcb3b048f6da3f61cbeab2cc57f9a43) sans la recompresser.

```bash
GEOLITH_TGZ="$HOME/cache/core.tgz" M206_ROMS="$HOME/cache/roms" \
  bash test-geolith.sh "$HOME/bios"
```

## English instructions

On Debian 13 x86-64, install the packages listed at the top as root. As a regular user, run the clone command and `bash test-geolith.sh "$HOME/bios"`. Supply only your authorized **aes.zip and neogeo.zip**. Keep them outside the checkout. See the [BIOS table](#bios) for exact filenames and reference hashes. Each member must appear once at the ZIP root and be 128 KiB. The runner checks names and sizes and prints member hashes for comparison.

The script verifies the pinned public Geolith archive and all three M206 release ROMs. It compiles an unmodified core with a [headless frontend](tools/geolith/bridge.c). No private library, special hostname, IR68 installation, display or controller is required. Set TMPDIR to an absolute path on an executable filesystem if needed.

Wait for exit code 0 and `M206 OK: 311 scenarios, 16 routes, 1884 PNG`. The final audit checks boot hashes, options in temporary MVS images, all exit codes, complete routes and exact PNG files. The printed Results directory contains disposable cards, one log per scenario and bilan.txt. Run `grep -v ' 0$' bilan.txt` there to locate failures. Compare Runs.tsv and captures.sha256 to [Validation/M206](Validation/M206/README.md). Check BIOS and zlib versions if screenshots differ. Keep the scenario order because some cases consume earlier saves. Delete the printed Bench directory after review.

For separate hosts use `bash test-geolith.sh --prepare` and copy input/, run.py, audit.py and expected.sha256 together privately to a compatible Linux x86-64 machine with Python 3, coreutils, glibc and libz. Run `python3 -IB run.py "$HOME/bios"` there. Each run creates a fresh directory. For offline preparation set GEOLITH_TGZ to the exact pinned source archive and M206_ROMS to the directory containing the three original release filenames, as shown above.

## Versions antérieures et diagnostics / Older releases and diagnostics

Pour rejouer les 288 cas de M201 sans modifier ton dossier courant, crée une copie Git séparée. Les scénarios, les références et les ROM doivent appartenir à la même version. Le [banc différentiel](tools/parity/README.md) et les [mesures de coût](Validation/M206/README.md) sont indépendants des 311 tests. Les ROM jouables ne contiennent aucun diagnostic.

To replay the 288 M201 cases, use the matching code, reference files and ROMs in a separate worktree. The [differential checks](tools/parity/README.md) and [profiling](Validation/M206/README.md) are separate from the 311 release tests.

```bash
git worktree add --detach ../pd-tests-m201 bc7ad3b3946232b692fdf4abc28d50e61b0f5286
bash ../pd-tests-m201/test-geolith.sh "$HOME/bios"
```
