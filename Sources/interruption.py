"""M52. Interruption puis tour libre apres chargement."""
exec(open("scorpion.py").read().split("for i in range(2):")[0])
name+='-interruption'
s=state()
tap(32);tap(16)
assert state()[58]==7 and word(0x440)==2,state()
tap(16);go(12)
print('dard contré',state(),meta(46),meta(48))
assert state()[3]==s[3] and state()[37]==s[37]-5 and state()[9]==348
assert not meta(46) and meta(48)==1 and 'RECHARGE' in message()
snap('contre')
save('repos')
for i in range(2):
 if i:op(2,27);verify('repos')
 tap(128)
 assert state()[3]==s[3] and meta(46)==meta(48)==0
 tap(128)
 assert state()[3]==s[3] and meta(46)==s[1] and meta(48)==0
 tap(128)
 assert state()[3]<s[3] and meta(46)==0 and meta(48)==1
 snap('suite'+str(i))
print('OK interruption',frames,deltas,d.errors25())
