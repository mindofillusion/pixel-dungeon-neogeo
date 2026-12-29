"""M88. Les quatre classes consultent les provisions sans jouer de tour."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-bonus'
monitor=True
for j in range(4):
 if j:tap(8)
 tap(16)
 assert meta(36)==j
 c=card();old=ram()
 tap(32);tap(64);go(5)
 line=''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
 print(j,line)
 assert ['+5 PV','+1 CHARGE','A REPAS  C','A REPAS  C'][j] in line
 snap(str(j))
 tap(32);tap(32)
 assert state()[7]==0 and not state()[14] and old==ram() and card()==c
 tap(32);tap(128);tap(16)
assert d.errors25()==0
print('OK repas',frames,deltas)

