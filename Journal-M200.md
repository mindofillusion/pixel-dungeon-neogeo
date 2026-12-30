# Pixel Dungeon sur Neo Geo · Carnet de la troisième roadmap

[Accueil](README.md) · [English report](Report-M200.md) · [Rapport](Rapport-M200.md) · [Résultats](Validation/README.md)

## M94 · Mesure initiale des commandes
Les trois variantes ont été recompilées avec le même moteur de jeu que M93. Le script cadence.py injecte les commandes au port 1 de Geolith sur le SER5, puis observe le compteur de tours et la position en mémoire sans modifier la partie. Les numéros d’image ci-dessous commencent au premier appel du cœur où la commande est envoyée. Ils ne mesurent pas la latence d’un écran ou d’une manette physique.

Graine 1, guerrier, premier étage, AES avec carte et MVS sans carte. En tenant la droite pendant 26 images, le personnage se déplace aux images 1, 12 et 23. Ses PV passent de 30 à 24, puis 22 et 22. Après relâchement, aucun tour en 20 images. D seul maintenu pendant 36 images coûte un tour puis une nouvelle pression en coûte un autre. Le scénario de la ROM Finale atteint la surface avec l’Amulette en 10 122 images. Le premier lancement du scénario de borne a omis le paramètre ram. Le contrôle des préconditions a refusé cette configuration avant le test de crédit, puis le scénario a été relancé avec borne.py mvs arcade ram.

## M95 · Interrompre la marche en cas de blessure
Quand le héros vient de subir un impact pendant une marche répétée, la temporisation de répétition prend la valeur réservée 65535. Le relâchement du stick et de D la remet à zéro. Une nouvelle impulsion directionnelle permet aussi de repartir dès que l’animation est terminée. Cette valeur est volatile. Le format de partie, la graine et les cartes restent inchangés. Le code compilé IR68 passe de 7 300 à 7 354 octets. La taille de chaque ROM reste de 3 411 968 octets.

M94 a également bouclé les 26 étages sur la borne MVS sans carte, avec un crédit et effacement de la session après victoire, en 25 298 images. Le compteur d’erreurs du banc est resté à zéro.

M95 a passé le test sur AES avec carte et sur MVS sans carte. Sur 60 images à droite le héros blessé s’arrête à la case 166 avec 24 PV. Une nouvelle impulsion après relâchement rejoint la case 167 avec 22 PV. D seul conserve son fonctionnement. Les tests de titre MVS et de graines limites AES passent.

M95 a aussi terminé la Finale et la campagne MVS payante sur le SER5, avec un crédit et sans carte. Les six contrôles initialement prévus sont passés.

## M96 · Une pression brève sur B ouvre le sac après le déplacement

Sur M95, une seule image de B trois images après le début du pas laissait le personnage en exploration. Le scénario tampon.py reproduit cette perte de commande. Sur M96, l’entrée filtrée conserve une pression de B seul jusqu’à la fin du pas. Une autre commande l’annule. Le jeu ne mémorise ni direction, ni attaque, ni consommation d’un objet. Le tampon réutilise le compteur de maintien hors du menu. Aucun octet supplémentaire n’est sauvegardé.

Le premier essai en Rust a provoqué une erreur interne dans la sortie assembleur LLVM 19 pour le 68000. Deux formulations de cette fonction ont rencontré le même problème. Le traitement se fait donc dans engine.s, à la suite du filtrage de la manette par la borne et le repos. Aucun changement de compilateur ou de bibliothèque n’a été nécessaire.

Sur le SER5, l’impulsion ouvre le sac à la case 166 sans deuxième tour sur AES et MVS. Le test du maintien initialement limité à 23 images était trop court pour inclure le déplacement et le délai du raccourci. Avec 35 images de maintien, le raccourci 30 apparaît au deuxième tour. Le scénario raccourcis.py confirme le comportement depuis le repos. Les salles, ambiances, six anciennes cartes, cadence, Finale et parcours MVS sans carte passent également.

## M100 · Des couloirs décalés

Le plan 6, réservé aux nouvelles parties, décale certains tronçons d’une case perpendiculairement à l’axe entre deux pièces. Les deux coudes se trouvent à trois cases des centres. La porte médiane conserve son index dans le masque des douze liaisons. Les arêtes absentes restent disponibles pour les passages secrets. Le calcul relit deux bits du générateur après le dernier tirage, sans en effectuer un de plus. Le contenu des coffres, les emplacements des créatures et les tirages ultérieurs restent ainsi indépendants de ce tracé.

La version du plan est l’octet 169 du bloc de 832 octets. Les versions 0 à 5 continuent de générer leurs couloirs droits même en entrant dans un nouvel étage. Les anciens programmes qui ne connaissent pas le plan 6 peuvent refuser une nouvelle sauvegarde. Conserver une copie de la carte avant de changer de ROM. Les cinq arènes et le temple conservent leur géométrie.

Le modèle indépendant reference.py a vérifié la connexité sur 26 624 étages pour les graines 1 à 1 024. passages.py a contrôlé 4 901 raccourcis cachés, avec 20 plans déjà entièrement reliés. geometrie.py compare séparément les versions 5 et 6 sur les graines 0 à 1 023, 65 534 et 65 535. Parmi 20 520 étages ordinaires, 20 470 changent et 91 448 portes sont déplacées. Le plus court chemin entre escaliers varie de −6 à +12 cases. Il reste de même longueur dans 9 783 cas. Ces mesures concernent le modèle Python. Le banc Geolith confronte ensuite les 1 024 cases et les index de porte au modèle sur les étages parcourus.

Sur le SER5, le parcours MVS payant sans carte retrouve la surface en 25 788 images avec un crédit, contre 25 298 pour le parcours M96. La Finale utilise la carte préparée au 25e étage et atteint la victoire en 10 122 images. Les cinq nouvelles cartes de référence M96-1 à M96-5 ont été créées sur le SER5 avec la ROM M96 et le script ambiance.py.

Les trois ROM M100 ont été reconstruites dans un répertoire vierge. Les comparaisons binaires et les empreintes des trois copies du SER5 concordent avec les fichiers locaux. La campagne AES rejoint la surface en 25 494 images. Le contrôle des quatre classes, du défi, de D maintenu et des reprises passe, ainsi que l’ouverture des passages secrets sur les deux axes. La porte 0 de la première graine passe de la case 170 à la case 138. Le scénario MVS sans carte vérifie son ouverture, son franchissement et sa restauration en RAM. La première tentative d’import AES n’a pas trouvé les fichiers M96 car l’archive de transfert avait été réutilisée avant la fin de la file d’attente. Les cartes ont été remises dans le dossier du banc et le test remis en file.

### Qualification M100

Le SER5 a terminé les 105 scénarios distincts de cette série après correction du banc. Le scénario des provisions attendait le manque d’argent après l’achat de l’ankh. Avec les nouveaux combats, le mage avait encore sept pièces et une ration coûte six pièces. Le magasin a correctement signalé le sac plein. Le test vérifie désormais la priorité du prix par rapport à la capacité et provoque ensuite le refus d’une carte à douze pièces. Les deux configurations sont passées. Les cinq cartes M96 ont retrouvé leurs positions de porte et les 832 octets de référence. Un des 105 scénarios est le contrôle Python des passages sans émulateur.

## M101 · Contours des salles

Les nouvelles parties utilisent le plan 7. Le tirage des extensions d’une pièce détermine aussi sa forme. Les six salles secondaires peuvent rester rectangulaires, avoir un contour octogonal, s’élargir aux extrémités de leur axe horizontal ou former une galerie de sept cases sur cinq. L’entrée, la sortie et la salle centrale gardent leur implantation. Les nouveaux gabarits laissent un cœur de cinq cases sur cinq aux objets, aux décors et aux accès. Les anciens plans conservent leurs dimensions.

Les douze scénarios Geolith M101 ont réussi. Sur les graines 1 à 5 au premier étage, contours.py relève respectivement 36, 43, 75, 30 et 53 différences de sol ou mur, avec les mêmes portes. Il vérifie la reprise en RAM sur MVS sans carte et sur carte en AES, puis l’import de cinq cartes du plan 6 générées sur M100. Les parcours AES, MVS payant sans carte et Finale ont atteint la surface en 25 494, 25 788 et 10 122 images.

## M102 · Des régions plus ou moins ouvertes

