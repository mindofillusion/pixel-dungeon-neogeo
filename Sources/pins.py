"""Interruption simulée au nième sondage de REG_STATUS_B pendant la confirmation."""
exec(open("checks.py").read().split("if __name__==")[0])
blank=card()
tap(16)
tap(9)
before=ram()[:56]+ram()[60:]
@cb
def transition():
 global calls
 calls+=1
 return 63 if calls>=cut else 15
def trial(n):
 global cut,calls
 C.memmove(ptr,blank,2048)
 tap(32);tap(1)
 cut=n;calls=0
 d.geo_input_sys_set_callback(1,transition)
 tap(16);go(22)
 d.geo_input_sys_set_callback(1,status)
 total=calls
 assert state()[7]==0 and d.errors25()==0
 changed=card()!=blank
 msg=state()[9]
 assert before==ram()[:56]+ram()[60:]
 tap(9);op(8,29)
 assert before==ram()[:56]+ram()[60:]
 print('retrait',n,'sondages',total,'message',msg,'carte modifiee',changed,'RAM OK')
 return total
count=trial(100000)
assert 0<count<1000
for i in range(1,min(count,32)+1):trial(i)
print('OK transitions simulées',min(count,32),frames)
