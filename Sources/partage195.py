"""M195. Carte Geolith synthétique, deux chaînes entrelacées et deux entrées."""
exec(open("persistence.py").read().split("blank=card()")[0])
from lire_carte import lecture,extraire
assert pins==15
monitor=True
name+='-partage195'
tap(16);tap(9);tap(9);op(1,26)
from compact203 import pack,unpack
saved=ram()
packed=pack(saved)
x=bytearray(card())
assert extraire(x)==packed and unpack(extraire(x))==saved
# Dossier étranger en première position, PD68 en seconde.
x[64:72]=bytes((0,88,89,6,0,104,79,5))
for j in range(13):
 odd=5+2*j
 x[64*odd:64*odd+64]=packed[j*64:j*64+64]
 x[64*(odd+1):64*(odd+2)]=bytes([j+47])*64
 for off in (192,256):
  x[off+odd]=odd+2 if j<12 else 1
  x[off+odd+1]=odd+3 if j<12 else 1
x[13]=x[14]=sum(x[192:224])&255
assert extraire(x)==packed and unpack(extraire(x))==saved and lecture(x)==lecture(saved)
inject(x);tap(4);op(2,27)
assert ram()==saved and card()==x
print('OK deux chaînes distinctes de treize blocs')
for test in ('double','croisement','boucle','copie','reserve','courte'):
 bad=x.copy()
 if test=='double':bad[65:67]=bytes((104,79))
 if test=='croisement':bad[67]=7
 if test=='boucle':bad[192+29]=bad[256+29]=5
 if test=='copie':bad[256+5]=30
 if test=='reserve':bad[71]=4
 if test=='courte':bad[192+27]=bad[256+27]=1
 bad[13]=sum(bad[192:224])&255
 bad[14]=sum(bad[256:288])&255
 try:lecture(bad)
 except ValueError as exc:print(test,exc)
 else:raise AssertionError(test)
 inject(bad)
 fail(2,34);fail(1,34)
inject(x);op(2,27)
assert ram()==saved and card()==x
print('OK partage, relecture et douze refus',frames,d.errors25())
