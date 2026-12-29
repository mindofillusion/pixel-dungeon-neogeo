"""M17. Parcours par commandes avec observations des cinq comportements."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-faune'
seen=set()
base=tap
def tap(key):
 old=state()
 cap=word(0x448)
 before=meta(118)
 base(key)
 s=state()
 if old[2]!=s[2] or old[14]==s[14] or s[7] or s[2]%5==0:return
 n=s[2]
 def event(tag):
  if tag in seen:return
  seen.add(tag)
  print(tag,n,old[3],s[3],old[32:40],s[32:40],s[9],flush=True)
  snap(tag)
 for i in range(32,36):
  p,q=old[i],s[i]
  if not p:continue
  if n==4 and q and abs(q-p) in (64,2):event('crabe')
  if 6<=n<=9 and not q and s[9]==189:
   assert s[3]<=old[3]-1+word(0x448)-cap,(old,s,cap,word(0x448))
   event('squelette')
  if 11<=n<=14 and s[9]==190:
   assert max(s[36:40])<=12
   event('vampire')
 if meta(116)==2 or meta(118)==2:
  tag='moine' if meta(116) else 'succube'
  if tag not in seen:
   assert meta(120)==8
   event(tag)
   save(tag);base(128);op(2,27);verify(tag)
 if before and old[1]==s[1] and key&15:
  assert old[36:40]==s[36:40]
  event('charme')
tap(16);tap(16)
descend();ascend()
print('observations',sorted(seen))
assert set(['crabe','squelette','vampire','moine','succube'])<=seen

