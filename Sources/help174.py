"""M174. Lire les sept lignes des vingt pages anglaises."""
exec(open("lang170.py").read().split("base=word")[0])
from english import pages
name+='-help174'
change(1);tap(16);go(12)
before=ram()
go(24,32);go(6);tap(64)
for j,page in enumerate(pages):
 go(10)
 for k,s in enumerate(page.split('|')):
  label=''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+2*k),1)[0]) for x in range(16)).strip()
  assert s==label,(j,k,s,label)
 assert str(j+1)+'/20' in line(27) and 'STICK PAGE' in line()
 if j in (0,8,17,18,19):snap(str(j))
 tap(8)
assert state()[58]==40 and before==ram() and state()[14]==0
print('OK 140 lines',frames,d.errors25())
