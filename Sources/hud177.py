"""M177. English HUD, defeat, victory, recorded seed and turn count."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-hud177'
change(1);tap(16);go(12)
def load(f):
 assert d.geo_savedata_load(2,(f+'.mcr').encode())==1
 op(2,27);go(12)
 print(f,line(1),line(2))
def score(label):
 go(10)
 print(label,line(2),line(27),line())
 assert 'TURNS %05d'%state()[14] in line(2) and 'SEED   %05d'%state()[8] in line(2)
 assert 'BOSSES   %d/5'%meta(180) in line(27)
 snap(label)
assert 'SEWERS' in line(1) and 'LV' in line(2)
load('20-Roi')
assert 'KNG' in line(2)
load('Yog')
for _ in range(5):tap(1)
for _ in range(80):
 if state()[7]==2:break
 tap(16)
assert state()[7]==2
score('defeat')
tap(32);tap(16)
load('Surface')
assert 'AMULET ' in line(2)
tap(16);assert state()[7]==3
score('victory')
assert 'MAIN MENU' in line()
print('OK HUD and scores',frames,d.errors25())
