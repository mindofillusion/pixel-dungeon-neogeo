# M93 — Quatre héros, une expédition complète

[Accueil](README.md) · [English home](README.en.md) · [Guide FR](Jouer.md) · [Guide EN](Playing.md) · [Sources](Sources/README.md) · [Cartes / Cards](Cartes/README.md) · [Validation](Validation/README.md)

> **Archive M93** · [Sources, guides et essais de M93 / M93 source, guides and tests](https://github.com/mindofillusion/pixel-dungeon-neogeo/tree/9e878ae53dd8229d9ec8d901ffa0bd7978bd6ee2) · [Rapport actuel](Rapport-M200.md) · [Current report](Report-M200.md)

**English overview.** M93 is playable from the sewers to the surface. This report covers class abilities, the 832-byte save format and the 107 Geolith scenarios. Real hardware testing is still pending.

## À essayer en premier

Charge **Pixel-Dungeon-M93.neo** avec ton BIOS. Garde la graine 00001, choisis le guerrier et valide avec A. Le premier coffre des égouts donne de quoi améliorer une pièce d’équipement. Presse B, C, → puis A pour renforcer l’armure. Observe la tenue avant et après le changement. B maintenu puis C donne accès aux 18 pages d’aide.

Pour comparer les personnages, repars avec la même graine. Le guerrier se soigne en mangeant, le mage récupère une charge, le voleur reconnaît la rune de cartographie et la chasseuse tire parti de la force et de la rosée. Les portraits annoncent la tenue royale. Les quatre héros ont chacun six apparences en jeu, du tissu à la tenue de classe. Les améliorations utilisent cette représentation simplifiée de l’équipement du jeu Java.

## Progression

L’expédition couvre 26 étages et cinq gardiens. Explore les jardins, les bibliothèques et les salles fermées, accomplis les missions et choisis une maîtrise. Les graines se lancent dans huit directions jusqu’à trois cases. La racine protège le héros tant qu’il reste sur place. L’herbier, les effets temporaires et l’identification sont consultables depuis le journal. Le retour à la surface nécessite l’Amulette.

La variante **Arcade** utilise les crédits en MVS. **Finale** commence devant Yog. Utilise des copies des cartes de test. La version libre fonctionne sans lecteur. Une partie en mémoire vive ne survit pas à la fermeture de Geolith.

## Moteur et sauvegarde

La graine de campagne et les états des étages occupent 832 octets au total, soit 13 blocs sur les 27 utiles de la carte. Quatre zones de 832 octets coexistent en mémoire de travail pour la campagne active, le point manuel, la relecture et le point automatique. Elles représentent 3 328 octets de données, hors espaces d’alignement et état du niveau courant. Les menus et les tenues n’ajoutent aucun champ. La carte et la RAM partagent le format PD68 M5.

La ROM de campagne comprend 36 182 octets de moteur 68000 et 7 300 octets de logique compilée. Les tenues ajoutent 200 tuiles dans la capacité existante. Les dix poses par tenue partagent une palette. La fin de partie utilise une ligne FIX de 40 colonnes pour le héros, les tours et la graine. Un décalage d’une colonne observé sur M89 à M91 a été corrigé dans le modèle de cette ligne.

## Bilan de la partie

Les captures de M92 montraient deux fois les commandes à la mort et à la victoire. M93 réserve la dernière ligne aux commandes. La ligne précédente donne le nombre de gardiens battus, la possession de l’Amulette et la difficulté. Sur borne payante, à la mort, les instructions de crédit et le compte à rebours gardent la priorité. Les tests limites.py couvrent les graines 00000 et 65535 ainsi que le passage de l’une à l’autre au stick.

## IR68 et outils

La construction utilise le kit IR68 et les dépendances de Reconstruction.md. Aucun changement de bibliothèque ou de compilateur n’a été nécessaire. Le code spécifique, les convertisseurs et les tests sont dans Sources. Le lecteur hors ligne lire_carte.py a été contrôlé sous Python 3.13 avec les 24 cartes synthétiques et 11 blocs de référence, puis 96 cas d’entrée altérée ou invalide. Sa lecture est indépendante du cœur Geolith.

Cette adaptation condense les combats, les objets, les quêtes et les déplacements pour le stick et les quatre boutons. Elle ne lit pas les parties Java. Le son utilise les bruitages fournis. Ni BIOS ni musique ne sont inclus.

Les essais automatisés utilisent le cœur Geolith instrumenté du SER5. Le frontal Windows, le confort à la manette et le matériel Neo Geo physique restent à vérifier. Les rapports antérieurs décrivent leur propre version. Les commandes de Reconstruction.md incluent des essais complémentaires hors du bilan de cette version.

Pixel Dungeon © 2012–2015 Oleg Dolya (Watabou). Adaptation de l’archive fournie sous [GPL version 3 ou ultérieure](LICENSE.txt). Le kit IR68 et les BIOS restent externes.


## Essais sur le SER5

Les 107 scénarios ont réussi sur les ROM livrées. Le bilan enregistre chaque commande avec son code de sortie. Les tests pilotent les entrées du cœur Geolith sur le SER5. Les essais de carte corrompue utilisent uniquement des copies synthétiques.

| Contrôle | Résultat observé |
|---|---|
| 13 traversées depuis le premier étage | Les 26 étages, les cinq gardiens, l’Amulette et la remontée ont été parcourus. Le trajet supplémentaire de la ROM Finale commence au 25. |
| Quatre héros | Chaque héros emploie sa technique royale, reprend sa partie et revient à la surface. Les quatre tenues royales sont vérifiées dans la VRAM en marche et en attaque sur AES et MVS. |
| Graines et difficulté | En plus de la graine 1 en mode normal, le mage termine en graine 2, le voleur en 3, la chasseuse en 4 et le guerrier en défi sur la graine 1. Les graines 00000 et 65535 sont testées au premier étage avec reprise et bouclage du sélecteur. |
| Carte mémoire | Huit écritures suivies de relecture par configuration, reprise à froid, retrait, protection, saturation et contrôle des anciennes parties. Chaque BIOS refuse les 97 cas incohérents de validite.py. |
| Borne sans carte | Une campagne sur un crédit, retour au titre et contrôle de l’effacement des points RAM. Les essais de la chasseuse vérifient également la reprise manuelle sans lecteur. |
| Bilan de fin | Graine, nombre de tours, gardiens et Amulette contrôlés à la mort et à la victoire. Les captures du guide illustrent les deux écrans. |

Les trois reconstructions indépendantes produisent les mêmes empreintes que les fichiers exécutés sur le SER5. Les 56 ressources correspondent aux fichiers de l’archive originale. Les 253 fichiers répertoriés dans le manifeste local de M7 ont conservé leurs empreintes.
