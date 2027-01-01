# Atlas M207 · Explorer les plans de Watabou sur Neo Geo

[Accueil](README.md) · [English guide](Atlas.en.md) · [Télécharger la ROM](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M207-Atlas) · [Essais sous Geolith](Validation/M207/README.md)

**Pour jouer la campagne de 26 étages, choisis [Campagne M207](Campaign.md).** Cette seconde cartouche sert à tester la génération. Tu peux marcher, passer des portes, comparer deux étages et retrouver un plan à partir de sa graine. Les combats, les récompenses et les sauvegardes de la campagne sont désactivés.

![Écran de sélection de la graine](Validation/M207/aes/aes-title.png) ![Plan du premier étage](Validation/M207/aes/aes-map-1.png)

## Premier essai

1. Charge `Pixel-Dungeon-M207-Atlas.neo` dans Geolith avec ton BIOS AES ou MVS. Règle la manette du joueur 1. Tu peux laisser la carte mémoire de la campagne en place. L’Atlas ne l’utilise pas.
2. Appuie sur **B**, puis **A** pour partir avec la graine **00001**. Tu arrives sur l’escalier d’entrée. Éloigne-toi avant de rappuyer sur A, sinon tu remonteras au menu.
3. Appuie sur **D**. Le rouge indique ta position et recouvre le vert de l’entrée au départ. Repère la sortie jaune. Les salles spéciales apparaissent en bleu, boutique comprise. **D** referme le plan.
4. Suis les couloirs jusqu’à la sortie. Une porte s’ouvre quand tu entres sur sa case et se referme quand tu la quittes. Appuie sur **A** sur la sortie pour descendre, puis de nouveau sur **A** à l’arrivée pour faire demi-tour. Tu retrouves le plan précédent du côté de sa sortie.

| Écran | Stick | A | B | C | D |
|---|---|---|---|---|---|
| Titre | Gauche/droite pour choisir le rang, haut/bas pour ajouter ou retirer sa valeur | Explorer | Revenir à 00001 | — | Français / anglais |
| Étage | Marcher dans les quatre directions | Escalier sur sa case, sinon plan | Précédent | Suivant | Plan |
| Plan | — | Retour aux graines | Précédent | Suivant | Reprendre la marche |

Le nombre passe de 65535 à 00000. Modifier les dizaines ajoute ou retire 10 à la valeur entière. **B** au premier étage et **C** au dernier ramènent au titre. Au redémarrage, saisis la même graine pour retrouver les mêmes plans.

## Trois visites utiles

| Graine | Étage | Observation |
|---|---|---|
| 00001 | 4 → 6 | C saute le gardien. Le plan du 6 permet de repérer la boutique. |
| 37857 | 16 | Le générateur rejette 58 propositions avant de retenir la 59ᵉ. Vérifie le compteur « ESSAIS » sur le plan. |
| 56009 | 21 | La boutique finale utilise sa propre règle. Il faut ici 28 propositions. Passe au 22 pour comparer les couloirs. |

![Boutique finale](Validation/M207/aes/aes-map-21.png) ![Premier plan des profondeurs après la boutique](Validation/M207/aes/aes-map-22.png)

Le compteur inclut la proposition acceptée. Une courte attente est possible, surtout aux étages de boutique. Pour signaler un problème, note la graine, l’étage, le BIOS et les derniers boutons utilisés. Une photo du plan aide à localiser la case.

## Limites de cette cartouche

Les 20 étages visitables sont **1–4, 6–9, 11–14, 16–19 et 21–24**. Les cinq arènes et l’étage de l’Amulette ont leur propre génération. Les noms comme « pièges », « fosse » ou « chambre forte » indiquent le rôle attribué à la salle. L’intérieur reste vide et praticable. Les serrures, passages secrets, fusions et points de chute font l’objet d’[essais séparés](tools/parity/Network.md). Le plan montre tout dès l’arrivée pour faciliter les comparaisons.

La graine désigne un parcours reproductible de cette version de l’Atlas. Il n’y a pas de correspondance de numéro avec la campagne M206 ou avec Android.

[Reconstruction](BUILD.md) · [Protocole](GEOLITH.md) · [Feuille de route](ROADMAP.md)
