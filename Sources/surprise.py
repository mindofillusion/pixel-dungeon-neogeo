"""M50. Comparer les degats d'un coup furtif, d'une frappe annoncee et du tir."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-surprise'
monitor=True
tap(8);tap(8);tap(16)
tap(9);tap(9);walk(174);go(12)
assert state()[17]==0x4001 and state()[34]==175
snap('approche')
save('pret')
for ranged in (0,1):
 for alert in (0,1):
  op(2,27);verify('pret')
  if alert:tap(128)
  s=state()
  assert s[17]==(1 if alert else 0x4001)
  expect=7 if ranged else 4+(s[14]&1)
  if not alert:expect+=2
  if ranged:tap(32);tap(16);tap(16)
  else:tap(8)
  a=state()
  print('tir',ranged,'attente',alert,'puissance',expect,'pv',a[38])
  assert a[17]==1 and a[14]==s[14]+1 and a[38]==max(0,8-expect),a
  if not alert:assert a[3]>=s[3]
print('OK quatre attaques',frames,deltas,d.errors25())

