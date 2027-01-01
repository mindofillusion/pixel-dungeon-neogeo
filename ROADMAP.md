# Pixel Dungeon Neo Geo · Feuille de route et historique

[Accueil](README.md) · [English home](README.en.md) · [Guide FR](Jouer.md) · [Guide EN](Playing.md) · [Résultats · Results](Validation/README.md)

## M202 à M212 · Fidélité à Watabou

**M207-Sewers · [Essayer la nouvelle campagne](Sewers.md).** Les quatre premiers étages utilisent les nappes d’eau et d’herbe, les dalles décorées, les écoulements animés et deux variantes de salle standard. Le plan 12 est enregistré en 6/8. Les parties 6/7 conservent le plan 11. Voir [les écarts mesurés](tools/parity/SewerCampaign.md) et [les contrôles locaux](Validation/M207-Sewers/README.md).

**Prochaines étapes, dans cet ordre**

1. Transposer sur le 68000 le [modèle à 133 bits](tools/parity/DoorStorage.md) vérifié sur l’hôte. Le maximum mesuré est de 125 touffes pour les quatre étages d’une même graine. Valider le nouveau codec avant de passer de la coupe par zone à la coupe par case. Préserver la numérotation des seuils. Tester les retours, la visibilité, les graines, le butin et les effets de feu. Conserver les lecteurs 6/7 et 6/8.
2. Relier les salles brûlées à la simulation des [plaques et des flammes](tools/parity/Traps.md). Accorder les états du terrain, les effets sur le héros et le signal visuel. Ajouter ensuite cimetières et cabinets avec leur butin persistant.
3. Étendre les chutes aux ponts sur gouffre et aux fissures avec une destination vérifiée. Reprendre les ambiances d’étage et l’ordre des tirages avant les salles spéciales, les boutiques et les quêtes.
4. Qualifier la préversion sur SER5 dès la reprise des essais sur cette machine. Garder la validation sur Neo Geo physique séparée.

**English.** [The playable sewers](Sewers.en.md) introduce layout 12. Next come per-cell grass persistence, fire and trap effects, rooms with loot, fall destinations, level feelings and special rooms. The [local tests](Validation/M207-Sewers/README.md) cover sampled card loads and separate generation checks.

La [campagne M207](Campaign.md) reprend les cinq premiers jalons de [M206](Fidelity.md) et intègre le générateur. La fidélité de la génération reste en cours. Les numéros indiquent les sujets en cours. Les critères ci-dessous guident la suite. Les anciens jalons et leurs bilans restent consultables plus bas.

| Jalon | État dans la préversion | Vérification encore attendue |
|---|---|---|
| M202 · Référence | ZIP épinglé, routage complet, 1 593 comparaisons par BIOS | Étendre les séquences à plusieurs acteurs et confronter une nouvelle archive |
| M203 · Mémoire | Lecture et écriture M5, 156 octets réservés en 6/6 et 14 en 6/7. [Étude de compression](tools/parity/DoorStorage.md) | Borner les objets, les piles et le terrain dynamique dans une partie maximale |
| M204 · Temps | Demi-tours de trois espèces, deux flux de combat, reprise sur 1 000 attentes | Coûts de toutes les actions, arbitrage des égalités, reprise en plein combat mixte |
| M205 · Combat | Précision, esquive, protection au contact et six pertes consultables | Tir, dégâts bruts, progression, équipement et gardiens à rapprocher ensemble |
| M206 · Survie | Poison par profondeur, brûlure simultanée et rinçage | [Huit familles de pièges](tools/parity/Traps.md), résistance, feu, gaz, eau, vol et repos |
| M207 · Génération | [Campagne](Campaign.md) sur 26 étages. Vingt plans générés, portes, chutes, objets, reprise 6/7, [égouts 6/8](Sewers.md) et [mesures](Validation/M207-Campaign/README.md) | Reprendre les peintres de salles, l’ordre des tirages, les conditions des quêtes, les arènes et le temple. Étendre les reprises à des états de jeu plus variés |
| M208 · Créatures | À venir | Tables pondérées, sommeil, fuite, réapparition et saturation des emplacements |
| M209 · Objets et héros | À venir | Objets distincts, sac plein, identification, dépôt, achats, ventes, classes et voies |
| M210 · Quêtes et arènes | À venir | Variantes des PNJ, reprise à chaque phase des gardiens et solutions de repli |
| M211 · Victoire et défis | À venir | Retour facultatif, statistiques, sept défis et 128 combinaisons au démarrage |
| M212 · Présentation | À venir | Aide FR et EN, lisibilité, son, timings et qualification physique AES et MVS |

