"""M175. Premier sac anglais, carte et bandeaux."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-bag175'
change(1);tap(16)
before=ram()
tap(32);go(12)
def row(k):return ''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+2*k),1)[0]) for x in range(16))
for k,label in enumerate(('WEAP +0 ARMOR +0','SCROLLS','MEALS','FLASKS','SIGHT','DEW','SUN')):
 print(k,row(k))
 assert row(k).startswith(label)
snap('inventory')
tap(16);go(12);snap('aim')
tap(64);go(12);snap('inspect')
tap(32);tap(32)
assert state()[14]==0 and ram()==before
print('OK bag',frames,d.errors25())
