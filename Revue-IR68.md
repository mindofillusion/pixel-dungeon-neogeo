# Pixel Dungeon M200 · Revue technique IR68

[Accueil](README.md) · [English home](README.en.md) · [Reconstruction](Reconstruction.md) · [Résultats / Results](Validation/README.md)

## Suite donnée à la revue le 30 décembre 2026

**Le défaut de la sonde à deux lectures a été corrigé sur une branche distincte d’IR68.** Les sections suivantes décrivent le kit d’origine de M200 et les priorités établies avant les travaux. La proposition de mise à jour conserve l’option `--word-guards`. Elle traite les lectures répétées lorsque toutes les lectures de la fonction sont des accès volatils i16 à la même adresse, sans assembleur intégré. Elle signale les motifs ambigus reconnus. Le désassemblage de la sonde sur SER5 confirme un MOVE.W au second accès. La protection reste ciblée.

Quatre améliorations accompagnent la correction. L’emballeur tire l’identifiant du P1 et peut refuser une valeur inattendue. L’outil audio prépare les 29 entrées ADPCM-A. Deux modules Rust sans allocation dynamique extraient un fichier dans une image de carte de 2 Kio et calculent les directions vers un but. L’accès BIOS, l’écriture sur carte et les règles de jeu restent dans la ROM.

Sur le SER5, le banc du kit a réussi 746 tests Rust et 206 tests Python. La lecture de 306 images temporaires de carte a donné les mêmes octets que le lecteur de référence. Ces images comprennent plusieurs sauvegardes des mêmes parties. Les 29 extraits encodés ont reproduit M1 et V1. Une recompilation de la logique et un réassemblage des trois variantes, avec les ressources déjà préparées et sans réécriture manuelle du numéro de cartouche, ont produit des ROM identiques aux trois fichiers qualifiés. Les modules Rust ont été testés sur le processeur hôte du SER5. Le jeu diffusé garde les routines de grille et de sauvegarde avec lesquelles il a été qualifié.

**English update.** A separate IR68 branch fixes the repeated-read example and flags recognized ambiguous cases. It adds P1-based cartridge identification, ADPCM-A table construction, read-only card extraction and fixed-memory direction fields. On the SER5, 746 Rust and 206 Python tests passed. The new reader matched the reference on 306 temporary images. The repacked audio and all three reassembled ROMs matched the qualified files byte for byte. The released game retains its own grid and save routines. The review below documents the original toolchain.

## Ce que le portage a réellement dû ajouter

**La reprise du jeu Java et les lacunes du kit sont deux sujets distincts.** Le format de carte, le calcul des chemins en RAM et l’assemblage de la cartouche méritent un effort commun. Le contenu des salles, les pouvoirs des classes, les contrats et les phases des gardiens appartiennent au jeu. Les mettre dans IR68 compliquerait les autres projets.

Cette revue porte sur les sources Java fournies pour cette adaptation, le [code M200](Sources/README.md) et les répertoires utilisés par le [script de construction](Sources/build.sh). Pour IR68, la référence est le kit de l’atelier, en particulier `tmp/phare17-r31/commun/{port,console}`, avec les sources locales de pad68 et audio68 dans `port`. Le jeu lie aussi des bibliothèques hôtes précompilées. L’examen de leurs sources locales ne prouve pas l’identité de chaque binaire. Les conclusions d’absence se limitent aux interfaces examinées. Aucune modification du kit partagé n’a été nécessaire pour construire M200.

Une lecture de contrôle de la branche principale de l’atelier IR68 le 30 décembre 2026 a confirmé les mêmes objets Git pour width68.py, packneo.py, ym2610.asm et navigation.rs. Le pilote de compilation compiler.py a évolué. Il expose notamment le détail des corrections word_guards dans son rapport. La reproduction ci-dessous concerne le kit de construction de M200. Les essais du correctif sont décrits en tête de page.

### De Java à la Neo Geo

Les références Java sont relatives à `src/com/watabou/pixeldungeon/` dans l’archive originale. Elles identifient les comportements comparés. La ROM ne charge ni classes Java ni sauvegardes Android.

