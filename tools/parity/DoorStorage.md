# PD68 · Étude de compression des portes de campagne

[Sauvegarde publiée](../../Storage.md) · [Données de l’Atlas](../../Validation/M207/access_budget.txt) · [Étude des égouts](Sewers.md) · [English summary](#english-summary)

**Proposition après M207-Campaign, sans changement de codec.** Le format 6/7 exige toujours 14 octets nuls. La piste privilégiée ci-dessous pourrait porter cette marge à **57 octets au total**, soit 43 de plus, sans dépasser les 832 octets actuels. Ce chiffre est conditionnel. Il dépend d’une borne à confirmer sur les états de la campagne, pas seulement sur les cartes initiales de l’Atlas.

## Partir de la copie existante

Dans [integration207.inc](../../Sources/integration207.inc), `retain207` remet son tampon à zéro, parcourt les seuils dans l’ordre et remplit des paires de bits. La routine recopie sept octets pour chacun des vingt plans générés. Les deux bits du 29ᵉ seuil sont déjà ailleurs, dans le bas du mot de drapeaux de la fiche d’étage. Les drapeaux hauts incluent le sommeil. Les arènes et le temple n’ont pas de fiche de sept octets.

Il est possible de conserver **cette représentation en RAM active**, y compris les 140 octets de l’extension. Le travail de compression n’interviendrait qu’à la production des copies de reprise. Le décodage reconstruirait les 140 octets avant de les confier au moteur. Aucun pointeur de jeu ne dépendrait d’une longueur variable. Le gain concerne les données que l’on peut loger dans chaque copie, sans réduction automatique de la RAM de travail.

## Variante proposée · retirer les octets nuls en fin de fiche

1. Pour chaque bloc de sept octets, conserver le préfixe jusqu’au dernier octet non nul inclus. La longueur vaut zéro pour un bloc entièrement nul. Ne supprimer aucun zéro intermédiaire.
2. Inscrire les vingt longueurs de 0 à 7 dans un index de 60 bits. Huit octets suffisent. Enregistrer les longueurs dans l’ordre des étages 1–4, 6–9, 11–14, 16–19 et 21–24, bit de poids fort en premier. Les quatre bits finaux de l’index restent nuls.
3. Concaténer les préfixes sans alignement supplémentaire. Les octets restants de la zone de données sont nuls. Les champs du 29ᵉ seuil demeurent dans les fiches existantes. La longueur de l’étage ne dépend donc pas du bit de débordement.
4. À la lecture, déployer dans une copie temporaire de 140 octets initialement nuls. Pour localiser un étage, additionner au plus 19 longueurs. Le décodage ne consomme aucun tirage et ne reconstruit pas les plans précédents.

**Exemple sur trois étages.** Le premier bloc est entièrement nul. Le deuxième vaut `01 00 04 00 00 00 00`. Le troisième n’a que le 29ᵉ seuil ouvert. Les longueurs valent 0, 3 et 0. Le flux contient `01 00 04`. Le zéro central est nécessaire. Le troisième état est porté par le mot de drapeaux du troisième étage. Il faut relire les deux structures avant de vérifier ce seuil.

## D’où vient la borne de 89 octets ?

L’[ancienne simulation](access_budget.py) lit le flux de liens Java. Elle réserve deux bits pour une porte ordinaire ou secrète, trois pour une serrure avec sa collecte, deux pour un obstacle inflammable avec sa collecte. Les liaisons libres et les fusions n’y prennent aucun bit. Elle a mesuré un maximum de **89 octets après arrondi par étage** pour la graine 14789 sur les vingt plans. Le maximum de **645 bits avant arrondi** concerne une autre graine, 61635. Ces maxima portent sur les 65 536 graines du profil étudié.

Pour une profondeur donnée, soit *n* le nombre de seuils réellement conservés et *w* le nombre de bits du modèle Atlas pour cette profondeur. La campagne utilise deux bits par seuil, ramassage inclus. Si chaque seuil conservé correspond à un lien distinct coûtant au moins deux bits dans le modèle, alors *2n ≤ w*. La longueur physique du préfixe est bornée par le plus petit de 7 et de ⌈*n*/4⌉. Elle ne dépasse donc pas ⌈*w*/8⌉. En additionnant sur les vingt profondeurs **de la même graine**, on obtient la borne conditionnelle de 89 octets.

Cette déduction exige de confirmer la correspondance entre les liens et les seuils de la ROM, ainsi que l’absence de données résiduelles après le dernier seuil. Le bilan de génération AES/MVS et la comparaison de la géométrie normalisée ne prouvent pas ces propriétés pour toute partie sauvegardée. Une évolution du générateur ou des états de serrure peut invalider la borne.

## Répartition possible dans un nouveau format

| Octets inclus | Taille | Usage proposé |
|---|---:|---|
| 0–643 | 644 | En-tête versionné, état commun et 26 fiches, mêmes tailles |
| 644–651 | 8 | Longueurs sur trois bits et quatre bits nuls |
| 652–740 | 89 | Préfixes des vingt fiches, puis zéros |
| 741–797 | 57 | Réserve, nulle tant qu’aucun nouveau champ n’est défini |
| 798–799 | 2 | Ralentissement après chute, même valeur, emplacement déplacé |
| 800–831 | 32 | Exploration courante |

Dans la ROM publiée, le ralentissement reste aux octets **784–785**. Un lecteur doit sélectionner le format avant de consulter cet emplacement. Une carte 6/7 ne doit jamais être interprétée selon le tableau ci-dessus.

### Comparaison des options

| Organisation des portes | Index | Données | Ralentissement | Marge sur les 156 octets |
|---|---:|---:|---:|---:|
| 6/7 publié, sept octets par étage | 0 | 140 | 2 | 14 |
| Préfixes entiers, option privilégiée | 8 | 89 | 2 | 57 |
| Préfixes de paires, cinq bits de longueur par étage | 13 | 81 | 2 | 60 |

La troisième ligne découpe chaque fiche par paires de bits au lieu de l’arrêter à un octet entier. Les vingt longueurs de 0 à 28 occupent 100 bits. Le plafond de 81 octets suppose la même correspondance avec les liens Java et utilise ⌈645/8⌉. Les trois octets supplémentaires demandent des décalages entre fiches. Commencer par les préfixes entiers, plus simples à inspecter à la main.

La coïncidence avec les 57 octets de l’expérience Atlas est arithmétique. L’expérience comptait un index de dix octets et aucun compteur de chute. La proposition en compte huit plus deux octets de ralentissement. Les contenus ne sont pas interchangeables.

## Conditions avant toute écriture de carte

- Conserver les lecteurs M5, 6/6 et 6/7. Identifier le nouveau codec indépendamment du choix de générateur. Laisser les anciennes parties dans leur format au chargement et ne pas convertir une carte à son insu.
- Vérifier le CRC, la version, les quatre bits de remplissage, la somme des longueurs avant toute copie, la réserve et le ralentissement. Une longueur non nulle doit finir sur un octet non nul. Contrôler aussi les états interdits et les données de fin de fiche. Accepter une empreinte valide ne suffit pas.
- La borne doit tenir **avant** de déployer le format. En cas de dépassement pendant le développement, garder la copie précédente intacte et consigner la graine. Ne jamais tronquer des portes ni écrire un état partiel.
- Pour chaque graine, calculer une majoration indépendante des choix du joueur en remplissant les paires utilisables jusqu’au dernier seuil de chaque étage. Inclure les deux indicateurs du 29ᵉ seuil dans la comparaison de reprise. Confronter les graines 14789 et 61635 aux [huit plans limites](../../Validation/M207-Campaign/README.md).
- Comparer les 140 octets déployés et les 26 fiches avant et après sauvegarde. Faire évoluer les longueurs en ordre inverse pendant la remontée. Vérifier les copies automatique, manuelle et sur carte ainsi que l’absence d’altération de la partie active en cas de refus.
- Mesurer le temps de préparation des copies sur 68000 et la consommation de pile. Réutiliser la zone de préparation seulement si la copie précédente reste disponible en cas d’erreur.

Un budget de 57 octets représente 456 bits pour **toute la campagne**. Il ne garantit pas la persistance de toutes les herbes, plaques, flammes et piles d’objets. Les maxima des autres familles sont à établir séparément, puis conjointement, avant d’affecter cette place.

## Deux expériences de reprise par touffe

Les [mesures de la campagne](../../Validation/M207-Sewers/README.md) utilisent les terrains bruts de Geolith, après apparition du jardin. Les vingt nombres de portes et les quatre cartes sont regroupés par graine. Les deux expériences travaillent sur l’hôte et ne modifient aucune sauvegarde. La [ROM jouable](../../Storage.md) conserve les 140 octets des portes et la coupe par zone.

1. **Conserver les portes.** Dans les 23 octets commençant à 133, les bits 0 à 35 sont les neuf indicateurs de chacune des quatre premières profondeurs. Le marché et les gardiens n’ont pas de récolte. L’étage 24 utilise les bits 162 à 170. Les bits 171 à 183 n’ont pas de zone récoltable dans cette campagne. On garde les bits 36 à 170 intacts. Dans les 36 premiers, quatre largeurs de sept bits indiquent les nombres de touffes à l’origine et les huit bits suivants marquent les premières coupes. Avec 112 bits de réserve et les treize bits de fin, cela donne **133 bits de coupe**. Un étage à plus de 127 touffes ou une campagne à plus de 133 nécessiterait un autre format. Le modèle compte explicitement ces dépassements.
2. **Comprimer les portes.** Le modèle [door_prefix.py](door_prefix.py) réserve 97 octets en comptant l’index. Deux octets conservent le ralentissement. Dans les 57 octets restants, quatre largeurs de 16 bits laissent **392 bits de coupe**. Les bits du 29ᵉ seuil restent dans les fiches des étages. Le banc remplit toutes les paires utilisables des 28 premières portes, y compris les combinaisons inaccessibles en jeu.

Dans [sewer_state.py](sewer_state.py), les cases initialement hautes portent le code 2 dans le terrain de collision. Les quatre listes, triées par position croissante, se suivent en ordre de profondeur. Le banc applique trois motifs (aucune coupe, toutes, alternance), puis relit les étages du quatrième au premier. Le test vérifie toutes les cases, y compris les cellules intactes. Il ne couvre ni une plante créée ultérieurement ni la création d’objets en récoltant. Le CRC et les contrôles du format jouable restent hors de cette simulation. Avant tout changement de version, adapter aussi `validate26`, `validate77` et les règles de butin. Un champ de longueur non nul ne doit jamais être interprété comme une récolte.

```bash
python3 -B tools/parity/test_door_prefix.py
python3 -B tools/parity/test_sewer_state.py
python3 -IB tools/parity/door_prefix.py /path/to/exhaustive-validation
python3 -IB tools/parity/sewer_state.py /path/to/exhaustive-validation
```

## English summary

The [new host experiments](../../Validation/M207-Sewers/README.md) compare two ways to store individual cuts on the four sewer floors. Reusing the first four plot groups, spare plot bits and the 14 reserved bytes allows 133 cut flags and four seven-bit lengths. Prefix compression for doors allows 392 flags after four 16-bit lengths. Both models rely on the initial grass positions. Neither accounts for new plants or item drops. M207-Sewers still saves group cuts in version 6/8.

The published 6/7 reader requires 14 zero bytes. This design keeps the live 140-byte door extension and stores only the nonzero-ended prefix of each seven-byte floor record. Twenty three-bit lengths take eight bytes. Door 29 stays in the floor flags. A conditional 89-byte payload bound follows from the earlier Atlas model if each retained threshold maps to a distinct budgeted link and unused state remains zero. With two bytes for the fall counter, that would leave 57 bytes in total, a gain of 43. The new layout is a proposal. It requires a separate codec version and independent worst-case coverage before any card can use it.
