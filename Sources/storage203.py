"""Cross-check packed card, manual and automatic copies against expanded RAM."""
exec(open("persistence.py").read().split("blank=card()")[0])
from compact203 import unpack, pack, checksum, M6, ACTIVE, M5
from lire_carte import extraire, lecture

def point(addr):
 return C.string_at(w+addr,832)

tap(16)
assert ram()[:32]==ACTIVE
auto=point(0x5b00)
assert unpack(auto)[60]==1 and auto[:32]==M6
assert pack(unpack(auto))==auto
tap(9)
op(4,28)
manual=point(0x5000)
assert manual==pack(ram()) and unpack(manual)==ram()
menu();resume()
assert core()==unpack(auto)[:56]+unpack(auto)[60:]
assert point(0x5000)==manual
op(8,29)
assert ram()==unpack(manual)
# Loading any point establishes a fresh checkpoint.
assert unpack(point(0x5b00))==ram()
walk(state()[23]);tap(16);go(10)
assert state()[2]==2 and ram()[60]==2
auto=point(0x5b00)
assert unpack(auto)[60]==2
if 'ram' in sys.argv:
 op(4,28)
 saved=ram()
 assert point(0x5000)==pack(saved)
 tap(9);op(8,29)
 assert ram()==saved
 print('OK M6 no card',frames)
else:
 for i in range(3):
  op(1,26)
  packed=extraire(card())
  assert packed==point(0x5000)==pack(ram())
  assert unpack(packed)==ram()
  assert lecture(packed)==lecture(ram())==lecture(card())
  saved=ram()
  tap(9);op(2,27)
  assert ram()==saved
 original=card()
 auto=point(0x5b00)
 index=original[67]*64
 assert original[index:index+832]==packed
 for pos,mask in [(15,1),(25,1),(27,1),(281,128),(281,24),(281,96),
                  (295,128),(631,128),(644,1),(799,128)]:
  image=bytearray(original)
  data=bytearray(packed)
  data[pos]|=mask
  if pos in (15,25,27):data[pos]=packed[pos]^mask
  data[56:60]=checksum(data)
  image[index:index+832]=data
  inject(image)
  fail(2,37)
  assert point(0x5b00)==auto
 inject(original);op(2,27)
 assert ram()==saved
 mount("Yog");op(2,27)
 assert ram()[:32]==M5
 op(4,28)
 assert point(0x5000)==ram() and ram()[:32]==M5
 print("OK M5 and M6, three replacements, ten corruptions",frames)
assert d.errors25()==0
