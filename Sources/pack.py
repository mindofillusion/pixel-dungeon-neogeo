"""Assemblage du programme P1 via la console IR68 et assemblage de la cartouche."""
from pathlib import Path
import sys,struct,subprocess
from packneo import main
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
sys.argv=['packneo.py','PD M93 ARCADE' if cab else ('PD M93 FINALE' if duel else 'PIXEL DUNGEON M93')]
main()
p=bytearray(Path("demo.neo").read_bytes())
assert len(Path("engine.bin").read_bytes())<=0x10000
assert len(Path("p1.bin").read_bytes())<0x20000
assert len(Path('messages.bin').read_bytes())<=0x10000
assert len(Path('heroes.bin').read_bytes())==4368
assert len(Path('screens.bin').read_bytes())<=8192
assert len(Path('idle.bin').read_bytes())<=4096
assert len(Path('guide.bin').read_bytes())==4032
assert len(Path('journal.bin').read_bytes())<=4096
for pos,name in [(0x20000,"pal.bin"),(0x24000,"screens.bin"),(0x26000,"rays.bin"),(0x27000,"dark.bin"),(0x30000,"engine.bin"),(0x40000,"messages.bin"),(0x50000,"idle.bin"),(0x51000,"guide.bin"),(0x52000,"journal.bin"),(0x54000,"heroes.bin")]:
 block=Path(name).read_bytes();assert len(block)%2==0 and pos+len(block)<0x100000
 p[4096+pos:4096+pos+len(block)]=bytes(z for a,b in zip(block[::2],block[1::2]) for z in (b,a))
Path("demo.neo").write_bytes(p)
import hashlib
print("M93 finale",hashlib.sha256(p).hexdigest())
