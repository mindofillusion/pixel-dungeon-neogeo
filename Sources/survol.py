"""M122. Le vol ne presse pas une dalle révélée."""
exec(open("vol.py").read().split("tap(2)")[0])
name+='-survol'
tap(128)
assert terrain()[166]==25 and ram()[485]==1
hp=state()[36]
save('revele')
for i in range(2):
 if i:op(2,27);verify('revele')
 tap(2)
 assert state()[1]==197 and state()[32]==166 and state()[36]==hp,state()
 assert terrain()[166]==25 and ram()[485]==1
 before=ram()
 tap(32);tap(16);tap(64)
 label=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 assert 'SURVOLE DALLES' in label,label
 snap('survol')
 tap(32);tap(32)
 assert before==ram()
 op(4,28);op(8,29)
 assert state()[32]==166 and terrain()[166]==25 and ram()[485]==1
 tap(6)
 assert state()[32]==197 and terrain()[166]==25
print('OK survol dalle active',frames,d.errors25())
