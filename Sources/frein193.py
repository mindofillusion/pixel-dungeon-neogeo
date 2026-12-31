"""M193. Une dalle identifiée arrête la répétition, pas le mouvement volontaire."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-frein193'
if 'ram' in sys.argv:change(1)
for seed in range(1,4):
 if seed>1:tap(1)
 tap(16);legacy_traps()
 assert state()[8]==seed
 tap(9);tap(9)
 assert not state()[32]
 tap(128)
 assert terrain()[166]==25
 tap(4)
 assert state()[1]==164
 before=state()
 go(42,8)
 s=state()
 print(seed,s[1],s[3],s[12],s[14],line(27))
 assert s[1]==165 and s[14]==before[14]+1 and s[12]==65535 and s[3]==before[3]
 assert terrain()[166]==25 and ('TRAP' if 'ram' in sys.argv else 'PIEGE') in line(27)
 snap(str(seed))
 go(65,8)
 assert state()[1]==165 and state()[14]==s[14]
 go(8);tap(8)
 assert state()[1]==166 and terrain()[166]!=25 and state()[14]==s[14]+1
 print('franchi',state()[3],meta(122),meta(124))
 if 'arcade' in sys.argv:break
 tap(32);tap(128);tap(16)
 assert state()[7]==4
print('OK frein',frames,d.errors25())
