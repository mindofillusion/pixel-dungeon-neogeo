"""M31. Suivre la tuile et la palette du sprite 22 dans Geolith."""
exec(open("checks.py").read().split("if __name__==")[0])
job=int(sys.argv[2])
name+='-frappe'+str(job)
monitor=True
for i in range(job):tap(8)
tap(16)
def sprite():
 return struct.unpack('<HH',C.string_at(d.vram()+2*1408,4))
idle=sprite()
t=state()[14];poses=[]
for i in range(15):
 go(1,9 if i<3 else 0)
 tile,attr=sprite()
 if 148<=tile<160:
  assert attr>>8==[23,231,239,247][job],(tile,attr)
  if tile not in poses:snap('pose'+str(tile))
  poses.append(tile)
assert poses==[148+job*3+i//3 for i in range(9)],poses
assert state()[14]==t+1 and sprite()[0] in (idle[0],idle[0]+1,idle[0]-1)
go(1,9);go(3);tap(32);tap(32)
assert not word(0x460)
print('OK 3 poses 9 images 1 action',job,poses,frames,deltas,d.errors25())

