"""Lecture seule des cartes Geolith PD68 M5 du banc et des images brutes."""
import argparse
from pathlib import Path
import zlib

HEROS = ('Guerrier', 'Mage', 'Voleur', 'Chasseuse')


def lecture(image):
    if len(image) == 2048:
        # Le banc Geolith place la partie dans la première entrée.
        debut = 64 * image[67]
        if not 64 <= debut <= 2048 - 832:
            raise ValueError("emplacement de partie hors carte")
        image = image[debut:debut + 832]
    elif len(image) != 832:
        raise ValueError("taille attendue de 2 048 ou 832 octets")
    if image[:32] != b"PIXEL DUNGEON M5    PD68\0\5\0\5IR68":
        raise ValueError("première entrée incompatible avec PD68 M5")
    if zlib.crc32(image[:56] + image[60:]) != int.from_bytes(image[56:60], "big"):
        raise ValueError("CRC incorrect")

    def mot(n):
        return int.from_bytes(image[n:n + 2], "big")

    if mot(36) > 3 or mot(38) > 1 or mot(40) > 1 or not 1 <= image[60] <= 26:
        raise ValueError("classe, défi, amulette ou étage incohérent")
    mode = "défi" if mot(38) else "normal"
    but = "avec amulette" if mot(40) else "sans amulette"
    return (f"{HEROS[mot(36)]} · {mode} · graine {mot(34):05d} · étage {image[60]} · "
            f"{mot(72)} tours · {mot(64)} PV · {mot(66)} or · {mot(68)} potions · {but}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fichiers", type=Path, nargs="+")
    echecs = 0
    for fichier in parser.parse_args().fichiers:
        try:
            with fichier.open("rb") as source:
                print(fichier.name, lecture(source.read(2049)), sep=" — ")
        except (ValueError, OSError) as exc:
            print(fichier.name, exc, sep=" — ")
            echecs += 1
    return int(bool(echecs))


if __name__ == "__main__":
    raise SystemExit(main())

