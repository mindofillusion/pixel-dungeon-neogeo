"""M24. Import des cinq combats historiques de M12."""
exec(open("checks.py").read().split("if __name__==")[0])
name+='-ancien'
tap(16)
for floor,tag in [(5,'Goo'),(10,'Tengu'),(15,'DM300'),(20,'Roi'),(25,'Yog')]:
 f=f'{floor:02}-{tag}.mcr'
 assert d.geo_savedata_load(2,f.encode())==1
 op(2,27)
 s=state()
 assert s[2]==floor and s[32] and s[36] and not meta(128)
 snap(tag)
 save(tag);tap(128);op(2,27);verify(tag)
 assert state()[32:40]==s[32:40]
 print('OK',floor,tag,state()[32:40])
print('OK cinq combats M12',frames,d.errors25())