Le plan 8 conserve les huit chemins nécessaires pour relier les neuf salles. Sur chacune des quatre occasions de former une boucle, la prison accepte un tirage sur huit, les grottes quatre sur huit et la cité six sur huit. Les enfers gardent un arbre sans boucle avant la découverte du passage secret. Les égouts conservent le tirage antérieur. Ailleurs, le jeu limite les boucles à trois afin de garder au moins une arête disponible pour un passage caché. Le niveau 21 reste paisible et sans passage caché. La variation de tracé ne modifie pas le nombre de tirages.

regions.py a comparé 2 056 plans ordinaires par région entre les versions 7 et 8. Le nouveau trajet moyen en quatre directions mesure 42,65 pas dans les égouts, 43,54 en prison, 41,64 dans les grottes, 40,97 dans la cité et 44,76 dans les enfers. Il s’agit du chemin entre escaliers, hors fouille et combat. Les 2 056 plans des enfers ont exactement huit liaisons. Le test indépendant reference.py vérifie 26 624 étages et passages.py vérifie 4 917 passages. Sur Geolith la campagne AES et la Finale réussissent en 24 464 et 10 122 images.

M102 a aussi réussi le parcours MVS en un crédit sans carte, avec purge après victoire en 24 758 images.

## M103 · Une réserve derrière le passage secret

Le plan 9 ajoute une pièce de trois cases sur trois dans un des quatre espaces libres entre les salles. La fouille avec D révèle l’ancien passage puis une branche perpendiculaire de trois cases. L’entrée est toujours au milieu du passage, y compris si le couloir découvert est vertical. Sur les plans plus anciens, l’action se limite toujours à ouvrir la liaison. La position du coffre est recalculée depuis la liaison, sans tirage supplémentaire.

Le bit 2 du mot des coffres de chaque étage indique si le coffre supplémentaire est vide. Les deux autres coffres gardent leurs bits respectifs 0 et 1. L’ouverture avec A rapporte quatre pièces sans potion, événement de quête ou mimique. Le bloc de sauvegarde reste de 832 octets. passages.py vérifie sur 4 917 passages que les douze cases de la réserve et de sa branche étaient des murs, que la salle est accessible et que son centre est à cinq pas de la jonction.

## M104 · Retour sonore de la fouille

L’ancien pilote s’arrêtait au numéro de message 280. Les messages plus récents qui ont déjà un bruitage associé pouvaient donc rester silencieux, dont le message 458 de la réserve. Le 68000 vérifie désormais la longueur réelle de la table assemblée. Le travail utilise les mêmes 18 bruitages ADPCM-A. Aucun morceau de musique n’a été ajouté. Une reconstruction indépendante a reproduit les trois ROM à l’octet près.

M102 a terminé tous ses dix scénarios, dont l’expédition avec détours et retour en 33 907 images. M103 a reproduit la perte du son de découverte sur la graine 4. Le banc a aussi révélé un refus de la sauvegarde après ouverture du nouveau coffre en RAM comme sur carte. La lecture a renvoyé le message 37 sur ces deux configurations. M103 et M104 ne doivent pas être diffusées.

## M105 · Restaurer la chambre après ouverture

Le contrôle de cohérence des étages appliquait encore une limite de deux coffres. Le nouveau contrôle n’accepte le troisième bit que sur un plan 9 ou ultérieur, hors arène, temple et marché paisible, avec au moins une ouverture dans le masque des douze liaisons. Il refuse les bits supérieurs. Ce contrôle ne reconstruit pas tous les plans pendant la lecture. Le test validite.py ajoute trois cas de données incohérentes, avec une somme de contrôle recalculée.

Les quinze contrôles M105 ont réussi sur le SER5. Le test de reprise retrouve le coffre vide sans second gain, sur carte en AES et en RAM sur MVS sans lecteur. Une partie M100 garde son simple passage sans réserve. Le message de découverte 458 émet la commande sonore 46. validite.py constate le refus de cent cartes incohérentes en préservant la partie. Les parcours complet, Finale et MVS payant atteignent tous la surface.

## M106 · Les coffres sur la carte du sac

Les trois bits libres du registre volatile found45 mémorisent la découverte des trois coffres. Un C apparaît lors de l’ouverture du sac si la case exacte a été vue et que le coffre est encore fermé. Le héros et les escaliers restent prioritaires et les points de quête conservent leurs symboles. Ce souvenir est recalculé en entrant dans un étage ou en chargeant la partie. M106 a passé six scénarios sur le SER5. butin.py lit directement la carte FIX, sur AES et MVS sans carte. Il vérifie que le repère ne révèle pas un coffre hors de vue, qu’il disparaît à l’ouverture et que la consultation ne modifie pas la sauvegarde.

## M107 · Indication de direction

La fouille annonce la direction du coffre depuis la bifurcation. Cette indication réapparaît au carrefour tant que le coffre est fermé. Le programme conserve deux mots volatils en RAM et les recalcule à la génération. Les six scénarios M107 ont réussi. Les graines 4, 6, 9 et 13 du premier étage donnent respectivement droite, gauche, bas et haut sur le bandeau. Les tests comparent les caractères avant et après reprise, puis vérifient la disparition de l’indice.

## M108 et M109 · Réserves et contrôle des accès

Les réserves se distinguent par la forme de leurs angles. Une chambre aux angles en eau contient une potion de soin supplémentaire et une chambre aux quatre angles maçonnés donne une ration supplémentaire. Si le stock correspondant est plein, le coffre verse les quatre pièces sans dépasser la capacité. L’aspect et la récompense proviennent du même calcul sur la graine et l’étage, sans nouveau tirage.

Les onze contrôles M108 ont réussi sous Geolith. Le test de qualification M109 utilise la même ROM avec le script liaisons.py. Il couvre les douze positions de passage secret, les quatre emplacements de réserve et les quatre valeurs du tirage. Sur le SER5, le trajet par le port 1 prend 6 936 images en mode MVS sans carte. Chaque passage est découvert puis emprunté, le coffre ouvert et la partie reprise depuis la RAM.

## M110 et M111 · Passerelles sur le gouffre

Le plan 10 ajoute un quatrième type de chambre. Trois planches de passage sont bordées de six cases de gouffre. Le héros et les monstres terrestres ne peuvent pas entrer dans le vide. Le jeu ne simule pas de chute à l’étage inférieur. Le marquage utilise les cases 44 et 45 selon l’axe et le code de collision 12 pour le vide. Le temple garde ses deux éléments décoratifs historiques. Trois tuiles C sont dessinées hors ligne par art.py et les palettes 252 et 253 distinguent la vue directe et le souvenir. Le déplacement du code a fait dépasser la portée relative du branchement vers update dans diablotin.inc. Un saut absolu 68000 remplace ce branchement, sans changement du compilateur.

Sur M110, le test des deux orientations a détecté une écriture en dehors du couloir prévu. Le registre d1 qui contenait le pas signé avait été utilisé pour la dernière case de la pièce. M111 affecte d3 au tracé de la chambre. Le contrôle pont.py vérifie maintenant le nombre exact de cases de gouffre et de passerelle ainsi que l’absence de modifications hors de la zone. La ROM intermédiaire M110 est exclue de la diffusion.
M111 a été reconstruite dans un répertoire vierge avec trois résultats binaires identiques. La première vérification de la zone de modification a détecté une seconde action de la commande de fouille. Sur la graine 7, la case 559 est également à portée du piège 494. Le scénario vérifie désormais la révélation de ce piège et l’absence de tout autre changement hors de la zone. Il lit également les numéros de tuiles dans la VRAM.

Au dernier passage, les 17 scénarios distincts M111 sont passés. La lecture VRAM donne 3433 et 3432 pour les planches horizontales et verticales et 3431 pour le vide. Sur la graine 7, seule la case du piège 494 change en dehors de la réserve et du raccourci. Sur la graine 11, aucune autre case ne change. Les captures des deux orientations ont été examinées. La reprise fonctionne sur les planches en RAM et sur carte.

## M112 · Désamorçage à distance

Une graine peut atterrir sur un piège déjà révélé, en respectant les règles de portée et de visibilité du lancer. Une case encore secrète reste interdite pour éviter de détecter les pièges avec la mire. La confirmation en A neutralise la dalle puis laisse la plante sur cette même case. B annule sans dépense. Le jeu enregistre l’état désamorcé et la position de la plante dans les champs existants. Un appel de seed49 passe en adressage absolu pour rester dans les limites du 68000.

