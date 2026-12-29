"""M57. Purification, cout exact, refus et remplacement."""
exec(open("maudit.py").read().split("for sale in (0,1):")[0])
tap(16);tap(16)
assert ram()[189]==3
walk(state()[22]);tap(16)
assert state()[2]==16
walk(824)
assert terrain()[824]==27
save('marchand')
origin=card()
for gold in (29,30):
 # Seule la copie jetable de la carte emulee est modifiee pour les deux bornes.
 raw=bytearray(origin);i=64*raw[67]
 assert raw[i:i+4]==b'PIXE'
 raw[i+66:i+68]=struct.pack('>H',gold)
 raw[i+56:i+60]=struct.pack('>I',zlib.crc32(raw[i:i+56]+raw[i+60:i+832]))
 C.memmove(ptr,bytes(raw),len(raw))
 op(2,27);assert state()[4]==gold
 t=state()[14];old=ram()
 tap(16);assert state()[58]==10
 snap('boutique')
 tap(128);assert state()[58]==32
 def fixedrow(row):
  return ''.join(chr(C.string_at(d.vram()+2*(0x7000+row+32*x),1)[0]) for x in range(40))
 assert '30 OR' in fixedrow(27) and 'A OUI' in fixedrow(28) and 'B NON' in fixedrow(28),(fixedrow(27),fixedrow(28))
 snap('tarif')
 tap(32);assert state()[58]==10 and old==ram()
 tap(128);tap(16)
 print('cout',gold,state()[4],ram()[189],state()[9])
 assert state()[58]==0 and card()==raw
 if gold<30:
  assert state()[14]==t and state()[4]==gold and state()[9]==367 and ram()==old
  snap('refus')
 else:
  assert state()[14]==t+1 and state()[4]==0 and ram()[189]==4
  snap('purifie')
  save('purifie');op(2,27);verify('purifie')
  q=gauge()
  for _ in range(5):tap(128)
  assert gauge()-q==5
  tap(16);tap(128)
  assert state()[58]==10
  tap(32)
for bound in (False,True):
 loadcard('marchand' if bound else 'purifie');op(2,27)
 for level in range(16,19):
  assert state()[2]==level
  if meta(86)>=26 and ram()[85]:tap(32);tap(64);tap(16)
  walk(state()[23]);tap(16)
 walk(153);tap(16)
 assert ram()[187]&8
 walk(431);tap(16)
 if bound:
  assert state()[9]==361 and not state()[58] and ram()[189]==3 and terrain()[431]==37
  snap('lie')
 else:
  assert state()[58]==24
  tap(16);assert ram()[189]==1 and ram()[188]&8
  op(4,28);op(8,29)
  assert ram()[189]==1
print('OK deux prix, reprise et remplacement',frames,deltas,d.errors25())
