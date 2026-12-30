# Reconstruire M93 et reproduire les essais

[Accueil](README.md) · [English home](README.en.md) · [Guide FR](Jouer.md) · [Guide EN](Playing.md) · [Sources](Sources/README.md) · [Cartes / Cards](Cartes/README.md) · [Validation](Validation/README.md)

**English overview.** The Linux build requires IR68 and the external dependencies listed below. Run the build in a fresh copy of Sources. Geolith integration tests require the instrumented core and your own BIOS files. Only use disposable copies of memory cards.

## Construction dans IR68-PC

Travailler sous Linux dans une copie neuve de Sources. Le script écrit ses intermédiaires dans le répertoire courant. Le kit installé dans l’atelier reste nécessaire. La livraison ne comprend ni le SDK IR68 ni les BIOS.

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
bash build.sh
cp demo.neo campagne.neo
DUEL=1 FAST=1 CODE=1 bash build.sh
cp demo.neo duel.neo
CABINET=1 FAST=1 CODE=1 bash build.sh
cp demo.neo arcade.neo
cp campagne.neo demo.neo
sha256sum demo.neo duel.neo arcade.neo
```

La commande sans option recompile aussi le convertisseur de tuiles, les écrans et le son. FAST conserve le convertisseur hôte. CODE conserve les données converties. Ne réutiliser ces options qu’après une première construction complète et sans modification des ressources. Le programme P1 est complété après le passage de packneo. Dans le dossier local, comparer les empreintes avec Validation/empreintes.txt. Dans le dépôt GitHub, utiliser Validation/ROM-SHA256.txt ou le fichier SHA256SUMS.txt fourni avec les ROM. Les lignes sont dans l’ordre campagne libre, finale et arcade. Le nom demo.neo du banc désigne la campagne libre.

### Références du pilote employé

```text
9d725c0d34adb708fe0ea5fcdb413c65448ba2ba47b47814ebbbb371d7767afa  ir68_audio/ir68_audio.py
c800be976eba11e2c2dcf17c4d275f4f617e6e9beee9bf16e32fda243e9f7c03  ir68_audio/ym2610.asm
```

## Essais sur ser5-infra

Créer un répertoire de banc privé sous ~/neo-atelier-temp. Copier les scripts Python, les quatre .mcr du dossier Cartes, les cinq .mcr de Cartes/Gardiens et les quatre .mcr de Cartes/Armures et les paires .mcr et .ref de Cartes/Import et Cartes/Reprise, tous à côté des scripts, et les trois ROM. Nommer la campagne demo.neo, la finale duel.neo et la version à crédits arcade.neo. Fournir localement le cœur instrumenté de l’atelier geo28.so et les BIOS autorisés aes.zip et neogeo.zip. Les scripts sont destinés à ce banc. Ils utilisent des cartes de travail qu’ils peuvent écraser ou corrompre volontairement pour contrôler les refus.

### Rejouer la qualification publiée

Validation/bilan.txt donne les scénarios dans leur ordre d’exécution. Chaque ligne commence par le nom du script sans extension, suivi des arguments et du code de sortie. Par exemple, la ligne « classes mvs ram 0 » correspond à la commande « python3 -Bu classes.py mvs ram » qui a réussi. Le dernier code de sortie par scénario fait foi en cas de reprise. Les commandes ci-dessous forment un catalogue étendu. Certains essais historiques ou combinaisons supplémentaires ne font pas partie de cette qualification.

```bash
(
  flock -w 1800 9 || exit 1
  set -e
  for b in aes mvs; do
    python3 -Bu checks.py "$b"
    python3 -Bu pad.py "$b"
    python3 -Bu limites.py "$b"
    python3 -Bu dose.py "$b"
    python3 -Bu tenues.py "$b"
    python3 -Bu classes.py "$b"
    python3 -Bu bilan.py "$b"
    python3 -Bu repas.py "$b"
    python3 -Bu chasse.py "$b"
    python3 -Bu cartographie.py "$b"
    python3 -Bu titre.py "$b"
    python3 -Bu obstacle.py "$b"
    python3 -Bu plantes83.py "$b" 1
    python3 -Bu terre.py "$b" 1
    python3 -Bu racine.py "$b" 1
    python3 -Bu diagonale.py "$b"
    python3 -Bu lancer.py "$b"
    python3 -Bu memoire.py "$b"
    python3 -Bu dernier.py "$b"
    python3 -Bu carnet.py "$b"
    python3 -Bu effets.py "$b"
    python3 -Bu rosee.py "$b"
    python3 -Bu legende.py "$b"
    python3 -Bu royaume.py "$b"
    python3 -Bu lames.py "$b"
    python3 -Bu fumee.py "$b"
    python3 -Bu fusion.py "$b"
    python3 -Bu bond.py "$b"
    python3 -Bu armure.py "$b"
    python3 -Bu guide.py "$b"
    python3 -Bu reperes.py "$b"
    python3 -Bu torche.py "$b"
    python3 -Bu bibliotheque.py "$b"
    python3 -Bu jardin.py "$b" 1
    python3 -Bu jardin.py "$b" 2
    python3 -Bu ambiance.py "$b"
    python3 -Bu equipement.py "$b"
    python3 -Bu journal.py "$b"
    python3 -Bu purifier.py "$b"
    python3 -Bu maudit.py "$b"
    python3 -Bu diablotin.py "$b"
    python3 -Bu reprise.py "$b"
    python3 -Bu impact.py "$b"
    python3 -Bu interruption.py "$b"
    python3 -Bu scorpion.py "$b"
    python3 -Bu surprise.py "$b"
    python3 -Bu sommeil.py "$b" 0
    python3 -Bu sommeil.py "$b" 2

    python3 -Bu trempe.py "$b"
    python3 -Bu forge.py "$b"
    python3 -Bu plan.py "$b"
    python3 -Bu eau.py "$b"
    python3 -Bu vivants.py "$b"
    python3 -Bu expedition.py "$b" detours
    for s in 1 2; do python3 -Bu anneau.py "$b" "$s"; done
    for s in 1 2; do python3 -Bu coffre.py "$b" "$s"; done
    python3 -Bu menace.py "$b"
    python3 -Bu bandeau.py "$b"
    python3 -Bu gestes.py "$b"
    for s in 1 2; do python3 -Bu baguette.py "$b" "$s"; done
    python3 -Bu salles.py "$b"
    python3 -Bu examiner.py "$b"
    python3 -Bu projectile.py "$b"
    for j in 0 1 2 3; do python3 -Bu frappe.py "$b" "$j"; done
    python3 -Bu raccourcis.py "$b"
    python3 -Bu parchemins.py "$b"
    python3 -Bu alchimie.py "$b"
    python3 -Bu plantes.py "$b"
    python3 -Bu herbe.py "$b"
    python3 -Bu secrets.py "$b"
    python3 -Bu expedition.py "$b"
    python3 -Bu mimique.py "$b"
    for j in 0 1 2 3; do python3 -Bu maitrise.py "$b" "$j"; done
    python3 -Bu antidote.py "$b"
    python3 -Bu fantome.py "$b"
    python3 -Bu puits.py "$b"
    python3 -Bu pieges.py "$b"
    python3 -Bu sac.py "$b"
    python3 -Bu faune.py "$b"
    python3 -Bu potions.py "$b"
    python3 -Bu upgrade.py "$b"
    python3 -Bu guardians.py "$b"
    python3 -Bu repos.py "$b"
    python3 -Bu xp.py "$b"
    python3 -Bu shop.py "$b"
    python3 -Bu provisions.py "$b"
    python3 -Bu faim.py "$b"
    python3 -Bu armes.py "$b"
    python3 -Bu persistence.py "$b"
    python3 -Bu cold.py "$b"
    python3 -Bu pins.py "$b"
    python3 -Bu checks.py "$b" duel
    python3 -Bu m7.py "$b" libre
    python3 -Bu m7.py "$b" arcade
  done
  python3 -Bu options.py mvs arcade
  python3 -Bu options.py mvs arcade mute
  python3 -Bu borne.py mvs arcade ram
  python3 -Bu expedition.py aes detours film48
  python3 -Bu expedition.py mvs detours maille
  python3 -Bu reference.py
  python3 -Bu extrait.py aes
  python3 -Bu balance.py aes 2 1 0
  python3 -Bu balance.py mvs 3 2 0
  python3 -Bu balance.py aes 4 3 0
  python3 -Bu balance.py mvs 1 0 1
) 9>"$HOME/neo-atelier-temp/.vgr-essais.lock"
```

L’ordre est important. checks.py produit les cartes retour, surface et cite nécessaires à pad.py. persistence.py produit le fichier de cold.py. Les noms internes M6 de ces deux scripts sont conservés. Les captures portant le même nom sont remplacées au passage suivant. Les journaux identifient la ROM par son SHA-256, sauf pour la variation des paramètres qui possède sa propre empreinte.

Les essais utilisent des séquences d’entrées du port 1 et lisent la RAM du jeu. Les simulations de retrait et de corruption concernent les broches ou les données de la carte virtuelle. options.py change uniquement les valeurs par défaut des quatre options dans une copie volatile de la ROM avant le démarrage du BIOS. Le fichier .neo sur disque reste inchangé.

extrait.py capture une image BGRA 320 × 224 sur deux, sous forme de flux zlib continu, et le PCM stéréo du cœur dans jeu.wav. Pour obtenir la vidéo, décompresser le flux, afficher 420 images sur la durée exacte du WAV avec un agrandissement au plus proche voisin, puis encoder la vidéo en H.264 et le son en AAC. Le son provient du jeu.

Avec M93, python3 -Bu balance.py aes 1 0 0 sans conserve les parchemins, ce qui donne un témoin sans amélioration. Les autres parcours dépensent les cinq parchemins au fil de la descente. Pour comparer à graine constante, rejouer la commande sans le dernier argument, puis faire varier la classe entre 0 et 3.
Exécuter aussi python3 -Bu validite.py aes et python3 -Bu validite.py mvs dans le répertoire du banc.
Pour compat.py, copier les paires .mcr et .ref fournies dans Cartes/Import au même niveau que le script. Exécuter python3 -Bu compat.py aes puis python3 -Bu compat.py mvs dans une copie de travail.
Copier aussi les cinq images de Cartes/Gardiens dans le répertoire du banc pour python3 -Bu anciens.py aes et python3 -Bu anciens.py mvs.
Exécuter aussi python3 -B passages.py pour le contrôle des 259 graines sur hôte.
Exécuter également python3 -Bu appat.py aes puis python3 -Bu appat.py mvs pour tester le passage d’un ennemi sur la fleur de feu.
raccourcis.py accepte après le BIOS un indice de classe de 0 à 3. Le scénario par défaut emploie le guerrier.

## Contrôle des reprises de M49 à M53

Copier les dix fichiers du sous-dossier Cartes/Reprise à côté du script reprise.py sur le banc. Ce sont cinq cartes produites par Geolith et les cinq états de référence au moment de la sauvegarde. Le test ouvre chaque fichier en lecture et transfère son contenu à la carte émulée. Comme pour les autres contrôles d’écriture, utiliser une instance de test indépendante de la partie personnelle.

Les commandes balance.py prennent ensuite la graine, le numéro de classe de 0 à 3 et le défi de 0 à 1. La suite à graine fixe joue 1 0 0, 1 1 0, 1 2 0, 1 3 0 et 1 0 1. Le test de scorpion ramène le héros à l’entrée après la succube, soigne le personnage avant la mesure et contourne le piège de feu en case 494.

Copier aussi les quatre cartes Roi0.mcr à Roi3.mcr de Cartes/Armures au même niveau que armure.py. Elles proviennent des parcours de M54 juste après le quatrième gardien, dans l’ordre guerrier, mage, voleur et chasseuse.

## Campagnes avec technique de classe

Dans une copie de travail du banc, une fois les quatre cartes en place, lancer les commandes suivantes.

    python3 -Bu royaume.py aes 0
    python3 -Bu royaume.py mvs 1
    python3 -Bu royaume.py aes 2
    python3 -Bu royaume.py mvs 3 arcade ram

Le dernier parcours prend un seul crédit et émule une borne sans lecteur. Les sauvegardes des trois premiers essais se font sur la carte de travail.

Pour isoler le bonus de garde, exécuter python3 -Bu garde.py aes puis python3 -Bu garde.py mvs. Le scénario lit une copie de Cite.mcr de M7.

Pour vérifier le rappel après reprise, lancer également la variante de borne sans lecteur avec python3 -Bu memoire.py mvs arcade ram. Le scénario memoire.py mvs teste la carte en mode MVS domestique du banc.

### Contrôles supplémentaires des classes

Avant les essais, préparer aussi Cartes/Armures et Cartes/Reprise comme indiqué plus haut. Les cas supplémentaires de la qualification comparent le lecteur et la mémoire de session.

```bash
python3 -Bu classes.py mvs ram
python3 -Bu titre.py mvs arcade ram
python3 -Bu m7.py mvs arcade
```

## Vérifier les tenues et le bilan de M93

Sur le banc préparé avec les cartes Roi0 à Roi3 et la campagne, lancer les commandes suivantes. Le test de la tenue royale parcourt les quatre classes et lit les références des tuiles dans la VRAM émulée. Le test dose.py vérifie le soin sans plafonnement. Le test bilan.py contrôle les chiffres affichés à la mort et à la victoire.

```bash
for b in aes mvs
do
    python3 -Bu royale92.py "$b"
    python3 -Bu dose.py "$b"
    python3 -Bu bilan.py "$b"
