# M207 Campaign · Validation Geolith · 1ᵉʳ janvier 2027

[Guide français](../../Campaign.md) · [English guide](../../Campaign.en.md) · [Commandes de test / Test commands](../../GEOLITH.md) · [Détails techniques](../../tools/parity/Campaign.md)

## Périmètre

La **[ROM jouable](ROM-SHA256.txt)** de 3 411 968 octets est pilotée par les commandes du joueur 1. Le pilote lit la RAM pour choisir ses déplacements et vérifier les résultats. Les cartes de test sont montées via l’interface Geolith. Aucun scénario ne modifie la mémoire de jeu pour téléporter le héros, ajuster ses PV ou lui donner un objet. Les cartes volontairement altérées sont des fichiers temporaires.

La **[ROM de diagnostic](matrix.sha256)** réutilise la génération de campagne. Elle passe automatiquement d’un étage à l’autre et publie des instantanés de RAM. Elle contrôle l’état initial. Elle ne combat pas les monstres et ne teste pas toutes les sauvegardes possibles. Le test structurel autorise la découverte de tous les secrets. Il vérifie l’accès aux sorties sans clé, la disponibilité des objets garantis, les positions distinctes des acteurs et repères, la connexité après déverrouillage et les destinations de chute. Les cinq arènes et l’étage 26 font l’objet de vérifications distinctes.

## Parcours en jeu

| Série | Cas | Démarrages de Geolith | Vérifications |
|---|---:|---:|---|
| [Complète locale](local-full.txt) | 28 | 48 | Quatre classes sur les deux BIOS, retour à la surface, cartes, chutes, obstacles, démonstrations |
| [Étendue locale](local-survey.txt) | 92 | 112 | Série complète et 64 traversées supplémentaires |
| [Limite locale](local-boundary.txt) | 16 | 32 | Huit graines, deux BIOS, fermeture du cœur puis reprise sur la 29ᵉ porte |

La série étendue contient les 28 cas de la série complète. Les totaux ne se cumulent pas. Par BIOS, les quatre premiers parcours emploient les graines 1, 2, 0 et 65 535. Les autres vont de 3 à 34. Ces **72 traversées** par série étendue prennent l’Amulette et reviennent à la surface. Le pilote utilise la sauvegarde et la reprise manuelles à la sortie des étages 1 à 25. Pour la graine 1, huit reprises de carte dans un nouveau processus vérifient le départ, les sorties 1, 5, 11, 19, 24 et 25 et l’Amulette. Les cas de chute testent aussi une reprise dans la fosse.

Les tests de stockage comparent les 832 octets à un codec Python indépendant. Ils vérifient la reprise automatique, le point manuel sans carte, le chargement d’une ancienne carte et d’une carte écrite par M206. Ils provoquent sept refus contrôlés, dont un CRC périmé, une paire de version incorrecte, deux dispositions incohérentes, une durée invalide et deux altérations de la réserve avec CRC recalculé.

Les huit plans à 29 seuils sont vérifiés séparément. La sauvegarde intervient lorsque le héros occupe le dernier seuil. Le pilote vérifie le premier bit du mot de drapeaux et compare l’état, le terrain, l’extension et les compteurs après redémarrage.

| Étage | Graines |
|---|---|
| 22 | 19045 |
| 23 | 13550, 44078, 44752, 49847 |
| 24 | 04249, 09344, 38583 |

## SER5 · Grilles de diagnostic

Les **32 lots** exécutés sous Geolith sur le SER5 entre 10 h 05 et 13 h 28 UTC le 1ᵉʳ janvier 2027 correspondent à la matrice locale. Le premier passage répartit les seize plages de graines entre AES et MVS. Le second inverse les BIOS. La [trace SER5](ser5-progress.tsv) donne les deux compteurs d’images et la durée cumulée de chaque lot à chaque palier de 64 graines. L’empreinte commune figure après comparaison des deux colonnes de contrôle. Les temps sont mesurés avec deux processus concurrents.

Après le contrôle visuel, le dernier chiffre du titre a été corrigé dans la ROM jouable. Cette retouche concerne uniquement la banque graphique. Les diagnostics ne montrent pas le titre et conservent leurs empreintes. Les traversées de développement interrompues pour actualiser la ROM ne sont pas incluses dans les bilans.

All 32 SER5 diagnostic batches matched the independent local runs, including the 1,024 cumulative AES/MVS terrain hashes. The title-only update affects the playable cartridge. Diagnostic images remained byte-identical. Superseded partial runs are excluded.

## Matrice et référence Java

[Empreintes et compteurs](matrix.txt) · [Comparaison des traces](reference.txt) · [Empreintes des 16 cartouches de diagnostic](shards.sha256)

Les 65 536 graines donnent **1 703 936 couples graine et étage par BIOS**. Les deux BIOS produisent les mêmes empreintes de terrain, par paliers de 64 graines. Le script compare 1 024 condensats par BIOS. L’intervalle maximal mesuré entre deux instantanés est de 76 images. Cette mesure du banc de diagnostic ne correspond pas au temps de réponse de la manette.

La projection Java et les grilles de campagne normalisées concordent sur **1 310 720 étages**. Le contrôle complémentaire recalcule les seuils, les fusions et les bandes de sol fragile. Il exclut les six scènes fixes. L’eau, l’herbe et les objets praticables deviennent du sol dans la comparaison géométrique. Les positions des objets garantis sont examinées séparément. Les 5 626 tirages en double sont inclus dans les 1 209 629 demandes. Le test exige qu’un objet reste sur la case commune et que les autres disposent de places distinctes accessibles.

