from pathlib import Path
import sys
a,b=Path('probe.py').read_text().split('for f in range(800):',1)
exec(a)
cb=C.CFUNCTYPE(C.c_uint)
pins=63 if 'duel' in sys.argv or 'ram' in sys.argv else 15
@cb
def status():return pins
d.geo_input_sys_set_callback(1,status)
d.geo_mem_ptr.restype=C.c_void_p
sz=C.c_size_t()
ptr=d.geo_mem_ptr(7,C.byref(sz))
print('mem',sz.value)
assert sz.value==2048
def card():return C.string_at(ptr,2048)

