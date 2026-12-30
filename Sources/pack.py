"""Assemblage du programme P1 via la console IR68 et assemblage de la cartouche."""
from pathlib import Path
import sys,struct,subprocess
from packneo import main
from audit194 import GAME_ID,check
C=Path(sys.argv[1])
Path("header.inc").write_text((C/"header.inc").read_text().replace("$0729","$684f"))
s=(C/"startup.s").read_text().replace('IR68 AUDIO LAB  ','PIXEL DUNGEON   ')
s=s.replace("    jsr INIT_RUST.l","    jsr INIT_RUST.l\n    jsr $30000.l").replace("    jsr FRAME_RUST.l","    jsr $30004.l\n    jsr FRAME_RUST.l\n    jsr $30008.l")
import os
cab=os.getenv('CABINET')=='1'
duel=os.getenv('DUEL')=='1'
assert not (cab and duel)
# Chaque option est un index de 0 à 1 en RAM. La seconde est le défi.
opts=[('TARIF','1 PIECE','LIBRE'),('DEFI','NORMAL','DIFFICILE'),('EFFETS','AVEC','SANS'),('SON DEMO','SANS','AVEC')]
dip="    dc.w $ffff,$ffff,$ffff\n    dc.b 2,2,2,2,0,0,0,0,0,0\n"
for option in opts:
 for item in option:dip+="    dc.b '"+item.ljust(12)+"'\n"
s=s.replace("    dcb.b 48,0",dip)
subprocess.run([os.environ['IR68_VASM'],*(['-DDUEL=1'] if duel else ['-DCABINET=1'] if cab else []),'-quiet','-m68000','-Fbin','-L','engine.lst','-o','engine.bin','engine.s'],check=True)
Path("startup.s").write_text(s)
sys.argv=['packneo.py','PD M200 ARCADE' if cab else ('PD M200 FINALE' if duel else 'PIXEL DUNGEON M200')]
main()
p=bytearray(Path("demo.neo").read_bytes())
# Le gabarit du kit fixe son propre numéro de jeu dans le conteneur.
# L'aligner sur le programme P1 et l'identifiant des cartes PD68 existantes.
struct.pack_into('<I',p,40,GAME_ID)
assert len(Path("engine.bin").read_bytes())<=0x10000
assert len(Path("p1.bin").read_bytes())<0x20000
assert len(Path('messages.bin').read_bytes())<=0x10000
assert len(Path('heroes.bin').read_bytes())==4368
assert len(Path('screens.bin').read_bytes())<=8192
assert len(Path('idle.bin').read_bytes())<=4096
assert len(Path('guide.bin').read_bytes())==4480
assert len(Path('journal.bin').read_bytes())<=4096
# Chaque banque anglaise a le même nombre de mots que la française.
for en,fr in [('english','messages'),('heroesen','heroes'),('panelsen','screens'),('journalen','journal'),('zonesen','zones'),('guideen','guide'),('englishcontrols','controls')]:
 assert Path(en+'.bin').stat().st_size==Path(fr+'.bin').stat().st_size,(en,fr)
assert Path('bagen.bin').stat().st_size==364
last_end=0x20000
for pos,name in [(0x20000,"pal.bin"),(0x24000,"screens.bin"),(0x26000,"rays.bin"),(0x27000,"dark.bin"),(0x30000,"engine.bin"),(0x40000,"messages.bin"),(0x50000,"idle.bin"),(0x52000,"journal.bin"),(0x54000,"heroes.bin"),(0x56000,"heroesen.bin"),(0x58000,"englishcontrols.bin"),(0x60000,"english.bin"),(0x71000,"zonesen.bin"),(0x72000,"panelsen.bin"),(0x74000,"bagen.bin"),(0x75000,"journalen.bin"),(0x76000,"guide.bin"),(0x78000,"guideen.bin")]:
 block=Path(name).read_bytes();assert len(block)%2==0 and pos+len(block)<0x100000
 assert pos>=last_end,(name,pos,last_end)
 last_end=pos+len(block)
 p[4096+pos:4096+pos+len(block)]=bytes(z for a,b in zip(block[::2],block[1::2]) for z in (b,a))
check(p)
Path("demo.neo").write_bytes(p)
import hashlib
print("M200", "arcade" if cab else "finale" if duel else "campagne", hashlib.sha256(p).hexdigest())
