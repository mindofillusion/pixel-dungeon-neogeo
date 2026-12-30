"""M186. Avertissement en cours de lecture et remise à zéro par START."""
exec(open("checks.py").read().split("if __name__==")[0])
monitor=True
coin=63
@cb
def piece():return coin
d.geo_input_sys_set_callback(0,piece)
coin=62;go(5);coin=63;go(5)
assert word(0x404)==1
def line():
 return ''.join(chr(C.string_at(d.vram()+2*(0x701c+32*x),1)[0]) for x in range(40))
name+='-idle186'
assert word(0x402)
if 'ram' in sys.argv:
 go(48,128);go(12);assert word(0x4e6)==1
tap(16);go(20);tap(32)
mode=state()[7]
assert mode!=0 and not word(0x404)
before=ram();initial=card()
go(4808-word(0x40a))
print('warning',word(0x40a),line())
assert 'START' in line() and '10' in line()
snap('ten')
go(540)
print('last',word(0x40a),line())
assert '01' in line()
pins-=1;go(3);pins+=1;go(9)
assert word(0x40a)<20 and 'START' not in line()
assert state()[7]==mode and ram()==before and card()==initial
go(5401)
assert state()[7]==4 and card()==initial and not word(0x404)
for off in [0x2000,0x5000,0x5700,0x5b00]:assert C.string_at(w+off,832)==bytes(832)
print('OK START sans tour, expiration et purge',frames,d.errors25())
