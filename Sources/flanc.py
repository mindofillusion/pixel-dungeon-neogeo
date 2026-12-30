"""M123. Le gnoll contourne l'escalier en deux actions."""
exec(open("checks.py").read().split("if __name__==")[0].replace('range(state()[2],26)','range(state()[2],3)').split(" logwhere('TEMPLE')")[0])
name+='-flanc'
monitor=True
tap(16);descend()
assert state()[2]==3 and state()[32]==134
tap(6)
print('axe',state())
assert state()[1]==196 and state()[32]==133
if 'ram' in sys.argv:op(4,28)
else:save('axe')
for i in range(2):
 if i:
  if 'ram' in sys.argv:op(8,29)
  else:op(2,27);verify('axe')
 turn=state()[14]
 tap(8)
 print('flanc',state())
 assert state()[1]==197 and state()[32]==134 and state()[14]==turn+1
 snap('flanc')
 tap(128)
 assert state()[32]==166 and state()[14]==turn+2,state()
print('OK deux pas du gnoll',frames,d.errors25())