Les sept contrôles M112 ont réussi. Avec le guerrier en graine 5, le banc vise la case 166 depuis 165 et vérifie l’annulation, la perte d’une graine et le coût d’un seul tour à la confirmation. Après reprise, le héros déclenche la plante sans subir le piège. Les captures du viseur et de la plante ont été examinées. Les 144 essais de trajectoire donnent 72 cibles possibles et 72 refus.

## M113 · Attirer un adversaire sur un piège

Les créatures qui poursuivent le héros peuvent entrer sur une dalle révélée. Le piège est consommé et inflige immédiatement quatre points de dégâts pour la foudre, trois pour le venin et cinq pour les flammes. Les effets prolongés du héros restent distincts. Un crabe interrompt son déplacement si son premier pas rencontre une dalle révélée ou une plante active.

Les huit essais M113 réussissent sur le SER5. Le rat de départ suit le héros sur la case 166. Sur les graines 1, 2 et 3, ses huit points de vie deviennent respectivement quatre, cinq et trois. Sur la graine 4, une première attaque le laisse à trois points et la décharge le tue. Le héros reçoit deux pièces. Les tests répètent le trajet après reprise puis vérifient le cadavre ou les points de vie restants et la dalle désactivée.

## M114 · Pièges sur le plan et aide de proximité

Le sac indique les pièges révélés avec un X rouge. La consultation du plan ne découvre aucune dalle. Le code de l’aide et celui du désarmement utilisent le même contrôle de portée. Les huit contrôles ont réussi. danger.py lit la tuile FIX 0x3058 après la première fouille et après reprise, puis vérifie son retrait à la seconde fouille pour les trois types de pièges.

## M115 · Se rincer sans quitter sa case

À côté de l’eau, une pression sur D sans direction remplace la fouille par un rinçage lorsque le héros brûle ou subit de l’acide. Le rinçage prend un tour et intervient avant les dégâts de ces deux effets. Il ne neutralise pas le poison. Seules comptent les quatre cases orthogonales. Le coût d’une action laisse aux ennemis la possibilité de répondre.

Les dix scénarios M115 sont passés. La graine 3 donne une case sèche et des dégâts de brûlure normaux. Avec les graines 9 et 24, l’eau au sud ou au nord permet de conserver les 27 PV après le déclenchement du piège. Ces trajets ont été rejoués après reprise en RAM et sur carte. La campagne payante sans carte atteint la surface en 24 758 images avec un crédit.

## M116 · Lire le combat de Goo

La récupération de Goo sur l’eau existait déjà. Le nouveau bandeau la signale tant que le gardien est visible sur le bassin. La possibilité de se rincer et les alertes de choc sont prioritaires. Avec la carte historique 05-Goo, le SER5 observe 62, 63 puis 64 PV pour le gardien pendant la charge. Après deux frappes, le héros a onze PV et trois tours d’acide. D supprime l’acide sans perte de vie et le message de la prochaine charge reprend la priorité. L’essai a été répété après restauration.

Les neuf contrôles M116 ont réussi, y compris les quatre personnages et la remontée AES en 24 464 images.

## M117 · Conduction de la baguette

La baguette du mage reçoit deux points de dégâts supplémentaires si la cible est sur une case d’eau. Le sol du tireur ne compte pas. Cette règle d’adaptation s’applique au tir, sans ajouter de coût ni d’effet persistant. La visée consulte la même case que le calcul du projectile. Les sept scénarios sont passés. La lecture de la puissance du tir donne 9 sur le sol et 11 sur l’eau avec le mage et 5 avec le guerrier sur cette même case. La graine 2 du mage atteint la surface en 23 744 images.

## M118 et M119 · Prévision du tir et contrôle à la manette

Pour les ennemis ordinaires, le bandeau de visée donne maintenant la puissance avant limitation aux points de vie restants. La fonction de calcul est commune à la visée et au tir. Le soin de la baguette verte, la consommation de charges et la recharge sont réservés au tir confirmé. Les combats des gardiens gardent leurs propres règles de protection et ne présentent pas cette estimation.

Le scénario prevision.py vérifie sur AES et MVS les valeurs 5, 9, 7 et 2 des quatre héros face au premier rat à bout portant. Le contrôle complémentaire de la carte M49 vérifie sept points sur une cible endormie. L’annulation conserve la partie à l’octet près, puis la confirmation retire la quantité attendue dans la limite des PV restants. Les captures de la mire du mage, de l’indice de piège et du combat de Goo ont été examinées.
Une reconstruction séparée M118 a donné trois fichiers identiques aux ROM du banc. La campagne AES rejoint la surface en 24 464 images. Le test de la mission du fabricant sur la graine 1 confirme que le tir feu enlève sept points et le tir vert cinq, avec un gain de deux PV par rapport au même tour sans soin.
La série courte M119 a passé ses 18 contrôles, dont la victoire en Arcade MVS sans carte en un crédit, sur 24 758 images.

## M120 et M121 — Repli et vol

Dans l’archive de Watabou, Scorpio.getCloser appelle getFurther à la chasse. Le scorpion Neo Geo tente désormais un pas cardinal qui le ramène à deux cases. Une visée abandonnée et un déplacement sont deux actions distinctes. Les obstacles, les escaliers et les autres occupants bloquent la fuite. Le repli utilise la recharge existante, ce qui laisse un tour au joueur. Les dalles et plantes agissent sur la destination. Le test scorpion.py sur AES et MVS a reproduit la fuite de 495 en 496 à l’étage 23, la recharge conservée par la carte, le retour en visée et la poursuite au contact. L’interruption à distance reste opérationnelle.

Bat.java combine vol et vitesse élevée. Pour conserver le rythme du tour à la manette, la chauve-souris peut réduire les deux écarts en un seul pas. Il faut une destination libre et au moins un côté libre. Le mimique conserve sa marche normale. Depuis la carte Tengu, vol.py sur AES et MVS suit la première chauve-souris du 11. Elle évite l’escalier en 165, passe en 166 puis vole vers 197 lorsque le joueur atteint 228. La même trajectoire est rejouée après lecture de la carte. La position reste exacte après copie et restauration RAM.

## M122 — Dalles et vol

Le même test de type sépare les chauves-souris des mimiques pour le déplacement et le contact avec le sol. Une chauve-souris survole une dalle révélée ou une plante sans les consommer. Sur Geolith en AES et MVS, survol.py fait découvrir la dalle 166 du 11 puis vérifie la vie de la chauve-souris, le terrain 25 et l’octet 485 à 1 avant et après reprise. Une fois la case libérée, le piège est toujours actif. Les tests de dalles sur les rats restent distincts.

## M123 et M124 — Contournement et lecture du danger

Quand un gnoll est aligné et bloqué, il sonde la case latérale puis la case de progression sur ce flanc. Il se déplace d’un seul pas et réévalue la situation au prochain tour. Si aucun passage ne convient, il reste en place. Le scénario flanc.py part du titre et montre le contournement de l’escalier 165 au niveau 3. Depuis 133 le gnoll passe par 134 puis 166 en deux actions, avec la même séquence après restauration AES sur carte ou MVS en RAM.

L’examen tient compte de la distance des éclats, de la recharge des entraves et des trois situations du scorpion. L’indication du sommeil reste prioritaire. Les tests de M124 ont réussi sur les dix scénarios sélectionnés du SER5. Lecture des lignes FIX et contrôle des 832 octets avant et après consultation dans avertir.py, scorpion.py et survol.py. Les captures du scorpion en recharge et du vol sur le piège sont lisibles sur deux lignes.

## M125 — Éclats lors d’une mort sur le terrain

La mort sur une dalle ou une plante passait à côté de la règle des squelettes. Une routine commune conserve la position avant de libérer l’emplacement, crédite l’or, applique les éclats à une case puis vérifie la survie du héros avant le prochain adversaire. Le mimique en est exempt. eclats.py reprend la carte Goo, rejoint la prison, affaiblit le squelette à 3 PV et le conduit sur la dalle incendiaire en 826. Résultat AES et MVS identique après chargement, de 34 à 32 PV et de 102 à 104 pièces, avec un seul mort. La reprise RAM laisse la dalle désactivée.

## M126 — Potion des cavernes

