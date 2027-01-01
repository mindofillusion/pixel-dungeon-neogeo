# Pixel Dungeon M207 et M206 • Guide de la manette Neo Geo

[Accueil](README.md) · **Français** · [English player guide](Playing.md) · [Cartes de test](Cartes/README.md)

**[M207-Sewers · Nouvelle préversion](Sewers.md)** · Pour les ponts, les bandes d’herbe, les écoulements et la sauvegarde 6/8, commence par le guide des égouts. Les commandes de campagne ci-dessous restent les mêmes. Copie ta carte avant de changer de ROM.

## [Démarrer une partie M207](Campaign.md)

Utilise le [guide M207](Campaign.md) pour les nouveaux plans, la fouille, les clés, le feu liquide et les gouffres. Le stick et les boutons de base restent les mêmes. Les parcours pas à pas, les coordonnées et les conseils propres aux salles ci-dessous concernent la campagne M206 et les anciennes sauvegardes.

Ces commandes concernent la campagne. Pour la cartouche d’exploration, voir le [guide de l’Atlas M207](Atlas.md).

Descends les 26 étages, combats les cinq gardiens, prends l’Amulette et remonte jusqu’à l’escalier des égouts. Cherche les coffres avant de descendre.

**Préversion M206** · Pour essayer les nouvelles règles, démarre une partie. Une carte M5 conserve les règles M5. La M201 ne lit pas M6. Garde une copie de ta carte avant de changer de ROM.

**Sur borne payante, vérifie le menu avant de confirmer.** Maintiens B jusqu’à voir les raccourcis du sac, puis relâche. Après D, vérifie que tu vois les missions. Si tu lis « FIN DU CREDIT », appuie sur **B** pour annuler. Un appui court sur B suivi de D puis A efface les points RAM de ce crédit.

**D’où viennent les dégâts ?** Maintiens **B** pour ouvrir le sac, relâche, puis appuie sur **D** pour les missions et sur **A** pour les six dernières pertes de PV. La plus récente est en haut. Lis l’étage, la cause et la perte effective. **B** revient à l’écran précédent. Un coup absorbé ou esquivé ne retire aucun PV et n’ajoute aucune ligne. Le journal est remis à zéro à la reprise. La consultation ne fait pas avancer les monstres.

| B maintenu, puis D et A · Journal | B bref, puis D · Annule avec B pour garder le crédit |
|---|---|
| ![Historique des dégâts](Validation/M206/aes-field206-poison.png) | ![Confirmation de fin du crédit](Validation/M206/borne-paid-exit.png) |

![Choix du héros dans Geolith](Validation/M206/aes-titre-0.png)

