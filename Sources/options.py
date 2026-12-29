"""Variation des valeurs par défaut dans la copie de banc du programme, avant boot."""
from pathlib import Path
import sys,array
assert sys.argv[1:3]==['mvs','arcade']
opts=[1,1,int('mute' in sys.argv),1]
def defaults(cart):
 for i,v in enumerate(opts):
  pos=4096+((512+22+i)^1)
  assert cart[pos]==2
  cart[pos]|=v<<4
exec(Path('probe.py').read_text().replace('sha=hashlib','defaults(cart)\nsha=hashlib'))
print('DIP',opts,C.string_at(w+0xfd84,16).hex(),word(0x402),state()[61],word(0x412),word(0x414))
assert [1-word(0x402),state()[61],word(0x412),word(0x414)]==opts
d.audio25.restype=C.c_void_p
pcm=array.array('h')
for i in range(1050):
 go()
 pcm.frombytes(C.string_at(d.audio25(),d.count25()*2))
assert word(0x40c) and not d.errors25()
print('audio',min(pcm),max(pcm),word(0x432))
assert (max(pcm)==0)==bool(opts[2])
print('OK options BIOS')