Dans Bat.java, la probabilité d’une potion de soin est de 0,125. L’adaptation utilise les trois bits bas de la somme graine + 5 × profondeur + 3 × emplacement. La valeur zéro accorde une potion, avec un plafond de 99. Le premier passage du bit de mort de 0 à 1 déclenche la remise automatique. Le mimique est exclu. Aucune case de sauvegarde supplémentaire et aucun tirage dans la séquence des attaques.

Le scénario vampire.py sur AES et MVS a comparé deux éliminations depuis la même carte du 11. Le stock passe de 10 à 11. Les mots 68 et 202 sont cohérents, y compris au retour de RAM et de carte, et la recherche suivante ne duplique rien. La campagne AES de M126 rejoint la surface en 24 444 images.

## M127 — Ravitaillement

Les probabilités de Crab.java et Monk.java sont adaptées à une ration sur six et une sur douze. Le crabe donne directement de quoi manger, sans cuisson ni nouvel objet au sol. Le calcul utilise le reste de la somme graine + 5 × profondeur + 5 × emplacement + 3. La règle s’applique aussi à la mort sur le terrain. Le sac reste limité à cinq rations.

Sur le SER5, vivres127.py sur AES et MVS a suivi la graine 1 du titre au premier crabe puis repris DM-300 pour atteindre le premier moine. Les deux cas passent de quatre à cinq rations. Le gain est reproduit depuis la carte avant le combat et ne se répète pas après reprise RAM du combat gagné. Une reconstruction isolée restitue les trois ROM à l’octet près.

## M128 et M129 — Entraves à la manette

Les 14 contrôles M127 passent, dont retour à la surface sur AES et victoire en un crédit sans carte. Lors du désarmement ou du charme, la ligne basse compte en actions. Une alerte de tir garde la priorité. La visée prévient du blocage par charme tout en gardant la consultation possible.

Depuis les cartes DM-300 et Cité, entrave.py vérifie sur Geolith AES et MVS les deux libellés, leur stabilité sur 120 images, la restauration à deux puis à une action, l’expiration et l’annulation de la visée. riposte.py vérifie les effets réels. Le tir refusé ne coûte ni tour ni munition. Au corps à corps, la cible charmante conserve ses 12 PV et le compteur passe de deux à un. Le calcul du coup désarmé conserve le bonus du guerrier. Le premier lancement de ce dernier script a révélé une découpe incorrecte du préambule Python, corrigée avant les deux passages réussis.

## M130 à M132 — Armes et protections

Les deux premiers coffres ordinaires de chaque étage 1 et 2 servent de preuve de possession. L’équipement initial correspond au code zéro pour conserver les dégâts des anciennes parties. Les octets 276 et 277 de la réserve PD68 contiennent respectivement l’arme et la protection, avec les codes 0 à 2. Les données de racine en 272 à 275 et les fiches à partir de 280 restent intactes. L’équipement initial, la dague et la masse partagent le grade d’arme. La protection initiale, le cuir et la plaque partagent le grade d’armure. B annule gratuitement. A sur un objet fermé ou déjà porté laisse le menu intact. Un changement effectif dépense une action avec riposte.

La routine de contact Rust applique le profil avant la force et la maîtrise. La dague et la masse ne modifient ni les tirs ni les règles particulières des gardiens. Le désarmement ignore les deux modificateurs. Sur les attaques ordinaires et les dards de scorpion, le 68000 applique le cuir ou la plaque avant les réductions de forge et de grade. Le plancher à un point reste en vigueur avant la racine.

M130 a passé six scénarios. M131 et M132 en ont passé sept chacune. Sur Geolith AES et MVS, profils131.py compare le même adversaire de huit PV après le passage au niveau 2. Les trois parcours enlèvent respectivement six, quatre et sept points, le modèle tenant compte de la parité du tour de changement. cuir.py garde la dague et compare les protections au niveau 3. Pour un coup de deux, le cuir laisse passer un point et la plaque trois. Les tests de carte invalide comptent désormais 108 refus, dont huit sélections impossibles avec un CRC recalculé. Aucun changement dans IR68. Les appels trop éloignés pour le déplacement relatif du 68000 ont reçu un adressage absolu dans le jeu.

## M133 à M135 — Découverte et comparaison

Le joueur découvre les commandes d’équipement sur la deuxième ligne lors de l’ouverture des quatre coffres concernés. Le premier essai SER5 a isolé un défaut au coffre d’entrée de l’étage 2. Son message de récompense porte le numéro 59, ce qui privait le cuir de son indication. Après correction les quatre annonces apparaissent sur AES et MVS sans carte. Le lecteur hors ligne lire_carte.py affiche l’équipement et refuse les combinaisons incohérentes avec les coffres.

La vérification M134 utilise la carte Cité. Sur une même visée au niveau 23, plaque.py vérifie cinq points perdus avec la protection initiale, six pour le cuir et quatre pour la plaque après rechargement. Les huit contrôles M133 et M134 passent. L’examen M135 indique le modificateur de l’arme si la cible n’a pas d’avertissement prioritaire. seuil.py en AES et MVS part de huit PV, utilise le boomerang à une case pour tomber à six et mesure les deux profils au contact. L’examen restitue à chaque fois les 832 octets sans modification et le sens des deux bonus s’inverse au seuil. Les captures du sac dague et plaque et de la fiche du rat à six PV confirment la lisibilité.

Une vérification complémentaire du lecteur a porté sur neuf combinaisons d’équipement et quatre incohérences avec CRC recalculé. Les copies construites en mémoire à partir de la carte Cité donnent le même texte en image brute de 832 octets et en carte de 2 048 octets. Aucun fichier de jeu n’a été modifié.

## M136 — Risque du dard

La ligne rouge de visée calcule le risque avec la même fonction de protection que le scorpion. Elle lit le sceau et la racine sans les consommer. Sur Geolith AES et MVS, plaque.py vérifie que les valeurs affichées 05, 06 et 04 correspondent aux pertes réelles avec les trois tenues. Le test garantit aussi que trente images d’attente laissent les 832 octets inchangés. La capture SER5 de l’étage 23 montre la ligne complète après reprise avec la plaque.

## M137 à M139 — Comparaison et campagne équipée

Le grade commun aux trois armes ou aux trois protections est affiché sur chaque ligne de comparaison. Le guide intégré rappelle l’accès par C. Dans l’arsenal, C bascule entre arme et protection en présentant l’objet porté. Le survol d’un autre objet reste sans effet. grades.py vérifie sur carte Cité les six lignes avec les grades +1 et +2. bascule.py confirme le retour sur l’équipement dans les deux sens et l’intégrité de la RAM et de la carte. Les sept scénarios M137 passent. M138 et la campagne M139 totalisent huit succès.

chargeur.py suit une vraie partie depuis la sélection du guerrier. La masse est équipée au premier étage, le cuir au deuxième, la plaque au 21. À chaque changement, la partie est sauvegardée puis relue et comparée à l’octet près. La masse +2 et la plaque +3 atteignent Yog, puis le héros rapporte l’Amulette à la surface. Le parcours AES complet représente 24 566 images.

## M140 à M142 — Gravure d’arme

Les deux familles de runes ont désormais un usage alternatif. C ouvre une confirmation montrant la pièce en main, le stock et le coût. A dépense un exemplaire et une action. Les effets s’inspirent de Leech et Shock de l’archive, avec des règles adaptées au tour par tour. KA rend jusqu’à deux points de vie par élimination ordinaire au contact. YR ajoute deux points si l’adversaire est dans l’eau. Ni le tir ni les combats de gardiens ne passent par ce calcul. Le désarmement le suspend.

L’octet 278 contient trois paires de bits, en partant du poids faible pour l’arme initiale puis la dague et la masse. Dans chaque paire, 0 garde l’arme neutre, 1 indique KA et 2 indique YR. Une gravure ne peut être remplacée. Le jeu refuse le code 3, les deux bits de réserve, les objets absents et une consommation supérieure aux exemplaires collectés. La lecture et la gravure partagent le stock. Seule la lecture identifie l’effet du parchemin, qui dépend toujours de la graine.

Sous Geolith sur le SER5, M140 a passé sept scénarios et M141 six, dont 120 refus de cartes incohérentes et un retour de la Finale. M142 a passé sept scénarios. gravure.py vérifie l’annulation, le refus, la reprise et deux armes portant des gravures différentes. vampirisme.py compare deux combats de durée identique au tour 75, avec 23 PV sans gravure et 25 PV avec KA. foudre.py compare les graines 1 et 11 dans la même situation à l’étage 3. La différence est nulle à sec et de deux points sur l’eau. Le lecteur hors ligne contrôle aussi le stock et nomme chaque arme gravée.

