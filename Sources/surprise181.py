"""M181. Les voix du fantôme et du coffre vivant."""
exec(open("effects180.py").read().split("for seed in (1,2)")[0])
name+='-surprise181'
tap(16);tap(16)
for i in range(1,4):
 checkmap()
 if i==2:
  walk(824)
  turn=state()[14]
  use(56)
  assert state()[14]==turn and state()[9]==204
  count=word(0x432);tap(16);go(12)
  assert count==word(0x432)
 walk(state()[40]);tap(16)
 walk(state()[23]);tap(16)
assert state()[2]==4 and word(0x458)
walk(state()[41])
use(55)
assert state()[9]==223 and state()[35]
print('OK deux rencontres',frames,d.errors25())
