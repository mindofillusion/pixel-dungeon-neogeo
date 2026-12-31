"""Controller-only variant of the direct walk. Equip armor after the floor 2 chests."""
exec(open("balance.py").read().split("try:descend();ascend()")[0])
armor = 1 if '--leather' in sys.argv else 2
label = 'leather' if armor == 1 else 'plate'
def equip_armor(level):
 if level!=2:return
 assert ram()[277]==0
 tap(32);tap(64);tap(8);tap(64);tap(8 if armor==1 else 4)
 assert state()[58]==204+armor and state()[7]==1,state()
 snap(label)
 tap(16)
 assert ram()[277]==armor and state()[7]==0
 print(label.upper(),state()[2],state()[3],state()[14])
try:descend(gear=equip_armor);ascend()
finally:report()
assert ram()[277]==armor and state()[7]==3 and not d.errors25()
print('OK scenario',seed,job,hard,'pv,or,potions',state()[3:5],state()[6],'niveau',word(0x44a),frames,deltas,d.errors25())
