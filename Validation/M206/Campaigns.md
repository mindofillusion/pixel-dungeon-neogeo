# Campagnes comparées sous Geolith · Matched campaigns

[Qualification M206](README.md) · [Guide](../../Jouer.md) · [English summary](#english-summary) · [Player guide](../../Playing.md)

## Ce que mesure le test

Le même pilote parcourt les 26 étages, affronte les cinq gardiens, prend l’Amulette et tente de regagner la surface. Les commandes sont celles du port 1. Le pilote lit l’état émulé pour se diriger et contrôler les événements. Ses décisions sont déterministes, y compris les achats et les soins. Il n’explore pas toutes les tactiques possibles.

Le [panel](../../tools/geolith/survey.py) croise 16 graines fixes avec le guerrier (0), le mage (1), le voleur (2), la chasseuse (3) et les deux difficultés. Les BIOS alternent, avec 64 campagnes AES et 64 MVS par série. Chaque indice conserve les mêmes graine, classe, difficulté et BIOS. Les plans et combats peuvent évoluer entre versions. Ces résultats ne donnent pas la probabilité de victoire d’un joueur.

| ROM et pilote | Normal | Difficile | Ensemble | Exécution |
|---|---:|---:|---:|---|
| [M201, direct](M201.tsv) | 64/64 | 64/64 | 128/128 | SER5 |
| [M206, direct](M206.tsv) | 64/64 | 58/64 | 122/128 | SER5 et poste de compilation |
| [M206, fouille](careful.tsv) | 64/64 | 57/64 | 121/128 | Poste de compilation |
| [M206, plaque](plate.tsv) | 64/64 | 64/64 | 128/128 | Poste de compilation |

Les 128 relevés M206 directs du SER5 correspondent aux relevés locaux. En normal, les deux versions terminent chaque trajet direct. En difficile, le pilote perd six parties supplémentaires en M206, dont quatre à l’étage 20. Sur les 58 trajets difficiles réussis dans les deux versions, il reste au total 407 potions en M201 contre 194 en M206 à la dernière entrée de l’étage 1, soit environ 7,0 contre 3,3 par campagne. Les six décès sont exclus de ce calcul. Les achats et les trouvailles influencent aussi le stock final.

Le trajet **direct** ouvre des coffres, achète des potions et conserve l’armure de départ. La **fouille** ajoute deux appuis sur D près de l’entrée de chaque étage ordinaire, sauf aux étages 1 et 21. Elle change aussi le temps disponible pour les monstres. La variante **plaque** reprend le trajet direct et change uniquement la décision d’équipement à l’étage 2. Les conséquences de ce choix peuvent ensuite modifier les soins, les tours et les jets.

## Les onze cas à rejouer en difficile

Les deux premières stratégies M206 réussissent toutes les deux dans 117 cas sur 128. La fouille permet quatre retours supplémentaires et échoue dans cinq cas où le trajet direct réussissait. Dans deux cas, ni l’une ni l’autre n’aboutit. Les valeurs numériques donnent l’étage du décès vérifié dans l’état du jeu.

| Indice | Graine | Classe | Direct | Fouille | Plaque |
|---:|---:|---|---:|---:|---:|
| 1 | 1 | Guerrier | 20 | Surface | Surface |
| 7 | 1 | Chasseuse | 20 | 20 | Surface |
| 23 | 65535 | Chasseuse | 20 | Surface | Surface |
| 53 | 2 | Voleur | Surface | 20 | Surface |
| 57 | 3 | Guerrier | 24 | Surface | Surface |
| 61 | 3 | Voleur | 20 | Surface | Surface |
| 63 | 3 | Chasseuse | 25 | 20 | Surface |
| 79 | 8191 | Chasseuse | Surface | 25 | Surface |
| 87 | 16384 | Chasseuse | Surface | 20 | Surface |
| 97 | 32768 | Guerrier | Surface | 20 | Surface |
| 103 | 32768 | Chasseuse | Surface | 20 | Surface |

Sur le SER5, les 11 contre-essais de [fouille](careful-ser5.tsv) et les 11 de [plaque](plate-ser5.tsv) reproduisent les lignes locales, images émulées comprises. La sélection cible les échecs connus. Elle ne constitue pas un second échantillon indépendant. Le prochain contrôle d’équilibrage doit isoler le combat de l’étage 20 et comparer les armures intermédiaires. Le panel seul ne justifie pas un changement de difficulté.

**Pour essayer à la manette**, choisir la Chasseuse en difficile, graine 1 ou 3. Ouvrir les deux coffres ordinaires de l’étage 2. Depuis l’armure de départ, presser **B, C, droite, C, gauche**. Vérifier la mention **PLAQUE**, puis presser **A**. L’équipement consomme un tour. Les captures montrent la sélection juste avant validation.

| Graine 1 · AES | Graine 3 · MVS |
|---|---|
| ![Plaque, graine 1](aes-s1-j3-h1-plate.png) | ![Plaque, graine 3](mvs-s3-j3-h1-plate.png) |

## Reproduire / Reproduce

Utiliser un répertoire neuf et les variables B, P et T du [protocole](../../tools/parity/README.md). Les BIOS sont à fournir. `survey.py` finit avec le code 1 si un parcours échoue. Examiner les journaux avant de classer les résultats. Un code 1 isolé ne démontre pas un décès. Le programme [outcomes.py](../../tools/geolith/outcomes.py) vérifie les indices, l’empreinte au démarrage et les marqueurs de fin ou l’état de mort. Une ligne `review` exige une enquête. Ne pas réutiliser un dossier interrompu.

```bash
run_panel() {
    local name=$1 rom=$2
    shift 2
    python3 -B tools/geolith/survey.py "$P/input" "$HOME/bios" "$rom" "$T/$name" "$@" || {
        local rc=$?
        if [ "$rc" -ne 1 ]; then return "$rc"; fi
    }
    python3 -B tools/geolith/outcomes.py "$T/$name.tsv" "$T/$name" &&
    cmp "$T/$name.tsv" "Validation/M206/$name.tsv"
}
rom="$P/input/Pixel-Dungeon-M206.neo"
run_panel M201 "$B/rom/Pixel-Dungeon-M201.neo"
run_panel M206 "$rom"
run_panel careful "$rom" --careful
run_panel plate "$rom" --plate
```

Pour isoler l’indice 7, ajouter `--start 7 --stop 8` à la commande de collecte et `--indices 7` au classement, puis comparer uniquement cette ligne. Pour exécuter des tranches, fournir tous leurs dossiers au même classement, sans doublons. Les TSV retirent la durée murale. Les champs phase, étage, PV, or, potions et images décrivent **la dernière entrée d’étage enregistrée**. Seule la colonne finale indique le résultat du parcours.

## Contrôle avec une armure intermédiaire

Après publication, les onze cas difficiles sélectionnés ont été rejoués avec le cuir au lieu de la plaque sur la même ROM M206. [Résultats du SER5](leather-ser5.tsv). En partant du tissu, la séquence est **B, C, droite, C, droite, A** au deuxième étage après les deux coffres. Le pilote vérifie la sélection du cuir avant de valider, puis l’équipement effectif en mémoire. Il dépense le même tour d’équipement qu’avec la plaque.

| Variante | Surfaces sur les onze cas | Décès |
|---|---:|---|
| Armure de départ | 5 | 4 au 20, 1 au 24, 1 au 25 |
| Cuir | 2 | 1 au 19, 7 au 20, 1 au 25 |
| Plaque | 11 | Aucun |

Le cuir ramène les indices 53 et 97 à la surface. Les onze lignes correspondent au second poste. L’ajout de l’option cuir a aussi été vérifié en rejouant les onze cas avec la plaque sur le poste de compilation. Les relevés précédents restent identiques. Les cas ont été choisis **parce qu’au moins une des deux premières stratégies avait échoué**. Ils ne permettent pas de classer les armures sur l’ensemble du jeu. Avant de modifier une valeur, il reste à comparer les pertes au contact, les dards et les ressources disponibles à l’entrée du combat du 20. Un tour d’équipement et des combats différents modifient aussi la suite des événements.

### Rejouer le sous-ensemble avec le cuir

Les outils de cette section sont dans la branche principale après le tag M206. Ils utilisent la ROM publiée sans modification. Avec les variables ci-dessus et les onze indices dans le même ordre, exécuter ce bloc dans un répertoire T neuf.

```bash
indices=(1 7 23 53 57 61 63 79 87 97 103)
dirs=()
for i in "${indices[@]}"; do
    dest="$T/leather-$i"
    dirs+=("$dest")
    python3 -B tools/geolith/survey.py "$P/input" "$HOME/bios" \
      "$P/input/Pixel-Dungeon-M206.neo" "$dest" --leather --start "$i" --stop "$((i+1))" ||
      { rc=$?; if [ "$rc" -ne 1 ]; then exit "$rc"; fi; }
done
python3 -B tools/geolith/outcomes.py "$T/leather.tsv" "${dirs[@]}" --indices "${indices[@]}" &&
cmp "$T/leather.tsv" Validation/M206/leather-ser5.tsv
```

## English summary

On SER5, M201 cleared all 128 direct campaigns. M206 cleared all 64 normal and 58 of 64 hard campaigns. Four losses occurred on floor 20. Across the 58 shared hard successes the pilot returned to floor 1 with 7.0 potions on average in M201 and 3.3 in M206. The M206 direct panel matched the local run. Two local variants searched twice near ordinary floor entrances (except 1 and 21) or equipped plate on floor 2. The table above lists all eleven hard cases where either the direct or search strategy died. Numbers are death floors. SER5 reproduced all 22 selected search and plate reruns. This fixed automated sample cannot predict human win rates.

A post-release check on the same ROM compared leather and plate on those eleven selected hard cases. Leather finished two, starting armor five and plate all eleven. Both equipment variants spend one turn changing armor. These selected runs cannot establish the best equipment for the full game. The post-tag tools on main include the `--leather` option. Use the command block above with a fresh T.

Try Huntress, hard, seed 1 or 3. Open both regular floor 2 chests. From starting armor press **B, C, right, C, left**, check **PLATE** and confirm with **A**. Equipping takes one turn.

Use a fresh output directory and B, P, T from the [setup](../../tools/parity/README.md). Supply your own BIOS files. A survey with deaths exits 1. Inspect the logs and classify the full set with `outcomes.py`. For a single case use `--start 7 --stop 8` when collecting and `--indices 7` when classifying. A `review` row requires investigation. TSV fields before the outcome reflect the last floor entry, including HP and frame count. Wall time is omitted.