## M143 à M145 — Cartographie, destination et soins

La lecture magique du plan suit le principe de ScrollOfMagicMapping.java. Elle dévoile les pièges intacts, laisse les dalles déjà neutralisées inactives et ouvre la liaison secrète si elle existe. Les cartes de la boutique gardent leur portée initiale. Le test decouverte.py des graines 1 et 11 contrôle la réserve, le pont, la restauration et l’ouverture du coffre. Une capture de l’étage 1 confirme la présence des deux croix sur le plan. Les sept scénarios M143 ont réussi.

Une fois la téléportation identifiée, la recherche de destination est commune à la lecture et à la marque T. Elle exclut le joueur, les ennemis, la plante et les cases spéciales. Le test destination.py n’observe aucune marque avant la première lecture. Après reprise, le point annoncé à l’étage 21 correspond à l’arrivée sur AES et MVS. Les huit contrôles initiaux de M144 ont réussi.

La fiole de guérison identifiée annonce les PV manquants avant riposte. guerison.py vérifie sur les deux systèmes le secret initial, la valeur zéro à pleine vie, huit PV manquants au 22, l’annulation sans consommation et le résultat après reprise.

En préparant la qualification, trois collisions entre noms de scripts récents et anciens ont été corrigées. Les contrôles historiques armes.py, provisions.py et secrets.py sont conservés à côté de profils131.py, vivres127.py et decouverte.py. Le mage du test de magasin atteint désormais la limite de cinq rations grâce au crabe. Le scénario vérifie cette limite et lui fait prendre un repas après Goo. Avec sept pièces après l’ankh, le sac plein empêche l’achat à six et le prix empêche les achats à dix et douze. Les contrôles AES et MVS sans carte confirment les trois refus sans débit.
Les sept contrôles M145 sont passés. La reconstruction dans un répertoire isolé donne les mêmes empreintes pour les trois cartouches.

## M146 à M149 — Pureté et alchimie

La pureté dissipe le nuage de DM-300 et empêche son renouvellement pendant la protection. Le choc reste indépendant. À partir de la carte du niveau 15, nuage146.py compare l’attente qui coûte trois PV au héros de 32 PV avec la prise de pureté qui conserve ces 32 PV. Le compteur de choc reste à un et le coup suivant reste dangereux après reprise. Six essais M146 réussis.

Le brassage identifie désormais la couleur produite dans le sélecteur et le carnet avant même la première consommation. Les deux écrans interrogent les masques de recettes de la partie. Le chaudron affiche le résultat attendu, le stock et le nombre exact de graines manquantes. La recette de pureté est présélectionnée si elle est la seule possible. Le stick permet toujours de changer de recette. M147 et M148 ont passé leurs six scénarios respectifs. Les tests de M149, dont une partie avec zéro graine solaire et quatre de feu, confirment la sélection du feu, le refus gratuit avec trop peu de graines et la relecture RAM.

## M150 à M153 — Le rat fétide

Une troisième mission du fantôme reprend le rat fétide du code de Watabou. Quand la graine est divisible par quatre et que la cible centrale est encore vivante au premier dialogue, elle devient la cible de la chasse. Le jeu réutilise le deuxième emplacement du niveau 2 et ajoute sept PV une seule fois, pour un maximum de quinze. Il suffit de vaincre cette cible pour obtenir le choix de récompense. Si elle a déjà disparu, la mission de nettoyage reste disponible. Les scénarios rose et quatre rats et les anciennes missions en cours restent inchangés.

Le champ 127 conserve les codes 0 à 4 et utilise 5 pendant la chasse, 6 pour le cadeau d’arme et 7 pour le cadeau d’armure. Le contrôle vérifie la graine, les PV et le statut du rat et le grade obtenu. Aucun crédit de parchemin avant la remise du cadeau. Les quatre poses à bulles vertes utilisent les tuiles 3434 à 3437 et la palette 251. Le cache d’animation envoie le même nombre de mots à la VRAM. La palette libre est vérifiée à la construction.

Sur Geolith, rat150.py lit les quatre poses sur 48 images sans dépense de tour, puis vérifie la paralysie lors du passage de 10 à 4 PV au contact. La même cible est abattue par trois fléchettes dans chasse153.py, en trois actions simples. Le journal passe de RAT FETIDE à AU FANTOME. Les deux récompenses sont testées depuis la même carte et relues en RAM. Captures examinées du rat et du message de paralysie.

## M154 · La garde du roi

À l’étage 20, les deux gardes visibles à distance se rapprochent d’une case les tours pairs. Ils essaient l’axe vertical puis horizontal en vérifiant les obstacles et les occupants. Le déplacement vient après les attaques et ne donne aucun coup supplémentaire. La position et la parité sont déjà enregistrées. Sur la carte historique 20-Roi.mcr, garde154.py vérifie en AES et MVS les positions 558/560, 590/592, une pause puis 622/624, avec reprise à la fois sur carte et en RAM. Le premier recul laisse les 26 PV intacts.

## M155 · Anticiper les bonds de Tengu

La fiche consultable sans dépenser de tour précise le seuil de PV et le côté de réception selon la colonne du héros. Le test initial supposait à tort que la carte 10-Tengu.mcr précédait le premier bond. Elle reprend à 54 PV, après celui-ci. Le test de reprise contrôle donc les deux dernières phases en AES et MVS. Un parcours AES depuis le titre vérifie les trois indications, les deux seuils (58 et 28 PV) et la destination réelle des bonds jusqu’à la clé. Les appels distants de world.inc, video.inc et impact.inc sont maintenant explicites pour l’assembleur 68000.

## M156 · Dégâts à distance

La visée des gardiens emploie la même routine que le calcul d’impact pour le corps du Roi et de Yog. Le Roi absorbe deux points hors préparation de la frappe, avec au moins un point infligé. Les gardes et les poings ne bénéficient pas de cette réduction. Chaque poing vivant divise par deux les dégâts reçus par Yog, avec un minimum de un. Sur Geolith en AES et MVS, renforts156.py vérifie annulation gratuite et impacts. Une fléchette de puissance 5 inflige 1 à Yog avec deux poings puis 2 après destruction du premier. Elle inflige 3 au Roi et 5 à sa garde. Les soins éventuels sont comptabilisés séparément.

## M157 · Poing putréfié

Yog.java de l’archive fournie fait régénérer le poing putréfié dans l’eau. La variante Neo Geo donne un point par tour, dans la limite de 14, seulement quand le héros laisse souffler ce poing. La fiche de Yog indique le nombre de poings protecteurs. Dans putride157.py, une première fléchette ramène le poing de 14 à 9 PV, puis une pause le remonte à 10. Vérification après relecture de carte et destruction des deux poings. Le tir final touche le corps pour cinq points. Aucun champ de sauvegarde ajouté.

## M158 · Poing de feu

Dans le jeu fourni, le poing ardent répand du feu autour de lui. La conversion applique deux tours de brûlure au contact sur sol sec, sans stocker de cases en feu. Un tir à distance ne provoque pas de brûlure. Le test brasier158.py traverse les cases 497, 496 et 495 de la carte Yog.mcr, relève les compteurs 2, 1 et 0, attend dans l’eau à portée du poing puis répète depuis une sauvegarde. La première route de test par le nord était trop dangereuse pour le héros de cette carte. La route finale teste directement l’extinction en entrant dans le bassin. Aucun changement de format.

## M159 · Examiner la menace

Les fiches de Goo, de DM300, du Roi et des gardes distinguent le terrain, la présence du gaz, la protection de pureté, la charge et la position du héros. Le conseil de poursuite indique le prochain tour de déplacement possible, sans garantir de passage si un obstacle bloque la route. tactique159.py lit les textes du FIX en AES et en MVS et compare le tour et les 832 octets avant et après consultation.

## M160 · Retour visuel des blessures

Le mage, le voleur et la chasseuse utilisent désormais la palette 102 pour rougir au repos et en déplacement comme le guerrier. Les index des couleurs de leurs tenues sont classés par luminance pour garder les volumes avec un dégradé commun. Les poses de frappe de départ conservent leurs palettes dédiées. Le test choc160.py suit vingt images par classe après un coup de rat. Sur le SER5, les quatre héros perdent deux PV et rougissent pendant neuf images avant de reprendre leur couleur. Le test des tenues royales accepte le nouveau rouge pendant une blessure. Lecture visuelle du mage sur Geolith. Aucun mot supplémentaire écrit en VRAM.

