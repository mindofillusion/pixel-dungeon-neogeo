"""M83. Le FIX de l'herbier indique la plante, l'etage et la reserve."""
def herb(label):
 t=state()[14];old=ram();c=card()
 go(24,32);go(6);tap(128);tap(64);tap(16);tap(16);go(6)
 p=[''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+2*y),1)[0]) for x in range(16)).strip() for y in range(7)]
 print(label,p)
 assert p[0]=='HERBIER' and p[1]=='SOL %d FEU %d RA %d'%(old[156],old[157],old[63])
 assert p[2]==['AUCUNE PLANTE','SOLEIL EN TERRE','FEU EN TERRE','RACINE EN TERRE'][old[159]]
 assert p[3].endswith('%02d'%old[160] if old[160] else '--')
 assert int(p[4][-2:])==old[272] and int(p[5][-2:])==old[161]
 snap(label)
 for _ in range(6):tap(32)
 assert state()[14]==t and state()[7]==0 and old==ram() and card()==c
src=open('terre.py').read()
for call,label in [("tap(16)\nassert ram()[63]==1",'reserve'),("snap('germe')",'racine'),("save('ancre')",'protection'),("snap('absorption')",'usure'),("op(2,27);verify('ancre')",'reprise')]:
 assert call in src
 src=src.replace(call,call+"\nherb('"+label+"')")
exec(src)
herb('fin')
print('OK herbier',frames,d.errors25())

