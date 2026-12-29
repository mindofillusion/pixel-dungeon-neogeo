"""M73. Le pied du sac suit le contexte sans consommer de tour."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-legende'
monitor=True
tap(16)
t=state()[14];old=ram()
def panel(label):
 go(7)
 assert state()[7]==1
 snap(label)
 return C.string_at(w+0x4000+552,16)
tap(32);a=panel('sac')
tap(64);b=panel('provisions')
tap(1);c=panel('fioles')
tap(32);assert panel('retour')==b
tap(32);assert panel('ferme')==a
tap(32);go(24,32);go(6)
q=panel('raccourcis')
tap(64);g=panel('guide')
tap(32);tap(128);m=panel('journal')
tap(8);e=panel('equipement')
assert len(set([a,b,c,q,g,m,e]))==7
tap(32);tap(32);tap(32)
assert state()[7]==0 and state()[14]==t and ram()==old
print('OK sept volets',frames,deltas,d.errors25())