[Commandes](#démarrage-et-commandes) · [Sauvegardes](#sauvegarde-et-reprise) · [Combat](#combat-et-tactique) · [Exploration](#exploration-des-étages) · [Missions](#missions-et-équipement) · [Survie](#survie-et-consommables) · [Parcours](#des-égouts-à-la-surface)

## Démarrage et commandes

### Première partie sous Geolith

Charge **Pixel-Dungeon-M206.neo** et presse **A**. Commence avec le guerrier en graine 1. Pour tester une borne, charge **Pixel-Dungeon-M206-Arcade.neo** en mode MVS, insère un crédit et démarre. La variante **Finale** commence devant Yog.

| Objectif | Entrées successives |
|---|---|
| Combattre | Pousse le stick vers l’ennemi, puis relâche-le. Les diagonales fonctionnent. |
| Ouvrir un coffre ou emprunter un escalier | Marche sur la case, puis presse A. |
| Tirer | B puis A, stick pour viser, A pour tirer. |
| Boire un soin ordinaire | C en exploration. |
| Manger ou se reposer | B puis C, enfin A pour manger ou D pour se reposer. |
| Améliorer l’équipement | B puis C, gauche pour l’arme ou droite pour l’armure, puis A. |
| Boire une fiole ou lire le tome | B puis C, haut pour les fioles ou bas pour le tome, sélection au stick et A. |
| Sauver en RAM ou reprendre | B puis gauche ou droite respectivement, puis A. |
| Sauver sur carte ou reprendre | B puis haut ou bas respectivement, puis A. |
| Journal et équipement | B maintenu, D puis stick pour changer de volet. |
| Aide en jeu | B maintenu, C puis stick pour feuilleter. |

| B ouvre le sac | B maintenu puis C ouvre le guide |
|---|---|
| ![Équipement et provisions au niveau 22](Validation/aes-detours-equipement.png) | ![Première des 20 pages du guide](Validation/aes-guide-page0.png) |

### Langue, démonstrations et crédits

Au titre, maintiens D seul environ une demi-seconde pour passer en anglais ou revenir en français. Relâche avant de choisir le personnage. Une pression courte change la difficulté. La langue reste sélectionnée jusqu’à une nouvelle bascule ou au redémarrage de la machine. Elle ne modifie pas les sauvegardes.

Laisse le titre affiché une douzaine de secondes pour voir jouer un héros. Les démonstrations alternent entre les quatre classes. Une commande interrompt la démonstration et revient au titre. Relâche la commande avant de jouer.

Pendant la démonstration, lis les commandes en bas de l’écran. Elles changent avec les actions du héros.

En mode borne payante, après environ 80 secondes sans commande, un compte à rebours signale la fin du crédit. Appuie sur START avant la fin des dix secondes pour rester en jeu sans dépenser de tour. Si le décompte expire, la borne efface la partie en mémoire et revient au titre. La carte reste intacte.

### Choisir son donjon

Pour saisir une graine de 00000 à 65535, appuie simultanément sur D et haut au titre. Gauche multiplie le pas par dix, droite le divise par dix. Haut ajoute le pas et bas le retranche. Les valeurs bouclent aux deux extrémités. A valide, B annule. Relâche puis appuie de nouveau sur A pour jouer. La saisie ne coûte aucun crédit. Après douze secondes sans action, le jeu reprend la graine précédente.

Pour essayer un premier étage long, choisis 53584. Le chemin direct de 94 cases se réduit à 46 en ouvrant le passage secret. Avec 00641, toutes les liaisons sont déjà présentes.

![Réglage de la graine 54321](Validation/aes-guide-lang170-digits187-edit.png)

### Raccourcis en partie

| Objectif | Commande depuis l’exploration |
|---|---|
| Ouvrir la dernière fiole ou rune | B maintenu puis ↑. Vérifie le stock et confirme avec A. |
| Boire toute la rosée | B, C, ↑, C puis A. À dix gouttes, garde la réserve pour un secours automatique ou bois-la maintenant. |
| Voir les effets en tours | B maintenu, D, C. Le rouge signale les malus actifs. |
| Identifier les couleurs et les runes déjà utilisées | B maintenu, D, C, A. La force est connue du guerrier dès le départ. |
| Revenir au volet précédent | B dans le carnet, les effets ou la fiche de classe. |
| Consulter les dernières pages du guide | B maintenu, C, puis ← pour la page 20, et encore ← pour la page 19. |

Le rappel avec ↑ concerne la rosée bue volontairement, les fioles de couleur et les deux runes. Avant leur première utilisation, le haut fait défiler les raccourcis comme la gauche. Le stick horizontal reste disponible. La sauvegarde sur carte actualise également le point de session. Pour comparer deux instants de la partie, écris la carte puis, plus tard, uniquement la RAM.

### Utiliser une armure royale

Après le roi nain, l’armure de classe réduit chaque coup au contact d’un point, avec un minimum de un dégât. Maintiens **B**, relâche, puis presse **D**, **→** et **A**. La fiche indique le coût et les PV restants avant toute riposte. **B** revient à l’équipement.

| Classe | Depuis la fiche | Effet |
|---|---|---|
| Guerrier | Direction puis A | Bond de deux cases sur une voie dégagée. |
| Mage | A | Terre en fusion inflige 12 dégâts aux monstres ordinaires visibles et empêche leur riposte immédiate. |
| Voleur | Direction puis A | La fumée franchit trois cases, même au-dessus des monstres. Le scorpion perd sa visée et les monstres ordinaires ne ripostent pas ce tour. |
| Chasseuse | A | Une lame par monstre ordinaire visible, avec les dégâts de ton arme de mêlée. Les survivants peuvent agir. |

Chaque technique exige au moins 3 PV, coûte un tour et retire le tiers entier de ta vie actuelle. Avec 35 PV, tu en dépenses 11 et il t’en reste 24 avant la suite du tour. Les deux déplacements demandent une arrivée visible, libre et sur sol ordinaire. Les attaques de zone excluent les gardiens et leurs auxiliaires. Sans cible ou en cas de destination impossible, tu ne dépenses rien.

Pour essayer directement les quatre classes, utilise une copie de **Cartes/Armures/Roi0.mcr** à **Roi3.mcr** dans l’ordre du tableau. Ces parties de la graine 1 commencent sur la sortie du niveau 20 après la victoire. Teste le déplacement vers la gauche. Pour les deux attaques de zone, descends jusqu’aux premiers ennemis du niveau 22. Conserve ta carte habituelle à part.

### Itinéraire de découverte

Commence avec le guerrier, graine **00001**. Au premier étage, frappe en diagonale vers le haut et la droite. Ouvre le coffre voisin. Maintiens **B** puis appuie sur **C** pour consulter les commandes, en particulier les pages 9 et 10. Fais une sauvegarde de session avec **B ← A**. Essaie une reprise avec **B → A**.

Au niveau 2, cherche le fantôme à gauche du départ. Au niveau 4, approche le coffre fermé de la salle centrale. Cherche la clé au sud-ouest. L’anneau de troc sera utile après Goo. Au niveau 7, parle au fabricant à gauche de l’arrivée. Pour essayer les gardiens directement, utilise les cartes de test sur une copie de la ROM ou choisis la variante Finale pour Yog.

![Premier étage des égouts](Validation/aes-niveau1.png)

### Choisir une ROM dans Geolith

Pour essayer la version libre, ouvre la ROM principale. Attends environ 12 secondes au menu pour voir une partie automatique. Le premier appui réveille le menu. Relâche le bouton avant de jouer. Les indications du héros apparaissent en bas, la graine complète et le défi en haut. La bannière temporaire au changement d’étage ne demande aucune validation.

**Pixel-Dungeon-M206.neo** propose toute l’expédition. Au premier lancement, appuie sur **A** pour partir avec le guerrier, graine 00001, sans défi. Le trajet complet a été vérifié avec ces réglages.

**Pixel-Dungeon-M206-Finale.neo** démarre devant Yog-Dzewa à l’étage 25. Elle est autonome et fonctionne sans carte. Le personnage provient de la traversée du SER5. Il possède 30 PV, quatre clés, 248 pièces, 36 potions et le talisman. Le cinquième boss est encore vivant. Cette variante utilise les mêmes règles et permet de remonter les 26 étages.

![Menu](Validation/aes-depart.png)

**Pixel-Dungeon-M206-Arcade.neo** active les crédits en mode MVS. En AES, elle reste en jeu libre. Pour le mode payant, affecte Coin 1 et Start 1 dans Geolith. Insère une pièce puis presse Start ou A. B au menu coûte aussi un crédit si le chargement de carte réussit. La carte reste facultative. Une pièce pendant la démonstration réveille le menu en conservant le crédit.

**Attention en mode payant.** B puis D puis A termine le crédit et efface les points RAM. C au menu est désactivé. À la mort, tu disposes d’environ dix secondes pour continuer avec un crédit et Start ou C. B termine immédiatement. Après environ 90 secondes sans action sur le stick ni les quatre boutons en jeu ou dans le sac, la partie est effacée. Appuie sur Start pendant les dix dernières secondes pour rester en jeu. Les sauvegardes sur carte restent disponibles. Les indications de reprise libre et de nouvelle partie après la mort dans ce guide concernent le jeu libre.

### Tout se joue avec le stick et quatre boutons

| Commande | En exploration | Dans le sac |
|---|---|---|
| Stick | Marcher dans huit directions, frapper en avançant sur l’ennemi, pousser une porte | Sélectionner une sauvegarde ou une reprise |
| A | Utiliser l’objet sous les pieds, emprunter un escalier ou fouiller une case ordinaire | Viser un adversaire ou confirmer un choix |
| B | Ouvrir le sac et le plan, en pause | Annuler la question ou fermer le sac |
| C | Boire une potion, jusqu’à 12 PV récupérés | Ouvrir les provisions. A mange et C dépose ou reprend une potion |
| D | Fouiller et passer un tour. Avec l’Amulette, suivre le chemin de remontée | Demander le retour au menu. A confirme et B annule |

Le stick se répète quand il est maintenu. Relâche-le pendant les combats pour décider de chaque tour. Ni souris, ni clavier, ni bouton supplémentaire ne sont nécessaires une fois la ROM chargée. Sur le profil clavier de test, **A, B, C, D** correspondent à **A, Z, E, R**. Si les boutons du pad ne correspondent pas, vérifie les quatre affectations du joueur 1 dans Geolith.

#### Au menu

- Gauche et droite sélectionnent le héros. Le nom et le bonus apparaissent au bas de l’écran.
- Haut et bas changent la graine. Le menu indique sa valeur complète de 00000 à 65535.
- D active ou désactive le défi. La faim progresse deux fois plus vite et les boss frappent plus fort.
- A ou Start lance le donjon. B charge la partie sur carte. C reprend le point automatique en RAM.

### Choisir une classe

Déplace le cadre doré avec **←** ou **→**. **↑** et **↓** règlent la graine. Une pression courte sur **D** change la difficulté. **A** lance la partie. Les portraits montrent les tenues de classe. La tenue en exploration évolue avec les améliorations. Consulte le sac pour connaître leur valeur.

| Héros | Bonus M206 |
|---|---|
| Guerrier | Un point de dégâts supplémentaire contre les ennemis ordinaires. Un repas rend jusqu’à cinq PV |
| Mage | Trois points de dégâts supplémentaires contre les boss. Un repas restaure une charge dépensée de la baguette |
| Voleur | 45 pièces, faim plus lente et rune du plan connue dès le début |
| Chasseuse | Cinq potions. Chaque point de force ajoute un dégât au boomerang et chaque goutte bue rend un PV supplémentaire, dans la limite des PV manquants |

### Armures visibles

Le héros porte du tissu au départ. Chaque parchemin affecté à l’armure change sa silhouette. La récompense défensive du forgeron remplace ce visuel, puis la victoire sur le roi nain donne la tenue de classe du portrait. Le sac indique toujours la valeur des améliorations.

### Aide à la manette

Maintiens **B** jusqu’aux raccourcis et appuie sur **C**. Le volet de droite affiche une fiche sur la commande sélectionnée. Parcours les 20 fiches avec le stick. Les pages 15 à 18 présentent l’armure royale, les techniques, les effets et le rappel. **B** ou **C** revient aux raccourcis. Le bouton **A** reste inactif pendant la lecture du guide.

![Commandes de sauvegarde](Validation/aes-guide-page8.png)

### Aide en jeu

Maintiens B, relâche puis presse C. Le stick fait défiler vingt fiches sans dépenser de tour. Depuis la première, va à gauche pour lire la page 20 sur les pièges, encore à gauche pour l’équipement, puis une troisième fois pour le rappel. B ou C ramène aux raccourcis.

![Aide sur les pièges, page 20](Validation/aes-guide-page19.png)

### Retrouver une commande en maintenant B

En exploration, un appui bref sur **B** ouvre toujours le sac. Garde **B** enfoncé environ un quart de seconde pour afficher les raccourcis. Relâche le bouton. Choisis au stick, puis presse **A**. **B** annule et revient au sac. Le jeu garde en mémoire le dernier raccourci confirmé pour cette partie.

Tu peux ouvrir les fioles, les runes, la plantation, les améliorations, le tome, la visée ou les provisions. La commande **Lancer le repos** démarre directement le repos si les conditions le permettent. L’ouverture du sélecteur seule ne dépense aucune ressource. Maintenir **B** pendant une annulation n’ouvre pas le sélecteur.

![Sélection rapide à la manette](Validation/aes-rapide-choix.png)

### Lire le bandeau

La jauge de vie passe du vert au jaune à mi-vie, puis au rouge au quart. Les PV exacts restent au-dessus. Le petit bouclier indique les gardes restantes du sceau. La fourchette indique les provisions. Le mot FAIM la remplace quand vous pouvez manger. Les pictogrammes suivants représentent l’Ankh, l’épée, la maille et, si vous avez aidé le fabricant, le feu ou la pousse. La clé indique le nombre de gardiens vaincus et le losange le nombre de fragments.

### Lire le sac

**B** affiche le plan à gauche et les statistiques à droite. **B** le referme sans dépenser de tour. Les chiffres indiquent les rangs de l’arme et de l’armure, les parchemins disponibles, les rations, la faim, les quatre stocks de fioles dans l’ordre or, rubis, jade, azur, les durées des effets et la force gagnée. La dernière ligne signale le désarmement ou le charme avec sa durée restante.

La faim passe à l’orange à 26 et au rouge à 36. **C** dans le sac ouvre les provisions. Le bouton **A** depuis le sac lance la visée, tandis que **A** dans les provisions sert à manger. Le stick sur la première page du sac donne accès aux sauvegardes.

### Itinéraire conseillé

Pars avec le guerrier et la graine 1. Au troisième étage, la fleur de la salle sud-ouest donne les trois graines nécessaires au chaudron. Au quatrième, la bibliothèque se trouve au nord-est. Plus bas, surveille les offres du diablotin et le compteur des torches. Au retour, maintiens **D** au neutre pour emprunter le chemin de sortie, en validant chaque escalier avec **A**.

### Reprise d’une ancienne carte

Les sauvegardes qui contiennent des monstres endormis sont prises en compte par le nouveau contrôle. Si une version intermédiaire a refusé une carte, choisis la lecture avant toute nouvelle écriture. Une lecture refusée laisse la carte intacte.

### Lire le bilan

La deuxième ligne indique ton héros, le compteur de tours et la graine. Le bas de l’écran indique le nombre de gardiens vaincus, l’Amulette et le mode de difficulté, sauf pendant le décompte de reprise sur borne. À la surface, **A** ou **B** ramène au titre. Après une défaite en jeu libre, **A** recommence, **B** rejoint le menu et **C** reprend le dernier point automatique disponible. Sur borne payante, suis les instructions de crédit avant la fin du décompte.

| Face à Yog | Retour à la surface |
|---|---|
| ![Défaite au niveau 25, quatre gardiens vaincus](Validation/aes-bilan-mort.png) | ![Victoire avec les cinq clés et l’Amulette](Validation/aes-bilan-victoire.png) |

## Sauvegarde et reprise

### Sauvegarder et reprendre

Appuie sur B, relâche, puis donne une direction et confirme avec A. B annule une confirmation.

| Support | Sauver | Reprendre |
|---|---|---|
| RAM de la session | B ← A | B → A |
| Carte Geolith | B ↑ A | B ↓ A |

La RAM disparaît au reset ou à la fermeture. Dans Finale, elle contient initialement le point de départ du duel. Une sauvegarde manuelle le remplace. Une écriture carte actualise également la RAM, même si l’écriture échoue. Attends la confirmation de relecture puis quitte normalement Geolith pour conserver l’image sur disque. Après une mort, A rejoue la graine et B revient au menu.

Le dossier **Cartes** contient quatre points de reprise M5 issus des essais historiques. **Cite.mcr** correspond à la sortie du 20, **Yog.mcr** à l’entrée du 25, **Amulette.mcr** au piédestal après la prise et **Surface.mcr** à la dernière case avant la victoire.

Pour essayer l’un d’eux, ferme Geolith. Copie la ROM principale sous un nom libre comme **Essai-PD93.neo** et place une copie de la carte choisie dans le dossier de sauvegarde Geolith, sous le nom **Essai-PD93.mcr**. Préserve toutes tes cartes personnelles. Ouvre cette copie avec la carte activée, puis appuie sur B au menu. Les anciens formats M3 et M4 ne sont pas compatibles.

### Jeu libre • C au menu ou après une mort

Le jeu garde automatiquement en RAM la situation au début de la partie, à l’arrivée sur un étage et après un chargement réussi. Appuie sur **C au menu ou après la mort** pour la rétablir. En cours de jeu, fais **B puis D puis A** pour revenir au menu, puis C. Lancer une nouvelle expédition avec A remplace le point automatique. Dans le donjon, C reste le bouton de soin.

Le point manuel B ← A reste disponible séparément. Ni le point auto ni le point manuel ne survivent à la fermeture de la ROM. Pour revenir après extinction, utilise la carte. Une nouvelle partie utilise [PD68 M6](Storage.md). Une reprise M5 conserve son format et la version de son plan. Pour conserver un ancien fichier, copie-le sous un nom distinct avant de l’utiliser.

### Comprendre un refus de sauvegarde

Après **B ↑ A**, attends le message **CARTE VERIFIEE / RAM OK** avant de quitter Geolith. Si tu vois **RAM OK / ECHEC CARTE**, reste dans la session. Le point manuel est encore disponible avec **B → A**. Une nouvelle sauvegarde remplace ce point.

| Message affiché | Action conseillée |
|---|---|
| RAM VIDE | Utilise une carte existante ou crée un point manuel avec B ← A en jeu. |
| CARTE ABSENTE | Pour jouer sans lecteur, utilise la RAM. Pour conserver la partie après extinction, vérifie le lecteur avant de quitter. |
| CARTE PLEINE ou CARTE PROTEGEE | Utilise une carte inscriptible avec au moins 13 blocs disponibles pour chaque écriture. |
| CARTE NON FORMATEE ou AUCUNE PARTIE SUR CARTE | Vérifie que le profil Geolith a chargé le bon fichier .mcr. Préserve l’original avant toute manipulation. |
| DONNEES INVALIDES, ERREUR CARTE ou ECHEC DE VERIFICATION | Conserve la carte à part. Si la partie en cours est celle que tu veux garder, sauvegarde-la sur une autre carte. |

Sur une borne partagée, le point de session est temporaire. En mode payant, la fin du crédit peut effacer les points RAM même si la machine reste allumée.

### Carte partagée

Une partie occupe 832 octets. L’écriture demande treize blocs libres de 64 octets, même pour remplacer une partie. Ils peuvent être dispersés. Si la carte est pleine, garde la machine sous tension et utilise le point en mémoire. Sur borne payante, surveille le décompte d’inactivité. Si la carte est incohérente, conserve une copie du fichier avant toute intervention.

Au titre, utilise un seul bouton parmi A, B et C. Dans le sac, choisis la carte ou la RAM avec une direction simple. Si le jeu demande de relâcher les commandes, recentre le stick et relâche les boutons. Les diagonales restent disponibles pour te déplacer et combattre.

### Identifier une carte hors du jeu

Depuis le dossier du jeu, exécute `python3 Sources/lire_carte.py Cartes/Surface.mcr` pour lire le héros, l’étage, la graine et les ressources sans ouvrir Geolith. Le lecteur ne modifie aucun fichier. Il reconnaît les cartes Geolith de 2 Kio avec une entrée PD68 M5 ou M6, même si les blocs sont dispersés, et les images brutes de 832 octets. Il contrôle le répertoire, les deux tables d’allocation et leurs sommes, le CRC et quelques champs. Le jeu effectue les contrôles complets à la reprise.

### Cinq cartes pour entrer en plein combat

Dans **Cartes/Gardiens**, choisis une image de carte et associe une copie à une copie de la ROM Campagne en jeu libre, sous un nom distinct. Active le lecteur dans Geolith puis presse B au menu. La version Arcade demande également un crédit. La carte ne doit pas écraser une sauvegarde personnelle. Chaque image a été produite avec M12 sur le SER5. Le stock reflète les anciennes récompenses.

| Carte | Situation à la reprise |
|---|---|
| 05-Goo.mcr | Goo vient de préparer sa frappe |
| 10-Tengu.mcr | Tengu vient de faire son premier bond |
| 15-DM300.mcr | Le nuage toxique est actif et le robot charge |
| 20-Roi.mcr | Les deux gardes viennent d’apparaître |
| 25-Yog.mcr | Les deux poings protègent le boss. La version M5 de Yog.mcr, au niveau supérieur du dossier, précède cette phase |

Sur le héros de **25-Yog.mcr**, B puis A ouvre la visée sur Yog. Presse droite une fois pour viser le poing putréfié ou deux fois pour celui de feu. A tire et consomme une fléchette. Le sac permet aussi de vérifier la vie de chaque poing avant de choisir de le frapper au contact.

## Combat et tactique

### Lire un échange

En haut à droite, l’épée dorée indique les PV perdus par les ennemis. Le nombre rouge indique ta perte de PV et le vert ton gain. Tu vois la différence entre le début et la fin de l’action. Par exemple, si tu subis 4 dégâts et récupères 1 PV, tu lis −03. La graine redevient visible après environ une seconde. Ouvrir le sac efface l’indication.

### Regarder les ennemis au repos

Laisse le stick au neutre près du premier rat. Le monstre respire sans avancer vers toi. Les animations au repos ne font passer aucun tour. Une attaque remplace la pose par un signal de coup et la charge d’un gardien reste prioritaire.

### Dormeurs

Un Z dans le coin d’un monstre signale son sommeil. À deux cases, même en diagonale, il se réveille et passe son tour. Le voleur peut rester à deux cases. Une attaque réveille sa cible. Vérifie son état dans la fiche d’inspection.

### Attaque surprise

Contre une créature qui porte encore le Z, le premier coup inflige deux dégâts supplémentaires. Le bonus vaut au contact et au tir. Le voleur peut désormais avancer jusqu’à la case voisine sans réveiller la cible. Attendre à côté d’elle la réveille.

### Ennemis des profondeurs

Le scorpion des étages 22 à 24 peut reculer au contact. Profite de son tour de recharge pour le suivre ou te mettre à couvert. S’il te tient déjà en joue, change de case. Les chauves-souris des cavernes peuvent te rattraper en diagonale.
Elles passent au-dessus des dalles et des plantes. Une dalle révélée reste dangereuse après leur passage.

Un gnoll peut contourner un escalier. Pour examiner une cible, ouvre le sac avec **B**, vise avec **A** puis appuie sur **C**. Le stick change de cible. Tu peux vérifier si tu risques les éclats du squelette, si le scorpion recharge ou si le moine ou la succube peut à nouveau t’entraver. **B** revient au sac. L’examen ne coûte aucun tour.
Même si une dalle ou une plante tue le squelette, ses éclats te coûtent deux PV à une case, diagonales comprises.
Certaines chauves-souris donnent une potion de soin à leur mort. Le gain est automatique si le stock est inférieur à 99.
Certains crabes et moines donnent une ration si tu en portes moins de cinq. Recharger la partie ne change pas le butin.

**DESARME** suspend les bonus d’arme au contact. **CHARME** bloque le tir et fait manquer un coup au contact. Se déplacer ou attendre avec D fait avancer le décompte. Un tir refusé ne dépense ni tour ni projectile.

### Scorpion des profondeurs

Du 22e au 24e étage, un scorpion occupe la salle centrale. De deux à cinq cases, il te met en joue. **Change de case au tour suivant** ou quitte sa vue. À une case il tente de reculer pour reprendre sa visée. Consulter le sac ou sauvegarder ne lève pas la menace.

### Interrompre le tir

Quand le scorpion te met en joue, tu peux riposter. Avec **B puis A**, sélectionne le scorpion et valide avec **A**. Si tu le touches, il perd son tir et consacre son prochain tour à recharger. Tu peux aussi te déplacer pour esquiver. Après un tir, tu disposes d’un tour avant que le scorpion puisse recommencer à viser.

## Combat et progression

### Attaque au contact

Poussez le stick vers le monstre voisin, y compris en diagonale. Le héros enchaîne trois poses. Vous pouvez aussitôt agir de nouveau. La marche et l’ouverture du sac interrompent le geste sans annuler les dégâts.

![Frappe du guerrier](Validation/aes-frappe0-pose149.png)

### Attaquer à distance

Depuis le donjon, presse **B puis A**. Le jeu reste en pause. Un X doré repère la cible sur le plan, par groupe de quatre cases. D. indique la distance et PV les points de vie. Utilise le stick pour choisir parmi les adversaires visibles à portée. **A tire** et ferme le sac. **B annule** la visée. Aucun tour consommé en cas de refus. Pour boire, utilise C directement en exploration.

| Héros | Arme | Portée | Dégâts et stock |
|---|---|---|---|
| Guerrier | Fléchettes | 5 | 5 points, 8 unités |
| Mage | Projectile magique | 7 | 9 points, 3 charges. Une charge revient tous les 12 tours tant que la baguette est déchargée, même partiellement |
| Voleur | Dards | 5 | 7 points, 8 unités |
| Chasseuse | Boomerang | 7 | 4 points, seulement 2 sur une case voisine. Réutilisable |

Les dégâts de base du tableau précèdent les protections. La visée tient compte des protections du gardien, avant ses soins éventuels. La portée est la plus grande des distances horizontale et verticale. La visibilité du donjon limite également la visée. Les fléchettes dépensées restent consommées durant toute la campagne M206. Au premier étage, un rat près de l’entrée permet de tester immédiatement le tir. Essaie aussi le mage pour voir la recharge.

### Tir et terrain

Avec **B puis A**, la ligne **DEGATS** affiche la puissance du tir sur un ennemi ordinaire. Le bonus **EAU +2** est déjà compris dans le total quand le mage vise une cible dans l’eau. B annule la visée sans tirer. La prévision tient compte des protections des gardiens.

Quand Goo combat dans l’eau, il récupère un PV par tour jusqu’à son maximum. Attire-le hors du bassin. L’alerte de charge passe avant le conseil de rinçage.

### Trajet du tir

Appuyez sur **B**, puis **A**. Le X sur le plan désigne la cible. Changez de cible au stick puis validez avec **A**. L’éclat final marque la case que vous avez visée. Un ennemi peut déjà l’avoir quittée à sa riposte.

### Examiner sans tirer

Dans le sac, appuyez sur **A** pour viser, puis sur **C** pour lire la fiche. Le stick fait défiler les ennemis visibles. **B** revient au sac. Le nom, les PV et une caractéristique de combat s’affichent sous le plan. L’examen reste disponible depuis le message de refus du tir. Il n’utilise ni tour ni munition.

### Anticiper les attaques

| Étages | Adversaire | Réaction possible |
|---|---|---|
| 4 | Crabe | Il peut parcourir deux cases en ligne droite. Tire avant qu’il ne te rejoigne. |
| 6 à 9 | Squelette | Sa destruction coûte deux PV si tu touches sa case par le côté ou en diagonale. Achève-le à distance. |
| 11 à 14 | Chauve-souris | Elle récupère les dégâts qu’elle inflige, jusqu’à 12 PV. L’armure limite ce soin. |
| 16 à 19 | Moine | Ses coups peuvent annuler les bonus de lame et d’arme pendant deux tours. Tu conserves ta force et le tir. |
| 22 à 24 | Succube | Pendant les deux tours du charme, un coup au contact te coûte un tour sans infliger de dégâts. Le tir est refusé. Déplace-toi, soigne-toi ou attends avec D à la descente. |

Les moines et les succubes partagent un délai de huit tours entre deux entraves. Une sauvegarde conserve la durée restante. Le bandeau d’exploration distingue les clés, les fragments et le niveau **NV**.

### Anticiper la charge

Quand un gardien prépare un choc, les coins des cases de sol et d’eau dans un rayon de deux cases se colorent en jaune, puis en rouge. L’avertissement du bas indique le délai. Écartez-vous de plus de deux cases, diagonales comprises. La portée du choc diffère des tirs ordinaires de Tengu et des attaques des renforts.

### Faire progresser le héros

Chaque adversaire principal ou monstre ordinaire vaincu rapporte de l’expérience. Le premier niveau supplémentaire demande 10 points, le suivant 15, puis 20 et ainsi de suite. Un rat rapporte 1 point, un gnoll 2 et un crabe 3. Goo rapporte 10 points à lui seul. Les ennemis des profondeurs sont plus rémunérateurs.

**Ouvre le sac avec B** pour lire le niveau, les points accumulés et le seuil du prochain niveau. En exploration, NV indique le niveau hors des combats de gardiens. À chaque montée de niveau, la capacité et la vie courante augmentent ensemble de 5 PV jusqu’à une capacité maximale de 95. Un changement d’étage ne donne aucun soin de niveau.

Une ancienne carte est compatible en lecture. Le niveau du héros se déduit des ennemis déjà vaincus. Ses PV courants restent ceux de la carte. Pour rejouer avec une ROM antérieure, garde une copie de ta carte avant de sauvegarder dans M206. Les ROM M5 à M10 refusent les personnages dont les PV dépassent 30. Les versions antérieures à M12 ne gèrent pas les renforts des gardiens.

### Améliorer son équipement

Ouvre le premier coffre des étages 1, 6, 11, 16 et 21. Chacun fournit un parchemin d’amélioration. Presse **B puis C**, puis **gauche pour l’arme** ou **droite pour l’armure**. Le stick change la sélection. **A** dépense un parchemin et un tour. **B** revient aux provisions. Le menu indique le rang actuel et le stock. Si le stock est vide ou le rang maximal atteint, tu conserves ton tour.

Chaque rang ajoute un dégât au contact ou retire un dégât à un coup direct reçu. Le plafond est de trois rangs par équipement. Les cinq parchemins complètent le cadeau facultatif du fantôme pour atteindre les six rangs. Garde des soins contre le gaz et les pièges. Une amélioration ne renforce pas le tir.

### Changer d’équipement

Les deux coffres ordinaires du premier étage débloquent la dague à l’entrée et la masse au centre. Au deuxième, ils donnent le cuir et la plaque. La découverte conserve ton équipement actuel.

- Pour une arme, appuie sur **B**, **C**, **gauche**, puis **C**. Pour une armure, remplace gauche par **droite**.
- Parcours les objets au stick. **A** équipe le choix et coûte un tour. **B** revient sans changement. Les grades des parchemins restent acquis quand tu changes de pièce.
- Contre un adversaire ordinaire au contact, la dague donne +2 si la cible a encore 1 à 6 PV. La masse donne +2 à partir de 7 PV. Dans l’autre cas, l’arme retire un point de dégâts. L’arme initiale garde sa puissance habituelle.
- Pour essayer la plaque, ouvre les deux coffres ordinaires de l’étage 2. Depuis l’armure de départ, presse successivement **B, C, droite, C, gauche**. Vérifie que le bandeau indique **PLAQUE**, puis presse **A**. L’équipement prend un tour.
- En M6, au contact ordinaire, l’armure absorbe un nombre aléatoire de PV entre zéro et la limite affichée. Au grade zéro, le tissu protège jusqu’à 2 PV, le cuir 4, la maille 6 et la plaque 10. Les gardiens ont leurs propres règles.
- Pour les dards et les anciens combats M5, le cuir réduit d’un point un coup de 1 à 3 et la plaque réduit d’un point un coup de 4 ou plus. Chacune augmente d’un point les autres coups concernés. L’armure initiale reste neutre.
Dans la fiche d’un ennemi, le bonus ou malus au contact s’affiche quand aucun avertissement spécifique ne le remplace.
Quand le scorpion te vise, **DARD** estime les PV que le tir te coûtera avec tes protections actuelles si tu restes sur place. Déplace-toi pour l’éviter.
Dans l’arsenal, C passe de l’arme à l’armure et inversement. Le curseur revient sur la pièce portée. Le grade affiché reste le même pour tous les choix de sa catégorie.

### Choisir une spécialisation

Après la victoire sur Tengu à l’étage 10, presse **B puis C puis bas** pour ouvrir le tome de maîtrise. Le stick fait défiler les deux voies du héros. **B** revient aux provisions, **A** apprend définitivement la voie choisie en un tour. La lecture peut attendre. Le nom de la spécialisation s’affiche ensuite dans le sac.

| Héros | Premier choix | Second choix |
|---|---|---|
| Guerrier | Gladiateur, bonus croissant sur les frappes consécutives, jusqu’à trois points | Berserker, quatre dégâts supplémentaires au contact lorsque la vie tombe au tiers |
| Mage | Mage de combat, la baguette renforce le contact selon sa charge et récupère une charge par coup | Sorcier, deux PV et un point de faim récupérés à chaque ennemi ordinaire vaincu |
| Voleur | Assassin, trois dégâts supplémentaires sur un ennemi ordinaire à partir de douze PV | Coureur, les déplacements des tours pairs évitent la riposte ordinaire hors famine |
| Chasseuse | Tireuse, deux dégâts supplémentaires par tir | Gardienne, deux points de protection en marchant dans l’herbe pendant trois phases ennemies |

Pour les fioles, dans les provisions, pousse désormais le stick **vers le haut**. La direction du bas est réservée au tome.

## Salles et ressources

### Étages inondés et hautes herbes

Selon la graine et l’étage, certaines salles contiennent davantage de petits bassins ou de hautes herbes. Fouler les herbes permet de collecter une graine et de la rosée dans les limites du sac. Avec la graine 3, observe la végétation au premier étage. Avec la graine 4, regarde les bassins.

### Reconnaître l’eau

Le courant se voit sur l’eau découverte dans les cinq régions. Ces cases permettent toujours d’éteindre le feu. Pendant une charge de gardien, le courant s’arrête pour laisser les marques de danger lisibles.

### Lire les nouveaux repères

Dans le sac, **J** signale un jardin, **L** un livre et **T** une torche. Les repères apparaissent après avoir vu l’objet et disparaissent après utilisation. Ton propre marqueur reste prioritaire lorsque tu occupes la même cellule du plan. Maintiens **B** puis appuie sur **C** pour consulter les vingt pages d’aide. Depuis la première, incline le stick à gauche pour atteindre les nouvelles pages.

### Lire les nouveaux repères du plan

Ouvre le sac avec **B**. Le point d’interrogation vert indique une rencontre sur la cellule de l’escalier d’arrivée. **P** marque un puits encore plein, **O** un objet de quête et **C** un coffre à serrure. La petite clé dorée désigne une clé de fer. Le point du héros reste prioritaire. Éloigne-toi pour voir ce qui se trouve dessous. Les repères spéciaux sont à redécouvrir après un changement d’étage ou une reprise.

### Jardin solaire

Aux étages 3, 8, 13, 18 et 23, explore la salle du nord-est ou du sud-ouest. Au centre, place-toi sur la fleur solaire et appuie sur **A**. La récolte donne trois graines d’un coup. Si tu en portes déjà sept ou plus, le jardin t’attend. Le chaudron près de l’arrivée permet de préparer une fiole avec cette récolte.

### Bibliothèques

Aux étages 4, 9, 14, 19 et 24, l’une des salles du nord-est ou du sud-ouest contient une bibliothèque. Sur le livre, **A** ouvre le choix entre les runes KA et YR. Le stick change de rune, **B** conserve les deux options pour plus tard et **A** emporte un seul parchemin. Sa lecture suit les règles d’identification habituelles.

### Pénombre et torches

Aux étages 22 à 24 des nouvelles parties, **OMBRE** indique que ta vue est réduite. La torche se trouve une case à gauche de l’escalier d’arrivée. Marche dessus et appuie sur **A**. L’allumage prend un tour. Le compteur **TOR** indique les tours de lumière restants. Chaque étage garde sa propre torche quand tu le quittes. Une torche éteinte ne revient pas.

## Exploration des étages

### Six salles qui changent avec la région

Commencez une nouvelle partie pour essayer les nouveaux plans. Cherchez les bassins des égouts, les doubles piles de la prison, les herbes entre les rochers des grottes, les colonnades de la cité et les blocs entourant l’eau des profondeurs. Les piliers coupent la vue. Les passages centraux restent libres. Une ancienne partie conserve son plan d’origine.

### Marcher, ouvrir le sac et fouiller

Une blessure interrompt la marche au stick maintenu. Relâche le stick puis pousse-le à nouveau pour repartir. Le retour guidé avec D s’interrompt aussi en cas de coup. Tu peux presser brièvement B seul pendant un pas pour ouvrir le sac dès la fin du mouvement. Une autre direction ou un autre bouton avant la fin du pas annule cette demande. Maintiens B pour accéder aux raccourcis.

Les nouvelles parties ont des couloirs coudés et des salles latérales de formes différentes. Tu rencontreras souvent plusieurs chemins dans les grottes et la cité. Dans les enfers, cherche les passages cachés pour éviter les détours.

Quand **COURANT D AIR** apparaît, relâche le stick et presse **D**. La fouille coûte un tour. Suis le passage jusqu’à l’embranchement, puis explore le petit couloir perpendiculaire. Marche sur le coffre et presse **A**. Il contient quatre pièces d’or. Si tu reviens après une sauvegarde ou un changement d’étage, la salle reste accessible et le coffre vidé reste ouvert.

Le message indique la direction à prendre **depuis le croisement**. L’indice revient à cet endroit tant que le coffre est fermé. Le plan du sac marque d’un **C** les coffres fermés dont tu as vu la case depuis ton arrivée ou la dernière reprise. L’icône du héros est prioritaire.

| Aspect de la réserve | Contenu ou particularité |
|---|---|
| Sol ordinaire | Quatre pièces |
| Angles en eau | Quatre pièces et un soin si tu peux le porter |
| Angles murés | Quatre pièces et une ration si tu peux la porter |
| Passerelle | Quatre pièces au bout des planches. Le vide bloque les pas. |

Pour trouver une passerelle dès le premier étage, sélectionne la graine 11. Avec le guerrier, donne deux impulsions en diagonale haut-droite pour éliminer le rat, puis deux vers la droite et cherche le message **COURANT D AIR**. Après la fouille, prends la branche du bas.

**Anciennes parties**. La graine détermine le donjon avec la version de génération enregistrée. Une ancienne partie garde donc son architecture, même aux étages encore inexplorés. Commence une nouvelle partie pour découvrir les nouvelles salles. Duplique d’abord ta carte si tu veux alterner entre deux versions de la ROM. Une ancienne ROM peut refuser une carte plus récente.

### Découvrir un passage secret

Quand tu vois **COURANT D AIR**, appuie sur **D** pour fouiller. Une section de mur peut s’ouvrir vers la salle voisine. La fouille consomme un tour et les monstres réagissent. Les raccourcis ne sont jamais obligatoires. L’ouverture reste accessible au retour avec l’Amulette.

Pour un essai rapide, choisis la graine 4 au menu. Depuis l’entrée du premier étage, frappe deux fois en diagonale vers le haut et la droite. Avance de deux cases vers le bas puis presse D.

### Désamorcer un piège

**Une nouvelle partie commence sans piège au premier étage.** Une sauvegarde M200 conserve ses anciennes dalles. Dès le deuxième étage, le piège à poison projette trois particules et le bandeau décompte les tours de dégâts. Une plaque déjà déclenchée est sans danger. Tu peux aussi consulter les durées dans le sac.

![Déclenchement du poison](Validation/M206/aes-m201-sewers-effect.png)

![Deuxième perte de PV et trois tours restants](Validation/M206/aes-field206-tick.png)

À la descente, presse **D** à deux cases ou moins pour fouiller. Une croix apparaît et le message donne le type de piège. Reste à proximité et presse **D** une seconde fois pour le désarmer. Chaque fouille coûte un tour. Si tu marches sur le piège avant de le neutraliser, il se déclenche une fois.

| Piège | Effet | Que faire |
|---|---|---|
| Foudre | 4 PV immédiatement | Soigne-toi si nécessaire. |
| Poison | En M6, durée et dégâts augmentent avec la profondeur. À l’étage 2, tu perds successivement 2, 2, 2, 1 puis 1 PV. En M5, quatre fois 1 PV. | Une fiole de guérison neutralise le poison. |
| Feu | 1 PV immédiatement puis 1 pendant trois actions | Entre dans l’eau pour éteindre les flammes. |

Ouvre le sac pour voir les deux durées. Le repos est bloqué pendant ces effets. À la remontée, **D** reste affecté au trajet vers la sortie.

### Pièges et terrain

La marche au stick maintenu et le guidage avec D s’arrêtent avant un piège déjà révélé. Pour passer malgré le danger, relâche puis donne une nouvelle impulsion vers la dalle. Un piège encore caché ne provoque aucun arrêt préventif.

Presse **D** sans direction pour fouiller à deux cases autour du héros. Une dalle révélée est marquée d’un **X rouge** sur le plan du sac. Tu peux ensuite la désarmer avec D ou attirer un monstre dessus. La foudre lui retire 4 PV, le venin 3 et les flammes 5. La dalle ne fonctionne qu’une fois.

Si tu as une graine, ouvre son menu avec **B, C, haut, D**. Choisis la graine, presse **C** et vise une dalle déjà révélée à trois cases au plus. **A** la désarme et y fait pousser la plante en un tour. **B** annule la visée sans dépenser la graine.

**Essai rapide**. Avec la graine 1, descends au deuxième étage. Depuis l’escalier, presse **D** pour repérer le piège à poison juste à droite. Une seconde pression sur **D** le neutralise.

En cas de brûlure ou d’acide, place-toi à côté de l’eau, sur un côté et non en diagonale. Lorsque le bandeau propose de te rincer, **D** consacre un tour à éteindre le feu et enlever l’acide sur place. La fouille attend la prochaine pression.

### Reconnaître une mimique

Certains coffres secondaires cachent un monstre. En pressant **A**, tu réveilles la mimique dans une case voisine. Elle peut te mordre aussitôt. Frappe dans sa direction ou utilise une arme de jet. Le coffre reste verrouillé pendant le combat. Après la victoire, place-toi de nouveau sur le coffre et presse **A**. Tu reçois six pièces en plus du butin habituel.

La mimique remplace l’un des adversaires de la salle. Cherche-la aux étages 3 ou 4, puis 8 ou 9, 13 ou 14, 18 ou 19 et 23 ou 24. Sa présence dépend de la graine.

### Trouver un puits de santé

Explore les salles latérales des étages 2, 7, 12, 17 et 22. Une fontaine dorée entourée d’eau occupe un coin d’une de ces salles. **A** sur la fontaine permet de boire. Tu retrouves tes PV et ta satiété, tu éteins le feu et tu neutralises le poison et l’acide. Le soin prend un tour et les monstres peuvent riposter. Le puits ne sert qu’une fois. Tu peux aussi garder son eau pour le trajet du retour.

### Aider le fantôme

À l’étage 2, avance d’une case à gauche depuis l’entrée et presse **A**. Pour une graine impaire, le fantôme te demande sa rose. Cherche-la dans la salle centrale et ramasse-la avec **A**. Si la graine est divisible par quatre et que le rat central est encore vivant, il te confie la chasse au rat fétide. Dans les autres cas de graine paire, il te demande de vaincre les quatre rats de l’étage. Les victoires obtenues avant la conversation comptent.

Reviens auprès de lui et presse **A**. Le stick choisit entre un rang d’arme ou un rang d’armure. Confirme avec **A** ou diffère ton choix avec **B**. Le cadeau permet de compléter les deux équipements au rang 3 avec les cinq parchemins. Ce détour reste facultatif.

### Le rat fétide

Avec la graine 4, parle au fantôme du deuxième étage avant de traverser le centre. Cherche le rat aux bulles vertes. Si un coup au contact le fait passer de plus de sept PV à sept ou moins sans le tuer, le gaz te fait perdre un tour. Tire ou utilise la pureté pour éviter la paralysie. Rapporte la victoire au fantôme pour choisir ton amélioration.

### Le fabricant de baguettes

À la prison, au septième étage, faites un pas à gauche de l’escalier d’arrivée. Appuyez sur **A** pour parler au fabricant. Cherchez une graine ou de la poussière une case au sud du centre de la salle centrale. Ramassez l’objet avec **A** puis revenez le voir. Le stick choisit entre le feu (+2 dégâts au tir) et la repousse (+2 PV au tir dans la limite de votre maximum). **A** accepte le choix pour le reste de la partie. **B** laisse le temps de réfléchir.

### Trouver une clé de fer

Aux niveaux **4, 9, 14, 19 et 24**, un coffre à serrure vous attend deux cases au nord du centre de la salle centrale. Appuyez sur **A** sans clé pour connaître la salle à fouiller. Ramassez la clé avec **A** dans la salle au nord-est ou au sud-ouest puis ouvrez le coffre avec **A**. Chaque étage possède sa propre clé. Le détour est facultatif. La récompense de base est de 15 pièces.

### Porter un anneau

Au coffre à serrure, après avoir trouvé la clé, utilisez le stick pour choisir l’anneau. **A** l’équipe et empoche les 15 pièces. **B** laisse le trésor intact. L’anneau doré de troc réduit chaque prix de deux pièces. L’anneau vert de satiété ralentit la faim avant la famine. Le choix au coffre suivant remplace l’anneau porté. Les effets ne se cumulent pas.

### Acheter au marchand

Aux profondeurs 6, 11, 16 et 21, fais un pas vers la gauche depuis la case d’arrivée et appuie sur **A**. Le stick fait défiler quatre articles. Le prix et le stock apparaissent en bas. **A achète** et ferme le comptoir. **B repart** sans dépenser de tour. Reviens au comptoir pour un autre achat. Les stocks ne se renouvellent ni à l’escalier ni sur une reprise de la partie enregistrée après l’achat.

| Article | Prix en or | Stock par marchand | Effet |
|---|---:|---:|---|
| Potion | 10 | 2 | Ajoute une potion de soin |
| Ration | 6 | 2 | Ajoute une ration dans la limite de cinq |
| Ankh | 35 | 1 | Permet une résurrection, si tu ne possèdes pas déjà une Ankh |
| Parchemin de plan | 12 | 1 | Révèle immédiatement le plan de cet étage. Ouvre le sac pour le consulter |

Pour essayer le marché en quelques secondes, charge une copie de Cite.mcr, descends avec A, puis déplace-toi à gauche. Le héros de cette carte possède déjà une Ankh. Tu peux donc aussi vérifier que le marchand refuse de lui en vendre une seconde, sans débiter son or.

Avec l’anneau de troc, retire deux pièces à chaque tarif du tableau.

## Missions et équipement

### Retrouver les premiers personnages

Avec la graine 1, cherche le fantôme au niveau 2, le fabricant de baguettes au niveau 7, le forgeron au niveau 12 et le diablotin au niveau 17. Chaque personnage se trouve à gauche de l’escalier d’arrivée. Dans le sac, le symbole vert **?** indique l’emplacement partagé avec l’escalier. Quand tu occupes toi-même cette cellule, fais un pas vers l’extérieur pour voir ce repère.

### Journal des missions

Maintiens **B** pour ouvrir les raccourcis et appuie sur **D**. Le journal affiche les missions dont tu connais l’objectif. Le numéro en début de ligne indique l’étage du personnage. Blanc signale un objectif en cours, or un retour à effectuer, vert une mission terminée. **B** ou **D** te ramène au même raccourci sans dépenser de tour.

### Trouver le forgeron

Au douzième étage, parle au forgeron avec **A** sur la case à gauche de l’arrivée. Utilise **A** sur les filons dans les salles nord-est, centrale et sud-ouest. Chacun donne cinq minerais. Retourne au forgeron et choisis la lame ou la maille au stick, puis confirme avec **A**. **B** te laisse réfléchir. Le choix est définitif pour cette partie.

### Choisir une amélioration à la forge

La lame affûtée ajoute deux points aux coups au contact, même sur les gardiens, tant que l’arme est utilisable. La maille trempée réduit de deux points les attaques ordinaires et les coups directs des gardiens, avec un minimum d’un point de dégâts. Elle ne protège pas de l’acide, de la faim ou des pièges. Le symbole de l’équipement amélioré passe au vert.

### Contrat du diablotin

Au 17e étage, fais un pas à gauche dès ton arrivée et appuie sur **A**. Le diablotin te demande trois jetons. Chaque moine vaincu dans la Cité après l’acceptation donne un jeton. L’objectif diminue s’il reste moins de trois moines. Les mimiques ne comptent pas. Retourne parler au diablotin après la collecte.

### Choix du diablotin

Une fois les jetons réunis, reparle au diablotin. Le stick alterne entre deux offres. **B** te laisse réfléchir. **A** accepte le marché.

- L’anneau maudit remplace ton anneau actuel et ajoute trois dégâts au tir. La faim augmente d’une unité de temps supplémentaire par tour de descente. L’anneau rouge reste lié à ton doigt.
- La vente rapporte 40 pièces et conserve ton équipement.

### Lever la malédiction

À l’échoppe d’un étage 6, 11, 16 ou 21, appuie sur **D** quand tu portes l’anneau rouge. **A** dépense 30 pièces pour le purifier. **B** revient aux achats. L’anneau devient bleu, garde ses trois dégâts supplémentaires au tir et retrouve le rythme de faim normal. Dès lors, tu peux le remplacer à un coffre de fer.

### Lire l’équipement

Maintiens **B**, appuie sur **D** puis incline le stick. Tu passes des missions à la fiche d’équipement. Elle distingue les rangs de l’arme et de l’armure, la forge, le pouvoir du fabricant et l’anneau actuellement porté. La ligne de bonus de tir additionne le feu et l’anneau purifié. En cas de malédiction, la fiche rappelle le coût de la purification. **B** ou **D** revient aux raccourcis.

## Survie et consommables


### Jardins et racines

Chaque nouveau jardin récolté donne trois graines de soleil et une graine de racine. Le sac indique **SOL** pour le soleil, **FEU** pour le feu et **RA** pour la racine. La racine peut être plantée ou lancée.

### Lancer une graine

Presse **B**, **C**, **↑**, puis **D**. Choisis une graine au stick, puis presse **C**. Sur le terrain, appuie plusieurs fois dans la même direction pour viser à une, deux ou trois cases. **A** lance sur la croix verte et **B** revient à la sélection. Sans croix, le geste ne consomme rien.

### Viser en diagonale

Les huit directions du stick sont utilisables pendant le lancer. Les deux cases latérales ne peuvent pas être fermées en même temps. Le point vert indique l’arrivée avant la confirmation. Pendant le vol, la graine est verte pour le soleil et rouge pour le feu.

### Armure de racine

Récolte un jardin, puis ouvre la plantation avec **B**, **C**, **↑**, **D**. À partir du soleil, pousse une fois à gauche pour sélectionner la racine. **A** plante sur place et **C** ouvre la visée. Marche sur la plante pour recevoir une protection égale à tes PV maximum. Elle absorbe les coups et les dards tant que tu ne bouges pas.

### Herbier

Maintiens **B**, relâche, puis presse **D**, **C**, **A**, **A**. L’herbier indique les trois stocks, la plante en terre, son étage, le nombre de points encore protégés par la racine et les tours de soin du soleil. **B** revient au carnet.

| Mire de lancer | Protection active dans l’herbier |
|---|---|
| ![Cible à côté du héros dans les égouts](Validation/aes-plante-lancer-mire.png) | ![Racine active et réserve de 27 points](Validation/aes-jardin1-terre-protection.png) |

### Viser pendant une partie

Trouve le jardin du niveau 3. Garde sa racine pour le niveau suivant. Depuis l’entrée du niveau 4 en graine 1, ouvre la plantation avec **B**, **C**, **↑**, **D**, puis presse **←** pour la racine. Vise avec **C** et **↑**. Confirme avec **A** puis avance sur la plante. Tant que tu restes sur place, les coups du crabe entament la protection avant tes PV.

### Manger ou attendre

Les boutons se pressent successivement. **B puis C** ouvre les provisions. **A** mange une ration, **C** dépose ou reprend une potion sur ta case, **B** revient au sac. Le soin rapide reste sur C en exploration.

Tu commences avec une ration. Le coffre proche de l’entrée des quatre premiers étages, les victoires sur les gardiens et les achats alimentaires permettent de refaire tes réserves, jusqu’à cinq rations. Manger devient possible au signal jaune FAIM. En rouge FAM!, le héros commence à perdre des PV périodiquement. Le voleur résiste plus longtemps. La famine reste distincte d’un sac vide.

**Un repas dure trois tours.** Mets-toi à l’abri des ennemis avant de manger. Le guerrier récupère aussi cinq PV au maximum et le mage restaure une charge manquante. Les rations restent dans le sac en cas de refus. Dès la prise de l’Amulette, la faim cesse.

### Se reposer

**B puis C puis D** lance le repos. Relâche la manette et laisse les tours passer. Une nouvelle pression ou un mouvement du stick interrompt le repos. Cette commande d’interruption ne fait pas avancer le héros. Relâche le stick avant de repartir.

Choisis une zone à l’abri. Le jeu refuse le repos pendant un combat de gardien, à la vue d’un monstre, sous l’effet de l’acide, à pleine vie ou en pleine famine. La récupération utilise les mêmes tours et la même nourriture qu’en exploration. Le héros s’arrête quand sa vie est pleine, quand un danger apparaît ou à l’entrée en famine. La reprise d’une sauvegarde se fait toujours éveillé.

### Garder des forces pour la descente

À chaque dixième tour, le héros regagne un PV tant que la famine ne se déclare pas. Surveille la réserve de nourriture et mange au calme. La régénération prend du temps et une attaque ennemie peut faire perdre beaucoup plus.

- Dans les quatre premiers étages, les coffres fournissent 10 pièces et une potion. Le premier coffre de chaque étage peut aussi donner une ration.
- Ensuite, les coffres donnent 4 pièces. Pour trouver une potion, cherche le deuxième coffre. Les marchands et les gardiens sont les autres sources de soins.
- Vaincre un gardien rend jusqu’à 12 PV et donne une potion ainsi qu’une ration, sous réserve de place. Une montée de niveau peut ajouter ses propres soins.
- Les ennemis frappent plus fort à mesure que tu descends. Réserve si possible six fléchettes pour les poings de Yog. À cinq cases, trois tirs consécutifs du guerrier peuvent détruire un poing. La zone à quatre cases est déjà dangereuse.

### Reconnaître les fioles

**B puis C puis haut** ouvre les fioles. Déplace le stick pour choisir une couleur. **A** boit une fiole et prend un tour. **B** revient aux provisions. En exploration, **C** utilise toujours une potion de soin ordinaire.

Le premier coffre des quatre étages ordinaires de chaque région donne successivement une fiole or, rubis, jade ou azur. La graine détermine ce que chaque couleur contient. Le guerrier reconnaît d’emblée la force. Les autres effets sont indiqués après la première dégustation, même si le stock est ensuite vide.

| Effet | Usage |
|---|---|
| Guérison | Restaure les PV jusqu’au maximum et retire l’acide. Attention à la riposte. |
| Force | Ajoute un dégât au contact pour le reste de la partie. |
| Vision | Signale pendant 20 tours les ennemis par des points d’exclamation sur le plan. Les obstacles continuent de bloquer le tir. |
| Pureté | Dissipe l’acide et protège temporairement des gaz. Le compteur affiche 5 après la prise et diminue à chaque tour. |

### Lire une rune

Ouvre le deuxième coffre des étages 1, 6, 11, 16 et 21 pour trouver une rune **KA**, et celui des étages 2, 7, 12, 17 et 22 pour la rune **YR**. Pour lire un parchemin, presse **B puis C puis gauche ou droite puis D**. Le stick choisit la rune, **A** la lit et **B** revient à l’équipement.

La graine du donjon détermine laquelle des deux runes révèle le plan et laquelle téléporte le héros. Le nom de l’effet apparaît après la première lecture réussie. Le voleur reconnaît le plan dès le départ. La carte ne désarme aucun piège. La téléportation cherche une case libre au centre d’une salle du même étage. Les arènes, le temple et la remontée avec l’Amulette interdisent la téléportation. Un refus ne coûte ni parchemin ni tour.

### Graver une arme ou lire une rune

Depuis le jeu, appuie sur **B**, **C**, **gauche**, puis **D**. Choisis KA ou YR au stick. **A** lit la rune. **C** montre la gravure proposée pour l’arme en main. Vérifie son nom et le stock. **A** confirme, **B** revient en arrière.

Chaque arme accepte **une seule gravure définitive**. Elle coûte une rune et un tour. La ranger conserve sa gravure. KA rend jusqu’à 2 PV si un coup au contact tue un adversaire ordinaire. YR ajoute 2 dégâts au contact si la cible est dans l’eau. Les gravures sont suspendues pendant le désarmement. Elles ne s’appliquent ni aux tirs ni aux gardiens.

Graver ne révèle pas l’effet de lecture, qui dépend de la graine. La cartographie magique révèle les dalles actives et le passage secret. Une téléportation identifiée et disponible marque son arrivée par **T** sur le plan. Pour les fioles de guérison identifiées, le chiffre indique le soin avant la riposte ennemie.

Le chaudron accepte trois graines solaires pour une fiole de guérison ou trois graines de feu pour la pureté. Une seule préparation par chaudron. Le brassage identifie la couleur obtenue dans le sac et le carnet. Si seule la pureté est possible, elle est déjà sélectionnée. Face à DM-300, elle dissipe le gaz. **Le choc arrive quand même.**

### Récolter la rosée et les graines

Traverse les herbes hautes pour récolter une goutte de rosée et une graine de soleil ou de feu. La récolte épuise le bosquet de cette salle. Tu peux conserver neuf graines de chaque type. Le sac indique le stock et le remplissage de la fiole de rosée.

À **dix gouttes**, la fiole te sauve automatiquement du prochain coup mortel et te rend tous tes PV avant d’utiliser une éventuelle ankh. Elle se vide alors entièrement. Un nouveau passage dans la même salle ne permet pas de récolter une seconde fois. La gardienne reçoit sa protection au premier passage sur l’herbe haute.

![Réserves du héros](Validation/aes-rosees-reserve.png)

### Planter une graine

Sur du sol nu, presse **B puis C puis haut puis D**. Le stick sélectionne **soleil**, **feu** ou **racine**. **A** plante sur ta case et prend un tour. **B** revient aux fioles. Écarte-toi ensuite de la case pour laisser la plante agir au prochain passage. Dans ce menu, **D** arrache la plante active, même à un autre étage, sans rendre la graine.

- **Soleil** soigne à l’activation puis pendant deux tours supplémentaires si tu restes immobile. Un monstre qui la piétine la détruit.
- **Feu** enlève huit PV à un monstre qui marche dessus. Si tu reviens dessus toi-même, tu prends feu.

Une seule plante peut rester active dans le donjon. Les arènes, le marché et le temple sont exclus. Le refus de planter et l’annulation sont gratuits.

![Sélection des graines](Validation/aes-plante-menu.png)
![Plante au sol](Validation/aes-plante-champ.png)

### Préparer une fiole

Les étages 3, 8, 13, 18 et 23 comportent un chaudron une case sous l’escalier d’arrivée. Marche dessus et presse **A**. Le stick fait défiler les deux recettes. **A** brasse la fiole et prend un tour. **B** annule.

| Coût | Résultat |
|---|---|
| Trois graines de soleil | Une fiole de guérison |
| Trois graines de feu | Une fiole de pureté |

Tu peux brasser une seule fois par chaudron. La couleur dépend de la graine du donjon. La fiole rejoint le stock de sa couleur, même si tu ne l’as jamais goûtée. Un signe **+** dans le sac signifie dix fioles de cette couleur. Le détail reste visible dans la sélection des fioles.

## Des égouts à la surface

### Traverser le donjon

La montée est verte, la descente dorée. L’escalier sous le héros peut être masqué par son marqueur sur le plan. Les coffres s’ouvrent avec A en se plaçant dessus. Aux étages ordinaires, le premier coffre se trouve une case plus bas et deux cases à gauche ou à droite de l’entrée. Le second se trouve dans la salle centrale. Ouvre-les pour renouveler tes provisions.

| Étages | Objectif |
|---|---|
| 1–5 • Égouts | Récupère le sceau, l’Ankh, l’épée et la maille dans les coffres proches de l’entrée aux niveaux 1 à 4. Attire Goo hors de l’eau. |
| 6–10 • Prison | Rends visite au marchand du 6. Cherche le premier fragment au centre du 7. Tengu tire à quatre cases et change de position deux fois. |
| 11–15 • Cavernes | Marchand au 11, fragment au 12. Évite la frappe lourde de DM-300. |
| 16–20 • Cité | Marchand au 16, dernier fragment au 17. Le Roi nain est moins protégé quand il prépare sa frappe. |
| 21–25 • Marché et profondeurs | Le 21 est un refuge. Fais tes provisions avant les trois derniers étages ordinaires et Yog-Dzewa. |
| 26 • Sanctuaire | Avance de trois cases vers le nord. Sur le piédestal, appuie sur A pour prendre l’Amulette. |

Les marchands sont une case à gauche de l’entrée. Appuie sur A sur leur case pour consulter leurs articles. Les réserves sont propres à chaque boutique. Les trois fragments des coffres centraux réunis réduisent d’un point les dégâts des boss.

#### Lire les avertissements

- La fourchette, **FAIM** ou **FAM!** précède le nombre de rations. Les pictogrammes de l’Ankh, de l’épée et de la maille indiquent leur présence. L’Ankh rend automatiquement 20 PV une fois.
- La clé compte les gardiens vaincus, le losange les fragments. Dans une arène, les PV du boss remplacent ces compteurs. Un premier examen avec D révèle les pièges proches. Un second les désarme.
- **!2** annonce la charge. Recule de deux cases si la voie est libre. À **!1**, il ne reste qu’une action. Mets au moins trois cases entre le héros et le boss au moment de la frappe. **X** signale l’acide. Rejoindre l’eau le dissipe.
- Une fois le boss vaincu, rejoins la flèche dorée au nord de l’arène puis valide avec A. La clé est remise automatiquement.

### Gardiens et derniers étages

Au vingtième étage, surveille les deux gardes du roi. Quand tu les vois, ils avancent un tour sur deux. Recule pour gagner de la distance, mais garde une issue ouverte.

Avec B puis A, vise un ennemi. C affiche sa fiche. Tengu bondit à 58 puis à 28 PV. La fiche annonce sa destination si tu frappes depuis ta colonne actuelle. Si tu traverses le milieu de la salle, la destination change de côté.

La visée indique les dégâts du tir avant les soins éventuels. Le roi absorbe deux points sauf pendant la préparation de sa frappe. Chaque poing de Yog divise par deux les dégâts reçus par le corps. Un tir réussi inflige toujours au moins un point.

Dans le bassin, le poing putréfié récupère un PV par tour si tu ne le touches pas. Concentre tes tirs sur lui pour empêcher sa régénération.

Le poing de feu peut te brûler au contact pendant deux tours. Entre dans l’eau pour éteindre les flammes. Elle ne te protège pas des coups.

Consulte les fiches pendant les combats. Elles signalent notamment si Goo est dans l’eau et si la pureté te protège du gaz de DM300. Même protégé, éloigne-toi pour éviter le choc.

Aux étages 22 à 24, allume la torche près de l’entrée avec A. Pendant 60 tours, elle élargit la vue et donne une teinte chaude aux dalles proches.

### Affronter les cinq gardiens

Le poing de feu à droite de Yog peut tirer à quatre cases, diagonales comprises, un tour sur deux tant qu’il est visible. Le projectile violet et le message « POING DE FEU » expliquent la perte de 2 PV. Seul le contact peut t’enflammer. Les murs mémorisés s’assombrissent sans changer de décor.

![Tir du poing de feu](Validation/M206/aes-m201-yog-effect.png)

Pour aller directement au dernier combat, ouvre **Pixel-Dungeon-M206-Finale.neo**. Yog est au centre. Les deux poings apparaissent lors du premier tour. À ta première avancée, ouvre le sac avec B, vise avec A, puis utilise le stick avant de confirmer avec A. Le X et les PV indiquent la cible. Les poings ont chacun 14 PV. Un coup en diagonale est aussi possible au contact.

| Étage | Comportement | Décision utile |
|---|---|---|
| 5 • Goo | Regagne un PV par tour dans l’eau et prépare une attaque de zone | Attire-le au sec, puis sors du rayon de deux cases |
| 10 • Tengu | Tire à quatre cases et bondit à deux reprises | Préserve quelques projectiles et utilise les piliers pour couper la ligne de vue |
| 15 • DM-300 | La charge s’accompagne d’un gaz toxique pendant deux tours | Éloigne-toi de trois cases du centre. Le gaz peut encore coûter trois PV pendant la fuite |
| 20 • Roi nain | À 60 PV ou moins, il invoque deux morts-vivants de 12 PV | Les gardes avancent un tour sur deux. Garde une issue ou élimine-les en premier |
| 25 • Yog | Chaque poing vivant divise par deux les dégâts reçus par Yog, avec un minimum de un | Cible les poings en premier. Celui de feu frappe aussi à distance, l’autre inflige de l’acide au contact |

Les renforts ne donnent ni expérience, ni clé. La victoire sur le gardien les fait disparaître. Une sauvegarde de combat conserve leurs positions et leurs PV. Les effets d’un combat restent au même stade après une reprise sur carte.

### Remonter avec l’Amulette

Dans une nouvelle partie en défi, l’Amulette réveille les survivants. Les ennemis mobiles cherchent l’escalier par lequel tu arrives. Les scorpions ont toujours besoin de te voir pour tirer. Le nombre d’ennemis en bas de l’écran inclut ceux qui restent hors de vue. Maintiens D pour suivre le chemin du retour et presse A sur l’escalier. La remontée des anciennes cartes et du mode normal reste inchangée.

![Compteur de survivants pendant la remontée](Validation/aes-s36402-j0-h1-appelfr-pursuit.png)

### Revenir à la surface

![L’Amulette](Validation/aes-temple.png)

La prise de l’Amulette rend les PV, arrête la faim et transforme D en guide. **Stick au neutre, maintiens D** pour suivre le chemin jusqu’à l’escalier vert. Relâche D pour interrompre la marche. Les déplacements, attaques, ouvertures de portes et dégâts restent actifs. Surveille tes PV et utilise C si nécessaire.

**À chaque escalier, relâche D puis presse A.** Le guide s’arrête à l’escalier. Au premier étage, valide encore une fois l’escalier vert avec A pour rejoindre la surface. L’écran de victoire clôt la partie. A ou B ramène au menu.