| Source originale et comportement | Réalisation dans M200 | Conséquence pour IR68 |
|---|---|---|
| Dungeon.java, newLevel, choisit la région et les étages spéciaux selon la profondeur. levels/RegularLevel.java, build et split, subdivise des salles, relie un graphe et effectue des tirages. | [world.inc](Sources/world.inc), generate et connect, [salles.inc](Sources/salles.inc) et [secret.inc](Sources/secret.inc) construisent une grille 32 × 32. Les étages ordinaires partent de neuf centres. Les arènes et le temple ont des règles dédiées. | Conserver les plans et les séquences de tirages dans le jeu. Une primitive de grille et un générateur déterministe sont mutualisables. |
| Dungeon.java, saveGame, saveLevel et loadLevel, utilise des Bundle et des fichiers par profondeur. | [world.inc](Sources/world.inc), record4 et archive, conserve 26 fiches de 20 octets à partir de l’offset 280. Les drapeaux et coffres ouverts, les morts, les positions et PV de quatre adversaires et la phase d’attaque sont notamment conservés. [persist.inc](Sources/persist.inc) sépare le point automatique du manuel. | Le format PD68 M5 relève du jeu. L’accès à la carte, le contrôle d’intégrité et les tampons servent à d’autres titres. |
| levels/Level.java, updateFieldOfView, appelle mechanics/ShadowCaster.java. Dungeon.java appelle PathFinder.getStep et getStepBack. | [turn.inc](Sources/turn.inc), sight, parcourt des rayons entiers préparés par [art.py](Sources/art.py). [campaign.inc](Sources/campaign.inc), route5, propage des directions sur la grille. | Deux opérations distinctes. Les règles de visibilité et de franchissement restent configurables. La logique de PathFinder est identifiée par ses appels, sans supposer que le code de sa dépendance est livré. |
| actors/Actor.java, process, ordonnance les acteurs. actors/Char.java, attack, applique les effets du combat. actors/hero/HeroClass.java, initHero, prépare les classes. | [game.rs](Sources/game.rs), attempt, interact, hit et turn, traite les actions. [turn.inc](Sources/turn.inc), monsters, et [faune.inc](Sources/faune.inc) appliquent les comportements. Les emplacements sont bornés et le tour consommé est signalé au moteur. | Le jeu choisit ses coûts, sa progression et ses limites. Une couche générale d’objets Java apporterait peu à ce moteur. |
| actors/mobs/Goo.java, act et attack, combine récupération dans l’eau et coup chargé à portée accrue. | [chapter.inc](Sources/chapter.inc), gooturn, vérifie le terrain, limite la récupération et décompte pump avant de tester portée et visibilité. [guardians.inc](Sources/guardians.inc) traite d’autres phases. | Il s’agit d’une adaptation des règles. Les valeurs de dégâts et le calendrier des attaques peuvent différer de l’original. |
| scenes/GameScene.java, selectCell et selectItem, attend des sélections de cases et d’objets. | [arcade.inc](Sources/arcade.inc), input7, [engine.s](Sources/engine.s), step, et [game.rs](Sources/game.rs), ir68_frame, interprètent le stick, les maintiens, le tampon du sac, le titre et les crédits. | Les événements de boutons sont réutilisables. Les raccourcis et les règles de crédit restent propres au titre. |

**Une graine pour une expédition** est un choix de ce portage. La génération procédurale du jeu Java n’implique pas que sa sauvegarde soit reproductible à partir d’une graine unique. Dans M200, le mot à l’offset 34, les constantes de campagne et une constante par profondeur initialisent le générateur. L’octet 169 conserve la version du plan. La suite xorshift 32 bits de world.inc utilise les décalages 13, 17 et 5. Le combat possède un état distinct. Remplacer cette suite ou déplacer un tirage dans une ancienne version peut reconstruire un autre plan sous les mêmes ennemis. Le [modèle Python](Sources/reference.py), le [contrôle exhaustif](Sources/exhaustif.py) et les [cartes témoins](Cartes/README.md) constituent les références de non-régression.

### Ce que fournit déjà le kit

