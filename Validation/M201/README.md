# M201 · Pixel Dungeon Neo Geo

[ROM et sommes de contrôle](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M201) · [Guide](../../Jouer.md) · [English summary](#english-summary) · [Reproduire](../../GEOLITH.md) · [Version précédente](../Geolith-public.md)

**288 scénarios réussis sur 288 sur le SER5**, le 31 décembre 2026 de 15 h 13 min 04 s à 15 h 42 min 03 s UTC. Durée de la suite séquentielle hors préparation et audit final, 28 min 59 s. M201 reste candidate à la version 1.0.

## Ce qui change

| Situation | Résultat dans Geolith |
| --- | --- |
| [Eau](aes-m201-sewers-water.png) ou [sol ordinaire](aes-m201-sewers-floor.png) | Le message de serrure apparaissait par défaut après expiration du dernier message. Il est désormais réservé à la case 37, celle du [vrai coffre verrouillé](aes-fer1-serrure.png). |
| [Salle du rat](aes-m201-legacy-poison.png) | Avec la graine 1 dans M200, après la mort du rat, marcher sur la case 494 juste à droite du coffre 493 déclenche le poison. Les PV mesurés passent de 26 à 25, 24, 23 puis 22 en quatre déplacements. Le texte du coffre masquait la cause. Sur le même trajet en partie neuve M201, les PV restent à 26. C’est une reproduction compatible avec le signalement. La capture seule ne permet pas de reconstituer la partie du joueur. |
| [Poison](aes-m201-sewers-effect.png) et [dalle déclenchée](aes-m201-sewers-spent.png) | Le premier étage neuf est sans piège comme dans RegularLevel. Les cartes M200 conservent leurs marques. À partir du deuxième étage, trois particules signalent le poison et la plaque inactive apparaît sur le sol après le départ du héros. Le bandeau suit les tours restants et préserve [l’action de rinçage](aes-rincage-berge9.png). |
| [Poing de feu de Yog](aes-m201-yog-effect.png) | Le tir d’ombre va du poing au héros. Le texte indique la source et les 2 PV perdus. [Impact](aes-m201-yog-impact.png). Le tir distant ne déclenche pas la brûlure de contact. |
| [Murs de l’arène](aes-m201-yog-walls.png) | Les colonnes beiges appartiennent au décor d’origine. Elles étaient remplacées par des briques bleues dans la mémoire de la carte. Elles restent maintenant beiges et assombries hors de vue. Les cases inconnues restent noires. |

| Tir d’ombre | Murs mémorisés |
| --- | --- |
| ![Projectile en vol](aes-m201-yog-effect.png) | ![Mur sud de Yog](aes-m201-yog-walls.png) |
| ![Poison dans les égouts](aes-m201-sewers-effect.png) | ![Décompte et dalle inactive](aes-m201-sewers-spent.png) |

## Compatibilité et limites

- Même identifiant 684F et même format PD68 M5. La nouvelle partie neutralise les deux marqueurs de piège du premier étage. Les sauvegardes antérieures ne sont pas converties. Avec une ancienne partie, un piège peut donc encore se déclencher au premier étage. Préserver une copie de la carte avant de changer de ROM.
- Le [suivi de la version Java](../../UPSTREAM.md) distingue les règles reprises et les décisions du port. Les dégâts de poison restent fixes. La portée et la cadence du poing restent celles du port. La résolution du tour n’attend pas la fin de l’animation. Le bandeau indique le dernier effet signalé, sans historique exhaustif des dégâts simultanés.
- Les effets utilisent le sprite 24, huit tuiles supplémentaires et dix octets de RAM de travail hors sauvegarde. Aucun changement de compilateur, de bibliothèque IR68 ou de taille de ROM. Les essais ne couvrent pas la borne, une console physique, le confort sur manette ou le frontal Windows.

## Contrôles sur SER5

| ROM | AES | MVS | Total |
| --- | ---: | ---: | ---: |
| Campagne | 147 | 119 | 266 |
| Finale | 2 | 1 | 3 |
| Arcade | 0 | 19 | 19 |
| **Total** | **149** | **139** | **288** |

La [construction publique](../../BUILD.md) a produit trois ROM de 3 411 968 octets sous Debian 13 x86-64 isolé dans WSL. Une reconstruction indépendante a retrouvé les [trois empreintes](ROM-SHA256.txt). Le cœur public Geolith b165a0d et son frontal C ont été préparés sur le PC. Le SER5 Linux a exécuté les 288 commandes dans un répertoire neuf sous verrou via qualifier.py. Les fichiers d’entrée ont été contrôlés avant les essais. L’audit sur SER5 a vérifié les démarrages, y compris les variantes MVS modifiées en mémoire, et les retours avec les cinq clés et l’Amulette.

Les 281 commandes historiques restent dans le même ordre. Les tests qui dépendent des anciens pièges utilisent des [cartes M200 au tour zéro](../../tools/geolith/legacy/README.md). Les reprises historiques différencient explicitement l’ancien terrain du nouveau. Le contrôle de la torche lit la visibilité pour distinguer les palettes 13, 205 et 103. La série finale suit plusieurs essais de diagnostic qui ont mis au jour des attentes obsolètes et un conflit entre les conseils du sac et le décompte. Les chiffres ci-dessus proviennent d’une seule exécution complète après correction.

Les [six scénarios AES et MVS](../../Sources/regression201.py) supplémentaires observent les entrées, les PV, les états, les messages FIX, les palettes et le déplacement du projectile en mémoire vidéo. Le [septième](../../Sources/coffre.py) vérifie que la vraie serrure reste utilisable au quatrième étage, y compris après une sauvegarde.

- [Bilan des 288 commandes](bilan.txt) et [durée en secondes](timing.tsv). Les 281 premières lignes du bilan reproduisent exactement le [bilan M200](../bilan.txt).
- [816 relevés des 16 parcours](Runs.tsv). Comparaison avec [M200](../Runs.tsv) par scénario, phase, étage, position, PV, or, potions, clés, Amulette et image. 796 lignes sont strictement identiques. Les 20 autres se limitent aux PV du mage en graine 2, mode normal, avec des écarts de −2 à +1 PV. Aucun changement de position, d’image ou des autres champs relevés.
- [Empreintes des 1 853 captures](captures.sha256) et [références d’audit](expected.sha256). Ces empreintes établissent la référence M201. Seule une sélection d’images est publiée et examinée visuellement. Le dossier M200 reste disponible séparément.
- Six tests de l’[outil de comparaison](../../tools/test_upstream.py) réussis sur le PC et le SER5. Le [modèle indépendant](../../Sources/reference.py) a contrôlé la connectivité de 26 624 combinaisons de graine et d’étage sur le PC.

## English summary

**288 of 288 Geolith scenarios passed on SER5 in 28 minutes 59 seconds**, 149 AES and 139 MVS. The 281 existing commands are followed by six new input and display scenarios and one real locked chest check. All 16 full runs reached the surface. Only HP differed in 20 of 816 records from M200, all in one normal mage run with seed 2. The 1,853 PNG hashes form a new version-specific baseline.

Fresh first floors have no traps. Existing saves preserve old pressure plates. Poison splashes, a countdown and spent plates explain delayed damage. The right fist fires a visible shadow shot. Remembered regional walls retain their artwork. Water and ordinary floor tiles no longer show the locked chest prompt.

M201 remains a release candidate. Fixed damage, shot timing and controller-specific HUD behavior are documented in the [upstream guide](../../UPSTREAM.md#english-workflow). The ROMs and emulator were built under Debian on the PC. All emulated gameplay tests ran on SER5. Physical Neo Geo hardware and the Windows frontend still need manual testing. [Play](../../Playing.md) · [Rebuild](../../BUILD.md#english-instructions) · [Run the suite](../../GEOLITH.md#english-instructions).