## M161 · Halo de torche

Dans les profondeurs 22 à 24, une torche allumée réchauffe la couleur du sol visible dans un rayon de deux pas orthogonaux. La palette 103 utilise les mêmes index que la dalle 102. Le jeu ne recolore ni les souvenirs, ni les objets, ni les murs. Le test halo161.py lit les attributs des 273 tuiles dans Geolith. Sur la partie AES moderne de contrôle, il relève 0, 10, 7 puis 10 dalles chaudes avant allumage, après allumage, après déplacement et à la reprise. La carte historique Roi0 précède les torches, il faut une campagne moderne. Vérification visuelle de la scène, extinction après 60 tours, reconstruction indépendante des trois ROM identique.

## M162 · Flamme animée

Huit variations précalculées de la palette 103 occupent 256 octets dans idle.bin, soit 3 760 octets sur 4 096. Au plus 16 mots en RAM palette toutes les huit images si une torche brûle sur cet étage. Dans flamme162.py, Geolith montre six teintes distinctes sur le fragment de dalle lu pendant 80 images, avec retour identique après 64 images. Aucun tour écoulé et aucun octet modifié dans la sauvegarde. Testé en AES et MVS sur SER5.

## M163 · Les poings de Yog

Les deux poings reprennent les poses 0, 0, 1 des classes Sprite de l’archive originale à deux poses par seconde nominales. Les quatre tuiles supplémentaires utilisent les palettes 211 et 212, dans le cache d’animation existant. poings163.py observe 60 images de la première pose et 30 de la seconde sur un cycle complet, avant et après relecture de carte. Il vérifie la disparition du poing putréfié après trois tirs. Capture AES contrôlée visuellement, six scénarios réussis sur SER5.

## M164 à M166 · Projectiles

Fléchettes et dards suivent huit orientations. Le boomerang part en fonction de la direction de visée et tourne d’un huitième de tour par position. Le projectile magique emploie huit phases et une neuvième pour l’impact. Les tuiles 3442 à 3477 sont calculées hors ligne sans nouvelle image source. Les essais trait164.py vérifient les trois armes dans les huit directions en tournant autour du premier rat, avec reprise entre les tirs. projectile.py lit aussi la trajectoire plus longue vers un poing. La graine conserve sa propre tuile.

Le premier test de l’orbe supposait deux lectures VRAM identiques par pose. Geolith échantillonne parfois en cours de publication. Les dix-huit lectures du cas AES montrent les neuf étapes dans l’ordre avec une durée observée de une à quatre images par pose. orbe165.py contrôle toutes les étapes, la progression du compteur, la dépense d’un tour et d’une charge et la disparition de la cible. M164 et M165 ont chacun passé six scénarios, M166 sept, dont les trois variantes de cartouche.

## M170 · Choix de la langue au titre

D brièvement commute la difficulté. Au bout de 30 images de maintien seul, la difficulté est rétablie et la langue change. Un verrou attend le relâchement. Cette préférence reste en RAM de travail à $1004e6 et ne modifie aucun des 832 octets de partie. Le titre anglais possède ses quatre propres écrans, stockés à $56000. Les commandes anglaises sont à $58000 et la banque de messages à $60000, avec la même numérotation que le français. lang170.py alterne trois fois, sélectionne les quatre héros, conserve la graine et le défi et vérifie que le crédit MVS reste disponible. Captures relues du voleur en anglais et de la borne en français.

## M171 et M172 · Menus de jeu

Le premier essai anglais de M171 a relevé que la ligne dynamique de la ration et celle des dégâts étaient encore en français, bien que leurs menus de base soient traduits. M172 a traité ces surimpressions et ajouté les fiches des monstres, les quêtes et l’alchimie. menu171.py contrôle notamment la puissance 05, les huit fléchettes, les 008 PV du rat, la ligne de repas et le message de sauvegarde en RAM. Les libellés français du gnoll, de la chauve-souris et du garde ont été raccourcis pour laisser un espace avant les PV.

## M173 · Banque anglaise des messages

Les 571 entrées FIX de 40 caractères possèdent une version anglaise. La fabrication refuse un numéro manquant ou des tirets de substitution déplacés. combat173.py vérifie depuis cinq cartes historiques les cinq gardiens, leurs PV et les conseils de combat sans modifier la partie. Les textes graphiques du sac et les données de journal sont des ressources séparées qui restent à traduire à ce stade.

## M174 · Guide de jeu

Le guide anglais occupe 4 032 octets à $70000. Les zones disposent de sept libellés à $71000. help174.py vérifie les 126 lignes des 18 pages directement dans le FIX, le bouclage et l’absence de dépense de tour ou de modification de la sauvegarde. Réussi sur AES et sur la variante borne MVS sans carte. Le guide français reste accessible et vérifié.

## M175 · Sac et écrans graphiques

Le même dessin de base produit les deux jeux de planches. Les écrans anglais et les 21 bandeaux contextuels occupent 7 392 octets en ROM programme à $72000, les nouvelles tuiles dans les ROM graphiques. La mort et la remontée ont leur propre écran anglais. La carte, l’inventaire et les compteurs d’effets conservent leurs coordonnées. bag175.py lit les sept lignes de l’inventaire en AES et MVS, passe de la visée à la fiche, annule et compare la sauvegarde. Capture du sac examinée, les termes INVENTORY et HNGR remplacent HERO BAG et FOOD à partir de M176.

## M176 · Journal et effets

La banque anglaise de 100 lignes est à $75000. La compilation compare la position des champs chiffrés avec le texte français. book176.py parcourt les cinq volets des quêtes, de l’équipement, des effets, de l’identification et des plantes. Le même test sans écriture sur la partie passe en AES et en MVS sans carte. carnet.py vérifie le français.

## M177 et M178 · Affichage et commande de langue

Le HUD anglais distingue maintenant le niveau, la clé, la faim, la graine, le Roi, l’Amulette et l’obscurité. hud177.py charge les cartes du Roi et de Yog puis lit le bilan d’une défaite. Une reprise à la surface donne la victoire en 2 313 tours sur la carte de référence. Les chiffres des deux bilans et la traduction de l’écran final sont contrôlés, avec relecture visuelle de la victoire.

La première bascule de langue de M170 inversait temporairement le défi. Depuis M178, une pression courte sur D au titre attend le relâchement. Le maintien pendant 30 images change de langue sans jamais toucher au défi. Utiliser D en même temps que le stick annule le geste. switch178.py contrôle les pressions courtes et longues, puis transfère une même partie du français à l’anglais et de nouveau au français. Les 832 octets concordent après chaque reprise, sur carte en AES et en RAM seule en MVS.

## M179 · Parcours complet en anglais

La construction vérifie les tailles de chaque paire de banques, la position des zéros remplacés et l’absence de chevauchement en ROM programme. english179.py suit le guerrier depuis le titre jusqu’à l’Amulette et la surface. Les cartes concordent avec la référence de génération. Le SER5 a atteint l’écran final anglais en 24 578 images avec cinq clés, 90 PV et aucune erreur remontée par le banc.

## M180 · Sons des actions dans le sac

La fermeture d’un menu prenait la priorité sur le son de l’objet utilisé. Quand la sortie du sac consomme un tour, la commande sonore suit maintenant l’action. Quatre nouveaux échantillons de l’archive fournie couvrent repas, lecture du plan, plantation et téléportation (50 à 53). effects180.py enregistre les commandes et les crêtes PCM du cœur. Une seule commande pour chaque action dans ces scénarios sur AES et MVS sans carte. Par exemple la téléportation donne des valeurs de −5 344 à +5 224. Le mode muet de la borne est testé séparément.

## M181 · Passages et rencontres

Les commandes 54 à 56 annoncent la découverte du passage secret, le réveil du mimique et la demande du fantôme. Le dialogue du fantôme ne dépense pas de tour et le même texte immédiatement répété ne relance pas le bruitage. surprise181.py confirme la commande et la présence de signal en AES et MVS. reserve.py attend maintenant le son spécifique au passage au lieu du déverrouillage générique.

## M182 · Pièges, mine et fumée

