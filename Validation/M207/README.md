# Atlas M207 · Qualification sous Geolith

[Guide français](../../Atlas.md) · [English summary](#english-summary) · [Recette de test](../../GEOLITH.md) · [Profil Watabou](../../tools/parity/Network.md) · [Campagne M206](../M206/README.md)

**Portée.** M207 est une cartouche expérimentale d’exploration. Les mesures de structure portent sur 20 profondeurs, sans les étages 5, 10, 15, 20, 25 et 26. Les déplacements sont testés dans la ROM distribuée. Les traces exhaustives proviennent de programmes 68000 distincts qui appellent les mêmes modules de génération. Aucune mesure sur matériel Neo Geo physique.

[SHA-256 de la ROM](ROM-SHA256.txt) · [Six diagnostics](diagnostics.sha256) · [36 captures](visits.sha256)

![Entrée](aes/aes-floor-1.png) ![Carte de la prison](mvs/mvs-map-6.png)

## SER5 · 31 décembre 2026 et 1ᵉʳ janvier 2027, UTC

Le PC a préparé le cœur Geolith public et les ROM, puis les a transférés sur le SER5. Le SER5 a exécuté les essais en série avec les BIOS locaux fournis séparément. Les deux postes ont utilisé le cœur d’empreinte SHA-256 `b056f76089ba3760e15ce7113fbd97610b33d1cc560aa248b582023ec6f84b01`.

| Vérification | Heure UTC | Résultat |
|---|---|---|
| [Campagne M206](m206-tail.log) | 23:12:21 – 23:43:49 | 311 scénarios, 16 parcours complets, 1 884 PNG. Extrait final suivi du début, de la fin et du code retour. |
| [Graphe](graph.log) | 23:43:49 – 23:53:19 | 131 072 cas par BIOS. Les deux flux de 26 341 384 octets concordent avec Java. |
| [Rôles AES](atlas-aes.log) | 23:53:19 – 01:34:08 | 1 310 720 étages, 5 564 294 images émulées. |
| [Parcours](visits.log) | 01:34:08 – 01:45:50 | 18 graines sur chaque BIOS, 20 plans à la descente et 19 au retour par graine. |
| [Géométrie](maps.log) | 01:45:50 – 01:53:11 | Graines 0 à 2047, 40 960 cartes par BIOS. |
| [Rôles MVS](atlas-mvs.log) | 01:53:11 – 03:44:39 | 1 310 720 étages, 5 564 568 images émulées. Même SHA-256 de trace que sur AES et en Java. |
| [Accès](thresholds.log) | 03:44:39 – 03:51:39 | Graines 0 à 2047, 40 960 étages par BIOS, portes, secrets, dépôts et chutes. |
| [Chaque case](survey.log) | 03:51:39 – 04:24:46 | Graines 1, 37857, 56009 et 65535. Par BIOS, 80 étages, 21 601 cases praticables, 43 042 pas, 2 088 franchissements et 8 essais de collision en impasse. |

Les journaux des rôles et des cartes donnent le système, le nombre de cas terminés, les images émulées, les octets comparés, l’écart maximal entre deux résultats en images et le SHA-256 cumulatif. Le diagnostic réseau omet l’écart maximal. Les temps écoulés dépendent du poste et de sa charge. Ils ne mesurent pas la durée d’attente d’un joueur.

### Parcours à la manette

Les entrées passent par la manette émulée du joueur 1. Le banc lit l’état, sans écrire les positions du héros. Pour les [18 graines](../../tools/parity/witnesses.tsv), il retrouve la sortie par parcours en largeur, marche jusqu’à elle, descend avec A puis revient avec B. Il contrôle les plans et les rôles contre les empreintes des témoins Java. Le retour par le même escalier, les raccourcis depuis le plan et le retour au titre sont aussi exercés.

- Par BIOS, 14 289 pas, 1 219 franchissements, 360 visites à la descente et 342 au retour dans la boucle principale. Le banc contrôle l’ouverture et la fermeture sur la case exacte.
- Sur AES, la carte de test 05-Goo reste identique après chaque parcours. Sur MVS, le banc n’insère pas de carte. L’Atlas ne propose pas de sauvegarde.
- Des fenêtres PCM contiennent un signal positif et négatif pour un pas, une porte et un escalier. Cela vérifie la présence d’un son. Son équilibre à l’écoute reste à apprécier.
- Les 36 PNG du SER5 sont identiques aux captures locales. Vérification depuis ce dossier avec `sha256sum -c visits.sha256`. Les captures de la vue et du plan sont en français sur AES, en anglais sur MVS.

![Porte franchie](aes/aes-open.png) ![Porte refermée](aes/aes-closed.png)

### Vérification indépendante sur le poste de compilation

La [référence Java](reference.log) a été reconstruite depuis le ZIP contrôlé et les trois utilitaires du moteur. Les tests de suivi, de stockage, d’accès et de l’Atlas totalisent 25 contrôles hôte. Les 1 593 vecteurs précédents sont conservés. Le journal de [l’ancien prototype](../M206/diagnostics/graph207.log) a été reproduit à l’identique sur les deux BIOS avec la nouvelle version du banc.

Pour chaque BIOS, [comparaison directe](local.txt) des sorties 68000 sous Geolith avec les fichiers Java sur 65 536 graines et 20 profondeurs par graine. Les trois séries sont données dans l’ordre suivant.

| Série | Octets par BIOS | Étages |
|---|---:|---:|
| Rôles, connexions, priorités et coordonnées des portes | 384 061 515 | 1 310 720 |
| Cartes 32 × 32, graine, profondeur et état aléatoire | 1 350 041 600 | 1 310 720 |
| Seuils, objets d’accès et destination des chutes | 49 592 093 | 1 310 720 |

Un second essai avec les téléchargements publics et `ATLAS_JOBS=8 bash test-atlas.sh /chemin/bios --exhaustive` a vérifié les mêmes empreintes, les six diagnostics et les deux modes de parcours sur AES et MVS. [Extrait de la sortie du script](exhaustive.log). Le SER5 et le PC diffèrent par la taille des séries de géométrie et d’accès. Ces mesures ne doivent pas être additionnées pour compter des plans uniques.

## Enseignements pour la campagne

- [Génération](budget207.txt). Au plus 53 rectangles, 38 salles actives et 43 liens par étage. Les maxima ne sont pas nécessairement simultanés. La graine 37857 demande 59 propositions au 16 et la graine 56009 en demande 28 au 21.
- [Navigation](reach.tsv). Les 1 310 720 plans sans obstacles ont une bordure fermée et toutes leurs cases accessibles. La plus courte route entre escaliers mesure 20 à 88 pas. Le total de 360 443 724 cases se rapporte au test de connexité sur hôte.
- [Secrets](gates.tsv). 295 405 sorties ne sont pas accessibles sans révéler un secret. Après révélation, aucune sortie ne demande une clé ou une potion dans ce modèle. Les [4 690 501 tirages positifs](gates.log) correspondent à 2 337 941 portes secrètes finales car les deux extrémités d’un lien interviennent.
- [Objets et chutes](gates.tsv). Les 1 076 455 clés et 133 174 potions projetées sont accessibles après révélation. Sur 97 025 demandes de chute, 89 624 conduisent à une fosse et 7 401 à une salle ordinaire. Le test exclut les ennemis, les obstacles décoratifs et les autres objets.
- [Stockage](access_budget.txt). La proposition indexée requiert au plus 99 octets pour les états de portes et les ramassages d’accès. [Les limites](../../Storage.md) excluent notamment l’inventaire et les points de reprise du générateur. Le format M6 reste intact.

## English summary

The SER5 ran the public Geolith core with the supplied BIOS files. The unchanged M206 campaign passed all 311 scenarios. The network test covered 131,072 cases per BIOS. The Atlas role and door trace covered all 1,310,720 seed/floor pairs per BIOS. Geometry and access diagnostics on SER5 covered 40,960 floors per BIOS each. The build PC checked all three full streams byte for byte against Java on both systems and repeated the public exhaustive command.

On each BIOS, 18 controller routes took 14,289 steps through 1,219 doors. AES retained the test card unchanged. MVS ran without a card. All 36 screenshots matched the build PC. A separate controller survey covered every reachable tile of 80 floors per BIOS, including dead ends. Each system visited 21,601 tiles in 43,042 steps, crossing doors 2,088 times.

This lab skips the five boss floors and the Amulet. Geometry tests use empty interiors. The independent access model evaluates secrets, locks, guaranteed drops and falls. It does not simulate full campaign progression. This is emulator evidence only.
