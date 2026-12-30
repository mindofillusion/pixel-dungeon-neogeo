"""M173. Fiches et armures des gardiens dans la banque anglaise."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-combat173'
change(1);tap(16)
for f,enemy,hint in [('05-Goo','GOO','REGAINS'),('10-Tengu','TENGU','28 HP'),('15-DM300','DM 300','PURITY'),('20-Roi','DWARF KING','ARMOR -2'),('Yog','YOG','QUARTER DAMAGE')]:
 assert d.geo_savedata_load(2,(f+'.mcr').encode())==1
 op(2,27)
 if f=='Yog':tap(1)
 before=ram()
 tap(32);tap(16);tap(64);go(12)
 print(f,line(27),line())
 assert enemy in line(27) and hint in line()
 assert int(line(27)[35:38])==state()[36]
 snap(f)
 tap(32);tap(32)
 assert before==ram()
print('OK five bosses',frames,d.errors25())
