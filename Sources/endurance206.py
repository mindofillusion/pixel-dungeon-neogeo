"""One thousand waits and two resume boundaries on a retail cartridge."""
exec(open("checks.py").read().split("if __name__==")[0])
from compact203 import unpack, checksum

def canonical():
 data=ram()
 return data[:56]+checksum(data)+data[60:]
from lire_carte import extraire

tap(16)
walk(493)
assert not any(state()[32:34])
op(4,28)
origin=ram()
start=state()[14]
hunger=meta(86)*10+meta(88)
initial=state()[3]
rng=word(0x2a4),word(0x2a6)
trace=[]
for attempt in range(2):
 if attempt:
  op(8,29)
  assert ram()==origin
 for i in range(1,1001):
  tap(128)
  s=state()
  assert s[7]==0 and s[14]==start+i and s[1]==493,(i,s)
  assert (word(0x2a4),word(0x2a6))==rng
  assert meta(86)==min(36,(hunger+i)//10) and meta(88)==(hunger+i)%10
  if attempt and i in (251,777):
   before=canonical()
   op(1,26)
   assert unpack(extraire(card()))==before
   tap(128);op(2,27)
   assert ram()==before
  if not attempt:trace.append(canonical())
  else:assert trace[i-1]==canonical(),i
 print('trace',attempt,start,state()[14],initial,state()[3],hashlib.sha256(b''.join(trace)).hexdigest())
assert d.errors25()==0 and 0<state()[3]<initial
print('OK 1000 waits, manual and card resume',frames)
