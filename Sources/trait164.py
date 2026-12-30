"""M164. Tourner autour du premier rat sans le blesser puis tirer."""
exec(open("projectile.py").read().split("for j in range(4):")[0])
name+='-trait164'
for j in (0,2,3):
 for _ in range({0:0,2:2,3:1}[j]):tap(8)
 tap(16)
 print('classe',meta(36))
 assert meta(36)==j
 save('debut')
 for i in range(8):
  if i:op(2,27);verify('debut')
  for key in [8,8,1,1,4,4,2][:i]:tap(key)
  assert state()[32]==134 and state()[36]==8
  tap(32);tap(16);shot(str(j)+'-'+str(i))
 tap(32);tap(128);tap(16)
print('OK 24 directions et impacts',frames,d.errors25())
