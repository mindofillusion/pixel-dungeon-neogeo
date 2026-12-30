"""M185. Lecture des conseils de jeu en démonstration."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-lesson185'
if 'arcade' in sys.argv:
 assert word(0x404)==1
change(1)
for j,title in enumerate(('WARRIOR','MAGE','ROGUE','HUNTRESS')):
 go(752)
 assert word(0x40c) and meta(36)==j
 seen=set()
 for _ in range(198):
  go(5)
  if not word(0x40c):break
  hint=line(27).strip()
  if hint not in seen:
   print(j,hint,line())
   seen.add(hint);snap(str(j)+'-'+str(len(seen)))
 assert all(any(t in hint for hint in seen) for t in (title,'CHEST','MAP AND BAG','SEARCH NEARBY')),seen
 assert not word(0x40c) and state()[7]==4 and word(0x4e6)==1
 if 'arcade' in sys.argv:assert word(0x404)==1
 go(12)
print('OK quatre présentations',frames,d.errors25())
