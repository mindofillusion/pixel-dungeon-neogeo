"""Build the separate M207 walking atlas from a verified M206 release ROM."""
import argparse
import hashlib
from pathlib import Path
import struct
import subprocess
import tempfile
from check import swap

BASE = "60bc2655426dc54ce71c75ab7b1053f89419416bd0c6a28691548c537588b7ad"
HERE = Path(__file__).resolve().parent
FR = ("PORTE","ENTREE","SORTIE","BOUTIQUE","SALLE","TUNNEL","PASSAGE","FOSSE",
      "ARMURERIE","SOL FRAGILE","PUITS MAGIQUE","CRYPTE","BASSIN","JARDIN","BIBLIOTHEQUE",
      "TRESOR","PIEGES","RESERVE","STATUE","LABORATOIRE","CHAMBRE FORTE","AUTEL",
      "EGOUTS","PRISON","CAVERNES","CITE","ENFER")
EN = ("DOOR","ENTRANCE","EXIT","SHOP","STANDARD ROOM","TUNNEL","PASSAGE","PIT",
      "ARMORY","WEAK FLOOR","MAGIC WELL","CRYPT","POOL","GARDEN","LIBRARY",
      "TREASURY","TRAPS","STORAGE","STATUE","LABORATORY","VAULT","ALTAR",
      "SEWERS","PRISON","CAVES","CITY","HALLS")


def words(cells):
    return struct.pack(">"+str(len(cells))+"H",*cells)


def panel(mode,en):
    grid=[32 if mode in (0,3) else 0]*1120
    def put(x,y,text,palette):
        if not (0<=x<=40-len(text) and 0<=y<28):
            raise ValueError((x,y,text))
        p=y*40+x
        grid[p:p+len(text)]=[(palette<<12)+ord(c) for c in text]
    def centered(y,text,color):
        put((40-len(text))//2,y,text,color)
    for row in (0,1,26,27):
        put(0,row," "*40,1)
    if mode==0:
        centered(11,"PIXEL DUNGEON",0)
        centered(14,"DRAWING THE FLOOR" if en else "CREATION DE L ETAGE",2)
    elif mode==1:
        for y in range(5,23):
            put(5,y," "*30,1)
        put(5,5,chr(4)*30,2)
        put(5,22,chr(5)*30,2)
        centered(7,"PIXEL DUNGEON",0)
        centered(9,"ATLAS   M207",2)
        centered(11,"EXPLORATION ONLY" if en else "EXPLORATION SANS COMBAT",4)
        centered(16,"LEFT RIGHT   DIGIT" if en else "GAUCHE DROITE   CHIFFRE",4)
        centered(17,"UP DOWN      VALUE" if en else "HAUT BAS        VALEUR",4)
        centered(20,"A   EXPLORE" if en else "A   EXPLORER",1)
        centered(1,"SEED    00000 TO 65535" if en else "GRAINE    00000 A 65535",2)
        centered(26,"B  RESET         D  FRANCAIS" if en else "B  RESET         D  ENGLISH",1)
    else:
        put(15 if en else 13,1,"SEED" if en else "GRAINE",4)
        put(30,1,"FLOOR" if en else "ETAGE",4)
        if mode==2:
            put(20,26,"A STAIRS    D MAP" if en else "A ESCALIER  D PLAN",1)
            centered(27,"B PREVIOUS     C NEXT" if en else "B PRECEDENT    C SUIVANT",4)
        else:
            put(21,5,"M207  ATLAS",2)
            put(21,7,"YOU" if en else "VOUS",3)
            put(21,9,"ENTRANCE" if en else "ENTREE",2)
            put(21,11,"EXIT" if en else "SORTIE",0)
            put(21,13,"SPECIAL ROOM" if en else "SALLE SPECIALE",5)
            put(21,15,"B  PREVIOUS" if en else "B  PRECEDENT",1)
            put(21,17,"C  NEXT" if en else "C  SUIVANT",1)
            put(21,19,"D  BACK" if en else "D  RETOUR",1)
            put(21,21,"ATTEMPTS" if en else "ESSAIS",4)
            put(20,26,"A  NEW SEED" if en else "A  AUTRE GRAINE",0)
            centered(27,"EXPLORATION ONLY" if en else "EXPLORATION SANS COMBAT",4)
    return words(grid)


def build(assembler, rom, output):
    data=bytearray(Path(rom).read_bytes())
    if hashlib.sha256(data).hexdigest()!=BASE:
        raise ValueError("Original M206 campaign cartridge required")
    with tempfile.TemporaryDirectory() as work:
        Path(work,"panels207.bin").write_bytes(b"".join(panel(mode,en) for mode in range(4)
                                                       for en in (False,True)))
        text=[0x2000+ord(c) for names in (FR,EN) for name in names for c in name.ljust(16)]
        if len(text)!=864:
            raise ValueError("Wrong number or length of labels")
        Path(work,"words207.bin").write_bytes(words(text))
        subprocess.run([str(Path(assembler).resolve()),"-quiet","-m68000","-Fbin",
                        "-DNET207=1","-DATLAS207=1","-DMAP207=1","-DLAB207=1",
                        "-I"+str(HERE),"-o","walk.bin",str(HERE/"partition.s")],cwd=work,check=True)
        code=Path(work,"walk.bin").read_bytes()
    # Reuse the IR68 console startup, original sprite set and FIX font.
    # Replace the launch hook and the three consecutive frame calls only.
    block=swap(data[4096:4096+0x20000])
    for old,new in (("4eb900030000","4eb900080000"),
                    ("4eb9000300044eb900001cfc4eb900030008","4eb900080004"+"4e71"*6)):
        signature=bytes.fromhex(old)
        if block.count(signature)!=1:
            raise ValueError("Unexpected console call layout")
        block=block.replace(signature,bytes.fromhex(new))
    data[4096:4096+len(block)]=swap(block)
    if not 0<len(code)<0x80000 or len(code)%2:
        raise ValueError("Unexpected payload length")
    data[4096+0x80000:4096+0x80000+len(code)]=swap(code)
    data[44:77]=b"PD M207 ATLAS".ljust(33,b"\x00")
    with Path(output).open("xb") as f:
        f.write(data)
    print("M207 Atlas",hashlib.sha256(data).hexdigest(),len(code),"bytes of lab code and panels")


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ("assembler","rom","output"):
        cli.add_argument(name)
    build(**vars(cli.parse_args()))
