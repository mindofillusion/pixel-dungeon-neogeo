# Reconstruire M200 et reproduire les essais

Pour repartir des deux dépôts publics sans kit privé, suivre le [guide Debian 13](BUILD.md) et utiliser le mode `release` de [rebuild-public.sh](rebuild-public.sh). Le mode `current` utilise le pilote Z80 plus récent et change deux octets par ROM. Les instructions ci-dessous décrivent le banc initial.

To reproduce the published bytes from both public repositories, follow the [standalone build guide](BUILD.md#english-instructions) and use [rebuild-public.sh](rebuild-public.sh) in `release` mode. The [comparison report](Validation/Reconstruction-M200.md#english-overview) explains the newer Z80 driver. The original workshop procedure follows.

[Accueil](README.md) · [English home](README.en.md) · [Guide FR](Jouer.md) · [Guide EN](Playing.md) · [Sources](Sources/README.md) · [Cartes / Cards](Cartes/README.md) · [Validation](Validation/README.md)

**English overview.** Only the historical workflow below uses the private environment. Run the build in a fresh copy of Sources. Geolith integration tests require the instrumented core and your own BIOS files. Only use disposable copies of memory cards.

## Ancien banc IR68-PC · Historical workshop

Start in a fresh copy of Sources on Linux. All directories below are specific to the development bench. The external IR68 kit, host libraries, SDK adapters, audio driver, assemblers and cross-tools are required. The public build replaces this process. You can play a release ROM in Geolith without these tools.

Travailler sous Linux dans une copie neuve de Sources. Le script écrit ses intermédiaires dans le répertoire courant. Seule cette procédure historique requiert le kit installé dans l’atelier. La livraison ne comprend ni le SDK IR68 ni les BIOS.

| Dépendance | Emplacement ou version du banc |
|---|---|
| IR68_KIT | /srv/ir68/atelier avec env.sh, port/build.sh, vasmm68k_mot et sysroot |
| IR68_BASE | $IR68_KIT/tmp/phare17-r31 avec commun/console, commun/port, m68k et les adaptateurs |
| IR68_BINUTILS | $IR68_KIT/tmp/doom-mvs-r4/tools/usr |
| Bibliothèques hôte | $IR68_KIT/tmp/ajouts-amiga-28/strips/host pour ir68_portal, pad68 et audio68 |
| Pilote Z80 | $IR68_BASE/commun/port/ir68_audio/ym2610.asm |
| Assembleur Z80 | $IR68_KIT/console/pasmo_0.5.3-8_amd64.deb, extrait localement avec dpkg-deb |
| Outils | Rust 1.85.1, Python 3.13.5, Pillow 11.1.0, FFmpeg 7.1.5 |

```bash
set -e
export IR68_KIT=/srv/ir68/atelier
export PD_ASSETS="$PWD/assets"
unset DUEL FAST CODE CABINET
sha256sum -c ASSETS-SHA256.txt
bash build.sh
cp demo.neo campagne.neo
DUEL=1 FAST=1 CODE=1 bash build.sh
cp demo.neo duel.neo
CABINET=1 FAST=1 CODE=1 bash build.sh
cp demo.neo arcade.neo
cp campagne.neo demo.neo
python3 -B audit194.py demo.neo duel.neo arcade.neo
```

La commande sans option recompile aussi le convertisseur de tuiles, les écrans et le son. FAST conserve le convertisseur hôte. CODE conserve les données converties. Ne réutiliser ces options qu’après une première construction complète et sans modification des ressources. Le programme P1 est complété après le passage de packneo. Comparer les sorties avec [les empreintes de la version](Validation/ROM-SHA256.txt). Les lignes sont dans l’ordre campagne libre, finale et arcade. Le nom demo.neo du banc désigne la campagne libre.

### Références du pilote employé

```text
9d725c0d34adb708fe0ea5fcdb413c65448ba2ba47b47814ebbbb371d7767afa  ir68_audio/ir68_audio.py
c800be976eba11e2c2dcf17c4d275f4f617e6e9beee9bf16e32fda243e9f7c03  ir68_audio/ym2610.asm
```


The first build converts the graphics and sounds. Reuse FAST and CODE only after a full build and with the same resources. The final audit checks cartridge size, IDs and common data across campaign, finale and arcade, in that order. Compare its output with [the published hashes](Validation/ROM-SHA256.txt). The intermediate file produced by the kit precedes final packaging. Use the final .neo hash.

## Contrôles sur PC · Host checks

Depuis une copie de Sources, les commandes suivantes contrôlent le catalogue des scénarios, le modèle des plans et les passages. Le dernier programme utilise six processus pour examiner les 65 536 graines et les 26 profondeurs. Laisser les assertions Python actives.

In a copy of Sources, run these checks with Python assertions enabled. The last script uses six processes to test all 65,536 seeds at all 26 depths. It checks the Python model, including the geometry after a hidden passage opens. It does not launch Geolith.

```bash
python3 -B qualifier.py
python3 -B reference.py
python3 -B passages.py
python3 -B exhaustif.py
```

[Résultats de géométrie · Geometry results](Validation/Geometry.txt)

## Lire une partie · Inspect a save

Depuis la racine du dépôt, ces commandes lisent les fichiers sans les modifier. La première carte est au premier étage avec l’Amulette et la seconde au 25e sans l’Amulette. Le lecteur accepte aussi les images brutes de 832 octets et les cartes dont les blocs sont dispersés. Le CRC IEEE couvre les plages 0 à 55 et 60 à 831 incluses. Il est stocké aux octets 56 à 59, poids fort en premier.

Run these commands from the project root for read-only inspection. The first card should show floor 1 with the Amulet and the second floor 25 without it. The reader accepts raw 832-byte records and fragmented 2 KiB Geolith cards. The IEEE CRC covers bytes 0–55 and 60–831 inclusive. Bytes 56–59 store it in big-endian order.

```bash
python3 Sources/lire_carte.py Cartes/Surface.mcr Cartes/Yog.mcr
python3 Sources/lire_carte.py --en Cartes/Surface.mcr Cartes/Yog.mcr
```

## Essais sur le SER5 · SER5 integration tests

**Uniquement dans une copie jetable du banc.** Les tests simulent des retraits, des cartes pleines et des données corrompues. Ne jamais utiliser un répertoire de sauvegardes personnelles. Créer un dossier vide sur le SER5. Y placer les scripts Python, scenarios.txt et CARDS-SHA256.txt de Sources, puis les copies des 34 fichiers .mcr et 21 fichiers .ref de Cartes, tous sous leur nom d’origine au même niveau. Ajouter les trois ROM sous les noms internes du script de construction, le cœur instrumenté privé geo28.so et les BIOS autorisés aes.zip et neogeo.zip. Le banc dépend de cette interface et du nom d’hôte ser5-infra.

**Disposable bench copies only.** Tests intentionally simulate removal, full media and damaged records. Never point them at personal saves. Use a fresh directory on the SER5. Copy the Python scripts, scenarios.txt and CARDS-SHA256.txt from Sources and all 34 .mcr and 21 .ref fixtures from Cartes into that directory, without subdirectories. Add demo.neo, duel.neo, arcade.neo, the private instrumented core geo28.so and your authorized aes.zip and neogeo.zip BIOS files. Integration tests depend on that core interface and the ser5-infra hostname.

```bash
set -e
sha256sum -c CARDS-SHA256.txt
python3 -B audit194.py demo.neo duel.neo arcade.neo
python3 -B qualifier.py
python3 -Bu qualifier.py --run
```

Le [catalogue](Sources/scenarios.txt) fixe l’ordre d’exécution. Certains scénarios fabriquent la carte utilisée par le suivant. Ainsi, persistence précède cold, checks précède pad et le parcours de la graine 36402 précède appel191. Le lanceur crée bilan.txt et un journal par commande. Chaque ligne du [bilan publié](Validation/bilan.txt) se termine par le code de sortie. En cas de reprise, lire la dernière occurrence. Les erreurs ne sont pas effacées.

The [manifest](Sources/scenarios.txt) preserves dependencies between tests. For example, persistence prepares the card for cold, checks precedes pad, and the seed 36402 run prepares the card for appel191. The runner creates a new bilan.txt and a log per scenario. The last number on each [result line](Validation/bilan.txt) is the exit code. For retries use the last occurrence. The scripts drive player 1, observe work RAM and VRAM, and use copies of the virtual card. The options test changes the soft DIP defaults in a volatile ROM copy.

## Repères du kit de compilation

Empreintes SHA-256 des outils et points d’entrée de l’atelier utilisés pour cette construction. Les chemins sont relatifs à IR68_KIT. Ces empreintes ne couvrent pas les dépendances transitives.

```text
0d2bfd4f7f71696b0f138dc406ddf94de08862318f7e9aea55afa4e3b7b6dfd5  vasmm68k_mot
15bfffd3adf90a2f58f73598a8e563585ac0d783cf207b1622a4e3a52ecc3a8f  port/build.sh
b4e139165f4f075f9a3fb4b20e7e4898472f08304961706072752d4aa11522b1  sysroot/usr/bin/rustc
2edd975aeb612e680384a895a577fde5eb753ef706611b69f2f0a8d82aeb9514  tmp/phare17-r31/adapter.py
ae937c50ca45d1b04a5a2af1d42379e1c670d3430263952583eaae7ee793560e  tmp/phare17-r31/spill68.py
83b4716b9ab8ab6e56459d6b222f8d0acbd85f020d49219e4020d2d8ff220b89  tmp/phare17-r31/bool68.py
a3fa745bc84264a9a779532d03a1e1fa58e15c3e5f65a1c2cf93ed2fb34e8c0e  tmp/phare17-r31/commun/port/ir68_2d/src/lib.rs
c1ff48bc00ab219830e51c87cfa8d4e819556ec27eba9d5a7c4db2fd5b27a908  tmp/phare17-r31/commun/port/ir68_fps/lib.rs
f9802b499a0ce1d3dbf1eba1c4f1e9e9c9c900ea7872b65a137c8bf51e6c535f  tmp/phare17-r31/commun/port/ir68_3d/lib.rs
c800be976eba11e2c2dcf17c4d275f4f617e6e9beee9bf16e32fda243e9f7c03  tmp/phare17-r31/commun/port/ir68_audio/ym2610.asm
46d5dd98c1988b97bfe1b0efcd247a690f8f9133b149b715d45cb19f77155a3d  tmp/phare17-r31/commun/console/packneo.py
3fe05aa1e56fd115fb4706d2c58f44985d90fe429ad0fdb4fb68d88e6afea8b9  tmp/phare17-r31/commun/port/ir68_codegen/compiler.py
```

## Ressources et provenance

Les 38 fichiers PNG et les 29 bruitages MP3 dans Sources/assets sont identiques octet pour octet aux fichiers de même nom du dossier assets de l’archive de Pixel Dungeon fournie pour ce portage. La licence livrée correspond à LICENSE.txt de cette archive. Les droits de l’œuvre originale sont attribués à Oleg Dolya (Watabou), © 2012–2015. Le portage Neo Geo de décembre 2026 adapte la logique de jeu, les commandes, les écrans, la sauvegarde et le rendu pour IR68.

Depuis Sources, vérifier les ressources avant une construction complète avec la commande suivante.

```bash
sha256sum -c ASSETS-SHA256.txt
```

art.py et atlas.rs convertissent les planches en palettes et tuiles. fx.py traite les bruitages pour le pilote YM2610. Les musiques de la version Android ne font pas partie de cette adaptation.

The [asset directory](Sources/assets/README.md) contains 38 PNG images and 29 sound effects from the original Pixel Dungeon archive. Music and BIOS files are excluded.