| Composant examiné | Utilité et limite constatées |
|---|---|
| ir68_2d::sprite::Tile et ir68_3d::tiles::sprite | [atlas.rs](Sources/atlas.rs) les appelle sur l’hôte pour former les mots de tuiles et les données graphiques. [video.inc](Sources/video.inc) pilote la caméra, l’affichage du donjon et le bandeau dans la ROM. L’option --extern du build ne suffit pas à démontrer qu’une fonction Rust est appelée en jeu. |
| ir68_2d::map, sprite et fix | Grid, Camera, Layer, Actor et les utilitaires FIX couvrent une partie de l’affichage. Avant de remplacer publish ou minimap, comparer le nombre d’écritures vidéo, la taille et la cadence sur une scène chargée. La représentation graphique d’une grille ne décide pas par où un ennemi peut passer. |
| ir68_fps::navigation::Routes::explore | Ce planificateur pondéré utilise BinaryHeap et Vec. Le module est exclu de la cible m68k par cfg dans ir68_fps/lib.rs. Il pourrait servir de référence sur PC. Il ne répond pas au besoin d’un parcours en largeur en RAM fixe dans la cartouche. |
| ir68_fps::Sight et ir68_3d::visibility | Sight mémorise jusqu’à 128 indices avec 4 096 marques. Le module 3D traite notamment de profondeur caméra. Le masque de 1 024 cases et le blocage des rayons par le décor demandent une logique différente. |
| ir68_2d::gameplay, réexportations de ir68_fps | combat::roll fournit déjà un tirage sur 16 bits. resume::Code encode 20 symboles de reprise manuelle. survey::Cursor gère le curseur d’un plan. Ces fonctionnalités ne reproduisent ni le générateur 32 bits ni l’enregistrement de 832 octets. |
| ir68_checkpoint et ir68_arcade | Gate et Cursor suivent les balises chronométrées d’une course. Attract, credit et les compteurs d’arcade sont utiles au titre et à la démonstration. La restauration d’une partie et l’effacement en fin de crédit demandent d’autres garanties. |
| pad68, réexporté par ir68_2d::input | Profile::remap, Decoder::decode et Buttons::update traitent déjà profils et entrées. L’éditeur de graine, les diagonales autorisées en combat et refusées pour une écriture et la priorité du crédit nécessitent un contexte de jeu. |
| ir68_audio/ir68_audio.py et ym2610.asm | [fx.py](Sources/fx.py) réutilise encode_pcm et le pilote Z80 pour les 29 bruitages. La préparation des niveaux, l’ordre des sons et le choix des événements appartiennent à Pixel Dungeon. Le pilote accepte les commandes 32 à 60. Son commentaire près de mute_all indique encore 32 à 54, alors que events soustrait 32 puis teste la borne 29, conformément au README du pilote. |

### Ordre de travail recommandé

**1. Sécuriser la compilation et l’emballage avant de généraliser le moteur.** Le cas réduit de lecture volatile est détaillé plus bas. En parallèle, la correction la plus simple du kit est d’accepter un identifiant unique dans console/packneo.py. Le gabarit header.inc ligne 11 et le générateur du conteneur ligne 50 fixent chacun $0729. [pack.py](Sources/pack.py) adapte le premier et réécrit le second à l’offset décimal 40, en petit-boutiste. Le P1 décodé porte $684F à $108 en grand-boutiste. [save.inc](Sources/save.inc), card3, utilise également $684F pour le BIOS. L’identifiant historique doit rester stable pour les cartes existantes.

- Garder la valeur historique comme valeur par défaut du kit, proposer un paramètre sur 16 bits et refuser le désaccord P1/conteneur. Reprendre le principe de [audit194.py](Sources/audit194.py), qui contrôle aussi les tailles et les vecteurs. Tester les trois variantes, un identifiant divergent, une taille erronée et un ancien projet sans option.
- Remplacer les substitutions de texte dans startup.s par des points d’entrée optionnels pour l’initialisation et les traitements avant et après la trame Rust. M200 appelle $30000, $30004 et $30008. Une table structurée des réglages MVS éviterait de rechercher une réserve de 48 octets par son orthographe. Minimiser les changements de format pour les autres utilisateurs du kit.

**2. Extraire un service de carte Neo Geo.** C’est la bibliothèque la plus intéressante pour un second jeu AES/MVS. Aucun équivalent au protocole complet de save.inc et persist.inc n’a été identifié dans les modules examinés. La première version devrait viser la carte 2 Kio et le bus 8 bits effectivement testés, avec des tampons fournis par le jeu. Prévoir des opérations séparées de détection, contrôle, lecture, écriture et relecture. Distinguer absence, protection, manque d’espace, chaîne incorrecte et données rejetées par le jeu.