Le pilote YM2610 R31 en usage accepte les valeurs 32 à 60, vérifiées dans la branche de lecture des échantillons. Les quatre dernières commandes sont réservées au feu, à la foudre, à la roche et à la fumée du voleur. danger182.py contrôle les commandes et les crêtes du signal, et forge.py vérifie le son 59 sur les trois filons. Les 29 effets ADPCM-A occupent 251 904 octets avant remplissage des ROM. Les 11 nouveaux bruitages proviennent du même répertoire assets de l’archive utilisateur. ASSETS-SHA256.txt couvre 38 PNG et 29 MP3. Aucune musique ajoutée, pilote et compilateur inchangés.

## M183 · Ne pas rejouer le bruit du piège

Sur M182, le pas juste après un piège rejouait parfois le bruitage du piège. Le seuil de 84 images confondait un message récent et un nouvel événement. Dans echo183.py, le passage par 166 puis 198 donne la commande 58 deux fois, avec le compteur du message à 95 puis 87. À partir de M183 le jeu compare le compteur au début et à la fin de l’action. Les mêmes entrées produisent la foudre (58) puis un pas (32), vérifiés dans Geolith en AES et MVS. Les trois ROM ont été reconstruites à l’identique dans un dossier indépendant.

## M184 · Démonstrations au titre

Après douze secondes environ sans commande, la démonstration utilise la boucle normale de jeu et la première graine. Les quatre présentations se succèdent d’un retour au titre à l’autre. Le guerrier attaque au contact. Le mage examine le rat et lance un projectile, le voleur utilise deux dards, la chasseuse quatre boomerangs. Le test attract184.py laisse tourner quatre cycles, contrôle la disparition du rat, le coffre, le nombre de tirs et la restauration de la sélection, des deux emplacements RAM et du contenu de la carte.

## M185 · Conseils en situation

Le bandeau suit l’état de la démonstration. Il indique la commande du héros tant que le rat est vivant, puis l’ouverture du coffre, l’accès au plan et la fouille. La dernière passe d’affichage lui donne priorité sur les menus. Sur le SER5, lesson185.py lit les quatre groupes de conseils en anglais pour les quatre héros sur AES et sur MVS payant sans carte. Chaque cycle de quatre héros dure 6 471 images de test. Le crédit reste disponible. Six scénarios sur six ont abouti pour cette révision.

## M186 · Avertissement de fin de crédit

La borne payante décompte les dix dernières secondes d’inactivité, y compris au-dessus du plan. START remet à zéro le compteur sans déplacer le héros. Le test idle186.py vérifie 10 puis 01 dans la couche FIX, reprend sans changer les 832 octets, puis attend une nouvelle expiration et contrôle l’effacement des quatre zones de travail. Après correction d’une précondition du banc qui imposait l’absence de carte, le contrôle français avec carte passe en 11 108 images et l’anglais sans carte en 11 168. Les six scénarios distincts passent sur le SER5. Le compteur suppose 60 images par seconde.

## M187 · Choix de la graine au stick

Une impulsion simultanée D et haut ou bas au titre ouvre le réglage de la graine. Le programme conserve le choix initial pour B ou l’annulation après 720 images inactives. A ferme le réglage sans lancer la partie. Le filtre attend le relâchement, y compris si A est maintenu. Les pas de 1 à 10 000 s’appliquent sur 16 bits. Le test digits187.py vérifie le passage par 65 535, l’annulation, la saisie de 54 321, le maintien de A et le lancement. Le crédit MVS reste entier jusqu’au lancement. Les cinq scénarios passent sous Geolith sur le SER5.

## M188 · Repère de saisie et cartes limites

L’inspection visuelle de M187 a révélé une ligne de statistiques du héros sous la graine en cours de saisie. Elle affiche désormais le pas actif de 1 à 10 000. Un trait sous le chiffre sélectionné complète la couleur. La saisie ne nécessite ni clavier ni bouton supplémentaire.

Le scénario extremes188.py entre ces valeurs au stick, vérifie les 1 024 cases et les positions initiales par rapport au modèle, enregistre, recharge et contrôle le chemin après une fouille lorsque le passage existe. Les distances comptent uniquement les déplacements orthogonaux. Elles excluent les actions nécessaires pour ouvrir les portes, combattre et fouiller.

| Graine | Premier étage | Passage ouvert |
|---|---:|---:|
| 00000 | 44 | 40 |
| 65535 | 60 | 40 |
| 00641 | 39 | Toutes les liaisons existent |
| 53584 | 94 | 46 |
| 56417 | 93 | 43 |

Les cinq cartes réussissent en 2 840 images sur AES avec carte, puis 3 174 sur MVS sans carte. La saisie en borne payante et les tests des variantes Arcade et Finale passent également.

## Audit exhaustif de la géométrie du plan 10

Lancer `python3 -B exhaustif.py` depuis Sources avec les assertions activées. Le modèle Python a parcouru les 65 536 graines de 16 bits sur les 26 profondeurs, soit 1 703 936 couples graine et étage. Le parcours en largeur atteint toutes les cases franchissables, les emplacements des adversaires et des coffres, l’escalier ou l’Amulette. Il vérifie aussi la présence des deux objets de terrain des étages à clé. Une seconde passe ouvre les 1 244 160 passages secrets, contrôle la place disponible pour l’annexe et vérifie que le coffre est à cinq pas du passage. Dans 286 945 cas, l’ouverture raccourcit le trajet vers la sortie. Le meilleur gain sur un étage est de 50 cases.

En additionnant les plus courtes distances des 26 cartes sans ouvrir de passage, la descente mesure de 857 à 1 047 pas, avec une valeur centrale de 905. La graine 62997 atteint le minimum et 36402 le maximum. Pour 14693, les ouvertures réduisent le total de 1 047 à 895 pas. Ces valeurs excluent le retour, les détours pour les objets, les monstres et le coût de la fouille. Les arènes de gardiens restent très encadrées et le temple final est fixe.

Ce contrôle porte sur le modèle de référence exécuté sur le PC. Les vérifications de la ROM 68000 dans Geolith sur le SER5 concernent un échantillon de graines. L’audit ne prouve ni la survie du héros ni l’équilibrage du jeu.

La compilation signalait deux appels trop distants dans video.inc, vers tint39 et overlay51. Les deux appels utilisent désormais explicitement JSR avec une adresse longue. Une nouvelle compilation indépendante sans ces avertissements donne trois ROM identiques octet pour octet aux fichiers testés. Aucun changement dans IR68 n’a été nécessaire.

## M190 · Mesure sur huit campagnes complètes

Pour comparer deux parcours extrêmes, le guerrier suit les mêmes règles de déplacement, de repas, d’achat et de soin en normal et en défi sur M188. Le script balance.py observe la partie après chaque impulsion du port 1. Les pertes sont les baisses nettes de PV entre deux observations. Les soins simultanés peuvent masquer une partie des dégâts.

| Graine | Mode | PV minimum en descente | Pertes en descente | Potions utilisées en descente | Pertes au retour |
|---|---|---:|---:|---:|---:|
| 36402 | Normal | 7 | 318 | 9 | 14 |
| 36402 | Défi | 5 | 425 | 21 | 15 |
| 62997 | Normal | 11 | 286 | 8 | 8 |
| 62997 | Défi | 6 | 386 | 17 | 7 |

Les quatre retours se terminent sans boire une seule potion. Sur ces trajets, le défi demande environ deux fois plus de potions pendant la descente. Le retour reste très calme dans les deux modes. Quatre parcours supplémentaires ont atteint la surface, avec le guerrier en 53584 normal, le mage en 65535 défi, le voleur en 00000 défi et la chasseuse en 56417 défi. Ces résultats portent sur une stratégie automatisée qui connaît les cartes. Ils ne mesurent pas la difficulté pour un joueur qui découvre le donjon.

## M191 · L’appel de l’Amulette

Dans le code Java fourni, GameScene appelle beckon sur les monstres lors de l’arrivée du héros avec l’Amulette. Dans Level, les nouvelles apparitions sont également attirées. L’adaptation conserve les quatre emplacements et les morts définitives de chaque étage. Elle ne crée aucun adversaire supplémentaire.

En défi sur les plans 10, les ennemis survivants qui dorment passent un tour à se réveiller. Hors de vue, les combattants mobiles cherchent à rejoindre l’escalier d’arrivée. Les portes fermées, les cases déjà occupées et les escaliers restent interdits. Les scorpions gardent leur tir à vue. Dès que le héros et son adversaire se voient, les attaques et déplacements habituels reprennent. Le mode normal et les anciens plans restent inchangés.

