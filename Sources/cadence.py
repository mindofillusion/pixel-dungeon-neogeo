"""M95. Répétition du stick, relâchement et bouton D sur port 1."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-cadence'
monitor=True
tap(16);go(25)
assert state()[7]==0 and state()[14]==0
def sample(key,count):
 events=[]
 for i in range(count):
  before=state()[14]
  go(1,key)
  if state()[14]!=before:events.append((i+1,state()[1],state()[3]))
 print('port',key,'trames',count,'tours',events,flush=True)
 return events
held=sample(8,60)
assert len(held)==1 and held[0][2]<30 and not sample(0,20)
assert len(sample(8,3))==1 and not sample(0,15)
wait=sample(128,36)
assert len(wait)==1 and not sample(0,15)
assert len(sample(128,8))==1
go(20)
assert not d.errors25()
print('OK cadence',frames,deltas)
