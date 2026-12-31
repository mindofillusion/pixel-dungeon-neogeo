"""Fixture conversion occurs on a simulated card only. No RAM writes."""
exec(open("persistence.py").read().split("blank=card()")[0])
from compact203 import ACTIVE, checksum, pack, unpack
from lire_carte import extraire

def modern(f):
 mount(f)
 image=bytearray(card())
 data=bytearray(extraire(image))
 data[:32]=ACTIVE
 data[56:60]=checksum(data)
 block=image[67]
 for i in range(0,832,64):
  image[64*block:64*block+64]=pack(data)[i:i+64]
  block=image[192+block]
 inject(image)
 op(2,27)
 assert ram()==data

def attack(x):return (x*25173+13849)&65535

tap(16)
name+='-slices'
modern('10-Tengu')
if state()[32]:fight()
walk(state()[23]);tap(16)
assert state()[2]==11 and state()[32]==134
old=word(0x2a4)
tap(2)
print('bat',state()[:40],meta(184),old,word(0x2a4))
assert state()[1]==197 and state()[32]==166 and meta(184)&8
assert word(0x2a4)==attack(attack(old))
save('late')
assert unpack(extraire(card()))==ram()
for i in range(3):
 if i==1:op(8,29)
 if i==2:op(2,27)
 assert meta(184)&8
 tap(6)
 print('resumed',i,state()[32],meta(184))
 assert state()[1]==228 and state()[32]==197 and not meta(184)&8
 assert word(0x2a4)==attack(attack(old))
modern('15-DM300')
if state()[32]:fight()
walk(state()[23]);tap(16)
assert state()[2]==16
old=word(0x2a4)
tap(128)
print('monk',state()[:40],old,word(0x2a4),meta(184))
assert word(0x2a4)==attack(attack(attack(attack(old))))
assert meta(184)==0 and not d.errors25()
print('OK half-turn move, attack, RAM and card',frames)