done
```

Le lecteur hors ligne fonctionne sans dépendance externe à Python 3. Depuis la racine de la distribution, utiliser par exemple la commande suivante.

```bash
python3 Sources/lire_carte.py Cartes/Surface.mcr Cartes/Yog.mcr
```

La première carte doit donner l’étage 1 avec l’Amulette, la seconde l’étage 25 sans l’Amulette. La position du fichier est l’octet 67 multiplié par 64 dans les cartes de test de 2 048 octets. L’image logique contient 832 octets. Le CRC IEEE porte sur les octets 0 à 55 et 60 à 831 inclus. La somme elle-même occupe les octets 56 à 59, poids fort en premier. La lecture de la première entrée seule ne couvre pas les cartes contenant plusieurs jeux dans un ordre arbitraire.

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
```

## Contrôle du générateur sur l’hôte

Ces deux vérifications fonctionnent dans Sources avec Python 3, sans émulation.

```bash
python3 -B passages.py
python3 -B reference.py
```

Sous IR68-PC, passages.py a contrôlé les graines 1 à 256 puis 0, 65534 et 65535. Sur 4 901 passages et 20 plans déjà complets, 525 ouvertures raccourcissent le trajet vers la sortie. Le gain maximal est de 42 pas dans ce modèle à quatre directions.

