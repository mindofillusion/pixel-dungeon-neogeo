# M202 · Comparaisons Watabou et 68000 / Watabou and 68000 checks

[Retour au suivi des sources](../../UPSTREAM.md) · [Geolith](../../GEOLITH.md)

[M207-Sewers · Des salles Java aux tuiles Neo Geo / From Java rooms to Neo Geo tiles](SewerCampaign.md)

[M207 · Campagne / Campaign](Campaign.md) · [Égouts / Sewers](Sewers.md) · [Pièges / Traps](Traps.md) · [Stockage / Save design](DoorStorage.md)

[M207 · Connexions, plans, accès et parcours / Routes, floor plans, access and exploration](Network.md)

[Prototype M207 · Graphe des salles / Room partition and adjacency](Rooms.md)

Les commandes suivantes utilisent le dossier temporaire B indiqué par la construction M201 et le dossier P annoncé par le banc Geolith. Exécuter depuis la racine du dépôt, sous Debian 13 amd64. La vérification Java demande en plus un JDK 21 et l’archive exacte de Watabou (ca458a2, SHA-256 indiqué dans UPSTREAM.md). Les traces de référence sont déjà incluses pour vérifier le 68000 sans JDK. La ROM de diagnostic est temporaire. Ne jamais la distribuer comme version jouable.

Use the temporary build directory B from the M201 build and the prepared bench directory P printed by the scripts below. Run from the repository root on Debian 13 amd64. Only the Java step needs JDK 21 and the exact reviewed Watabou ZIP. The committed traces allow 68000 checks without Java. The diagnostic cartridge is disposable and cannot be played.

```bash
python3 -B tools/test_upstream.py
python3 -B tools/oracle.py /path/to/pixel-dungeon-master.zip
bash rebuild-public.sh ../ir68 m201
bash test-geolith.sh --prepare
B=/tmp/pd-m201.REPLACE
P=/tmp/m206.REPLACE
T=$(mktemp -d)
python3 -B tools/parity/check.py build "$B/sdk/vasmm68k_mot" \
  "$B/rom/Pixel-Dungeon-M201.neo" "$T/diag.neo"
for system in aes mvs; do
  python3 -B tools/parity/check.py run "$system" "$T/diag.neo" "$HOME/bios" "$P/input/bench.so"
done
```

## Étendue des contrôles

[oracle.py](../oracle.py) vérifie une empreinte indépendante du manifeste avant d’insérer les méthodes dans [Oracle.java.in](../Oracle.java.in). Aucun code du prochain ZIP à examiner n’est exécuté automatiquement. Les dépendances Android et le hasard sont remplacés par des entrées contrôlées. La commande avec `--print` affiche les valeurs sans écraser [la référence](../watabou.tsv).

Le diagnostic assemble [rules202.inc](../../Sources/rules202.inc) et [fixture.s](fixture.s) et redirige l’entrée de mise à jour dans une copie de la ROM campagne M201. Chaque image exécute un cas sur le 68000. Le contrôleur ne fournit que les entrées dans la ROM et compare en lecture seule la RAM à la référence. Le programme commercialisable ne contient ni test ni référence. Ces succès qualifient les routines et leur environnement précis. Ils ne prouvent pas que la campagne emploie déjà toutes ces règles.

| Cas | Nombre | Limite de la comparaison |
|---|---:|---|
| Hero.maxExp | 25 | Seuils des niveaux 1 à 25 |
| RegularLevel.nTraps | 26 | Neuf salles, borne basse imposée, aucune mesure de fréquence |
| PoisonTrap.trigger et Poison.act | 26 | Résistance neutre, cible vivante, suite complète des dégâts. Trois particules dans la référence Java, visuel vérifié séparément par regression201 |
| Actor et Char | 4 | Pas, repas de trois unités, report, vitesse et lenteur. Délais Q8.8. Aucun test de départage des acteurs ici |
| Char.hit | 128 | 8 × 8 couples de tirages imposés, attaque 10, défense 5, magique ou physique |
| Ballistica.cast | 1 344 | 224 destinations depuis le centre, six configurations. Case d’impact et trace complète, y compris cible répétée, obstacle, occlusion, occupant, prolongement magique et case évitable |
| Armor.DR | 40 | Cinq rangs, quatre grades et présence ou absence de glyphe |
| Total | 1 593 | Par BIOS |

