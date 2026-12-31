"""M196. Treize blocs libres non contigus et sommes FAT invalides."""
exec(open("partage195.py").read().split("for test in")[0])
for offset in (13,14,0):
 bad=x.copy()
 for index in ([offset] if offset else [13,14]):bad[index]^=1
 try:lecture(bad)
 except ValueError as exc:print(offset,exc)
 else:raise AssertionError(offset)
 inject(bad);fail(2,34);fail(1,34)
# Conserver la première entrée indépendante et lui affecter aussi le dernier bloc.
x[68]=255
for offset in (192,256):
 for i in range(5,30,2):
  x[offset+i]=0
  x[64*i:64*i+64]=bytes(64)
 x[offset+30]=31
 x[offset+31]=1
x[13]=x[14]=sum(x[192:224])&255
assert x[197:224].count(0)==13
inject(x);tap(4);op(1,26)
after=card()
assert after[64:68]==x[64:68]
for block in list(range(6,31,2))+[31]:
 assert x[64*block:64*block+64]==after[64*block:64*block+64]
assert extraire(after)==pack(ram()) and unpack(extraire(after))==ram() and not after[197:224].count(0)
expected=ram()
tap(8);op(2,27)
assert ram()==expected and card()==after
tap(8);fail(1,35)
assert card()==after
print('OK 13 blocs dispersés, carte pleine, 6 refus FAT',frames,d.errors25())
