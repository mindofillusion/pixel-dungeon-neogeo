"""M21. Refus des données incohérentes malgré un contrôle d'intégrité valide."""
exec(open("persistence.py").read().split("blank=card()")[0])
tap(8);tap(16)
assert meta(36)==1
op(1,26)
initial=card()
# Mutations below refer to the M5 layout. Feed this exact layout to the
# backwards-compatible reader. Compact M6 has its own corruption cases.
import compact203
offset=64*initial[67]
if initial[offset:offset+32]==compact203.M6:
 expanded=bytearray(compact203.unpack(initial[offset:offset+832]))
 assert expanded==ram()
 expanded[:32]=compact203.M5
 expanded[56:60]=compact203.checksum(expanded)
 initial=initial[:offset]+expanded+initial[offset+832:]
def trial(changes,expected=37):
 x=bytearray(initial)
 i=64*x[67]
 assert x[i:i+4]==b'PIXE'
 for offset,v in changes.items():x[i+offset]=v
 x[i+56:i+60]=struct.pack('>I',zlib.crc32(x[i:i+56]+x[i+60:i+832]))
 inject(x)
 if expected==37:fail(2,37)
 else:
  op(2,27);assert meta(82)==changes[83]
for bad in (1,2,3,4,8,12,16,32,48,64,128,255):trial({278:bad})
print('OK douze gravures incoherentes')
for bad in (1,2,3,255):trial({276:bad});trial({277:bad})
print('OK huit refus d equipement')
for n in (0,13,14,15,16,17,18,19,255):trial({81:1,83:n})
for change in ({298:0},{282:32,297:0},{189:4},{189:5},{191:131},{191:255},{189:3,191:131},{191:1},{191:3},{191:12},{282:16},{282:128},{282:240},{47:1},{46:0,47:165},{49:1},{49:2},{126:1},{126:32},{127:1},{127:4},{125:4},{123:5},{117:1},{111:21},{107:1},{103:1},{282:96},{282:32,284:130},{362:32},{190:1},{190:2},{190:63},{189:1},{189:3},{187:1},{187:32},{188:1},{188:255},{186:1},{186:5},{169:11},{53:1},{54:61},{55:62},{51:1},{52:32},{51:1,52:1},{50:1},{50:32},{168:8},{166:1},{167:1},{164:1},{165:1},{159:2},{160:2},{161:3},{158:11},{156:1},{157:10},{155:255},{133:1,158:2},{132:1},{128:1},{131:1}):trial(change)
for q in (1,15,16,19,20,28,29,30,130,131,255):trial({62:q})
trial({63:1});trial({63:255})
for x in ({272:1},{273:1},{275:165},{272:31,273:1,275:165},{272:1,273:1,275:165}):trial(x)
for n in (1,12):trial({81:1,83:n},27)
print('OK 93 refus, 2 bornes de recharge',frames,d.errors25())
for corrupt in ({281:8},{281:4},{281:4,169:8,283:1}):trial(corrupt)
print('OK trois refus supplémentaires sur les coffres')

# M51, visee active au 23e etage. Modifier seulement la copie de carte.
initial=Path("M51.mcr").read_bytes()
for changes in ({737:0},{730:1,731:235},{730:0,731:165},{49:1}):
 trial(changes)
print("OK quatre visees incoherentes refusees, 120 refus au total")
