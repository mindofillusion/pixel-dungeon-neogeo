"""M53. Valeurs nettes du dernier echange dans le FIX."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-impact'
monitor=True
def row():
 return [struct.unpack('<H',C.string_at(d.vram()+2*(0x7001+x*32),2))[0] for x in range(33,39)]
def play(k,label):
 s=state()
 tap(k);go(5)
 a=state()
 loss=sum(max(0,x-y) for x,y in zip(s[36:40],a[36:40]))
 diff=a[3]-s[3]
 expected=([145,48+loss//10,48+loss%10] if loss else [0x1020]*3)
 expected+=([ord(c)+(0x2000 if diff>0 else 0x3000) for c in f'{diff:+03d}'] if diff else [0x1020]*3)
 print(label,loss,diff,row(),word(0x4e0))
 assert row()==expected and 32<=word(0x4e0)<=54,(s,a,row(),expected)
 snap(label)
 return diff
tap(16);go(8)
base=row()
assert not word(0x4e0)
assert play(9,'echange')<0
go(64)
assert not word(0x4e0) and row()==base
play(9,'dernier')
assert play(64,'soin')>0
tap(32);go(8)
assert not word(0x4e0)
tap(32);go(8)
assert row()==base
print('OK retours PV',frames,deltas,d.errors25())
