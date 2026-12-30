# Compatibilité des anciennes cartes · Legacy save compatibility

[Accueil](../../README.md) · [English home](../../README.en.md) · [Guide FR](../../Jouer.md) · [Guide EN](../../Playing.md) · [Cartes / Cards](../README.md)

Les six paires M18 à M23 servent à [compat.py](../../Sources/compat.py). Chaque .mcr est une image Geolith de 2 048 octets. Le .ref associé contient les 832 octets attendus en mémoire après chargement. Seul le .mcr se charge dans Geolith.

The six M18–M23 pairs are used by [compat.py](../../Sources/compat.py). Each .mcr is a 2,048-byte Geolith image. Its .ref file contains the expected 832 bytes in memory after loading. Open only the .mcr in Geolith.

[Reproduire les essais / Test setup](../../Reconstruction.md) · `python3 -Bu compat.py aes` · `python3 -Bu compat.py mvs`
