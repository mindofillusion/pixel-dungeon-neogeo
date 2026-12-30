"""M170. Langue volatile du titre et conservation de la difficulté."""
exec(open("guide.py").read().split("tap(16)")[0])
name+='-lang170'
def line(y=28):
 return ''.join(chr(C.string_at(d.vram()+2*(0x7000+y+32*x),1)[0]) for x in range(40))
def change(lang):
 old=state()[60:62];seed=state()[8]
 go(48,128);go(12)
 print('titre',word(0x4e6),state()[60:62],line(27),line())
 assert word(0x4e6)==lang and state()[60:62]==old and state()[8]==seed and state()[7]==4
 assert ('WARRIOR' if lang else 'GUERRIER') in line(27)
 snap(str(lang))
base=word(0x4000)
tap(128);assert state()[61]==1
change(1)
assert word(0x4000)!=base
change(0)
assert word(0x4000)==base
tap(128);change(1)
for j,title in enumerate(('WARRIOR','MAGE','ROGUE','HUNTRESS')):
 go(15)
 assert title in line(27) and state()[60]==j
 snap(title)
 tap(8)
if 'arcade' in sys.argv:assert word(0x404)==1
tap(16);go(22)
assert state()[7]==0 and word(0x4e6)==1
if 'arcade' not in sys.argv:
 op(4,28);go(10)
 print('RAM',line(27))
 assert 'SAVED IN RAM' in line(27)
 op(8,29)
 assert word(0x4e6)==1
print('OK titre et langue',frames,d.errors25())
