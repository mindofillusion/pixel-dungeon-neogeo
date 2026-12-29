"""M49. Reveil, approche furtive, tir et deux reprises avant la porte."""
exec(open("checks.py").read().split("if __name__==")[0])
hero=int(sys.argv[2])
name+='-sommeil'+str(hero)
monitor=True
for i in range(hero):tap(8)
tap(16)
assert state()[17]==0x4000
tap(9);tap(9)
walk(172);go(12)
assert state()[34]==175 and state()[17]==0x4001
adr=64*(16-word(0x2b2))+2*(5-word(0x2b4))
assert struct.unpack('<H',C.string_at(d.vram()+2*adr,2))[0]==274
snap('repos')
save('repos')
tap(32);tap(16);tap(64)
assert state()[58]==11 and word(0x440)==4
txt=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
assert 'ENDORMI' in txt,txt
snap('fiche');tap(32);tap(32)
tap(8)
assert state()[34]==175 and bool(state()[17]&0x4000)==(hero==2),state()
if hero==2:
 tap(8);assert state()[17]==0x4001
 tap(128)
assert state()[17]==1 and state()[34]==175
op(2,27);verify('repos')
assert state()[17]==0x4001
tap(32);tap(16);tap(16)
assert state()[17]==1 and state()[38]==(1 if hero==0 else 0)
snap('reveil')
op(4,28);op(8,29)
assert state()[17]==1
print('OK sommeil',hero,state()[38],frames,deltas,d.errors25())

