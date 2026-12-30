"""M179. Entire run in English, with no change to the procedural reference."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-english179'
change(1);tap(16);go(12)
assert 'SEWERS' in line(1)
checkmap()
descend()
assert word(0x4e6)==1
ascend()
go(12)
print(line(2),line(27),line())
assert 'TURNS %05d'%state()[14] in line(2)
assert 'BOSSES   5/5' in line(27) and 'YES' in line(27)
assert 'MAIN MENU' in line()
snap('surface')
print('OK full English run',frames,d.errors25())
