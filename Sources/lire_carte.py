"""Lecture seule des cartes Geolith PD68 M5/M6 et campagne M207 et des images brutes."""
import compact203
import argparse
from pathlib import Path
import zlib

HEROS = ('Guerrier', 'Mage', 'Voleur', 'Chasseuse')


def extraire(image):
    """Suit le répertoire Geolith et les deux tables, sans modifier la carte."""
    if len(image) != 2048 or image[32:36:2] != b'NE':
        raise ValueError("carte non formatée ou taille incorrecte")
    table = image[192:224]
    if table != image[256:288]:
        raise ValueError("tables d’allocation différentes")
    if image[13] != image[14] or image[13] != (sum(table) & 255):
        raise ValueError("somme de contrôle des tables incorrecte")
    vus = set()
    partie = None
    for entree in range(64, 192, 4):
        identifiant = image[entree:entree + 3]
        if identifiant[0] == 255:
            continue
        bloc = image[entree + 3]
        chaine = []
        while True:
            if not 5 <= bloc <= 31 or bloc in vus:
                raise ValueError("bloc réservé, hors limites, partagé ou cyclique")
            vus.add(bloc)
            chaine.append(bloc)
            bloc = table[bloc]
            if bloc == 1:
                break
        if identifiant == b'\x00\x68\x4f':
            if partie is not None or len(chaine) != 13:
                raise ValueError("entrée PD68 en double ou de longueur incorrecte")
            partie = b''.join(image[64*i:64*i+64] for i in chaine)
    if partie is None:
        raise ValueError("aucune entrée PD68")
    return partie


EN_ERRORS = {
    "campagne M207 invalide": "invalid M207 campaign",
    "carte non formatée ou taille incorrecte": "unformatted card or invalid size",
    "tables d’allocation différentes": "allocation tables differ",
    "somme de contrôle des tables incorrecte": "invalid allocation table checksum",
    "bloc réservé, hors limites, partagé ou cyclique": "reserved, invalid, shared or cyclic block",
    "entrée PD68 en double ou de longueur incorrecte": "duplicate PD68 entry or incorrect length",
    "aucune entrée PD68": "no PD68 entry",
    "taille attendue de 2 048 ou 832 octets": "expected 2048 or 832 bytes",
    "entrée incompatible avec PD68 M5/M6": "entry is not PD68 M5/M6",
    "fiches PD68 M6 invalides": "invalid PD68 M6 records",
    "CRC incorrect": "invalid CRC",
    "classe, défi, amulette ou étage incohérent": "invalid hero class, challenge, Amulet or depth",
    "équipement incohérent avec les coffres": "equipment does not match opened chests",
    "gravures hors limites": "invalid engraving bits",
    "gravure impossible sur cette arme": "invalid engraving for this weapon",
    "plus de runes utilisées que collectées": "more runes spent than collected",
}


def lecture(image, english=False):
    if len(image) == 2048:
        image = extraire(image)
    elif len(image) != 832:
        raise ValueError("taille attendue de 2 048 ou 832 octets")
    if image[:32] not in (compact203.M5, compact203.M6, compact203.CAMPAIGN, compact203.NATURE, compact203.ACTIVE):
        raise ValueError("entrée incompatible avec PD68 M5/M6")
    if zlib.crc32(image[:56] + image[60:]) != int.from_bytes(image[56:60], "big"):
        raise ValueError("CRC incorrect")
    suffix = ""
    if image[:32] in (compact203.CAMPAIGN, compact203.NATURE):
        try:
            image, _, slow = compact203.unpack_campaign(image)
        except ValueError as exc:
            raise ValueError("campagne M207 invalide") from exc
        suffix = f" · M207 · slow {slow}" if english else f" · M207 · lenteur {slow}"
        if image[169] == 12:
            suffix += " · 6/8"
    elif image[:32] == compact203.M5 and image[169] >= 11:
        raise ValueError("campagne M207 invalide")
    elif image[:32] == compact203.M6:
        try:
            image = compact203.unpack(image)
        except ValueError as exc:
            raise ValueError("fiches PD68 M6 invalides") from exc

    def mot(n):
        return int.from_bytes(image[n:n + 2], "big")

    if mot(36) > 3 or mot(38) > 1 or mot(40) > 1 or not 1 <= image[60] <= 26:
        raise ValueError("classe, défi, amulette ou étage incohérent")
    choix = []
    equipment = (("starting weapon", "dagger", "mace"), ("starting armor", "leather", "plate")) if english else (
        ("arme initiale", "dague", "masse"), ("armure initiale", "cuir", "plaque"))
    for n, noms in enumerate(equipment):
        code = image[276+n]
        if code > 2 or (code and not image[281+20*n] & (1 << (code-1))):
            raise ValueError("équipement incohérent avec les coffres")
        choix.append(noms[code])
    gravures = image[278]
    if gravures >= 64:
        raise ValueError("gravures hors limites")
    noms = equipment[0]
    effets = []
    cout = [0, 0]
    for index, nom in enumerate(noms):
        code = (gravures >> (2 * index)) & 3
        if not code:
            continue
        if code == 3 or (index and not image[281] & (1 << (index-1))):
            raise ValueError("gravure impossible sur cette arme")
        cout[code-1] += 1
        effect = ("life steal", "lightning") if english else ("vampire", "foudre")
        effets.append(nom + " " + effect[code-1])
    for famille in range(2):
        acquis = (image[51+famille] & 31).bit_count()
        acquis += sum(bool(image[281+20*famille+100*i] & 2) for i in range(5))
        if image[166+famille]+cout[famille] > acquis:
            raise ValueError("plus de runes utilisées que collectées")
    if english:
        hero = ("Warrior", "Mage", "Rogue", "Huntress")[mot(36)]
        mode = "hard" if mot(38) else "normal"
        amulet = "with Amulet" if mot(40) else "without Amulet"
        extra = (" · engravings " + ", ".join(effets)) if effets else ""
        return (f"{hero} · {mode} · seed {mot(34):05d} · floor {image[60]} · "
                f"{mot(72)} turns · {mot(64)} HP · {mot(66)} gold · {mot(68)} potions · {amulet} · "
                f"{choix[0]} · {choix[1]}{extra}{suffix}")
    extra = (" · gravures " + ", ".join(effets)) if effets else ""
    mode = "défi" if mot(38) else "normal"
    but = "avec amulette" if mot(40) else "sans amulette"
    return (f"{HEROS[mot(36)]} · {mode} · graine {mot(34):05d} · étage {image[60]} · "
            f"{mot(72)} tours · {mot(64)} PV · {mot(66)} or · {mot(68)} potions · {but} · {choix[0]} · {choix[1]}{extra}{suffix}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fichiers", type=Path, nargs="+")
    echecs = 0
    parser.add_argument("--en", action="store_true", help="print the report in English")
    args = parser.parse_args()
    for fichier in args.fichiers:
        try:
            with fichier.open("rb") as source:
                print(fichier.name, lecture(source.read(2049), args.en), sep=" — ")
        except (ValueError, OSError) as exc:
            print(fichier.name, EN_ERRORS.get(str(exc), exc) if args.en else exc, sep=" — ")
            echecs += 1
    return int(bool(echecs))


if __name__ == "__main__":
    raise SystemExit(main())

