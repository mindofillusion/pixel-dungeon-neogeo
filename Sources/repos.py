"""M14. Repos réel, interruption au stick et refus, sans écriture de RAM."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-repos'
monitor=True
def prepare_rest():
 tap(32);tap(64);assert state()[58]==9
def refuse(message):
 old=state()
 prepare_rest();tap(128)
 assert state()[9]==message and state()[7]==0 and not word(0x452) and state()[14]==old[14],state()
tap(16)
refuse(158)
tap(9);assert state()[3]<30
refuse(160);snap('danger')
tap(9);assert not state()[32]
s=state()
prepare_rest()
go(4,128);go(3);assert word(0x452)
snap('attente')
go(4,8);go(10)
assert state()[1]==s[1] and state()[9]==157 and not word(0x452)
assert state()[14]>s[14]
print('OK interruption',s[14],state()[14])
prepare_rest();go(3,128);go(55)
assert not word(0x452) and state()[3]==30 and state()[9]==158,state()
print('OK soins et arret',state()[14],meta(86),meta(88))
while state()[14]<400:go(3,128);go(3)
assert meta(86)==36 and state()[3]<30
refuse(159);snap('famine')
tap(32);tap(64);tap(16)
assert state()[3]==30
print('OK refus pendant famine et repas',frames,deltas,d.errors25())
