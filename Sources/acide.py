"""M116. Avertissement de régénération, priorité et rinçage au bord du bassin."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-acide'
monitor=True
def hud():
 go(8)
 row=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(row,state()[1],state()[3],state()[32],state()[36],meta(178),meta(182))
 return row
tap(16)
assert d.geo_savedata_load(2,b'05-Goo.mcr')==1
op(2,27)
assert state()[1]==559 and terrain()[527]==9 and state()[32]==527
assert 'CHOC' in hud()
tap(128)
assert 'CHOC' in hud()
life=state()[36];tap(128)
assert 'GOO DANS L EAU' in hud() and state()[36]==min(life+1,80)
snap('bassin')
tap(1);hud()
tap(1)
assert 'SE RINCER' in hud() and meta(182)==3
snap('acide')
save('brule')
for i in range(2):
 if i:op(2,27);verify('brule')
 hp=state()[3];turn=state()[14];tap(128)
 assert 'CHOC' in hud() and not meta(182)
 assert state()[14]==turn+1 and state()[3]>=hp
print('OK bassin, acide et charge',frames,d.errors25())
