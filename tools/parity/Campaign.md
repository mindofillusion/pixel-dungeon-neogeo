# M207 · Du plan de référence à la partie sauvegardée

[Guide du jeu](../../Campaign.md) · [Étude des égouts / Sewer review](Sewers.md) · [English overview](#english-overview) · [Générateur de référence](Network.md) · [Validation](../../Validation/M207-Campaign/README.md)

La cartouche transpose les plans de l’Atlas dans la campagne. Elle reprend la logique de construction de certaines méthodes du [source de Watabou](https://github.com/watabou/pixel-dungeon/tree/ca458a28f053612973d5d6059dae5f6f2ca4fcb7), dans les conditions définies par les [traces Java](Network.md). Le jeu Android complet utilise d’autres tirages, notamment pendant la peinture des salles. Une graine Neo Geo est un identifiant local à sa version de générateur.

## Sélection du moteur

Le [constructeur](../campaign207.py) vérifie la ROM M206, assemble une première fois [engine.s](../../Sources/engine.s) avec onze tables repères, puis réinjecte les données de la cartouche publique à leurs emplacements déterminés par l’assembleur. Une seconde passe doit reproduire le moteur classique à l’octet près. La dernière passe active `CAMPAIGN207`. [Les macros](../../Sources/anchors207.inc) conservent les instructions classiques quand ce symbole est absent.

| Élément | Emplacement et coût |
|---|---|
| Code principal 68000 | P1 à `$30000`, 52 212 octets pour la ROM jouable |
| Extension de génération et d’interaction | P1 à `$80000`, 8 568 octets |
| Images et textes | Tuiles 6500 à 6520, palette 143, textes FR et EN à partir de 622. Le dernier chiffre des huit panneaux de titre provient de la police FIX. |
| Terrain et visibilité | `$103000` et `$103400`. Pendant la construction, la visibilité sert à identifier les rôles et les emplacements encore libres. |
| Graphe | À partir de `$107100` pour laisser libres le journal des dégâts et les horloges. Les salles, arêtes et portes réutilisent les structures de l’Atlas. |
| Projection d’accès | `$109000`. Les repères des objets commencent à `$109800`. |
| Cache | `$109900`, 25 emplacements de 16 octets, indexés par profondeur. Les étages spéciaux sautent le générateur. |
| État des portes | Extension à `$109B00`, copie de validation à `$109C00`, données de l’étage courant à `$109D00`. |
| Gouffres et obstacles | Deux grilles de 1 024 octets à `$10A000` et `$10A400`. Elles distinguent des cases qui partagent le même code de collision. |
| Diagnostic seul | Compteur à `$10AFF0`, pages alternées à `$10B000` et `$10C000`, 3 840 octets utiles par page. |

La ROM jouable conserve le code Rust de M206 et son pilote sonore. Le moteur 68000, les données graphiques et les messages changent. La reconstruction intégrale de la base avec IR68 reste disponible dans [BUILD](../../BUILD.md).

## Construction d’un étage

1. **Identifier le plan.** Une nouvelle partie utilise le numéro de disposition 11. Les anciennes cartes gardent leur numéro. Les quatre démonstrations du titre rejouent les commandes enregistrées pour la disposition 10. Les étages 5, 10, 15, 20, 25 et 26 restent les scènes de M206.
2. **Rejouer les décisions antérieures.** [floor207](../../Sources/integration207.inc) retrouve l’état précédant l’étage. Une reprise à froid reconstruit les étapes manquantes à partir de la graine unique. Les quatorze priorités de salles et deux indicateurs transitent entre étages. Une graine différente invalide le cache.
3. **Tracer les salles.** [partition.s](partition.s), [network.inc](network.inc), [atlas.inc](atlas.inc), [gates.inc](gates.inc) et [map.inc](map.inc) produisent les rectangles, leur graphe, les rôles, les seuils et les couloirs. Le marché au 21 suit la projection de quête réussie. Le traitement des quêtes de la campagne reste séparé.
4. **Résoudre les seuils.** Le code 12 de la projection fusionne les salles standard sur tout le segment commun sauf les coins. Les codes 1 et 13 donnent un passage libre. Un seuil secret apparaît comme un mur. Les codes 9, 10 et 11 demandent respectivement une clé, une potion pour une barricade ou une potion pour une bibliothèque. Le code de collision 12 de la campagne a une autre fonction. Il bloque le déplacement vers les serrures, les obstacles ou le vide.
5. **Réserver avant de décorer.** Une même case tirée deux fois pour un objet garanti doit conserver un premier objet. Le second rejoint une case libre par parcours déterministe. Une fosse contient sa clé. La destination de chute, les repères de quêtes, les filons, les coffres, les personnages et les acteurs sont réservés indépendamment de la collecte. Les décors d’eau et d’herbe utilisent les emplacements restants. Les ancrages de quêtes dépendent du rôle préféré et des disponibilités. Le pas de 353, premier avec 1 024, parcourt toute la grille avant répétition.
6. **Restaurer.** Les collectes, pièges, portes et positions sauvegardés remplacent l’état initial. Les clés et potions restantes sont recalculées sur l’étage. La visibilité ordinaire est rétablie avant affichage. La sauvegarde inclut les cases du cadrage final après défilement.

## Interactions et écarts assumés

- En passant une porte, le héros l’ouvre puis la laisse se refermer si la case se libère. Un acteur ou un dépôt peut la maintenir ouverte. La fouille au contact révèle un seuil caché. Au 21, la fouille fonctionne malgré l’absence de combat. En remontée, si la route automatique manque après une chute, D permet de chercher.
- Le déverrouillage est proposé à la boucle Rust. Le moteur consomme l’objet après une action acceptée. Une diagonale bloquée ne doit pas consommer une clé. Le lancer de feu liquide vise l’obstacle adjacent après confirmation. La propagation des flammes, l’identification des potions et le lancer libre restent à intégrer.
- Les bandes des sols fragiles partent du côté de la porte. La longueur reprend l’intervalle inclusif de `WeakFloorPainter.paint`. Son tirage utilise ici l’état après tracé. La chute utilise la projection de `pitCell`. Une destination occupée par un acteur lors d’une revisite renvoie à l’entrée. Les dégâts sont tirés entre un tiers et la moitié des PV maximum. Dix tours de ralentissement affectent le coût de marche.
- Le jeu garde les contraintes de population, de dépôts et d’inventaire de M206. De nombreuses salles ont encore un décor simplifié. Le comptage des plantes utilise neuf secteurs par étage de récolte. L’emplacement des objets de quête ne reproduit pas encore tous les peintres Java.
- Le format [PD68 6/7](../../Storage.md) garde les deux points en RAM indépendants de la carte. Les 832 octets ne suffisent pas à représenter tous les objets et états d’une partie Android. Une mise à jour des tirages ou du classement des portes doit passer par les [contrôles de compatibilité](../../UPSTREAM.md).

## Refaire la comparaison

Utiliser le ZIP fourni et la révision de PD-classes indiquée dans [UPSTREAM](../../UPSTREAM.md). Le premier script imprime le répertoire `Reference`. Passer son chemin à la seconde commande, avec les deux BIOS. Les empreintes attendues sont versionnées avec le jeu.

```bash
bash verify-atlas-reference.sh /path/to/pixel-dungeon-master.zip /path/to/PD-classes
CAMPAIGN_REFERENCE=/path/to/reference CAMPAIGN_JOBS=4 bash test-campaign.sh /path/to/bios --exhaustive
bash test-campaign.sh /path/to/bios --boundary
```

[compare_campaign.py](compare_campaign.py) lit les trois flux Java `atlas.bin`, `fullmap.bin` et `policy.bin`. Il projette les fusions et les seuils, recalcule les bandes fragiles sur l’hôte et compare chaque grille issue de la ROM. L’eau, l’herbe et les objets praticables deviennent du sol pour ce contrôle. Un test supplémentaire vérifie les coordonnées des objets d’accès garantis. Si plusieurs tirages visent la même case, un seul objet peut y rester. La [matrice](../geolith/matrix207.py) vérifie séparément le nombre, le type et l’accessibilité des objets. Les boss et le temple ont des contrôles structurels propres.

[summary207.py](../geolith/summary207.py) vérifie 64 empreintes cumulées par lot de 4 096 graines et par BIOS, ainsi que les compteurs. Chaque empreinte porte sur les grilles brutes de 1 024 octets depuis le début du lot. La synthèse calcule SHA-256 sur les 1 024 condensats binaires AES, par graine de départ croissante et dans l’ordre des paliers de 64 graines. Les durées et les compteurs d’images sont exclus de ce calcul.

## English overview

The playable cartridge reuses the verified M206 foundation. Layout 11 connects the Atlas generator to ordinary campaign floors and the market. A single 16-bit seed plus the preceding room priorities and flags reconstructs a floor. A volatile cache avoids replaying all previous levels on every visit. Classic saves and prerecorded title demos retain their own layouts.

The optional reference run above reads the Java room, map and access streams. A host projection applies the shared wall spans, threshold types and weak-floor strips. It compares geometry after normalizing walkable decorations and checks guaranteed drop coordinates. The diagnostic ROM separately tests connectivity, door counts, unique reservations and key placement. The AES and MVS terrain hashes use raw cells. Playable-ROM tests use controller input, including cold card loads and all eight cases where a 29th door spills into the existing flags.

The scope excludes a full Android run, exact loot distribution, complete room painters, full monster populations and physical hardware timing. The five boss layouts and temple come from M206. See the [player guide](../../Campaign.en.md), [save format](../../Storage.md) and [validation report](../../Validation/M207-Campaign/README.md).
