# M206 · Qualification sur SER5

[Accueil](../../README.md) · [English summary](#english-summary) · [ROM et empreintes](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M206) · [Écarts avec Watabou](../../Fidelity.md) · [M201](../M201/README.md)

**Préversion de développement du 31 décembre 2026.** Les trois ROM de [la révision 4c7f85b](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/4c7f85b81052ec508606779053031f5fe04212e6) sont reproductibles depuis les sources publiques, avec le compilateur IR68 épinglé à 73d962b. Les [empreintes SHA-256](ROM-SHA256.txt) correspondent à la reconstruction depuis les objets Git dans un environnement Debian 13 amd64 isolé. Les outils supplémentaires et la documentation ne modifient pas les ROM. Conserver une copie de la carte avant de changer de version.

## Vérification depuis GitHub après publication

Le 31 décembre 2026, deux nouveaux clones complets du [jeu au tag M206](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/5c2b646643a60891371d38333e3a814490c526d9) et d’[IR68](https://github.com/mindofillusion/ir68/tree/66bb646bebd8c97d8ccbf876d7a0363a1b8bfe61) ont permis de reconstruire les trois ROM M206 et les trois M201 dans un environnement isolé Debian 13. Le script sélectionne lui-même les révisions d’IR68 épinglées. Les six empreintes sont exactes. Les huit contrôles de suivi amont, les cinq tests du format de sauvegarde et les 1 593 références issues du ZIP Watabou ont été revérifiés sur le poste de compilation.

Le script public de préparation a téléchargé le cœur Geolith et les ROM publiées. Les trois empreintes concordent avec le manifeste du dépôt et le fichier de la distribution. Le nouveau banc a été transféré sur le SER5, où les BIOS ont été fournis séparément.

- De 21 h 51 min 08 s à 22 h 22 min 32 s UTC, les **311 scénarios** ont réussi en 31 min 24 s. Le bilan, le TSV d’étages et le manifeste des 1 884 captures sont identiques octet pour octet à ceux du premier passage M206. Il s’agit d’une répétition des mêmes tests.
- De 22 h 23 min 04 s à 22 h 29 min 01 s UTC, les deux cartouches de diagnostic reconstruites ont reproduit sur chaque BIOS les 1 593 vecteurs et les 131 072 découpages avec leur liste de voisinage. La trace Java complète a été fournie pour la comparaison.
- [Relevé de contrôle après publication](diagnostics/proof206.txt) et [analyse des relances](diagnostics/retry207.log). Le calcul de relance s’exécute en Python sur la trace et son résultat est identique sur le poste de compilation et le SER5. La ROM jouable reste celle du tag.

## Résultats

Le [banc Geolith public](../../GEOLITH.md) utilise les BIOS de l’utilisateur. Le cœur de la qualification est inchangé. Le SHA-256 de la bibliothèque de test employée est `b056f76089ba3760e15ce7113fbd97610b33d1cc560aa248b582023ec6f84b01`. Les contrôles portent sur l’émulation sans écran avec entrées du port 1. Le frontal Windows, une manette physique et le matériel AES et MVS restent à essayer.

| Passage sur le SER5, UTC | AES | MVS | Scénarios réussis | Parcours complets | PNG vérifiés |
|---|---:|---:|---:|---:|---:|
| M201, 16 h 48 min 20 s à 17 h 17 min 11 s | 149 | 139 | 288 / 288 | 16 | 1 853 |
| M206, 18 h 11 min 09 s à 18 h 42 min 36 s | 161 | 150 | 311 / 311 | 16 | 1 884 |

Les 311 scénarios se répartissent entre la campagne libre (158 AES et 130 MVS), la finale (3 AES et 1 MVS) et la borne payante (19 MVS). Les reprises M5 font partie des essais. Un pilote peut mourir hors de cette liste. Voir les [campagnes comparées](Campaigns.md) pour les résultats avec les mêmes graines et des stratégies différentes.

- [Sortie du SER5](SER5.txt), avec les horodatages avant chaque série, l’extrait de fin M201 et la qualification M206. Le chemin temporaire a été retiré.
- [Codes de sortie](bilan.txt), [816 relevés d’étage](Runs.tsv), [empreintes des captures](captures.sha256) et [références des trois fichiers](expected.sha256). Les empreintes de référence ont été calculées sur le poste de compilation avant le passage sur SER5. Le [contrôle final](../../tools/geolith/audit.py) impose le nombre de cas, les ROM réellement démarrées, les cinq clés, l’Amulette et les 16 retours à la surface.
- [Audit de géométrie](Geometry.txt). Sur le poste de compilation, [exhaustif.py](../../Sources/exhaustif.py) vérifie 1 703 936 couples graine et étage dans le modèle Python actuel. Les 1 244 160 passages secrets comprennent 286 945 raccourcis. Le contrôle porte sur l’accessibilité géométrique.
- [Compatibilité des cartes M5 et M6](../../Storage.md). Le support simulé comporte 2 048 octets, dont 13 blocs de 64 utilisés pour la partie. Les copies manuelle et automatique en RAM restent indépendantes de la présence du support.

### Évolution des scénarios

Le [manifeste](../../Sources/scenarios.txt) reprend les 288 parcours de M201. Dans les deux parcours de défi du guerrier (graines 1 et 36 402), le pilote effectue maintenant deux fouilles à l’entrée des étages ordinaires à partir du deuxième. Le panel direct conserve la stratégie antérieure, y compris les morts. Les tests de mêlée tiennent compte des esquives et de l’absorption. Ceux de carte comparent le bloc M6 compact à la RAM décompactée. Les tests de dalles M5 continuent sur des cartes historiques.

| Nouveaux contrôles | Cas | Attendu |
|---|---:|---|
| [storage203](../../Sources/storage203.py) | 4 | RAM avec et sans carte, remplacement, refus malgré un CRC recalculé, relecture M5 |
| [slices204](../../Sources/slices204.py) | 2 | Demi-tours, chauve-souris, moine, reprises manuelle et sur carte |
| [history205](../../Sources/history205.py) | 3 | Journal vide, dégâts du poison et du poing de Yog, consultation sans tour |
| [contact205](../../Sources/contact205.py) | 8 | Les quatre combinaisons touche ou rate du héros et du rat, avant et après reprise |
| [poison206](../../Sources/poison206.py) | 2 | Compteur à deux chiffres, feu et eau, 16 accepté, 17 et valeurs supérieures refusées |
| [endurance206](../../Sources/endurance206.py) | 2 | Mille attentes, même état à chaque tour avec ou sans interruptions |
| [armor206](../../Sources/armor206.py) | 2 | Six combinaisons de dégâts et protection du tissu, aucune perte fictive |

## Essais complémentaires sur SER5

Les contrôles suivants ont leur propre protocole et ne sont pas ajoutés au décompte de 311.

| Essai | Résultat et limites |
|---|---|
| [Aller-retour des cartes](diagnostics/relay206.log) | M201 écrit une carte M5. Dans l’autre BIOS, M206 et M201 exécutent les mêmes gestes et réécrivent les mêmes 2 048 octets. M201 relit la carte M5 produite par M206. Une carte M6 est refusée par M201, sans modification de la carte ni des deux points RAM. Les deux sens AES et MVS sont couverts. |
| [Terrain AES](diagnostics/aes.log) et [MVS](diagnostics/mvs.log) | Graine 1, entrée du deuxième étage. Le journal enregistre cinq pertes successives de 2, 2, 2, 1 et 1 PV et garde le dernier coup du rat. Les images du [guide](../../Jouer.md) proviennent de ces parcours. |
| [Borne payante](diagnostics/paid.log) | Sans carte, vérifier les deux gestes B puis D puis A. Après B maintenu, le journal s’ouvre. Après B court, le joueur confirme la fin de son crédit et les copies en RAM sont effacées. |
| [Règles et compilateur](diagnostics/diag206.log) | 1 593 comparaisons à la référence Java par BIOS. Sur chaque BIOS, le témoin volontairement incorrect lit le mot inversé 1 048 576 fois. Le profil IR68 corrigé passe chaque combinaison de masque et d’indice. |
| [Prototype M207](diagnostics/graph207.log) | Le 68000 produit les mêmes 38 192 136 octets que le banc Java pour 131 072 partitions sur chaque BIOS. [Mesures](diagnostics/partition207.txt), [contraintes d’accès](diagnostics/access207.txt) et [hypothèses du moteur](../../tools/parity/Rooms.md). Ces plans expérimentaux restent hors campagne. |

![Journal du guerrier, exemple de poison](aes-field206-poison.png)
![Poison et brûlure sur support simulé](mvs-poison206-both.png)

### Deux gestes à distinguer sur borne

| B maintenu, puis D et A | B court, puis D, avant confirmation |
|---|---|
| ![Historique sans coût](borne-paid-history.png) | ![Fin du crédit à annuler avec B](borne-paid-exit.png) |

Les [empreintes supplémentaires](extra.sha256) distinguent ces captures de celles de la qualification principale. La cartouche Arcade peut être essayée avec le mode MVS et un crédit. Si le message **FIN DU CREDIT** apparaît, annuler avec **B** pour rester en jeu.

## Budget 68000

[Mesures brutes](diagnostics/metrics.txt) · [Instrumentation facultative](../../tools/geolith/measure.py)

Une copie indépendante du cœur compte les cycles facturés par Musashi aux instructions, les mots écrits dans le registre VRAM et le minimum de SP entre les trois appels de la boucle, du PC $04B6 à $04C8. Ces adresses sont liées au démarrage IR68 testé. Une tranche est un appel à geo_exec touché par cette boucle. Une boucle traversant une frontière touche deux tranches même si elle prend moins d’une image. Les coûts excluent l’attente STOP entre boucles et ne mesurent ni la fréquence réelle du matériel ni la latence de la manette.

Parcours direct, graine 1, guerrier, difficulté normale. Les deux BIOS donnent les mêmes mesures. Les parcours peuvent différer par le nombre de commandes et de combats.

| Par boucle terminée | M201 | M206 avant CRC groupé | M206 diffusée |
|---|---:|---:|---:|
| Nombre de boucles | 21 947 | 23 008 | 23 035 |
| Cycles médians | 17 421 | 18 338 | 18 346 |
| Cycles au 95e centile | 209 892 | 212 309 | 212 301 |
| Cycles au 99e centile | 242 712 | 242 422 | 242 490 |
| Pic de cycles | 474 350 | 572 744 | 500 454 |
| Maximum de tranches touchées | 4 | 5 | 4 |
| Pic de mots VRAM | 1 159 | 1 159 | 1 159 |
| Maximum observé de pile en octets | 100 | 98 | 98 |

La version de travail [68dafa4](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/68dafa42815614f5bf947d9d6e33df7ef3a47a05) précède l’optimisation. Le [CRC](../../Sources/save.inc) consomme maintenant quatre octets à la fois, avec quatre tables générées depuis le même polynôme. Le maximum mesuré baisse de 12,6 % et reste supérieur de 5,5 % à celui de M201. Les relevés d’étages et codes de sortie sont identiques avant et après cette optimisation. Les changements de cadence affectent les phases d’animation dans certaines captures. Les références PNG sont celles de la version finale.

L’assemblage Arcade occupe 51 134 octets sur la limite de 65 536 pour engine.bin. Les 621 messages occupent 49 680 octets par langue. La zone $107000 à $107027 réserve 40 octets, dont 24 pour le journal. Cette observation de pile porte sur un parcours et ne constitue pas une preuve du pire cas.

## Reproduire les essais complémentaires

Voir [la compilation](../../BUILD.md), [le banc public](../../GEOLITH.md) et [les diagnostics](../../tools/parity/README.md). B est le dossier de construction obtenu avec le mode m201 et P le dossier du banc préparé depuis M206. Utiliser des chemins absolus, des fichiers temporaires et les BIOS de l’utilisateur.

```bash
export PD_BIOS="$HOME/bios"
python3 -B tools/geolith/relay.py "$P/input" "$PD_BIOS" \
  "$B/rom/Pixel-Dungeon-M201.neo" "$P/input/Pixel-Dungeon-M206.neo"
T=$(mktemp -d)
cp "$P/input/"*.py "$P/input/bench.so" tools/geolith/{field,paid}.py "$T/"
cp "$P/input/Pixel-Dungeon-M206.neo" "$T/demo.neo"
cp "$P/input/Pixel-Dungeon-M206-Arcade.neo" "$T/arcade.neo"
(cd "$T" && export PD_BENCH="$PWD" && python3 -Bu field.py aes && \
  python3 -Bu field.py mvs && python3 -Bu paid.py mvs arcade ram)
python3 -B tools/geolith/measure.py "$P" "$PD_BIOS" "$P/input/Pixel-Dungeon-M206.neo"
python3 -B Sources/exhaustif.py
```

## English summary

**Development preview, tested on SER5 under headless Geolith.** After publication, fresh public clones reproduced all six M201 and M206 ROMs. The downloaded M206 release passed a second run of all 311 cases in 31 min 24 s with byte-identical result manifests. The [post-release log](diagnostics/proof206.txt) also covers both diagnostic cartridges. The first M206 run took 31 min 27 s. The 16 complete runs, 816 floor records and 1,884 screenshot hashes matched the local reference. The earlier M201 baseline also passed all 288 cases. Hardware, Windows UI and the feel of a physical controller remain unverified.

New campaigns use the 832-byte M6 format. Keep a backup of your card. Loading an M5 campaign preserves the old rules and format. The cross-version test ran in both BIOS directions. M201 rejected M6 and left the card and both RAM slots unchanged. The separate player tests distinguish holding B for the log from tapping B to end a paid session.

The optional profiler observed a worst loop of 500,454 billed cycles on the reference run. That is down 12.6% from the intermediate build but still 5.5% above M201. Peak VRAM traffic was unchanged. These are sample measurements. See [the field survey](Campaigns.md) for automatic player failures and [the scope of the port](../../Fidelity.md#english-summary) for the remaining differences. The room graph experiment runs on a separate diagnostic cartridge.
