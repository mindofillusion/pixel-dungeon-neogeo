"""Scénarios M7 avec entrées physiques du coeur et mesure PCM. Aucune écriture RAM."""
import array,wave
exec(open("checks.py").read().split("if __name__==")[0])
name+='-'+sys.argv[2]
coin=63
@cb
def credit():return coin
d.geo_input_sys_set_callback(0,credit)
d.audio25.restype=C.c_void_p
pcm=array.array('h')
step0=go
monitor=True
def go(n=1,key=0,start=0):
 for _ in range(n):
  step0(1,key,start)
  pcm.frombytes(C.string_at(d.audio25(),d.count25()*2))
 return state()
def pulse(value=62):
 global coin
 coin=value;go(7);coin=63;go(5)
def start1():
 global pins
 pins=14;go(3);pins=15;go(7)
def menu():
 tap(32);tap(128);tap(16);assert state()[7]==4
def info():
 print('M7',struct.unpack('>19H',C.string_at(w+1024,38)),state()[60:62],C.string_at(w+0xfd84,16).hex(),frames)
go(15);info();snap('titre')
if word(1026):
 assert not aes and 'arcade' in sys.argv
 tap(16);start1();assert state()[7]==4
 go(740);assert word(1036)
 pulse();info();assert word(1028)==1 and state()[7]==4
 tap(32);go(22);assert word(1028)==1 and state()[7]==4
 snap('credit')
 start1();info();assert not word(1028) and state()[7]==0
 go(40);menu()
 for x in [0x2000,0x5000,0x5700,0x5b00]:assert C.string_at(w+x,832)==bytes(832)
 print('OK refus sans credit, reveil, carte invalide sans debit, Start et purge')
 pulse(59);info()
 assert d.geo_savedata_load(2,b'Yog.mcr')==1
 tap(32);go(30);info();assert state()[2]==25 and not word(1028)
 for _ in range(5):tap(1)
 for _ in range(80):
  if state()[7]==2:break
  tap(16)
 assert state()[7]==2
 snap('mourir');start1();assert state()[7]==2
 pulse(61);start1();go(18);info()
 assert state()[2]==25 and state()[7]==0 and not word(1028)
 print('OK service, carte 25, mort, coin 2, reprise')
 go(5200);snap('inactif');go(280);assert state()[7]==4
 print('OK inactivite')
else:
 assert aes or 'arcade' not in sys.argv
 tap(8);tap(1);tap(128)
 select=state()[60:62],state()[8]
 start1();go(10);snap('transition');assert state()[7]==0
 first=ram()[:56]+ram()[60:]
 tap(9);tap(9);go(30);op(4,28);menu()
 assert max(pcm)>0
 with wave.open(name+'.wav','wb') as out:
  out.setparams((2,2,55556,0,'NONE','NONE'));out.writeframes(pcm.tobytes())
 print('PCM',min(pcm),max(pcm),len(pcm),'fx',word(0x432))
 saves=[C.string_at(w+x,832) for x in (0x5000,0x5b00)]
 go(680);pcm=array.array('h');go(175);info();snap('demo')
 assert word(1036)
 go(200);snap('plan')
 go(580);info();print('demo pic',min(pcm),max(pcm))
 assert max(pcm)==min(pcm)==0
 assert not word(1036) and state()[7]==4 and select==(state()[60:62],state()[8])
 assert saves==[C.string_at(w+x,832) for x in (0x5000,0x5b00)]
 go(730);assert word(1036)
 go(12,16);go(12);assert state()[7]==4
 tap(64);go(18);assert state()[7]==0 and ram()[:56]+ram()[60:]==first
 print('OK demo complete et interrompue, selection et deux sauvegardes conservees')
print('OK',frames,deltas,d.errors25())
