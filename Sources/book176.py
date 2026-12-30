"""M176. Journal, équipement, effets, identification et herbier."""
exec(open("lang170.py").read().split("base=word")[0])
name+='-book176'
change(1);tap(16)
before=ram()
def page(k,title):
 tap(k);go(12)
 rows=[''.join(chr(C.string_at(d.vram()+2*(0x72a7+32*x+2*j),1)[0]) for x in range(16)).strip() for j in range(7)]
 print(rows)
 assert rows[0]==title
 snap(title)
 return rows
go(24,32);go(6)
page(128,'QUESTS')
gear=page(8,'GEAR')
assert gear[1]=='WEAP +0 ARMOR +0' and gear[5]=='SHOT BONUS +0'
effects=page(64,'TURNS LEFT')
assert effects[1]=='SEE 00  GAS 00' and effects[2].endswith('00')
known=page(16,'IDENTIFICATION')
assert known[1].startswith('GOLD') and known[-1].endswith('UNKNOWN')
herbs=page(16,'HERBARIUM')
assert herbs[1]=='SUN 0 FIR 0 RT 0' and herbs[2]=='NO PLANT'
assert before==ram() and state()[14]==0
print('OK journal',frames,d.errors25())
