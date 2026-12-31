"""M19. Deux fouilles, un piège de chaque nature et trois reprises sur carte."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-pieges'
monitor=True
for i in range(3):
 if i:tap(1)
 tap(16);legacy_traps()
 assert state()[8]==i+1
 tap(9);tap(9)
 assert state()[1]==165 and state()[32]==0
 save('debut')
 tap(128)
 assert ram()[285]==1 and terrain()[166]==25 and state()[9]==194+i,state()
 snap('trouve'+str(i))
 save('vu');tap(128)
 assert ram()[285]==2 and terrain()[166]==1 and state()[9]==57
 life=state()[3]
 tap(8)
 assert state()[3]==life and not meta(122) and not meta(124)
 op(2,27);verify('vu')
 assert terrain()[166]==25
 life=state()[3];tap(8)
 assert ram()[285]==2 and terrain()[166]==1 and state()[9]==197+i,state()
 assert life-state()[3]==[4,0,1][i]
 assert (meta(122),meta(124))==[(0,0),(4,0),(0,3)][i]
 snap('effet'+str(i))
 save('blesse')
 tap(32);snap('sac'+str(i));tap(32)
 if i:
  tap(32);tap(64);tap(128)
  assert state()[9]==160,state()
 for j in range(4):tap(128)
 assert meta(122)==meta(124)==0
 assert life-state()[3]==4,(life,state())
 op(2,27);verify('blesse')
 assert terrain()[166]==1
 print('OK piege',i,life,state()[3],meta(122),meta(124))
 tap(32);tap(128);tap(16)
 assert state()[7]==4
print('OK trois pieges',frames,deltas,d.errors25())

