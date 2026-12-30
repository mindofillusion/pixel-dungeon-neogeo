# Reprises après correction · Save regression tests

[Accueil](../../README.md) · [English home](../../README.en.md) · [Guide FR](../../Jouer.md) · [Guide EN](../../Playing.md) · [Cartes / Cards](../README.md)

Les cinq paires M49 à M53 reproduisent des refus de chargement observés dans des versions intermédiaires. [reprise.py](../../Sources/reprise.py) compare le contenu de la RAM au .ref après lecture de la carte puis après reprise en RAM. Il vérifie aussi que la carte initiale reste intacte.

These five M49–M53 pairs reproduce loading failures in intermediate builds. [reprise.py](../../Sources/reprise.py) compares RAM with the .ref after loading the card and again after restoring the session save. It also checks that the original card is unchanged.

[Préparation du banc / Test setup](../../Reconstruction.md) · `python3 -Bu reprise.py aes` · `python3 -Bu reprise.py mvs`
