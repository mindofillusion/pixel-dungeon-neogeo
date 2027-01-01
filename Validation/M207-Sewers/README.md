# M207-Sewers · Geolith · 1ᵉʳ janvier 2027

[Guide français](../../Sewers.md) · [English guide](../../Sewers.en.md) · [English results](#english-results) · [Procédure](../../GEOLITH.md) · [Architecture](../../tools/parity/SewerCampaign.md)

**Périmètre local.** Toutes les mesures de cette page viennent de Debian 13 sous WSL sur le poste de développement. Aucun essai de cette préversion sur le SER5 ou sur Neo Geo physique. Les résultats [M207-Campaign](../M207-Campaign/README.md) concernent la ROM précédente. Le banc public construit Geolith et utilise les BIOS fournis localement. Aucun BIOS, contenu de carte personnelle ou cœur privé n’est distribué.

## Ce qui a été construit

[La reconstruction depuis les sources](source-build.txt) a utilisé le jeu à la révision [eaf9754](https://github.com/mindofillusion/pixel-dungeon-neogeo/commit/eaf9754bf17609c7826a916fec4290fe412c2860) et un clone complet du dépôt public IR68. Le script sélectionne les révisions historiques des bibliothèques et du bootstrap. Les trois ROM M206 ont retrouvé leurs empreintes. En donnant ce répertoire à `M206_ROMS`, les deux nouvelles ROM obtenues sont identiques octet pour octet à celles construites à partir de la M206 téléchargée. [Instructions de compilation](../../BUILD.md).

| Fichier | SHA-256 |
|---|---|
| [Jeu, 3 411 968 octets](ROM-SHA256.txt) | `f13856b6cb6ceb4d7418206d38cceacf10ebf219490b7d1fdb8d670d61f446d9` |
| [Diagnostic, première tranche](matrix.sha256) | `5d8149c1b376de9fa7b120da3d057f44a657890e51979b8405df8a26c9c91462` |

La version jouable assemble 52 668 octets de programme principal et 10 214 octets dans l’extension. Le diagnostic utilise 52 476 et 10 552 octets respectivement. Les ROM M207-Campaign conservent leurs empreintes. Le [banc court de compatibilité](classic-quick.txt) a aussi été rejoué sans l’option `--nature`.

## Parcours à la manette

Les entrées viennent de la manette 1. Le pilote lit la RAM pour choisir ses déplacements et vérifier les résultats. Les cartes de test sont insérées par le banc. Une reprise à froid démarre un nouveau processus Geolith. Les séries se recouvrent, notamment les campagnes de `--full` et `--survey`. Les additionner donnerait un total trompeur. Les nombres de cas et de démarrages du tableau couvrent les deux BIOS ensemble.

| Série | Cas | Démarrages | Ce qui est vérifié |
|---|---:|---:|---|
| [Cartes et images](cross.txt) | 8 | 20 | Aller-retour 6/7, refus 6/8 par l’ancienne ROM, dix phases des écoulements, pont et bandes avant et après reprise |
| [Cartes 6/7](migration.txt) | 32 | 1 696 | Graines 1 à 16, aller-retour de 832 cartes entre les deux ROM sur les 26 profondeurs |
| [Courte](quick.txt) | 10 | 12 | Anciennes cartes, RAM, chute et accès |
| [Campagne](full.txt) | 28 | 48 | Quatre classes, Amulette et remontée, cartes, chutes, démonstrations |
| [Étendue](survey.txt) | 92 | 112 | Série de campagne et 64 traversées supplémentaires |
| [29ᵉ seuil](boundary.txt) | 16 | 32 | Les huit occurrences et leur reprise sur les deux BIOS |
| [Égouts ciblés](sewer.txt) | 40 | 200 | Vingt graines, quatre sauvegardes puis 160 reprises à froid |
| [Échantillon des égouts](sample.txt) | 2 048 | 10 240 | Une graine par tranche de 64 et par BIOS, soit 8 192 reprises à froid |
| [Jardins](gardens.txt) | 256 | 1 536 | 128 graines, Amulette, surface et 1 280 reprises aux étages 3, 8, 13, 18 et 23 |

Les journaux de parcours indiquent la ROM et une ligne par cas avec le nombre de démarrages, le cumul de trames et la durée locale en secondes. Une écriture simultanée de deux lignes a été observée lors d’une répétition à huit processus. Le banc sérialise désormais l’écriture de chaque ligne. Les durées et l’ordre de fin des parcours dépendent du poste. Une [répétition à dix processus](repeated.txt) a retrouvé pour chaque parcours des modes `--sewer`, `--sample` et `--survey` le même nombre de trames et de démarrages. Pour comparer deux journaux, trier les lignes par cas en ignorant uniquement la durée en secondes.

Les [29 tests unitaires](unit.txt) contrôlent le suivi du code original, la sauvegarde, les deux budgets et le comparateur de terrain. Les [huit panneaux par BIOS](titles.txt) sont vérifiés séparément. Les [captures AES](aes.sha256) viennent de la ROM jouable. La graine 00308 vérifie que les trois écoulements et leurs rides parcourent les dix phases sans avancer d’un tour. Les deux autres trajets vérifient les nombres de tuiles dans le tampon de rendu et la position du héros, avant et après redémarrage.

![Pont à la graine 01865](aes/bridge.png) ![Bandes à la graine 01050](aes/stripes.png)

### Incidents et corrections

- Une version de travail laissait repousser de l’herbe après reprise au troisième étage. La graine 07469 exposait deux cases de pièges désactivés (719 et 751), la 10777 une clé ramassée (945). La 17851 présentait aussi l’écart en 431. [La correction](../../Sources/lieux.inc) vérifie que l’emplacement est libre dans la grille des rôles initiaux avant de faire pousser une touffe. Les deux premières graines sont dans la série ciblée. Les trois figurent dans l’échantillon. Le comportement des anciennes cartes est conservé.
- Lors d’une première campagne sur 13653, le guerrier du pilote a épuisé ses potions et est mort au 19ᵉ étage sur les deux BIOS. La série finale utilise explicitement la chasseuse pour cette graine. Elle termine le parcours et permet de vérifier les cinq cartes. Aucun changement de difficulté ou d’état RAM pour passer cet obstacle. Cette série ne prouve pas qu’une stratégie donnée gagne avec toutes les classes.

## Cartographie et Java

La [matrice](matrix.txt) couvre **65 536 graines × 26 étages par BIOS**, soit 1 703 936 générations par BIOS. Elle mesure le terrain initial. Les campagnes jouées et les reprises de carte sont échantillonnées. Une seconde exécution depuis un clone propre a reproduit la matrice, les comparaisons Java et les budgets à l’octet près. Les deux BIOS donnent les mêmes empreintes par groupe de 64 graines et les mêmes exports des égouts. Les 1 024 empreintes binaires concaténées ont pour SHA-256 `7402d68bcf19c13630ebadb2f226d5a1b8acea5c4a65dca5aec38dbfc357707c`. Le maximum de 76 trames entre observations concerne le diagnostic.

- [Géométrie](reference.txt) · 1 310 720 plans comparés à la référence Java, sur vingt profondeurs par graine. La comparaison normalise les sols franchissables.
- [Décoration](decoration.txt) · 262 144 étages d’égouts sur le jeu de graines commun, 443 673 murs à écoulement et 7 897 572 dalles décorées. Le contrôle réexécute les méthodes Java avec les rôles et les emplacements réservés du portage.
- [Salles intégrées](rooms-live.txt) · 53 348 salles à bandes et 11 113 demandes de pont sur eau. Les 3 504 demandes de pont sur gouffre laissent une salle ordinaire. Les 179 922 emplacements réservés au sein des variantes spéciales sont exclus du contrôle de peinture. Ces nombres comptent les sélections avant exclusion.
- [Projection des six variantes](rooms.txt) · Expérience Java avec dépôts d’objets simulés. Les fréquences de cette expérience diffèrent de celles du sous-ensemble intégré.
- [Changements de terrain](terrain-delta.txt) · Comparaison des grilles initiales avec la campagne publiée, avant normalisation. Aux étages 1 à 4, seuls sol, herbe et eau changent. Après Goo, seuls les retraits de touffes sur les huit positions du jardin sont admis, aux étages 8, 13, 18 et 23. Le comparateur vérifie aussi les empreintes des deux versions. Sur les 1 703 936 terrains, 351 952 présentent au moins une différence de collision. Les 8 669 440 cases modifiées passent exclusivement entre les codes de sol, d’herbe ou d’eau. Les autres terrains et les emplacements des escaliers sont inchangés.

## Sauvegarde

Les [portes](doors.txt) totalisent 16 939 062 seuils. En remplissant toutes les paires possibles des 28 premières portes de chaque étage, le pic cumulé est de 86 octets de préfixes à la graine 14789. Les bits du 29ᵉ seuil restent dans les fiches d’étage. Une enveloppe de 89 octets, huit octets d’index et deux de ralentissement laisserait 57 octets.

Le [modèle par touffe](grass.txt) mesure 2 453 428 touffes initiales sur les quatre étages cumulés de toutes les graines. Le maximum est **125 sur 23038**, réparti en 83, 4, 9 et 29. Quatorze graines dépassent les 112 bits de réserve. Le modèle à 133 bits sans compression des portes couvre les 65 536 graines et conserve les indicateurs des étages suivants. La marge au pire cas est de huit bits. Les 786 432 restitutions d’étage du modèle hôte simulent trois motifs de coupe. Les largeurs dépendent du générateur étudié. Tout autre peintre impose de les recalculer.

**La ROM conserve la coupe par zone.** Ces [deux études de stockage](../../tools/parity/DoorStorage.md) ne modifient ni le codec 6/8 de 832 octets, ni la carte. Elles ne couvrent pas les états de feu, les nouvelles plantes, les butins supplémentaires ou la durée des effets.

## English results

Local Geolith on Debian 13 under WSL, with both AES and MVS BIOS files. No SER5 or physical console run for this preview. A public IR68 checkout rebuilt all three M206 images. The playable and diagnostic M207-Sewers ROMs matched the builds using the published M206 base byte for byte.

Generation covered all 65,536 seeds and 26 depths per BIOS. The Java geometry comparison covers twenty generated floors per seed. The sewer checks cover 262,144 floors and the two integrated room variants. They rely on the port’s actor and item reservations. The six-variant projection is a separate host experiment.

The controller suites overlap. At all 26 depths, 832 version 6/7 saves made the round trip from M207-Campaign to M207-Sewers and back across both BIOS variants. The sewer sample alone covers 2,048 routes with 8,192 cold loads. An earlier build regenerated grass on spent traps and collected key positions. The fixed version protects those cells in all five gardens. The garden suite covers 256 complete runs with 1,280 cold loads. For seed 13653 the warrior died on floor 19 in a preliminary run. The final route takes the huntress through all five gardens.

The card still uses 832 bytes with group cuts and 14 zero bytes reserved. The host model peaked at 125 individual cuts on seed 23038. Fourteen seeds exceed the 112 spare bits. A proposed 133-bit allocation fits this generator without door compression. No new per-cell save format is enabled in the game.
