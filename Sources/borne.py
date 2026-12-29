"""Campagne MVS payante, 1 seul crédit, lecteur absent. Mesures par VBlank."""
exec(open("checks.py").read().split("if __name__==")[0])
assert not aes and 'arcade' in sys.argv and 'ram' in sys.argv and word(0x402)
name='borne'
coin=63
@cb
def piece():return coin
d.geo_input_sys_set_callback(0,piece)
monitor=True
coin=62;go(5);coin=63;go(5)
assert word(0x404)==1
def save(f):
 op(4,28)
 assert pins==63 and not word(0x404)
 print('point RAM',f,frames)
tap(16);checkmap();tap(16)
descend();ascend()
assert word(0x404)==0
tap(16)
assert state()[7]==4
for off in [0x2000,0x5000,0x5700,0x5b00]:assert C.string_at(w+off,832)==bytes(832)
print('OK 1 credit sans carte, purge victoire',frames,deltas,d.errors25())