La charge PD68 de 832 octets utilise 13 blocs de 64 octets sur 27. Elle laisse 14 blocs sur une carte initialement vide. Une carte partagée peut manquer de place pour le remplacement. Le contrôle des tables d’allocation et de leurs sommes, des chaînes et du répertoire peut être commun. Le CRC des données PD68, sa plage exclue aux octets 56 à 59, les versions compatibles et la validation du personnage restent du ressort du format de partie. L’API doit permettre une validation dans un tampon séparé avant de remplacer la partie active. La présence d’une carte ne doit jamais conditionner la sauvegarde en RAM. M200 réserve quatre blocs de 832 octets, soit 3 328 octets utiles pour la partie, le point manuel, la relecture et le point automatique. La relecture ne garantit pas la récupération après coupure de courant.

**Essais à porter.** Réutiliser [partage195.py](Sources/partage195.py), [espace196.py](Sources/espace196.py) et [catalogue199.py](Sources/catalogue199.py) sur des copies jetables. Contrôler aussi les octets étrangers à la partie. Ajouter des essais matériels sur cartes de test avant d’étendre le contrat à d’autres capacités.

**3. Proposer des outils de grille sans allocation dynamique.** Commencer par un champ de directions à quatre voisins et coûts uniformes. L’appelant fournit la grille, la règle de franchissement, le but, le tampon de sortie et la file. Fixer l’ordre de visite des voisins, les valeurs pour le but et les cases inaccessibles et les règles de bord. M200 suppose une bordure fermée et teste haut, bas, gauche, droite. Un composant général doit contrôler les bords ou vérifier ce prérequis.

Pour 32 × 32, route5 utilise 1 024 octets par champ et une file réutilisable de 1 024 mots. La remontée en défi peut conserver deux champs en même temps, soit 4 096 octets avec la file. Ce coût est distinct de la sauvegarde. Comparer les distances pas à pas avec [appel191.py](Sources/appel191.py), puis couvrir les impasses, les égalités, les cartes déconnectées et les changements de porte. Séparer le calcul de visibilité et le tester derrière un coin, dans une porte et au rayon maximal. Le jeu reste maître des murs opaques, des secrets et des effets de torche. Introduire le générateur 32 bits uniquement avec des vecteurs de référence qui figent l’ordre des tirages.

**4. Améliorer les entrées et les outils de son à faible coût.** Ajouter à pad68 une aide facultative pour appui bref, maintien, répétition et annulation. Vérifier [frein193.py](Sources/frein193.py), [choix198.py](Sources/choix198.py) et les scénarios d’ouverture du sac avant de déplacer le tampon du sac. Côté son, corriger le commentaire du pilote et centraliser dans l’outil d’encodage la borne de 29 commandes, l’alignement à 256 octets et les bornes inclusives de chaque échantillon à partir de $740 dans M1. Tester 29 entrées valides et le rejet d’une trentième. Les besoins actuels tiennent dans le pilote.

### English overview

The original Java game generates floors and writes level bundles. M200 uses one seed, a layout version and 26 records of 20 bytes in an 832-byte save. Room generation, turn costs, boss phases and controller choices belong to this adaptation. The host already uses IR68 tile packing and the audio encoder. The ROM uses the existing Z80 driver. The FPS route planner uses dynamic allocation on the host and is excluded on m68k. The checkpoint library tracks racing gates and the FPS resume code is a manual password.

Fix volatile-load diagnostics and make the cartridge ID a single build parameter first. The game already aligns the container, P1 and card ID to $684F. The most useful shared library would handle Neo Geo memory cards with caller-owned buffers and a separate validation step. Keep the RAM fallback independent. Next, add fixed-memory direction fields and visibility helpers, then optional input timing and sample-table checks. Keep game rules and save compatibility in the project. These are recommendations based on the workshop version of IR68. See the update above for the separate IR68 changes.


## Compilateur du kit initial · Une lecture volatile trop large

**Priorité haute pour la chaîne 68000.** Le profil de compilation de M200 peut encore produire une lecture de 32 bits pour un accès volatile Rust de 16 bits, même avec `--word-guards`. Le défaut a été reproduit sur un cas réduit. Aucune différence de code objet entre les deux réglages n’a été observée sur le jeu M200 lui-même. Les essais ne justifient donc pas de remplacer les ROM qualifiées.

### Expérience reproductible

Dans l’environnement Linux de [reconstruction](Reconstruction.md), lancer `bash probe-ir68.sh` à la racine. Le [script de diagnostic](probe-ir68.sh) reprend les commandes de [build.sh](Sources/build.sh) jusqu’à la compilation de l’objet et les exécute dans un répertoire temporaire indiqué au démarrage. Il produit les fichiers LLVM, les objets et leur désassemblage. Il ne lance ni Geolith ni l’emballage de la cartouche. La fin du script signifie que l’expérience est terminée. Lire les avertissements et les fichiers object.txt pour interpréter le résultat.