| Mesure sur les 65 536 graines, une seule fois | Nombre |
|---|---:|
| Seuils conservés | 16 939 062 |
| Dont secrets | 2 337 941 |
| Dont serrures | 1 166 079 |
| Dont obstacles inflammables | 133 174 |
| Bibliothèques parmi ces obstacles | 44 249 |
| Murs communs ouverts par fusion | 317 188 |
| Salles à sol fragile | 97 025 |
| Arrivées dans une fosse | 89 624 |
| Arrivées de repli | 7 401 |

## SER5 · Campagne jouable

| Série sur la ROM finale | Réussis | Démarrages | Retours avec l’Amulette | Durée |
|---|---:|---:|---:|---:|
| [Étendue](ser5-survey.txt) | 92/92 | 112 | 72 | 46 min 06 s |
| [Reprise sur la 29ᵉ porte](ser5-boundary.txt) | 16/16 | 32 | 16 | 10 min 07 s |

Sur le SER5, deux processus Geolith ont travaillé en parallèle du début de la série étendue à 13 h 28 min 27 s UTC jusqu’à la fin des reprises à 14 h 24 min 40 s UTC. Les lignes `PASS` donnent le nom du cas, le nombre de démarrages, le nombre total d’images et la durée en secondes. Après tri par nom, les 108 cas concordent avec les journaux locaux pour les démarrages et les images. Les durées varient selon la machine.

On SER5, the final playable cartridge passed all 92 survey cases and all 16 cold reload cases at the 29th door. The 144 boots included 88 successful returns with the Amulet. Each case matched its local counterpart in boot count and frame count.

## Captures SER5

[13 captures AES](aes) · [SHA-256 des images](ser5-aes.sha256)

Les images proviennent des scénarios de la ROM jouable finale. Le guerrier de graine 1 donne le titre, les sorties et les combats. La graine 11 montre les obstacles, la graine 18 le gouffre et la fosse. Les treize PNG sont identiques aux captures locales. Pour contrôler leurs empreintes depuis ce dossier, utiliser `(cd aes && sha256sum -c ../ser5-aes.sha256)`.

![Sortie de l'étage 2](aes/aes-exit2.png) ![Après le lancer de feu liquide](aes/aes-openTrue.png) ![Combat contre Yog](aes/aes-charge25.png)

## Construction et compatibilité

[Contrôles locaux](local-checks.txt) · [Titres](titles.txt) · [Référence M206 sur SER5](m206-ser5.txt)

- Deux clones locaux propres des dépôts publics du jeu et d’IR68, paquets Debian 13, VASM vérifié. Les trois ROM M206 reconstruites ont leurs empreintes publiées. À partir de cette base, la cartouche M207 et le diagnostic de graine initiale zéro sont identiques octet par octet aux fichiers du banc.
- Les [311 cas M206](../M206/README.md) sont rejoués séparément sur SER5 et en local. Les empreintes des trois bilans concordent. Les 1 884 captures et 16 routes de ce contrôle appartiennent à M206.
- L’Atlas séparé passe son essai court local. Les six tests du codec et neuf tests du suivi de source passent. Pour les quatre classes et les deux langues sur les deux BIOS, seule la zone 5 × 7 du dernier chiffre diffère des écrans de sélection M206.

**Dépendance de compilation.** L’URL courante de VASM a changé de contenu pendant la validation. Le contrôle a refusé la nouvelle archive. Les [scripts](../../BUILD.md) utilisent désormais une copie intégrale de VASM 2.0f de même empreinte que celle du banc. Le contrôle local après cette modification reproduit les trois ROM M206, la campagne, l’Atlas et ses six diagnostics. Les 92 scénarios étendus et les 16 cas limites repassent avec les mêmes nombres de démarrages et d’images.

## Vérification de la publication

Le [tag M207-Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M207-Campaign) désigne le commit `74717da4fb6c35d4133a93480818897f1582d4b0`. La ROM et l’archive de l’assembleur retéléchargées depuis GitHub ont les empreintes du manifeste publié et sont identiques octet par octet aux fichiers du banc. Le SER5 a chargé la ROM téléchargée et réussi les 10 cas rapides en 12 démarrages. Cette sélection recoupe la série étendue.

Un clone local propre du tag a exécuté `bash test-campaign.sh "$BIOS" --quick`, sans fournir d’archive VASM, de ROM M206 ou de source Geolith en cache. Les empreintes de la campagne et de son diagnostic concordent. Les reconstructions séparées de l’Atlas avec ses diagnostics et des trois ROM de base M206 avec IR68 ont également réussi.

The downloaded release matched the bench files byte for byte. SER5 passed all ten quick cases with the published ROM. A clean local checkout of the tag passed the quick command using public downloads and locally supplied BIOS files. These checks overlap with the larger suites.

## Limites

Les tests s’appuient sur le cœur Geolith du banc public et sur des BIOS fournis localement. Aucune mesure sur console physique. Ces scénarios automatisés connaissent le plan pour choisir leurs actions. Ils ne mesurent ni la difficulté perçue ni la facilité avec laquelle un joueur trouve les passages secrets. Les plans sont comparés à une projection de méthodes Java sélectionnées. Une graine Android ne garantit pas la même partie.

## English summary

The playable-ROM survey includes 92 cases, 112 separate boots and 72 full round trips. The smaller full suite is a subset. The boundary series adds 16 cases across both BIOS variants and covers every generated layout with a 29th threshold. A separate diagnostic cartridge checks 65,536 seeds × 26 floors on each BIOS. These counts describe initial states, not full playthroughs or all possible saves. The independent Java comparison covers 1,310,720 normalized generated floors. The five boss arenas and the final temple retain their M206 layouts. The historical M206 suite is reported separately. Physical hardware qualification is pending.
