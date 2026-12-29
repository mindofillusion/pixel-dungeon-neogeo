"""M12. Comparaison avant et après sauvegarde en combat, carte virtuelle."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-gardiens'
monitor=True
tested=set()
tap0=tap
def tap(key):
 tap0(key)
 s=state();depth=s[2]
 if depth not in (5,10,15,20,25) or s[7] or not s[32]:return
 ok={5:meta(178)==2,10:ram()[96]==1,15:ram()[99]==2,20:bool(s[33]),25:bool(s[33])}
 if depth in tested or not ok[depth]:return
 tested.add(depth)
 print('phase',depth,list(ram()[96:102]),s[32:40],s[9])
 if depth in (20,25):assert s[33]!=s[34] and s[37]==s[38]>0
 snap('phase'+str(depth))
 save('combat'+str(depth))
 tap0(128)
 op(2,27);verify('combat'+str(depth))
 assert state()[32:40]==s[32:40]
 if depth==25:
  tap0(32);tap0(16);tap0(8)
  assert word(0x440)==2
  snap('vise')
  tap0(16)
  assert state()[37]==s[37]-5 and state()[36]==s[36]
  print('OK premier poing vise')
tap(16);tap(16)
descend()
assert tested=={5,10,15,20,25},tested
assert ram()[96:100]==bytes([2,1,1,0])
print('OK cinq combats, relecture et double bond de Tengu',frames,d.errors25())