Le second champ de directions réutilise la file du guidage. Il prend 1 024 octets de travail à partir de $106C00. Il est reconstruit à chaque arrivée et à chaque reprise, sans ajouter un octet aux 832 octets de partie. Le test appel191.py vérifie sur 14 étages de la graine 36402 que chaque flèche avance d’un pas vers l’arrivée et que la reprise donne les mêmes flèches. Il observe 77 déplacements hors champ. Les deux parcours en défi retrouvent exactement leurs mesures de descente. Au retour, les pertes observées passent de 15 à 23 sur 36402 et restent à 7 sur 62997. Le changement de comportement ne garantit donc pas un combat supplémentaire.

## M192 · Informer le joueur pendant la remontée

En défi, la prise de l’Amulette annonce la poursuite. Sur les étages où il reste des adversaires, le bandeau donne le nombre de survivants, y compris les scorpions à distance. Le test appel191.py vérifie le nombre dans la VRAM en français puis en anglais, avec la même carte du temple. Les deux parcours aboutissent en 12 396 et 12 450 images respectivement. La taille du moteur a nécessité un saut long vers update dans examen.inc et deux appels absolus dans world.inc et video.inc.

## M193 · Ne pas marcher automatiquement sur un piège révélé

La marche répétée et le retour guidé s’arrêtent avant une dalle de type 25. Le test s’effectue après le traitement du combat. Il ne révèle pas les pièges cachés. Une impulsion manuelle reste possible. Le message ne dépense aucun tour et le maintien prolongé ne reprend pas tout seul. Le test frein193.py contrôle les trois types de pièges, puis vérifie que le relâchement suivi d’une nouvelle impulsion déclenche bien la dalle. Six scénarios sur six passent sur les trois variantes. Le code Rust compilé passe de 8 100 à 8 160 octets.

## M194 · Identifiant et contrôle du conteneur

L’en-tête du fichier .neo conservait le numéro 0729 du gabarit. Le programme P1 et la requête de carte utilisaient déjà 684F. Le conditionnement du jeu inscrit désormais 684F dans le conteneur également. Le numéro de carte n’a pas changé. Il s’agit du numéro utilisé par ce projet, sans revendication d’attribution officielle.

Le script audit194.py vérifie le marqueur NEO, les six dimensions, la taille du fichier, les vecteurs initiaux du 68000, la signature et le numéro P1, ainsi que les trois points d’entrée moteur. Avec les trois ROM de la même révision, il vérifie aussi l’identité des banques de messages, de sons et de graphismes. Le contrôle a détecté l’écart sur la version antérieure. Les trois variantes M194 le passent et les dix essais Geolith, dont les démarrages à froid AES et MVS sur carte, ont réussi. L’ajustement reste local au conditionnement de ce jeu.

## M195 · Carte partagée et blocs dispersés

Le lecteur hors ligne lire_carte.py supposait que la partie occupait la première entrée et treize blocs consécutifs. Il parcourt maintenant le répertoire et les deux tables d’allocation de la carte Geolith de 2 Kio. Le jeu et le lecteur refusent deux entrées de partie identiques. Une entrée d’un autre jeu reste autorisée.

Le test partage195.py simule deux chaînes de treize blocs entrelacés. La première version de la carte synthétique avait des sommes d’allocation périmées, correctement refusées par le BIOS. Après recalcul de ces deux octets sur la copie du banc, le jeu et le lecteur hors ligne retrouvent les mêmes 832 octets. Douze tentatives de lecture et d’écriture sur des variantes incohérentes sont refusées sans modifier la carte ni la partie. Les neuf scénarios distincts passent après correction du test. Le lecteur retrouve également les 24 cartes du dépôt précédent et les dix témoins des plans 5 et 6.

## M196 · Écriture sur carte presque pleine

Les deux tables de la carte Geolith ont chacune une somme sur huit bits. Le jeu et le lecteur hors ligne les vérifient avant toute utilisation des blocs. Le test espace196.py réserve quatorze blocs à une entrée étrangère et laisse exactement treize blocs libres non contigus. La ROM écrit puis recharge sa partie. L’entrée étrangère et ses quatorze blocs restent identiques. Une tentative d’enregistrement supplémentaire sur la carte pleine est refusée sans toucher aux données. Le test refuse aussi trois variantes de sommes incorrectes en lecture et en écriture. Il aboutit en 562 images sur AES et 836 sur MVS.

Les dix scénarios distincts passent sur le SER5. La reconstruction indépendante donne trois ROM binaires identiques. Le lecteur hors ligne a été contrôlé en français et en anglais sur les 34 cartes témoins. La commande `python3 Sources/lire_carte.py --en Cartes/Surface.mcr` affiche le bilan en anglais.

## M197 · Deux nouvelles fiches de commande

Les pages 19 et 20 du guide expliquent le choix d’équipement et les pièges. Le guide de chaque langue passe à 4 480 octets. Les banques sont déplacées en $76000 et $78000 dans P1 pour conserver la séparation avec le journal et les noms de zones. Les commandes de combat et les numéros des dix-huit premières pages sont conservés. Depuis la première page, trois impulsions à gauche mènent au rappel.

Le scénario guide.py vérifie les titres et la pagination française. help174.py relit les 140 lignes en anglais. Tous deux contrôlent l’absence de tour consommé sur AES et MVS payant sans carte.

Le parcours MVS avec les détours et la nouvelle boucle des fiches termine les 26 étages puis la remontée en 33 867 images. Les six scénarios de M197 réussissent.

## M198 · Éviter les commandes ambiguës

Au titre, appuyer simultanément sur plusieurs boutons parmi A, B et C risquait de lancer une partie et de demander aussitôt une reprise. La ROM attend désormais le relâchement. Dans le sac et les confirmations de sauvegarde, une diagonale ne sélectionne aucun support. Les quatre directions simples restent disponibles. B peut toujours annuler. En exploration, le déplacement et le combat conservent leurs huit directions.

Le test choix198.py couvre quatre combinaisons de boutons, quatre diagonales et deux paires de directions opposées. Il contrôle ensuite le choix RAM, la reprise et la première attaque diagonale. Les huit scénarios passent sous Geolith avec les trois variantes.

## M199 · Reprise des 34 cartes témoins

Le fichier CARDS-SHA256.txt contient les empreintes des 34 cartes et de leurs 21 références brutes disponibles. Le scénario catalogue199.py vérifie ces empreintes, examine le fichier avec le lecteur hors ligne, charge chaque carte dans Geolith puis compare les 832 octets de partie. Il retire le lecteur virtuel, enregistre en RAM et contrôle la reprise et le terrain. Les fichiers sources restent identiques. Les 17 cartes de plan 0, sept de plan 1, cinq de plan 5 et cinq de plan 6 passent sur la ROM de M198. Total de 4 324 images en français sur AES et 4 652 en anglais sur MVS. Le test exige désormais explicitement l’égalité intégrale constatée lors de cette première série.

## M200 · Qualification finale sur SER5

Le 30 décembre 2026, les 281 scénarios ont réussi dès la première exécution de la suite finale, 145 en AES et 136 en MVS. Le banc Geolith instrumenté a exécuté 261 scénarios sur la campagne, 19 sur Arcade en MVS et un sur Finale en AES. Les deux tests des réglages de borne utilisent des copies modifiées en mémoire. Les empreintes de démarrage ont été comparées à celles des trois ROM de départ et des deux copies paramétrées. Une construction indépendante depuis les sources préparées pour publication a reproduit les trois fichiers octet pour octet.

Les [16 parcours complets](Validation/Runs.tsv) comptent chacun 25 repères à la descente puis 26 à la remontée. À chaque étage du retour le pilote a retrouvé les cinq clés et l’Amulette, puis confirmé la victoire à la surface. Les parcours comprennent les quatre classes, une expédition en anglais et une victoire sur un seul crédit sans carte, suivie de la vérification de l’effacement des quatre blocs de 832 octets. Les essais de reprise utilisent des copies des cartes témoins.

Les 1 834 captures sont des PNG de 320 × 224 pixels contrôlés à la lecture. Une inspection visuelle des illustrations a permis de rectifier la vignette du premier étage et de sélectionner les écrans anglais pour le titre, la sauvegarde, l’inventaire et le temple. Les journaux détaillés restent sur le poste de développement. Voir le [bilan et les limites](Validation/README.md).
