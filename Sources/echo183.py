"""M183. Le son d'un piège n'est pas le son du pas suivant."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-echo183'
monitor=True
tap(16);legacy_traps();tap(9);tap(9);tap(128)
assert terrain()[166]==25
events=[]
for i in range(25):
 go(1,8 if i<3 else 2 if 9<=i<12 else 0)
 if word(0x422):events.append((i,state()[1],state()[10],word(0x422)))
print('son',events)
assert state()[1]==198 and state()[9]==197
assert [e[-1] for e in events]==[58,32]
print('OK deux sons distincts',frames,d.errors25())