Chaque sonde utilise l’adresse de la graine de [game.rs](Sources/game.rs), soit `g(8)` en $100220. Le mot suivant `g(9)` porte le message. Les sondes isolent les opérations sans lancer le jeu.

| Entrée | Sans option | Avec `--word-guards` |
|---|---|---|
| M200 inchangé | Même objet | Même objet |
| Lecture volatile u16, conversion u32 et décalage de 16 bits à gauche | MOVE.L | MOVE.W |
| Deux lectures volatiles u16 de la même adresse, seconde placée dans la moitié haute du résultat | MOVE.W puis MOVE.L | MOVE.W puis MOVE.L |

La première sonde donne, à l’offset 2 de seed32, les mots machine `2039 0010 0220` sans protection et `3039 0010 0220` avec protection. La seconde sonde calcule `(b << 16) | a` après extension à 32 bits. Les deux opérations de lecture apparaissent dans le fichier .ll sous la forme `load volatile i16`. À l’offset $1C de double, l’objet protégé contient encore `2039 0010 0220` juste avant le décalage. Sur le 68000 big-endian, si les mots restent à $1234 et $ABCD, on attend $12341234 et cette séquence donne $ABCD1234. Cet exemple est déduit du désassemblage. Aucun des deux programmes réduits n’a été exécuté sur une console.

### Cause et correction proposée

Dans la copie `tmp/phare17-r31/commun/port/ir68_codegen` du kit, `compiler.py::optimize` appelle `width68.py::word_shift` et `logical68.py::logical` avec cette option. Le premier filtre vérifie qu’il existe une seule lecture à l’adresse dans le corps LLVM. Il renonce donc à la correction lorsque la même adresse est lue deux fois. L’élargissement est déjà observable en sortie de génération 68000 sans cette correction. Activer systématiquement le drapeau ne suffirait pas.

1. Signaler les accès volatils dont la largeur ne peut être justifiée, avec la fonction, l’adresse et l’instruction. Pour le profil concerné, faire échouer le contrôle d’intégration sur les deux sondes si l’accès de 32 bits réapparaît.
2. Relier le chargement à son utilisation et au décalage dans le bloc, en validant les définitions de registres. Conserver les accès u32 légitimes et les fonctions qui lisent plusieurs largeurs à la même adresse. Une substitution globale de MOVE.L casserait ces cas.
3. Vérifier les lectures successives avec deux valeurs différentes, les accès indirects et les chemins conditionnels. Ajouter une sonde témoin u32, puis recompiler les autres projets et rejouer les contrôles AES et MVS avant toute mise à jour du kit commun.

La vérification locale de build.sh recherche une lecture longue absolue à $100220 dans assemble.s. Elle ne couvre pas une adresse calculée dans un registre. Le rapport ir68demo.ccr.json de M200 signale six sites de branchement CCR et quatre entrées address_words. Ces compteurs concernent les autres passes de la chaîne. Ils ne mesurent pas les corrections du filtre word_shift.

### Empreintes de l’expérience

- Objet M200, avec et sans option, SHA-256 `01c75541d4563680a025a91e80a9385c60f9319c8c49102601d9d46318db8ec5`.
- Objet double dans les deux configurations, SHA-256 `2a94d99c850fd8c88b94a80fb299239766a05308e88ac2798e87dce0b6465e4a`.
- width68.py, SHA-256 `772e66ff6254b050d6dedc0457c2dbed25f041f302278962d8ed4940eea6bfa3`.
- logical68.py, SHA-256 `83c770d622091685d71a1bfc9e261034469b2d149fc2a24256b9f73823ab6f74`.

### English compiler findings

The [reproducer](probe-ir68.sh) compares M200 and two small Rust programs with and without `--word-guards`. Both game objects match. The option fixes one absolute volatile 16-bit read shifted left by 16. With two reads of the same address the second read is still 32 bits wide in the disassembled object. This can mix the adjacent word into the result on a big-endian 68000. The width filter deliberately skips ambiguous cases. The separate update adds diagnostics and regression tests for mixed widths. This finding applies to the tested toolchain. The reduced programs were inspected statically. M200 itself was qualified on Geolith.
