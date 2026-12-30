"""M125. Mort sur la dalle incendiaire du 6."""
exec(open("avertir.py").read().split(" if level==5:")[0]+' break')
name+='-eclats'
tap(9)
print('frappe',state())
tap(128)
assert terrain()[826]==25 and ram()[385]==1
save('eclats')
for i in range(2):
 if i:op(2,27);verify('eclats')
 s=state()
 tap(10)
 print('piege',s,state())
 assert state()[1]==858 and terrain()[826]==1 and ram()[385]==2
 assert state()[19]&1 and not state()[32] and state()[4]==s[4]+2
 regen=int((s[14]+1)%10==0 and s[3]<word(0x448) and meta(86)<36)
 assert state()[9]==488 and state()[3]==s[3]+regen-2
 snap('explosion')
 op(4,28);op(8,29)
 assert state()[19]&1 and not state()[32] and state()[4]==s[4]+2
print('OK eclats et reprise',frames,d.errors25())
