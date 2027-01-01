# Construire M207 et M206 · Build M207 and M206

[Accueil](README.md) · [English instructions](#english-instructions) · [Script](rebuild-public.sh) · [Empreintes des ROM](Validation/M206/ROM-SHA256.txt)

## M207-Sewers · Égouts / Sewers

Installe les mêmes dépendances que pour la campagne ci-dessous. L’option `--nature` vérifie la première campagne puis construit [M207-Sewers](Sewers.md). Garde `--matrix` en deuxième position pour obtenir aussi le diagnostic. Le dernier chemin `ROM` désigne la cartouche jouable.

Use the campaign prerequisites below. Without `--nature` the build still targets M207-Campaign. The commands below reproduce [M207-Sewers](Sewers.en.md), with an optional diagnostic ROM. The previous and new campaign builds have separate checksums.

```bash
bash rebuild-campaign.sh --nature
bash rebuild-campaign.sh --nature --matrix
```

Pour la voie intégrale depuis les sources, prépare Debian et les deux clones complets comme indiqué dans la section M206. Récupère le répertoire affiché à la ligne `Verified ROMs (m206)`. To rebuild the base from both public repositories, follow the M206 prerequisites, then point the second command at the output directory from the first.

```bash
bash rebuild-public.sh ../ir68 m206
M206_ROMS=/path/to/rom bash rebuild-campaign.sh --nature --matrix
```

[Journal de reconstruction / Source build](Validation/M207-Sewers/source-build.txt) · [SHA-256](Validation/M207-Sewers/ROM-SHA256.txt) · [Diagnostic](Validation/M207-Sewers/matrix.sha256) · [Tests](GEOLITH.md)

## VASM 2.0f · Archive de compilation / Build dependency

Les trois scripts de reconstruction utilisent [l’archive Linux x86-64 de VASM 2.0f](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/vasmm68k_mot_linux.tar.gz), conservée sans modification avec son fichier `LICENSE` dans les fichiers de la préversion M207. Il s’agit d’un outil tiers de Volker Barthelmann et Frank Wille. Le lien courant de l’éditeur a changé de version pendant les essais du 1ᵉʳ janvier 2027. La nouvelle archive a été refusée avant extraction. Les trois scripts conservent le contrôle de l’empreinte historique.

All three build scripts use the unmodified VASM 2.0f Linux x86-64 archive distributed separately with the M207 campaign release. The archive includes its original `LICENSE`. The rolling upstream URL changed on 1 January 2027. The exact previously verified archive remains pinned. To build older revisions, pass this file as `VASM_ARCHIVE`. Players only need the game ROM and their own BIOS.

```bash
curl -fL --proto '=https' --proto-redir '=https' 'https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/vasmm68k_mot_linux.tar.gz' -o vasmm68k_mot_linux.tar.gz
echo 'd08bb418a5ac4607dc5135020b1cd246e2f5c5aee46a137a389511acb57555ae  vasmm68k_mot_linux.tar.gz' | sha256sum -c -
```

## Campagne M207 · Campaign cartridge

Sur Debian 13 amd64, installe Bash, Python 3, **python3-pil**, curl, ca-certificates, coreutils, tar et gzip. La commande suivante télécharge l’archive Linux officielle de VASM et la ROM principale publique M206, vérifie les empreintes et écrit la ROM dans un dossier temporaire neuf.

On Debian 13 amd64 install Bash, Python 3, **python3-pil**, curl, ca-certificates, coreutils, tar and gzip. The first command builds the game from the checked public M206 base. The second also builds the diagnostic cartridge. Each invocation prints a fresh output directory.

```bash
bash rebuild-campaign.sh
bash rebuild-campaign.sh --matrix
```

Pour reconstruire aussi la base, suis les étapes Debian ci-dessous pour M206. Utilise le chemin imprimé à la ligne `Verified ROMs (m206)`. To rebuild the base too, follow the M206 steps below with full clones and pass the reported ROM directory to the campaign build.

```bash
bash rebuild-public.sh ../ir68 m206
M206_ROMS=/path/to/rom VASM_ARCHIVE=/path/to/vasm.tar.gz bash rebuild-campaign.sh --matrix
```

Le [constructeur](tools/campaign207.py) retrouve les onze tables de données à partir des sources, exige une reconstruction à l’octet près du moteur classique puis active `CAMPAIGN207`. Le reste de la cartouche vient de la base vérifiée. Le script ajoute les graphismes et textes de campagne. Aucune modification du compilateur ou des bibliothèques IR68 n’est requise.

The builder reconstructs the classic engine first and requires byte equality. It then assembles the new campaign, adds its artwork and strings, and retains the other verified cartridge components. No custom IR68 or private emulator core is required.

[SHA-256](Validation/M207-Campaign/ROM-SHA256.txt) · [Architecture](tools/parity/Campaign.md) · [Tests](GEOLITH.md)

## Atlas M207 · ROM séparée / Separate cartridge

Sur Debian 13 amd64, installer Bash, Python 3, curl, ca-certificates, coreutils, tar et gzip. Le script télécharge VASM et la campagne publique M206, contrôle leurs SHA-256, assemble le code 68000, construit les panneaux bilingues et vérifie la ROM finale. L’option de diagnostic télécharge aussi la M201. Aucun BIOS n’est nécessaire à la construction. Le répertoire de sortie temporaire est indiqué par la ligne `Atlas`.

```bash
bash rebuild-atlas.sh
# Inclure les six diagnostics / Include all six diagnostics
bash rebuild-atlas.sh --diagnostics
```

[ROM attendue](Validation/M207/ROM-SHA256.txt) · [Diagnostics](Validation/M207/diagnostics.sha256) · [Commandes](Atlas.md) · [Architecture](tools/parity/Network.md)

Pour une reconstruction hors ligne, fixer `VASM_ARCHIVE` à l’archive Linux officielle vérifiée, `M206_ROMS` au dossier contenant `Pixel-Dungeon-M206.neo` et, pour les diagnostics, `M201_ROMS` au dossier contenant `Pixel-Dungeon-M201.neo`. La reconstruction complète de la base IR68 est décrite ci-dessous. L'Atlas conserve le moteur de rendu, le son et les ressources de la base. Il ne modifie aucun fichier d’entrée.

**English.** Run the commands above on Debian 13 amd64 with Bash, Python 3, curl, CA certificates, coreutils, tar and gzip. The script downloads and verifies VASM and the M206 cartridge, builds the new 68000 code and bilingual panels, then checks the result. Diagnostics also need the M201 base. No BIOS is required. See the printed Atlas directory. To work offline, set `VASM_ARCHIVE` to the verified tarball, and `M206_ROMS` and `M201_ROMS` to the respective release directories. To build the underlying game from source, follow the M206 instructions below.

## Debian 13 amd64

Le chemin public utilise deux clones Git complets et des outils publics. Il recrée les métadonnées Rust m68k, les bibliothèques, les graphismes, les effets sonores et les trois cartouches. Il ne consulte pas l’atelier IR68, n’utilise pas d’adaptateur privé et ne télécharge aucune ROM de référence. Aucun BIOS, émulateur ou fichier de sauvegarde n’est requis pour compiler.

### 1. Installer les dépendances publiques

Exécuter ces commandes avec les droits d’administration sur Debian 13 amd64. Sous Windows, utiliser une distribution Debian 13 dans WSL 2. Le répertoire /tmp doit permettre l’exécution des programmes.

```bash
apt-get update
apt-get install --no-install-recommends git ca-certificates curl gcc libc6-dev rustc rust-src librust-compiler-builtins-dev binutils-m68k-linux-gnu python3 python3-pil python3-llvmlite pasmo ffmpeg
```

### 2. Construire les trois ROM avec un compte ordinaire

Dans un dossier de travail vide, exécuter les commandes suivantes. Utiliser les clones complets. Les archives ZIP du site et les clones superficiels peuvent manquer des objets Git historiques.

```bash
git clone https://github.com/mindofillusion/ir68.git
git clone https://github.com/mindofillusion/pixel-dungeon-neogeo.git
cd pixel-dungeon-neogeo
bash rebuild-public.sh ../ir68
```

La dernière ligne `Verified ROMs (m206)` indique le dossier de sortie dans `/tmp/pd-m206.XXXXXXXX/rom/`. Chaque exécution crée un nouveau dossier. Conserver les fichiers voulus avant le nettoyage de /tmp.

| Fichier | Utilisation |
|---|---|
| Pixel-Dungeon-M206.neo | Campagne libre |
| Pixel-Dungeon-M206-Finale.neo | Départ devant Yog |
| Pixel-Dungeon-M206-Arcade.neo | Crédits sur MVS |
| SHA256SUMS.txt | Contrôle indépendant avec `sha256sum -c SHA256SUMS.txt` depuis le dossier rom |

Chaque ROM de la version publiée mesure 3 411 968 octets. Le script contrôle les ressources, le format des cartouches et les empreintes des trois fichiers. Un écart provoque un échec. La [procédure d’origine](Reconstruction.md) reste disponible pour consulter l’historique du projet. Le mode `m206` utilise le dossier Sources de HEAD et les [empreintes M206](Validation/M206/ROM-SHA256.txt). Pour reproduire M200, exécuter `bash rebuild-public.sh ../ir68 release`.

### 3. Conserver une copie de VASM pour recompiler hors ligne

Le [script Debian d’IR68](https://github.com/mindofillusion/ir68/blob/3e0e78d5a3563fae05b59db1b59747dff1e58b01/neogeo/tools/bootstrap_debian.sh) reçoit l’archive de [VASM pour Linux x86_64](https://sun.hasenbraten.de/vasm/index.php?view=binrel) via `VASM_ARCHIVE` et contrôle le SHA-256 avant extraction. Le fichier d’origine et la licence se trouvent dans `sdk/vasm.tar.gz` et `sdk/LICENSE` à côté du répertoire rom. Archiver le fichier tar.gz intact. Une fois les paquets et l’historique Git disponibles, on peut réutiliser cette archive sans accès réseau.

```bash
VASM_ARCHIVE="$HOME/archives/vasm.tar.gz" bash rebuild-public.sh ../ir68
```

Empreinte attendue de l’archive VASM, `d08bb418a5ac4607dc5135020b1cd246e2f5c5aee46a137a389511acb57555ae`. Si l’éditeur remplace la version en ligne, utiliser une copie correspondant à cette empreinte. Les mises à jour des paquets Debian peuvent également nécessiter une nouvelle validation.

## Révisions et variantes

Le script extrait des objets Git précis dans un dossier temporaire. Il ignore les modifications locales des sources. Les noms de mode identifient les trois configurations du [rapport comparatif](Validation/Reconstruction-M200.md). Le mode `current` reste fixé à la révision du comparatif, indépendamment de l’évolution ultérieure de main.

| Mode | IR68 utilisé pour compiler le jeu | Attendu |
|---|---|---|
| `m206` par défaut | 73d962b | ROM M206 du commit courant |
| `m201` | 73d962b | ROM M201 du commit bc7ad3b |
| `release` | [73d962b](https://github.com/mindofillusion/ir68/tree/73d962b97e67491394afe46ae8df6d2de7923fad/neogeo) | ROM M200 publiées |
| `current` | [4eab496](https://github.com/mindofillusion/ir68/tree/4eab496abd760865fb0e67a4e91391c100b44c4e/neogeo) | Deux octets différents par ROM, file audio Z80 élargie |
| `control` | 4eab496 avec le pilote Z80 de 73d962b | ROM M200 publiées |

Dans les trois modes historiques M200, le jeu provient du [commit 647a4af](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/647a4afe35f484bf7345142e41b7658201618830/Sources). Seule la préparation du répertoire d’outils utilise [IR68 3e0e78d](https://github.com/mindofillusion/ir68/blob/3e0e78d5a3563fae05b59db1b59747dff1e58b01/neogeo/DEBIAN.md). Les sources Debian de core et compiler_builtins remplacent les fichiers .rmeta préfabriqués. Le réglage `-Zalways-encode-mir` préserve les implémentations génériques. Le compilateur public pilote directement GNU as avec `--word-guards`. Le script n’importe pas les adaptateurs de l’ancien atelier.

## Vérification de M206

Les [résultats M206](Validation/M206/README.md) indiquent les trois empreintes obtenues et les contrôles sur SER5. Le pilote audio reste épinglé. Les nouvelles parties utilisent le [format M6](Storage.md).

## Historique M200 du 31 décembre 2026

Construction sous compte non privilégié dans une racine isolée Debian 13 amd64 créée à partir des paquets publics, sans montage du kit privé. Rust 1.85.1, LLVM 19.1.7, compiler_builtins 0.1.139, Python 3.13.5, llvmlite 0.44.0, Pillow 11.1.0, GNU binutils 2.44, Pasmo 0.5.3 et FFmpeg 7.1.5. Les trois modes ont produit les neuf empreintes attendues. La préparation avec téléchargement et celle avec archive locale ont été vérifiées. Une archive incorrecte a été rejetée avant extraction.

### Contrôle depuis les clones publics et sous Geolith

Après publication, deux clones neufs de [Pixel Dungeon a23ca35](https://github.com/mindofillusion/pixel-dungeon-neogeo/commit/a23ca353614888a4a6a0104a703c14a5ca9ca648) et [IR68 3e0e78d](https://github.com/mindofillusion/ir68/commit/3e0e78d5a3563fae05b59db1b59747dff1e58b01) ont été créés dans la racine isolée. La commande de l’étape 2 a téléchargé VASM et produit les trois ROM sans modifier les clones. Sur le SER5, la comparaison intégrale des octets a confirmé que les trois sorties après publication, celles de la construction autonome testée et les trois téléchargements M200 étaient identiques.

**281 scénarios réussis sur 281**, du 31 décembre 2026 à 10 h 18 min 26 s UTC jusqu’à 10 h 48 min 56 s UTC. Une série complète sur les ROM de référence reconstruites en mode `release`, sans relance. Les deux autres modes ont été contrôlés par empreinte au cours de cette validation.

| Variante | AES | MVS |
|---|---:|---:|
| Campagne | 144 | 117 |
| Finale | 1 | 0 |
| Arcade | 0 | 19 |
| Total | 145 | 136 |

Le contrôle des journaux de démarrage tient compte des deux variantes de réglage MVS. Les [codes de sortie](Validation/bilan.txt), les [816 points des 16 parcours complets](Validation/Runs.tsv) et le manifeste des 1 834 captures ont reproduit les [empreintes de référence](Validation/Reconstruction-M200.md). Les tests ont utilisé des copies jetables de 34 cartes et de 21 fichiers de référence.

Pour [rejouer les 311 essais](GEOLITH.md), fournir ses BIOS et lancer `bash test-geolith.sh "$HOME/bios"`. Le script compile Geolith et récupère les trois ROM. Définir `M206_ROMS` pour tester ses propres fichiers identiques à la publication. Cette vérification ne couvre pas une console physique.

## English instructions

Use Debian 13 on x86_64 with an executable /tmp. Install the packages in step 1 as root. As an ordinary user, run the two full Git clones and the build command in step 2. No private kit, prebuilt Rust metadata, ROM download, BIOS or emulator is required. The script uses pinned Git objects and ignores local source edits. It builds and verifies the three release ROMs in a new temporary directory. Save the contents of the printed rom directory before /tmp is cleared.

The only build-time download after installing dependencies and cloning the repositories is the pinned Linux VASM archive above. The script verifies its SHA-256 before extraction. Keep the original sdk/vasm.tar.gz for offline use with VASM_ARCHIVE as shown in step 3. A changed upstream archive will fail verification. The optional `current` mode selects the newer audio queue from the comparison report. The default `m206` mode uses Sources at HEAD. Use `m201` to build the previous candidate from bc7ad3b. Use `release` or `control` only for M200.

The M200 release build from fresh public clones matched all three published downloads byte for byte. The SER5 ran all 281 Geolith scenarios successfully, including 145 AES and 136 MVS scenarios. All 816 records from 16 full runs and the 1,834 screenshot hashes matched the original reference. The other two modes were checked against their expected hashes. The [public test runner](GEOLITH.md#english-instructions) builds Geolith and needs only your authorized BIOS files. Set M206_ROMS to check a local byte-identical release build.