## Scope

The runner verifies an independent SHA-256 pin before compiling the selected methods with deterministic substitutes for Android and randomness. No unreviewed archive is executed. Use `--print` to inspect rather than update the reference. The diagnostic ROM redirects the engine step in a copy of the M201 campaign and runs one input vector per frame. The host reads RAM to compare outputs. This verifies isolated rules, not their integration into gameplay. The 1,593 cases per BIOS cover 40 armor values, 25 XP thresholds, 26 minimum trap counts, 26 unresisted poison sequences, four clock cases, 128 opposed rolls and 1,344 projectile traces.

## Vérification du compilateur / Compiler diagnostic

[IR68 #13](https://github.com/mindofillusion/ir68/pull/13) · [bits.py](bits.py) charge une fonction Rust de 36 octets dans une copie de travail. Fournir dans D les deux fichiers produits par la procédure [BTST-SER5.md](https://github.com/mindofillusion/ir68/blob/2afa9ae395806d02c923da52e9f9f83ea5fe561a/neogeo/BTST-SER5.md) du dépôt IR68 avec le profil de scène 2D. Chaque appel présente deux mots complémentaires à la routine. Le premier contient le masque à lire. Le témoin doit échouer à chacune des 1 048 576 comparaisons et la variante corrigée doit toutes les réussir.

Use the IR68 [BTST-SER5.md](https://github.com/mindofillusion/ir68/blob/2afa9ae395806d02c923da52e9f9f83ea5fe561a/neogeo/BTST-SER5.md) instructions to produce control.bin and guarded.bin in D. The 2D scene profile matters. The unguarded control reads the deliberately inverted neighbor word. The corrected probe must pass all 65,536 masks × 16 positions on each BIOS. These temporary diagnostics are independent of the three playable ROMs.

```bash
for variant in control guarded; do
  python3 -B tools/parity/bits.py build "$B/sdk/vasmm68k_mot" \
    "$B/rom/Pixel-Dungeon-M201.neo" "$D/$variant.bin" "$T/$variant.neo"
  for system in aes mvs; do
    python3 -B tools/parity/bits.py run "$system" "$T/$variant.neo" \
      "$HOME/bios" "$P/input/bench.so" "$variant"
  done
done
```

## Campagnes appariées / Matched campaigns

[Résultats et variantes de stratégie / Results and alternate strategies](../../Validation/M206/Campaigns.md)

```bash
python3 -B tools/geolith/survey.py "$P/input" "$HOME/bios" \
  "$B/rom/Pixel-Dungeon-M201.neo" "$T/panel201"
python3 -B tools/geolith/survey.py "$P/input" "$HOME/bios" \
  "$P/input/Pixel-Dungeon-M206.neo" "$T/panel206"
```

Le panel déterministe croise 16 graines, quatre classes et deux difficultés. Les BIOS alternent, avec 64 cas de chaque type. `--start 0 --stop 4` sélectionne les indices 0 à 3. La dernière observation est l’entrée de l’étage indiqué, pas le bilan de victoire. Les 52 observations incluent le sanctuaire et la reprise au 26. Les journaux détaillent l’or, les soins et les PV. Un échec du pilote, dont la stratégie est fixe, doit être examiné avant toute conclusion sur la difficulté.

The fixed panel crosses 16 seeds, four classes and two difficulty levels. BIOS selection alternates. The start index is inclusive, stop exclusive. The TSV records the last floor entry, not the victory screen. A complete run logs 52 observations including the temple and start of the return on floor 26. Inspect individual logs before attributing a failed route to game balance.