Pour chaque ensemble de règles, commencer par les égouts et Goo, puis étendre aux autres régions après comparaison. Garder la campagne jouable et les cartes antérieures lisibles. Documenter les écarts volontaires liés à la manette et à la mémoire dans le [suivi des sources](UPSTREAM.md).

## M201 · Corrections après essais à la manette

- [Rapport et captures](Validation/M201/README.md) · [Guide de mise à jour depuis les sources originales](UPSTREAM.md).
- Premier étage sans piège pour les nouvelles parties, retour visuel du poison, du tir de Yog et des blessures. Décor régional conservé dans la pénombre et indication du coffre corrigée.
- New first floors are trap-free. Damage feedback, shadow shots, remembered terrain and chest prompts have dedicated regression tests. [Track future upstream updates](UPSTREAM.md#english-workflow).

## M200 · Candidate pour la version 1.0

La troisième feuille de route couvre les changements depuis [M93](Rapport-M93.md). Les numéros regroupent des travaux liés. Certains jalons de mesure ou d’essai utilisent la ROM du jalon précédent. Le [rapport M200](Rapport-M200.md) résume les résultats et le [carnet](Journal-M200.md) détaille les essais intermédiaires.

The third roadmap covers changes since M93. Numbers group related work. Some test milestones use the previous ROM. See the [English report](Report-M200.md) for measurements and limitations. The older French planning notes below describe earlier targets.

| Jalons | Résultat dans la candidate | Included in the candidate |
|---|---|---|
| M94–99 | Mesure des commandes, arrêt après blessure, ouverture du sac en fin de pas | Input timing, movement stops on damage, buffered bag access |
| M100–109 | Couloirs coudés, formes de salles, boucles régionales, réserves secrètes | Angled corridors, room shapes, regional loops, secret vaults |
| M110–119 | Passerelles, pièges, eau, tir et prévision des dégâts | Bridges, traps, water interactions and shot previews |
| M120–129 | Déplacements des ennemis, butin, entraves et inspection | Enemy movement, loot, status effects and inspection |
| M130–139 | Arsenal, choix d’arme et d’armure, comparaison | Equipment selection and comparisons |
| M140–149 | Gravures, runes, cartographie, fioles et alchimie | Engravings, runes, mapping, flasks and brewing |
| M150–159 | Rat fétide, gardes, Tengu, poings de Yog et immunités | Fetid rat, guards, Tengu, Yog’s fists and immunities |
| M160–169 | Éclairage de torche, impacts et projectiles | Torch lighting, impact feedback and projectiles |
| M170–179 | Interface, fiches, inventaire et journal en français et anglais | French and English interface, help, inventory and journal |
| M180–189 | 29 bruitages, démonstrations, crédits, saisie de la graine | 29 effects, four demos, credit prompts and seed editor |
| M190–199 | Mesures de difficulté, poursuite, cartes partagées et commandes | Difficulty measurements, pursuit, shared cards and controls |
| M200 | Trois variantes, 281 scénarios et reconstruction indépendante | Three variants, 281 scenarios and an independent rebuild |

## Avant la version stable · Before a stable release

1. **Manette et lisibilité.** Vérifier les diagonales, la durée de maintien de B et D, le cadrage du texte et les contrastes sur une borne. Tester aussi le frontal Windows de Geolith.
   **Controls and readability.** Check diagonals, B and D hold times, text margins and contrast on a cabinet. Test the Windows Geolith frontend.
2. **Matériel.** Essayer les variantes AES et MVS sur de vraies machines, avec et sans lecteur. Contrôler les crédits, l’audio et la reprise sur une carte de test après extinction.
   **Hardware.** Verify AES and MVS machines with and without a reader, credit handling, audio and cold starts from a disposable card.
3. **Équilibrage.** Comparer les retours des quatre classes sur plusieurs graines avec des joueurs qui ne connaissent pas les cartes. Examiner en priorité la difficulté de la remontée.
   **Balance.** Collect blind playthroughs across heroes and seeds, especially on the way back to the surface.
4. **Compatibilité.** Conserver une copie des 34 cartes témoins et vérifier les reprises à chaque évolution du format ou de la géométrie.
   **Compatibility.** Keep the 34 sample cards and repeat the import tests after changes to the save format or map generator.

La musique reste hors de cette candidate. Les règles et le contenu du jeu Android ne sont pas tous reproduits. Les limites actuelles incluent la grille de 32 × 32 et quatre emplacements d’adversaires par étage.

Music is outside the scope of this candidate. The adaptation retains a 32 × 32 grid and four enemy slots per floor and covers a subset of the Android game’s rules and content.

## Historique M7 à M93 · Earlier plans

La version de référence est M7. Les fichiers de jeu et les images de carte existants sont conservés. Les tests de chaque incrément passent par le cœur Geolith sur le SER5, avec un profil AES et un profil MVS. Les étapes ci-dessous indiquent les objectifs et leurs critères de sortie. Le journal des essais distingue les résultats obtenus des objectifs.

| Étape | Fonctions de l’original à retrouver | Critère de jeu et de sauvegarde |
|---|---|---|
| M8 • Armes de classe | HeroClass.java, Dart, WandOfMagicMissile, Boomerang. Viser un adversaire visible depuis le sac avec le stick et A. | Les obstacles et la portée limitent le tir. Un tir dépense un tour. Vérifier les quatre classes, les ressources et la lecture des cartes M5 à M7. |
| M9 • Faim et vivres | Hunger, Food, HornOfPlenty. Séparer les rations des potions et offrir le choix de manger ou de conserver ses réserves. | La faim progresse, les rations ont une capacité limitée, les états sont relus à l’identique. Contrôler une descente entière avant de régler le défi. |
| M10 • Échoppes et butin | ShopPainter, Shopkeeper, Heap. Remplacer les achats illimités par une sélection à stock fini. | Acheter à la manette, refuser sans or ou à capacité maximale, vérifier les stocks après changement d’étage et rechargement. |
| M11 • Progression | Hero.earnExp, Char et fiches des ennemis. Rendre les combats utiles à la progression du héros. | Un ennemi vaincu récompense une seule fois. L’expérience et ses effets survivent à la reprise. |
| M12 • Gardiens | Goo, Tengu, DM300, King et Yog. Distinguer davantage les décisions tactiques et télégraphier les attaques. | Un scénario ciblé par modification, y compris interruption, sauvegarde et retour après victoire. |
| M13 • Équilibre et livraison | Vérifier les interactions, les écarts et les limites matérielles. | Campagne complète dont une traversée sans carte, essais sur plusieurs graines, contrôle de la ROM reconstruite et manuel à jour. |

## Règles de réalisation

Conserver les quatre boutons et l’absence de dépendance à la carte. Maintenir les 832 octets par sauvegarde tant que la réserve suffit. Toute nouvelle donnée possède une valeur initiale définie lors de l’import des anciennes parties. Éviter les écrans de confirmation inutiles et garder une commande d’annulation. Contrôler l’intégrité des cartes du banc et la reconstruction des ROM. Signaler les tests manquants, notamment sur matériel réel. La priorité va aux étapes jouables et vérifiées. Les étapes suivantes restent ouvertes si la fenêtre de travail se termine avant leur qualification.

## Deuxième série

| Étape | Critère de jeu et de sauvegarde |
|---|---|
| M14 • Repos | Arrêt manuel et automatique, coût en faim, interruption en cas de danger. |
| M15 • Équipement | Cinq parchemins, amélioration de deux pièces, validation des rangs. |
| M16 • Identification | Couleurs liées à la graine, découverte et reprise des effets. |
| M17 • Bestiaire | Attaques propres à la région, portée et protection, reprise sous effet. |
| M18 • Ergonomie et équilibre | Vérifier les interactions, la lisibilité et plusieurs tactiques de descente. |

## Priorités suivantes

| Jalon | Apport envisagé | Vérification |
|---|---|---|
| M19 | Pièges variés et recherche avec D | Détection, déclenchement unique, interruption du repos et sauvegarde |
| M20 | Salles annexes et puits utilisables | Détour facultatif, aide identifiable, absence de recharge au retour |
| M21 | Quête du fantôme des égouts | Objectif propre au donjon et choix de récompense |
| M22 | Spécialisation après Tengu | Choix à la manette par classe, relecture après combat |
| M23 | Diversification des rencontres et du butin | Interaction avec les consommables et vérification sur plusieurs graines |
| M24 | Équilibre et contrôle des reprises | Comparaison à graine identique avec et sans améliorations, défi et ancienne carte |

Les priorités pourront évoluer en fonction des essais sur le SER5. Le matériel physique reste à qualifier. Les sauvegardes personnelles et les versions antérieures sont conservées.

## Exploration et inventaire

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M25 | Rendre la fouille utile pour découvrir des passages secrets facultatifs | Aucune sortie obligatoire derrière un mur indétectable. Même carte et même découverte après reprise. |
| M26 | Donner un rôle à l’herbe haute, à la rosée et aux graines | Une seule récolte par bosquet. Contrôler la gardienne et la guérison à pleine vie. |
| M27 | Planter une graine et exploiter sa plante | Activation par le héros ou un ennemi, limite de stockage explicite et persistance. |
| M28 | Ajouter une salle d’alchimie permettant de transformer des graines | Choix du joueur, consommation exacte, résultat lié à la graine du donjon. |
| M29 | Diversifier les parchemins et leur identification | Cartographie et téléportation sûres, aucun blocage au retour de l’Amulette. |
| M30 | Simplifier l’usage des nouveaux objets au stick avec une sélection rapide | Sauvegarder la sélection, tester l’annulation et les pressions maintenues dans les quatre classes. |

L’ordre reste ajustable selon les résultats. Préserver la sauvegarde de 832 octets et les cartes déjà produites. Les contrôles porteront aussi sur la lisibilité à la résolution de la Neo Geo.

## Lisibilité des combats et exploration

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M31 | Distinguer davantage les attaques au contact des quatre héros avec les planches de l’archive | Captures au premier coup et au retour au repos, cadence et répétition du stick. |
| M32 | Montrer le trajet des armes de jet | Départ et impact sur la cible exacte, obstacles, diagonales et changement de salle. |
| M33 | Faciliter l’inspection des ennemis sans dépenser de tour | Nom, PV et comportement de la cible au stick, sans dévoiler les ennemis cachés. |
| M34 | Donner plus de variété aux salles ordinaires | Motifs propres aux régions et obstacles qui laissent tous les objets accessibles. |
| M35 | Ajouter une rencontre facultative avec le fabricant de baguettes dans la prison | Mission, choix de récompense, relecture sur une carte antérieure à la quête. |
| M36 | Vérifier les interactions, le rendu et les limites de la borne | Comparer les quatre classes, les combats enregistrés, la mémoire et le coût des nouvelles animations. |

Les ajouts visuels doivent rester lisibles en 320 × 224 et ne pas imposer de tour supplémentaire. La priorité reste la compatibilité des cartes et le fonctionnement sans lecteur.

## Prise en main et choix d’équipement

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M37 | Lire d’un coup d’œil les ressources et les effets permanents sur le bandeau de jeu | Comparaison des glyphes FIX, des alertes et de la barre des gardiens. |
| M38 | Donner une aide consultable à la manette pendant une partie | Retrouver la partie sans coût de tour, même avec la borne sans lecteur. |
| M39 | Signaler les attaques dangereuses et leur portée avant de choisir son déplacement | Captures de charge, menace et impact, délai respecté après reprise. |
| M40 | Proposer un détour facultatif pour une clé de fer et un coffre verrouillé | Vérifier accessibilité, récompense unique et aller-retour entre étages. |
| M41 | Donner un choix d’anneaux à effet durable | Effet mesuré, remplacement, protection des anciennes sauvegardes. |
| M42 | Rejouer les campagnes et consolider les documents | Comparer parcours direct et facultatif sur Geolith, avec et sans carte. |

Les ajouts qui modifient une carte doivent laisser la sortie accessible et respecter les parties déjà enregistrées. La cible de sauvegarde reste 832 octets en RAM et sur le support.

## Animation, rencontres et navigation

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M43 | Animer les ennemis au repos avec les poses de l’archive | Rat, gardiens et réactions aux coups, arrêt dans le sac, aucun tour simulé. |
| M44 | Rendre l’eau plus reconnaissable dans les cinq régions | Animation compatible avec les charges, les cases cachées et le retour des menus. |
| M45 | Donner davantage de repères sur le plan du sac | Escaliers, puits, coffre spécial et personnage de quête uniquement après découverte. |
| M46 | Ajouter la mission du forgeron des grottes | Collecte, retour, choix et reprise d’une carte antérieure à la mission. |
| M47 | Donner un effet distinct aux armes améliorées chez le forgeron | Vérifier les effets, les cumuls et les limites du calcul de dégâts. |
| M48 | Refaire les parcours et vérifier la fluidité | Contrôles de VRAM sur le SER5, cartes historiques, borne, vidéo et relevés de mémoire. |

La simulation reste au tour par tour. Les ajouts visuels ne doivent ni dévoiler le terrain inconnu ni obliger à attendre une animation pour décider.

## Approche discrète et lecture du danger

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M49 | Donner un état de sommeil à certains ennemis et un avantage d’approche au voleur | Réveil, attaque et reprise exacte sans confondre portes et ennemis. |
| M50 | Permettre une attaque surprise sur une cible endormie | Comparaison des dégâts au contact et au tir, limites des cumuls. |
| M51 | Introduire un ennemi à distance dans les profondeurs | Portée, visibilité, tir annoncé et mise à couvert. |
| M52 | Donner une réponse tactique au héros face au tir annoncé | Esquive par mouvement, interruption et recharge après lecture de carte. |
| M53 | Montrer les dégâts des échanges sans quitter la carte | Valeurs après protections, durée, soin et annulation par les menus. |
| M54 | Vérifier les nouvelles décisions tactiques sur les parcours complets | Campagnes avec les quatre classes, contrôle du défi et essais de borne. |

Le comportement de référence est celui des personnages de Pixel Dungeon 1.9.1 dans les sources fournies. Le rythme des tours, la lecture à distance de la borne et les commandes à quatre boutons guident la simplification des règles.

## Le diablotin et les anneaux de la Cité

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M55 | Rencontrer le diablotin au niveau 17 et collecter les jetons des moines | Exclure les mimiques et les autres régions, compter une seule fois après acceptation, vérifier l’aller-retour. |
| M56 | Échanger les jetons contre un anneau puissant à double effet | Expliciter avantage et malédiction avant le choix. Conserver le choix de l’anneau en place. |
| M57 | Proposer un moyen de lever la malédiction | Vérifier le coût, le refus sans ressource, la sauvegarde et le remplacement. |
| M58 | Permettre de relire les missions acceptées et leurs objectifs depuis le sac | Aucun tour consommé, navigation sans bouton supplémentaire, pas de révélation anticipée. |
| M59 | Mieux distinguer les récompenses équipées des objets encore disponibles | Inspection des bonus réels, coûts et effets cumulés. |
| M60 | Rejouer les quatre rencontres facultatives sur la même campagne | Comparer les parcours AES et MVS, contrôler l’ancienne partie sans carte et les limites matérielles. |

La référence est la quête de Imp.java et DwarfToken.java dans l’archive fournie. L’original demande huit jetons de moines ou six de golems et offre un anneau amélioré maudit. La Cité de cette adaptation compte peu d’ennemis fixes. L’objectif doit rester atteignable si le héros a déjà vaincu une partie des moines en arrivant. Une quête secondaire ne doit jamais bloquer la remontée de l’Amulette.

## Variété des lieux et exploration

| Jalon | But de jeu | Contrôle prioritaire |
|---|---|---|
| M61 | Donner à certains étages une ambiance d’eau ou de végétation déterminée par la graine | Respecter les plans déjà sauvegardés et les passages, comparer les cartes à un modèle indépendant. |
| M62 | Ajouter des jardins où récolter de l’herbe solaire | Identifier les salles à la manette et empêcher la récolte répétée après reprise. |
| M63 | Introduire des bibliothèques et un choix de parchemins | Conserver les cases de circulation, les stocks et les objets non ramassés. |
| M64 | Donner aux profondeurs une pénombre particulière et des torches | Coût du tour, durée, carte révélée et visibilité réelle pour les deux camps. |
| M65 | Signaler les lieux découverts sur le plan et décrire leurs effets dans l’aide | Ne dévoiler aucun emplacement inconnu et garder le retour au bon raccourci. |
| M66 | Qualifier les variantes de terrain sur plusieurs graines et les sauvegardes historiques | Génération, descentes et remontées AES et MVS, recours à la RAM et à la carte. |

Les références sont les ambiances de Level.java, les salles de GardenPainter.java et LibraryPainter.java et les torches de Torch.java dans l’archive de départ. Chaque région conserve ses deux escaliers et les points d’interaction existants. Une modification de terrain doit dépendre d’une version enregistrée avec la partie pour préserver les anciennes positions.

## De M67 à M72, les armures de classe

| Étape | Fonction visée | Contrôle principal |
|---|---|---|
| M67 | Kit du roi nain, fiche de classe et protection au contact | Quatre cartes de la Cité, refus avant le roi et retour exact au sac |
| M68 | Bond du guerrier et coût commun en points de vie | Vérifier le terrain, les obstacles, l’annulation et les PV insuffisants |
| M69 | Décharge du mage | Distinguer les ennemis visibles des silhouettes derrière un mur |
| M70 | Bombe fumigène du voleur | Éviter les destinations occupées et préserver la cohérence du brouillard |
| M71 | Lames de la chasseuse | Respecter la portée et ne compter chaque victime qu’une fois |
| M72 | Régler les quatre techniques sur la campagne | Départs variés, reprise avant et après action, retour en borne sans carte |

ClassArmor.java exige au moins trois PV et les quatre sous-classes prélèvent le tiers entier de la vie actuelle. Le port conserve ces deux règles pour les techniques actives. Les trajectoires, le nombre de cibles et les effets temporaires sont à adapter au stick et au moteur de tours de la Neo Geo. Aucun geste tactile ne doit être nécessaire.

## De M73 à M78, utiliser le sac pendant un combat

| Étape | Fonction visée | Contrôle principal |
|---|---|---|
| M73 | Adapter la légende du sac au volet ouvert | Vérifier le retour depuis la visée, les fioles et le journal. |
| M74 | Autoriser la consommation manuelle de la rosée | Calculer le soin de DewVial.java selon les PV maximum et conserver le secours automatique à dix gouttes. |
| M75 | Consulter les effets actifs et leur durée | Distinguer les états bénéfiques et les malus sans avancer le tour. |
| M76 | Regrouper les fioles et les runes identifiées dans un carnet | S’appuyer sur les consommations enregistrées et garder secrets les effets inconnus. |
| M77 | Ajouter un raccourci direct vers le dernier consommable utilisé | Préserver le fonctionnement de B maintenu et gérer un stock épuisé. |
| M78 | Qualifier les commandes et la persistance | Vérifier les quatre classes, les refus et les reprises, avec et sans carte. |

Les références sont DewVial.java, les effets temporaires de Hero.java et l’identification des objets dans Potion.java et Scroll.java. La priorité reste de limiter le nombre de gestes, de ne jamais dépenser une ressource en parcourant un menu et de conserver les anciennes parties.

## De M79 à M84, cultiver et lancer des graines

| Étape | Fonction visée | Contrôle principal |
|---|---|---|
| M79 | Viser depuis le menu des graines et lancer en ligne droite | Ne consommer la graine qu’à la confirmation sur une case libre visible. |
| M80 | Permettre les diagonales et guider le regard pendant le lancer | Empêcher les tirs à travers les angles fermés et conserver la position du héros. |
| M81 | Donner une source de graines de racine à chaque région | Éviter la double récolte, respecter les anciennes cartes et la limite du stock. |
| M82 | Déployer la racine et absorber les dégâts tant que le héros reste immobile | Tenir compte des déplacements, des reprises et de l’épuisement de la protection. |
| M83 | Améliorer le suivi des plantes et le guide de survie | Afficher la plante active et son étage sans révéler les lieux inconnus. |
| M84 | Qualifier les variantes de terrain, les trajectoires et les protections | Désamorcer les combinaisons invalides, reprendre en RAM et sur carte, terminer une campagne. |

Dans Plant.java, la graine peut être lancée et germe au point visé. Earthroot.java lie la protection végétale à la position et au montant absorbé. La visée doit fonctionner au stick et aux quatre boutons sans immobiliser le jeu si aucune case ne convient.

## De M85 à M90, rendre les classes distinctes dès le départ

| Étape | Fonction visée | Contrôle principal |
|---|---|---|
| M85 | Refaire la sélection des quatre héros avec un repère visible et les aptitudes de départ | Vérifier les changements de classe, les deux sens du stick, la graine et le crédit. |
| M86 | Faire reconnaître la cartographie au voleur dès le départ | Respecter la permutation de KA et YR et la découverte normale pour les autres classes. |
| M87 | Renforcer le soin de la chasseuse par la rosée et ses attaques à distance avec la force | Vérifier le plafonnement et la cohérence entre prévision et effet. |
| M88 | Expliquer les bonus du guerrier et du mage et contrôler leur progression | Couvrir les repas, les recharges et le retour depuis les menus. |
| M89 | Montrer un bilan à la victoire ou à la mort | Lire les données de la partie sans provoquer de reprise involontaire. |
| M90 | Qualifier les quatre classes et la fin de partie | Réunir les parcours, les sauvegardes, les scénarios d’échec et la reprise avec ou sans carte. |

Les aptitudes sont tirées de HeroClass.java et des classes d’objets de l’archive utilisateur. Les bonus qui fonctionnent déjà dans la ROM sont à préserver, en particulier le soin du guerrier au repas et la récupération d’une charge du mage.

## M91 et qualification finale

M91 rend les améliorations visibles sur les quatre héros, au repos, en marche et en combat. Contrôler les paliers, la récompense du forgeron, les tenues après le roi et le retour depuis une ancienne sauvegarde. La qualification suivante doit vérifier les parcours complets avec le rendu retenu et les changements de classe. En cas de régression, conserver la dernière version validée pour la diffusion.

## M92 • Contrôle des reprises et de l’affichage

Réunir les 26 étages, les équipements évolutifs et le correctif des chiffres de fin de partie. Vérifier la montée depuis le temple, la reprise sur carte et en RAM, les quatre personnages et la fin d’un crédit sans carte. Conserver les anciens fichiers PD68. Le rapport M92 précise les résultats et les limites des essais.

## M93 • Lisibilité et graines limites

Distinguer les commandes et les résultats du parcours sur le bandeau de fin. Maintenir la priorité du crédit MVS. Vérifier la génération, l’écriture et la reprise aux deux extrêmes du compteur de graine.