reference.py a parcouru les 26 étages pour chacune des graines 1 à 1 024. Il vérifie l’accessibilité des points de jeu et trouve 20 482 plans distincts hors temple, 432 configurations de liaisons et des trajets de 10 à 82 pas entre les deux escaliers. Ces mesures concernent le modèle Python. Les comparaisons entre ce modèle et la ROM sur les parcours joués sont réalisées séparément par checkmap dans Geolith.

Pour le passage du compteur de graine de 00000 à 65535 puis son retour à zéro, les commandes du banc sont les suivantes.

```bash
python3 -Bu limites.py aes
python3 -Bu limites.py mvs ram
```

## Ressources et provenance

Les 38 fichiers PNG et les 18 bruitages MP3 dans Sources/assets sont identiques octet pour octet aux fichiers de même nom du dossier assets de l’archive de Pixel Dungeon fournie pour ce portage. La licence livrée correspond à LICENSE.txt de cette archive. Les droits de l’œuvre originale sont attribués à Oleg Dolya (Watabou), © 2012–2015. Le portage Neo Geo de décembre 2026 adapte la logique de jeu, les commandes, les écrans, la sauvegarde et le rendu pour IR68.

Depuis Sources, vérifier les ressources avant une construction complète avec la commande suivante.

```bash
sha256sum -c ASSETS-SHA256.txt
```

art.py et atlas.rs convertissent les planches en palettes et tuiles. fx.py traite les bruitages pour le pilote YM2610. Les musiques de la version Android ne font pas partie de cette adaptation.
