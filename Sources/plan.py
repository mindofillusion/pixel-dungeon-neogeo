"""M45. Reperes exacts, priorite du joueur, disparition apres collecte."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-carte'
monitor=True
def mark(p):
 n=0x7047+32*((p%32)//2)+(p//64)
 return struct.unpack('<H',C.string_at(d.vram()+2*n,2))[0]
def check(p,value,label):
 prev=ram();tap(32);print(p,hex(mark(p)),state()[1])
 snap(label)
 assert mark(p)==value
 tap(32)
 assert prev==ram()
tap(16);walk(state()[40]);tap(16);walk(state()[23]);tap(16)
assert state()[2]==2
check(824,0x308f,'arrivee')
walk(824);tap(16);walk(823)
check(824,0x203f,'fantome')
tap(32);assert mark(528)!=0x004f;tap(32)
walk(528);walk(527);check(528,0x004f,'rose')
walk(528);tap(16);walk(527);tap(32);assert mark(528)!=0x004f;tap(32)
for level in (2,3):
 walk(state()[40]);tap(16);walk(state()[23]);tap(16)
assert state()[2]==4
tap(32);assert mark(431)!=0x0043 and mark(837)!=0x0093;tap(32)
walk(431);walk(429);check(431,0x0043,'coffre')
walk(837);walk(805);check(837,0x0093,'cle')
walk(837);tap(16);walk(805);tap(32);assert mark(837)!=0x0093;tap(32)
print('OK reperes',frames,deltas,d.errors25())

