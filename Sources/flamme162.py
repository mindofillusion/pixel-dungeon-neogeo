"""M162. Observer le même fragment de dalle sans envoyer de commande."""
exec(open("halo161.py").read().split("save('clair')")[0])
name+='-flamme162'
start=state()[14];old=ram()
samples=[]
for i in range(80):
 go(1)
 x=word(0x2be)-12;y=word(0x2c0)+5
 samples.append(C.string_at(fb+4*(320*y+x),24))
 if i in (0,16,32,48):snap(str(i))
print(x,y,len(set(samples)),[i for i in range(1,80) if samples[i]!=samples[i-1]])
assert 3<=len(set(samples))<=8 and samples[:16]==samples[64:]
assert state()[14]==start and old==ram() and ram()[53]==61
print('OK lueur periodique sans tour',frames,d.errors25())
