"""Conversion hors ligne des planches fournies vers les index Neo Geo."""
from PIL import Image,ImageDraw
from pathlib import Path
import struct,os
from packneo import fixed
root=Path(os.environ['PD_ASSETS'])
def img(name):return Image.open(root/(name+'.png')).convert('RGBA')
def part(im,n):
 x=n%(im.width//16)*16;y=n//(im.width//16)*16
 return im.crop((x,y,x+16,y+16))
tiles=img('tiles0');water=img('water0');hero=img('warrior');items=img('items')
raw=bytearray(256);pal=bytearray(8192);pal[:2]=b'\x80\x00'
def word(rgb):
 r,g,b=[(v*31+127)//255 for v in rgb]
 return ((r&1)<<14)|((g&1)<<13)|((b&1)<<12)|((r>>1)<<8)|((g>>1)<<4)|(b>>1)
def palette(n,cols):
 for i,c in enumerate(cols,1):struct.pack_into('>H',pal,32*n+2*i,word(c))
for i,c in enumerate([(255,219,136),(255,246,202),(103,226,194),(226,132,79),(166,148,160)]):palette(i,[c])
def convert(im,count=15):
 pix=list(im.getdata());rgb=Image.new('RGB',(16,16));rgb.putdata([p[:3] if p[3]>=85 else (0,0,0) for p in pix])
 rgb=rgb.quantize(count,dither=Image.Dither.NONE).convert('RGB')
 cols=sorted(set(rgb.getdata()))
 return bytes(cols.index(c)+1 if p[3]>=85 else 0 for p,c in zip(pix,rgb.getdata())),cols
hazards={10:33,18:41,25:48}
for j in range(4):
 for k in (1,9):hazards[41+20*j+k]=144+20*j+k
def sprite(im,p):
 data,cols=convert(im,13 if len(raw)//256 in hazards else 15);palette(p,cols);raw.extend(data)
for i in range(8):
 t=Image.new('RGBA',(16,16));t.paste(hero.crop((i*12,15,i*12+12,30)),(2,1));sprite(t,16+i)

# Index C 9 à 40 pour les terrains 0 à 31, palette claire 32+n et souvenir 64+n.
for n in range(32):
 tile=part(tiles,1)
 if n==0:tile=Image.new('RGBA',(16,16),(10,12,17,255))
 elif n==9:
  tile=part(water,0)
 elif n==10:tile.alpha_composite(part(items,11))
 elif n==11:
  tile.alpha_composite(part(items,11))
  draw=ImageDraw.Draw(tile);draw.rectangle((1,5,14,9),fill='#281d18',outline='#98663f')
 elif n in (13,14):
  rat=img('rat').crop((0,0,16,15));tile.alpha_composite(rat,(0,1))
  if n==14:ImageDraw.Draw(tile).line((3,13,12,2),fill='#ffbb85',width=2)
 elif n in (19,20,21):
  goo=img('goo');ix={19:0,20:5,21:6}[n]*20
  body=goo.crop((ix,0,ix+20,14)).resize((16,14),Image.Resampling.NEAREST)
  tile=part(water,0);d=ImageDraw.Draw(tile)
  d.ellipse((0,2,15,15),fill='#192234',outline='#ff6535' if n==20 else '#5ccbc5')
  tile.alpha_composite(body,(0,1))
  d.line((5,8,6,8),fill='#ffd241');d.line((10,8,11,8),fill='#ffd241')
  if n==20:d.line((8,0,8,4),fill='#ff5128',width=2)
  if n==21:d.line((2,13,12,2),fill='#fff5b0',width=2)
 elif n in (22,23,26,27):
  if n in (22,26):tile.alpha_composite(img('gnoll').crop((0,0,12,15)),(2,1))
  else:tile.alpha_composite(img('crab').crop((0,0,16,16)))
  if n>=26:ImageDraw.Draw(tile).line((3,13,12,2),fill='#ffbb85',width=2)
 elif n==25:
  d=ImageDraw.Draw(tile);d.line((3,4,12,12),fill='#fa9366',width=2);d.line((12,4,3,12),fill='#fa9366',width=2)
 elif n==16:tile=part(tiles,24)
 elif n==17:tile=part(tiles,15)
 elif n==18:
  tile=part(tiles,4);tile.alpha_composite(part(tiles,12))
 elif n in (7,8):
  tile=part(tiles,n);dr=ImageDraw.Draw(tile)
  for j in range(3):
   y=2+j if n==7 else 13-j
   dr.line((7-j,y,8+j,y),fill=('#79e5df' if n==7 else '#ffe380'))
 elif n==3:
  tile.alpha_composite(img('ghost').crop((0,0,14,15)),(1,1))
 elif n==31:
  tile.alpha_composite(img('mimic').crop((48,0,64,16)))
  ImageDraw.Draw(tile).rectangle((0,0,15,15),outline='#ff5241')
 elif n==30:
  tile.alpha_composite(part(items,100))
 elif n==15:
  dr=ImageDraw.Draw(tile)
  dr.ellipse((1,5,14,14),fill='#263754',outline='#e3b65f')
  dr.ellipse((1,3,14,12),fill='#405465',outline='#ffe193')
  dr.ellipse((3,5,12,10),fill='#237b97',outline='#51e4dd')
  dr.line((7,3,7,9),fill='#c7fff8',width=2)
  dr.line((5,5,7,2,10,5),fill='#a6f4f3')
 elif n in (2,4,5,6,12):tile=part(tiles,n)
 under=Image.new('RGBA',(16,16),(14,17,21,255));under.alpha_composite(tile)
 data,cols=convert(under,13 if n+9 in hazards else 15);raw.extend(data)
 if n in (4,18):cols=[(r*52//100,g*62//100,b*66//100) for r,g,b in cols]
 palette(n+32,cols)
 palette(n+64,[(r*3//8,g*4//9,b*5//9) for r,g,b in cols])
# Quatre biomes supplémentaires. 20 tuiles par biome, offset C 41.
for reg,(enemy,boss) in enumerate(zip([('skeleton',12,15),('bat',15,15),('monk',15,14),('succubus',12,15)],[('tengu',14,16),('dm300',22,20),('king',16,16),('yog',20,19)])):
 sheet=img('tiles'+str(reg+1))
 for n in range(20):
  tile=part(sheet,n if n in [1,2,4,5,6,12] else 1)
  if n==9:tile=part(img('water'+str(reg+1)),0)
  if n in (13,14,15,16,17,18):
   f,w,h=enemy if n<15 else (boss if n<18 else ('shopkeeper',14,14))
   body=img(f).crop((0,0,w,h)).resize((16,16),Image.Resampling.NEAREST)
   tile.alpha_composite(body)
   if n==16:ImageDraw.Draw(tile).rectangle((0,0,15,15),outline='#ff6535')
   if n in (14,17):ImageDraw.Draw(tile).line((3,13,12,2),fill='#fff5b0',width=2)
  if (reg,n) in ((2,3),(3,7),(3,8)):
   f,w,h={3:('undead',12,16),7:('rotting_fist',24,17),8:('burning_fist',24,17)}[n]
   tile=part(sheet,1)
   tile.alpha_composite(img(f).crop((0,0,w,h)).resize((16,16),Image.Resampling.NEAREST))
  if n==19:tile.alpha_composite(part(items,87))
  under=Image.new('RGBA',(16,16),(15,14,18,255));under.alpha_composite(tile)
  sprite(under,144+reg*20+n)
  if reg==3 and n==1:
   _,stone161=convert(under,13)
   assert not any(pal[103*32:104*32])
   palette(103,[(min(255,r+44),min(255,g+19),b*4//5) for r,g,b in stone161])
for j,f in enumerate(['mage','rogue','ranger']):
 for i in range(8):
  t=Image.new('RGBA',(16,16));t.paste(img(f).crop((i*12,15,i*12+12,30)),(2,1));sprite(t,224+j*8+i)
assert len(raw)==145*256
for n,frame in enumerate((4,0)):
 bed=part(tiles,1)
 bed.alpha_composite(part(img('plants'),frame))
 sprite(bed,248+n)
assert len(raw)==147*256
# Le chaudron et la bibliotheque utilisent une palette commune.
shelf=part(tiles,41)
shelf.alpha_composite(part(items,40).resize((10,10),Image.Resampling.NEAREST),(3,6))
pair63=Image.new('RGB',(16,48))
pair63.paste(part(tiles,42),(0,0))
pair63.paste(shelf,(0,16))
torch64=part(img('tiles4'),1)
torch64.alpha_composite(part(items,84))
pair63.paste(torch64,(0,32))
pair63=pair63.quantize(15,dither=Image.Dither.NONE).convert('RGB')
cols63=sorted(set(pair63.getdata()))
palette(250,cols63)
tiles63=bytes(cols63.index(c)+1 for c in pair63.getdata())
raw.extend(tiles63[:256])
# Trois poses de contact par classe. Une palette commune aux trois poses.
assert len(raw)==148*256
for job,who in enumerate(('warrior','mage','rogue','ranger')):
 poses=Image.new('RGBA',(16,48))
 atlas=img(who)
 for i,fr in enumerate((13,14,15)):
  poses.paste(atlas.crop((fr*12,15,fr*12+12,30)),(2,1+16*i))
 pix=list(poses.getdata())
 base=Image.new('RGB',poses.size)
 base.putdata([c[:3] if c[3]>=85 else (0,0,0) for c in pix])
 rgb=base.quantize(15,dither=Image.Dither.NONE).convert('RGB')
 cols=sorted(set(rgb.getdata()))
 # Les huitiemes poses de marche ne sont pas affichees par la boucle a sept phases.
 palette([23,231,239,247][job],cols)
 raw.extend(bytes(cols.index(c)+1 if p[3]>=85 else 0 for p,c in zip(pix,rgb.getdata())))
# Les palettes 96..101 sont produites avec les tenues. Le dégradé
# commun suit la luminance croissante des index des trois autres classes.
palette(102,[(min(255,83+18*i),12+12*i,15+8*i) for i in range(15)])
# Quatre projectiles et un eclat terminal sur les palettes du FIX.
assert len(raw)==160*256
for glyph in [
 ['  +  ',' +#+ ','+###+',' +#+ ','  +  '],
 ['   #   ',' + # + ','  ###  ','#######','  ###  ',' + # + ','   #   '],
 ['   ##',' +## ','+##+ ',' ##  ','#    '],
 ['  ###',' +  #','# # #','#  + ','###  '],
 ['#   #   #',' #  #  # ','  +   +  ','         ','##  #  ##','         ','  +   +  ',' #  #  # ','#   #   #']]:
 t=Image.new('L',(16,16))
 for col in [2,1]:
  for y,line in enumerate(glyph):
   for x,c in enumerate(line):
    if c==' ':continue
    u,v=x+8-len(line)//2,y+8-len(glyph)//2
    if col==2:ImageDraw.Draw(t).rectangle((u-1,v-1,u+1,v+1),fill=2)
    else:t.putpixel((u,v),1 if c=='#' else 3)
 raw.extend(t.tobytes())
assert len(raw)==165*256
t=part(img('tiles1'),1)
t.alpha_composite(img('wandmaker').crop((0,0,12,14)),(2,2))
sprite(t,254)
pair=Image.new('RGB',(16,80))
for j,i in enumerate((121,95,9,12,102)):
 t=part(img('tiles1'),1)
 t.alpha_composite(part(items,i))
 pair.paste(t,(0,j*16))
rgb=pair.quantize(15,dither=Image.Dither.NONE).convert('RGB')
cols=sorted(set(rgb.getdata()))
palette(255,cols)
treasure=bytes(cols.index(c)+1 for c in rgb.getdata())
raw.extend(treasure[:512])
assert len(raw)==168*256
lut=bytearray(128)
for tile,pno in hazards.items():
 assert max(raw[tile*256:tile*256+256])<=13
 struct.pack_into('>HH',pal,pno*32+28,word((255,193,68)),word((255,71,55)))
 lut[tile]=len(raw)//256
 for stage in (0,1):
  data=bytearray(raw[tile*256:tile*256+256])
  for y in range(1,6):
   for x in range(1,6):
    if (x==1 or y==1) or (stage and (x==2 or y==2)):
     for a in (x,15-x):
      for b in (y,15-y):data[a+16*b]=14+stage
  raw.extend(data)
Path('tint.bin').write_bytes(lut)
assert len(raw)==190*256
raw.extend(treasure[512:1024])
# Repos du bestiaire. Les suites sont celles des classes Sprite de l'archive.
assert len(raw)==192*256
cycles=[
 (22,45,0,'rat',16,15,2,[0,0,0,1]),
 (31,54,0,'gnoll',12,15,2,[0,0,0,1,0,0,1,1]),
 (32,55,0,'crab',16,16,5,[0,1,0,2]),
 (54,157,1,'skeleton',12,15,12,[0]*13+[1,2,3]),
 (74,177,2,'bat',15,15,8,[0,1]),
 (94,197,3,'monk',15,14,6,[1,0,1,2]),
 (114,217,4,'succubus',12,15,8,[0]*14+[1,2,2,2,2,1]),
 (28,51,0,'goo',20,14,10,[0,1]),
 (56,159,1,'tengu',14,16,2,[0,0,0,1]),
 (76,179,2,'dm300',22,20,10,[0,1]),
 (96,199,3,'king',16,16,12,[0]*12+[1,2]),
 (116,219,4,'yog',20,19,10,[0,1,2,2,1,0,3,4,4,3,0,5,6,6,5])]
idle=bytearray(256)
sleep49=bytearray(128)
ztiles=[]
for tid,pno,reg,who,w,h,rate,frames in cycles:
 base=len(raw)//256
 count=max(frames)+1
 sheet=img(who)
 stack=Image.new('RGB',(16,16*count))
 for i in range(count):
  x=i%(sheet.width//w)*w;y=i//(sheet.width//w)*h
  assert y+h<=sheet.height,(who,i,sheet.size)
  src=sheet.crop((x,y,x+w,y+h))
  t=part(img('tiles'+str(reg)),1)
  if who=='goo':
   t=part(water,0)
   ImageDraw.Draw(t).ellipse((0,2,15,15),fill='#192234',outline='#5ccbc5')
   t.alpha_composite(src.resize((16,14),Image.Resampling.NEAREST),(0,1))
  elif reg:t.alpha_composite(src.resize((16,16),Image.Resampling.NEAREST))
  else:t.alpha_composite(src,((16-w)//2,16-h))
  stack.paste(t,(0,i*16))
 if who=='succubus':
  combined=Image.new('RGB',(16,16*(count+3)))
  combined.paste(stack,(0,0))
  sc=img('scorpio')
  for j,f in enumerate((0,3,4)):
   x=f%(sc.width//18)*18;y=f//(sc.width//18)*17
   src=sc.crop((x,y,x+18,y+17)).resize((16,16),Image.Resampling.NEAREST)
   tile=part(img('tiles4'),1)
   tile.alpha_composite(src)
   combined.paste(tile,(0,16*(count+j)))
  stack=combined
 seq=stack.quantize(15,dither=Image.Dither.NONE).convert('RGB')
 cols=sorted(set(seq.getdata()))
 palette(pno,cols)
 pixels=bytes(cols.index(c)+1 for c in seq.getdata())
 if who=='succubus':
  scorpion=pixels[count*256:]
  pixels=pixels[:count*256]
 raw[tid*256:(tid+1)*256]=pixels[:256]
 raw.extend(pixels)
 if len(ztiles)<7:
  t=bytearray(pixels[:256])
  light=max(range(len(cols)),key=lambda i:sum(cols[i]))+1
  dark=min(range(len(cols)),key=lambda i:sum(cols[i]))+1
  for y in range(7):
   for x in range(7):
    stroke=1<=x<=5 and 1<=y<=5 and (y in (1,5) or x==6-y)
    t[y*16+9+x]=light if stroke else dark
  sleep49[tid]=274+len(ztiles)-256
  ztiles.append(t)
  if who=='succubus':
   zsc=bytearray(scorpion[:256])
   for y in range(7):zsc[y*16+9:y*16+16]=t[y*16+9:y*16+16]
 struct.pack_into('>H',idle,tid*2,len(idle))
 idle.extend(bytes(base+frames[(tick*rate//60)%len(frames)] for tick in range(240)))
assert len(idle)==3136
idle162=idle+sleep49+bytes((tick//10)%4 for tick in range(240))
assert len(idle162)==3504
for warm in (0,6,12,4,8,-2,-6,-2):
 colors=[word((min(255,r+44+warm),min(255,g+19+warm//2),b*4//5)) for r,g,b in stone161]
 idle162+=struct.pack('>16H',0,*colors,*([0]*(15-len(colors))))
Path('idle.bin').write_bytes(idle162)
# Huit phases de courant a partir des index deja quantifies.
assert len(raw)<=232*256
raw.extend(bytes(232*256-len(raw)))
for tile in (18,50,70,90,110):
 block=bytes(raw[tile*256:tile*256+256])
 for n in range(8):
  raw.extend(bytes(block[16*y+((x+n*2*(1 if y<8 else -1))%16)] for y in range(16) for x in range(16)))
assert len(raw)==272*256
# Palette 254 partagee par les deux artisans et le diablotin.
pair46=Image.new('RGB',(16,48))
for j,(person,w,h) in enumerate((('wandmaker',12,14),('blacksmith',13,16),('demon',12,14))):
 t=part(img('tiles'+str(j+1)),1)
 t.alpha_composite(img(person).crop((0,0,w,h)),((16-w)//2,16-h))
 pair46.paste(t,(0,16*j))
rgb46=pair46.quantize(15,dither=Image.Dither.NONE).convert('RGB')
cols46=sorted(set(rgb46.getdata()))
palette(254,cols46)
actors46=bytes(cols46.index(c)+1 for c in rgb46.getdata())
raw[165*256:166*256]=actors46[:256]
raw.extend(actors46[256:512])
raw.extend(treasure[1024:])
assert len(raw)==274*256
for t in ztiles:raw.extend(t)
assert len(raw)==281*256
raw.extend(scorpion)
raw.extend(zsc)
assert len(raw)==285*256
raw.extend(actors46[512:])
assert len(raw)==286*256
raw.extend(tiles63[256:])
assert len(raw)==288*256
# Mire de plantation sur le fond sombre, palette 2 du FIX.
raw.extend(bytes(1 if (min(x,15-x,y,15-y)==1 and (min(x,15-x)<5 and min(y,15-y)<5)) or (x in (7,8) and 5<=y<=10) or (y in (7,8) and 5<=x<=10) else 2 for y in range(16) for x in range(16)))
assert len(raw)==289*256
raw.extend(bytes(1 if (x-7)**2+(y-7)**2<=5 or (x,y) in ((9,5),(10,4),(10,5)) else 0 for y in range(16) for x in range(16)))
assert len(raw)==290*256
root82=part(tiles,1)
root82.alpha_composite(part(img('plants'),5))
raw.extend(bytes(1+min(range(len(cols63)),key=lambda i:sum((c[k]-cols63[i][k])**2 for k in range(3))) for c in root82.getdata()))
font=fixed()
# Caractères FIX opaques. La première et la dernière rangée de tuiles
# couvrent le débord de la caméra durant les pas.
for i,c in enumerate([(255,210,103),(246,240,209),(109,228,184),(255,114,94),(163,176,191),(98,172,221)]):
 palette(i,[c,(19,22,32),(74,62,54),(35,40,52)])
for i in range(32,128):
 for y in range(8):
  for x in range(8):
   a=32*i+[16,24,0,8][x//2]+y;sh=4*(x&1)
   if not(font[a]&(15<<sh)):font[a]|=2<<sh
# Petites icônes de la barre d'état.
for k,rows in {1:[0,54,127,127,62,28,8,0],2:[28,28,8,28,62,62,62,28],3:[0,28,62,119,119,62,28,0],4:[0,0,0,0,0,0,0,255],5:[255,0,0,0,0,0,0,0]}.items():
 for y,row in enumerate(rows):
  for x in range(8):
   v=1 if row&(128>>x) else 2
   font[k*32+[16,24,0,8][x//2]+y]|=v<<(4*(x&1))
# Symboles de combat, codes 144..152 inutilises par la carte.
icons37=[
 [0x18,0x24,0x24,0x18,0x7e,0x18,0x18,0x18], # ankh
 [0x03,0x07,0x0e,0x5c,0x38,0x1c,0x22,0x40], # epee
 [0x66,0xdb,0xff,0x7e,0x3c,0x3c,0x3c,0x3c], # maille
 [0x00,0x70,0x88,0x8e,0x7e,0x0a,0x00,0x00], # cle
 [0x00,0x18,0x3c,0x7e,0x7e,0x3c,0x18,0x00], # fragment
 [0x7e,0xff,0xe7,0xdb,0x7e,0x7e,0x3c,0x18], # sceau
 [0x08,0x2c,0x36,0x7e,0x7e,0x76,0x24,0x18], # feu
 [0x02,0x0e,0x3e,0x3c,0x74,0x68,0x10,0x20], # pousse
 [0x54,0x54,0x54,0x7c,0x38,0x10,0x10,0x10]] # repas
def set37(k,x,y,v):
 a=k*32+[16,24,0,8][x//2]+y
 sh=4*(x&1)
 font[a]=(font[a]&~(15<<sh))|(v<<sh)
for k,rows in enumerate(icons37,144):
 for y,r in enumerate(rows):
  for x in range(8):set37(k,x,y,1 if r&(128>>x) else 2)
for y,r in enumerate((0x18,0x3c,0x7e,0x42,0x42,0x42,0x24,0x18)):
 for x in range(8):set37(162,x,y,1 if r&(128>>x) else 2)
for i in range(9):
 for y in range(8):
  for x in range(8):set37(153+i,x,y,2 if y in (0,1,6,7) else 4 if x==7 else 1 if x<i else 3)
# Carte du sac. Chaque glyphe regroupe quatre cases connues.
for mask in range(16):
 for y in range(8):
  for x in range(8):
   v=1 if (mask & (1<<((x//4)+2*(y//4)))) and x%4!=3 and y%4!=3 else 2
   font[(128+mask)*32+[16,24,0,8][x//2]+y]|=v<<(4*(x&1))
Path("s1.bin").write_bytes(font)
scene=bytearray();pals=[]
late205=bytearray()
def scene73(data,cols,late=False):
 # Regrouper les nuanciers sans changer les indices deja affectes.
 for i,group in enumerate(pals):
  if len(set(group).union(cols))<=15:break
 else:
  i=len(pals);group=[];pals.append(group)
 group.extend(c for c in cols if c not in group)
 p=(list(range(104,144))+list(range(6,16))+list(range(24,32))+[251])[i]
 mapping=[0]+[group.index(c)+1 for c in cols]
 palette(p,group)
 # Append extra panels after existing animation indices in the C ROM.
 dest=late205 if late else raw
 scene.extend(struct.pack('>HB',(6426 if late else 0)+len(dest)//256,p))
 dest.extend(mapping[x] for x in data)
def panels175(en):
 global txt,note,im,d
 start=len(scene)
 for title,sub,lines,icon in [
  ("SAC DU HEROS","INVENTAIRE",["ARME EQUIPEE    /    EQUIPEE","POTION    +12 PV","A  VISER       B FIN  D MENU"],56),
  ("VOUS ETES MORT","FIN DE PARTIE",["LE DONJON VOUS A VAINCU","B  MENU"],71),
  ("A LA SURFACE","AMULETTE RETROUVEE",["26 ETAGES    /    5 GARDIENS","RETOUR AU GRAND JOUR"],87),
  ("PIXEL DUNGEON","NEO GEO    /    M206",["GAUCHE  /  DROITE    HEROS","HAUT  /  BAS    GRAINE","D    DEFI"],88)]:
  if en and icon==71:title,sub,lines="YOU DIED","GAME OVER",["THE DUNGEON CLAIMED YOU","B  MENU"]
  if en and icon==87:title,sub,lines="BACK ON THE SURFACE","AMULET RECOVERED",["26 FLOORS    /    5 GUARDIANS","BACK TO DAYLIGHT"]
  im=Image.new('RGBA',(336,208),'#0c1015');d=ImageDraw.Draw(im)
  for y in range(0,200,8):
   for x in range(-8+(y%16),328,16):d.rectangle((x,y,x+14,y+6),fill='#171b22')
  for r,col in [(0,'#090a0d'),(2,'#765941'),(3,'#e1ac59'),(4,'#352b2a'),(7,'#191821')]:d.rectangle((32+r,15+r,287-r,176-r),fill=col)
  def txt(y,s,c,k=1):
   x=160-(len(s)*6-1)*k//2
   for j,ch in enumerate(s):
    for v in range(7):
     for u in range(1,6):
      if font[32*ord(ch)+[16,24,0,8][u//2]+v]&(1<<(4*(u&1))):
       a=x+(j*6+u-1)*k;b=y+v*k;d.rectangle((a,b,a+k-1,b+k-1),fill=c)
  txt(32,sub,'#85dac2');txt(48,title,'#ffd57c',2)
  im.alpha_composite(part(items,icon).resize((32,32),Image.Resampling.NEAREST),(144,73))
  for j,line in enumerate(lines):txt(116+j*16,line,'#fae9c2' if j==len(lines)-1 else '#baafac')
  if icon==88:
   d.rectangle((100,70,200,112),fill='#111420')
   for j,f in enumerate(('warrior','mage','rogue','ranger')):
    im.alpha_composite(img(f).crop((0,0,12,15)).resize((24,30),Image.Resampling.NEAREST),(91+j*38,76))
  if icon==56:
   d.rectangle((0,0,319,191),fill='#131720')
   for l,r in [(8,151),(157,311)]:
    d.rectangle((l,7,r,184),outline='#866745')
    d.rectangle((l+2,9,r-2,182),outline='#3e3434')
   def note(cx,y,s,col):
    for j,ch in enumerate(s):
     for v in range(7):
      for u in range(1,6):
       if font[32*ord(ch)+[16,24,0,8][u//2]+v]&(1<<(4*(u&1))):
        d.point((cx-len(s)*3+j*6+u,y+v),fill=col)
   note(80,16,'DUNGEON MAP' if en else 'PLAN DU DONJON','#ffcf76')
   note(80,168,'YOU' if en else 'VOUS','#ff705e')
   note(39,168,'UP' if en else 'HAUT','#74dfb4')
   note(121,168,'DOWN' if en else 'BAS','#ffcf76')
   note(234,16,'INVENTORY' if en else 'SAC DU HEROS','#ffcf76')
   d.line((168,28,299,28),fill='#554335')
   d.line((168,138,299,138),fill='#554335')
   bag73=im.copy()
   note(234,154,'A  AIM' if en else 'A  VISER','#ffcf76');note(234,143,'C  SUPPLIES' if en else 'C  PROVISIONS','#baa8a0');note(234,166,'B BACK  D MENU' if en else 'B FIN  D MENU','#baa8a0');note(234,175,'HOLD B  SHORTCUTS' if en else 'B LONG  RACCOURCIS','#78d8ba')
  for x in range(21):
   for y in range(13):
    data,cols=convert(im.crop((x*16,y*16,x*16+16,y*16+16)))
    scene73(data,cols)
 # M91. Les variantes ne stockent que neuf colonnes de quatre tuiles.
 foot73=[
  ('SAUVEGARDE','A CONFIRMER','B RETOUR',''),
  ('VISEE','STICK CIBLE','A TIR   C VOIR','B RETOUR'),
  ('PROVISIONS','A MANGER  D REPOS','HAUT FIOLES','B RETOUR'),
  ('EXAMEN','STICK CIBLE','B RETOUR',''),
  ('ARSENAL','STICK CHOISIR','A VALIDER','B RETOUR'),
  ('FIOLES','A BOIRE   C ROSEE','D PLANTER','B RETOUR'),
  ('MAITRISE','STICK CHOISIR','A APPRENDRE','B RETOUR'),
  ('PLANTATION','A ICI    C LANCER','D ARRACHER','B RETOUR'),
  ('RUNES','A VALIDER','C GRAVURE','B RETOUR'),
  ('RACCOURCIS','A OUVRIR','C AIDE   D JOURNAL','B RETOUR'),
  ('GUIDE','STICK PAGE','B OU C RETOUR',''),
  ('MISSIONS','STICK EQUIPEMENT','C EFFETS','B OU D RETOUR'),
  ('EQUIPEMENT','STICK MISSIONS','C EFFETS','B OU D RETOUR'),
  ('ARMURE ROYALE','STICK DIRECTION','A LANCER','B RETOUR'),
  ('ARMURE ROYALE','A LANCER','B RETOUR',''),
  ('MENU','A CONFIRMER','B RETOUR',''),
  ('SAC','A OU B RETOUR','C EXAMINER',''),('ROSEE','A TOUT BOIRE','B RETOUR',''),('EFFETS','TOURS RESTANTS','A CARNET','B OU C RETOUR'),('CARNET','EFFETS CONNUS','A PLANTES','B OU C RETOUR'),('PLANTES','GARDE SI IMMOBILE','B OU C RETOUR','')]
 assert len(scene)==start+4*273*3
 if en:
  foot73=[line.split('|') for line in '''SAVE|A CONFIRM|B BACK|
 AIM|STICK TARGET|A FIRE   C LOOK|B BACK
 SUPPLIES|A EAT   D REST|UP FLASKS|B BACK
 INSPECT|STICK TARGET|B BACK|
 GEAR|STICK SELECT|A CONFIRM|B BACK
 FLASKS|A DRINK  C DEW|D PLANT|B BACK
 MASTERY|STICK SELECT|A LEARN|B BACK
 PLANTING|A HERE   C THROW|D UPROOT|B BACK
 RUNES|A CONFIRM|C ENGRAVE|B BACK
 SHORTCUTS|A OPEN|C HELP  D JOURNAL|B BACK
 GUIDE|STICK PAGE|B OR C BACK|
 QUESTS|STICK GEAR|C EFFECTS|B OR D BACK
 GEAR|STICK QUESTS|C EFFECTS|B OR D BACK
 ROYAL ARMOR|STICK DIRECTION|A USE|B BACK
 ROYAL ARMOR|A USE|B BACK|
 MENU|A CONFIRM|B BACK|
 BAG|A OR B BACK|C INSPECT|
 DEW|A DRINK ALL|B BACK|
 EFFECTS|TURNS LEFT|A NOTES|B OR C BACK
 NOTES|KNOWN EFFECTS|A PLANTS|B OR C BACK
 PLANTS|STAND STILL TO GUARD|B OR C BACK|'''.splitlines()]
 foot73.append(('DAMAGE','NEWEST FIRST','A OR B BACK','') if en else
               ('DEGATS','RECENTS EN HAUT','A OU B RETOUR',''))
 assert len(foot73)==22
 for index205,lines in enumerate(foot73):
  im=bag73.copy();d=ImageDraw.Draw(im)
  for k,line in enumerate(lines):
   assert len(line)<=20
   note(234,144+10*k,line,['#ffcf76','#fae9c2','#baa8a0','#78d8ba'][k])
  for x in range(10,19):
   for y in range(8,12):
    data,cols=convert(im.crop((x*16,y*16,x*16+16,y*16+16)))
    scene73(data,cols,index205>=21)
panels175(False)
# M91. Quatre vues du meme ecran, un transfert ordinaire a chaque changement.
def title170(selected,en):
 global im,d
 im=Image.new('RGBA',(336,208),'#0c1015');d=ImageDraw.Draw(im)
 for y in range(0,193,9):
  for x in range(-9+(y%18),320,18):
   d.rectangle((x,y,x+16,y+7),fill=['#151a24','#191e29','#171a25'][(x//18+y)%3])
 for inset,col in [(0,'#090d13'),(1,'#75533c'),(2,'#cb9053'),(3,'#3e3030'),(5,'#121420')]:
  d.rectangle((14+inset,4+inset,305-inset,187-inset),fill=col)
 for x in [20,299]:
  for y in [10,181]:
   d.polygon([(x-3,y),(x,y-3),(x+3,y),(x,y+3)],fill='#fac777')
   d.point((x,y),fill='#fff5cd')
 txt(20,'PIXEL DUNGEON','#6d3028',3)
 txt(17,'PIXEL DUNGEON','#ffd176',3)
 for a,b in [(32,106),(212,287)]:d.line((a,47,b,47),fill='#845338')
 txt(44,'NEO GEO  /  M206','#75deb4')
 for j,(f,title85) in enumerate(zip(('warrior','mage','rogue','ranger'),(('WARRIOR','MAGE','ROGUE','HUNTRESS') if en else ('GUERRIER','MAGE','VOLEUR','CHASSEUSE')))):
  cx=61+66*j
  active=j==selected
  for k,col in enumerate(('#ffcc6d','#885036','#2c2230') if active else ('#3a3845','#1e2130','#171c29')):
   d.rectangle((cx-30+k,62+k,cx+30-k,130-k),fill=col)
  if active:
   d.polygon([(cx-5,56),(cx+5,56),(cx,61)],fill='#ffdc7f')
   for k in (0,1,2,3):
    d.line((cx-25+k*5,110+k,cx+25-k*5,110+k),fill='#956039' if not k else '#4c362c')
  pose=img(f).crop((0,90,12,105)).resize((36,45),Image.Resampling.NEAREST)
  im.alpha_composite(pose,(cx-18,65))
  note(cx,118,title85,'#ffdb85' if active else '#b2adbc')
 txt(140,(['MELEE +1    FOOD +5 HP','WAND    FOOD +1 CHARGE','45 GOLD   SLOW HUNGER   MAP KNOWN','BOOMERANG + STRENGTH   DEW +'] if en else ['CONTACT +1    REPAS +5 PV','BAGUETTE    REPAS +1 CHARGE','45 OR   FAIM LENTE   PLAN CONNU','BOOMERANG + FORCE   ROSEE +'])[selected],'#84e7bf')
 d.line((30,154,289,154),fill='#443745')
 txt(164,'LEFT RIGHT  HERO     HOLD D  FRANCAIS' if en else 'GAUCHE DROITE  HEROS   HOLD D  ENGLISH','#efe2cf')
 txt(175,'UP DOWN SEED   D+UP EDIT   D HARD MODE' if en else 'HAUT BAS GRAINE   D+HAUT EDITER   D DEFI','#b4afc1')
 for x in range(21):
  for y in range(13):
   data,cols=convert(im.crop((x*16,y*16,x*16+16,y*16+16)))
   scene73(data,cols)
for selected in range(4):title170(selected,False)
# M91. Une palette par tenue, sept phases de marche et trois de contact.
assert len(raw)==3231*256
for job91,who91 in enumerate(('warrior','mage','rogue','ranger')):
 sheet91=img(who91)
 for tier91 in range(6):
  strip91=Image.new('RGBA',(16,160))
  top91=15*(tier91+1)
  for j91,f91 in enumerate((0,1,2,3,4,5,6,13,14,15)):
   strip91.paste(sheet91.crop((12*f91,top91,12*f91+12,top91+15)),(2,1+16*j91))
  pixels91=list(strip91.getdata())
  base91=Image.new('RGB',strip91.size)
  base91.putdata([c[:3] if c[3]>=85 else (0,0,0) for c in pixels91])
  rgb91=base91.quantize(15,dither=Image.Dither.NONE).convert('RGB')
  colors91=sorted(set(rgb91.getdata()))
  if job91:colors91.sort(key=lambda c:3*c[0]+6*c[1]+c[2])
  palette((16,224,232,240)[job91]+tier91,colors91)
  if not job91:palette(96+tier91,[(245,68+g//3,46+b//4) for r,g,b in colors91])
  data91=bytes(colors91.index(c)+1 if p[3]>=85 else 0 for p,c in zip(pixels91,rgb91.getdata()))
  if tier91:raw.extend(data91)
  else:
   start91=(1,121,129,137)[job91]*256
   raw[start91:start91+7*256]=data91[:7*256]
assert len(raw)==3431*256
# M110. Gouffre, planches et cordages. Deux palettes selon la visibilité.
colors110=[(9,8,18),(14,13,28),(20,21,39),(28,31,55),(45,33,38),(91,52,37),(142,76,45),(185,112,62),(234,167,84),(255,215,132),(113,131,153)]
palette(252,colors110)
palette(253,[(r*3//8,g*4//9,b*5//9) for r,g,b in colors110])
pit110=bytearray(1+((x*13+y*11+x*y)%17<5) for y in range(16) for x in range(16))
for x,y in ((1,6),(4,2),(4,3),(5,3),(12,11),(13,11),(9,14)):pit110[16*y+x]=3
raw.extend(pit110)
deck110=bytearray(pit110)
for y in range(16):
 for x in range(16):
  if 1<=x<=14:
   if x in (3,12):v=9 if y%3 else 7
   elif y%4==3:v=4
   elif y%4==0:v=9
   elif x in (2,13) and y%4==1:v=11
   else:v=6+((x*3+y*5+x*y)%7)%3
   deck110[16*y+x]=v
raw.extend(deck110)
raw.extend(bytes(deck110[16*x+y] for y in range(16) for x in range(16)))
# M152. Rat fétide, quatre poses de gaz à partir du rat fourni.
assert len(raw)==3434*256 and not any(pal[251*32:252*32])
strip152=Image.new('RGB',(16,64))
for f in range(4):
 tile=part(tiles,1)
 i=1 if f==3 else 0
 tile.alpha_composite(img('rat').crop((16*i,0,16*i+16,15)),(0,1))
 d=ImageDraw.Draw(tile)
 for x,y in ((2,9),(7,5),(12,7)):
  y=(y-f*2)%10
  x+=(f+y)%2
  d.ellipse((x-1,y,x+1,y+2),fill='#54a540',outline='#304b25')
  d.point((x,y),fill='#ceff68')
 strip152.paste(tile,(0,f*16))
gas152=strip152.quantize(15,dither=Image.Dither.NONE).convert('RGB')
cols152=sorted(set(gas152.getdata()))
palette(251,cols152)
raw.extend(bytes(cols152.index(c)+1 for c in gas152.getdata()))
assert len(raw)==3438*256
for hand163,name163 in enumerate(('rotting_fist','burning_fist')):
 stack=Image.new('RGB',(16,32))
 atlas=img(name163)
 for i in range(2):
  t=part(img('tiles4'),1)
  t.alpha_composite(atlas.crop((24*i,0,24*i+24,17)).resize((16,16),Image.Resampling.NEAREST))
  stack.paste(t,(0,16*i))
 two=stack.quantize(15,dither=Image.Dither.NONE).convert('RGB')
 cols=sorted(set(two.getdata()))
 pixels=bytes(cols.index(c)+1 for c in two.getdata())
 assert pixels[:256]!=pixels[256:]
 palette(211+hand163,cols)
 raw[(108+hand163)*256:(109+hand163)*256]=pixels[:256]
 raw.extend(pixels)
# M164. Neuf directions indexées par arme, centre réservé.
assert len(raw)==3442*256
for job164 in range(4):
 for vy in (-1,0,1):
  for vx in (-1,0,1):
   t=Image.new('L',(16,16));draw=ImageDraw.Draw(t)
   def pt(u,v=0):return (8+u*vx-v*vy,8+u*vy+v*vx)
   if job164==1:
    phase=3*(vy+1)+vx+1
    orbit=[(5,0),(4,4),(0,5),(-4,4),(-5,0),(-4,-4),(0,-5),(4,-4)]
    if phase==8:
     for x,y in orbit:draw.line((8+x//2,8+y//2,8+x,8+y),fill=5)
     draw.ellipse((6,6,10,10),fill=6)
    else:
     for j in (0,4):
      x,y=orbit[(j+phase)%8]
      draw.ellipse((7+x,7+y,9+x,9+y),fill=5)
      draw.point((8+x,8+y),fill=6)
      x,y=orbit[(j+phase-1)%8]
      draw.point((8+x,8+y),fill=1)
     r=2+(phase%3==1)
     draw.ellipse((8-r,8-r,8+r,8+r),fill=1,outline=2)
     draw.point((8,8),fill=6)
   elif job164==3:
    i=3*(vy+1)+vx+1
    x,y=[(4,0),(3,3),(0,4),(-3,3),(-4,0),(-3,-3),(0,-4),(3,-3),(4,0)][i]
    ends=[(8-x-y,8-y+x),(8+x,8+y),(8-x+y,8-y-x)]
    draw.line(ends,fill=2,width=4)
    draw.line(ends,fill=5,width=2)
    draw.line(ends,fill=1)
    draw.rectangle((7+x,7+y,9+x,9+y),fill=6)
   elif job164==2:
    draw.polygon([pt(6),pt(0,-2),pt(-2),pt(0,2)],fill=1)
    draw.line([pt(-5),pt(-2)],fill=3,width=2)
    draw.line([pt(-2,-2),pt(-2,2)],fill=2)
   else:
    end=4
    draw.line([pt(-end),pt(end)],fill=1)
    draw.line([pt(end-2,-2),pt(end),pt(end-2,2)],fill=1)
    draw.line([pt(-end,-1),pt(2-end),pt(-end,1)],fill=3)
   raw.extend(t.tobytes())
struct.pack_into('>HH',pal,4*32+10,word((202,114,52)),word((255,211,91)))
struct.pack_into('>HH',pal,3*32+10,word((255,176,57)),word((255,249,199)))
for selected in range(4):title170(selected,True)
panels175(True)
assert len(pals)<=58
Path('scene.raw').write_bytes(scene)
# Remember regional floors, walls, vegetation and doors in their own tones.
for region in range(4):
 for tile,base in [(4,6),(1,10),(2,24),(5,28)]:
  src=32*(144+20*region+tile)
  dst=base+region
  assert not any(pal[dst*32:dst*32+32])
  for i in range(16):
   v=struct.unpack_from('>H',pal,src+2*i)[0]
   struct.pack_into('>H',pal,dst*32+2*i,(v&0xeee)>>1)
assert len(raw)==6418*256 and not any(pal[14*32:15*32])
palette(14,[(46,16,76),(148,60,205),(255,220,255)])
assert not any(pal[15*32:16*32])
palette(15,[(120,57,240),(63,224,91),(196,255,140)])
for radius in (5,6,7):
 t=Image.new('L',(16,16));draw=ImageDraw.Draw(t)
 for i,r in enumerate((radius,radius-2,radius-4),1):
  draw.ellipse((8-r,8-r,8+r,8+r),fill=i)
 raw.extend(t.tobytes())
for step in range(4):
 t=Image.new('L',(16,16));draw=ImageDraw.Draw(t)
 for x,y in [(3,9),(8,6),(12,11)]:
  r=1+(step%3)
  y-=step
  draw.ellipse((x-r,y-r,x+r,y+r),fill=1,outline=2)
  draw.point((x-1,y-1),fill=3)
 raw.extend(t.tobytes())
# Terrain.INACTIVE_TRAP = 23. One shared palette for the spent plate.
assert not any(pal[142*32:143*32])
sprite(part(tiles,23),142)
assert len(raw)==6426*256 and len(late205)==72*256
raw.extend(late205)
Path('c.raw').write_bytes(raw)
Path('pal.bin').write_bytes(pal)
# Suite de rayons dirigés vers le bord d'un carré de rayon 7. Tout
# rayon s'arrête sur le premier mur. Les coins sont arrondis.
rays=bytearray()
for y in range(-7,8):
 for x in range(-7,8):
  if max(abs(x),abs(y))!=7:continue
  steps=[round(t*x/7)+32*round(t*y/7) for t in range(1,8) if (t*x)**2+(t*y)**2<=53*49]
  rays.extend(struct.pack('>h'+'h'*len(steps),len(steps)-1,*steps))
rays.extend(b'\xff\xff');Path('rays.bin').write_bytes(rays)
print('Palettes cartels',len(pals),'rayons',len(rays))
dark=bytearray()
for y in range(-3,4):
 for x in range(-3,4):
  if max(abs(x),abs(y))!=3:continue
  steps=[round(t*x/3)+32*round(t*y/3) for t in (1,2,3) if (t*x)**2+(t*y)**2<=10*9]
  dark.extend(struct.pack('>h'+'h'*len(steps),len(steps)-1,*steps))
dark.extend(b'\xff\xff');Path('dark.bin').write_bytes(dark)
def words(seq):return struct.pack('>'+str(len(seq))+'H',*seq)
bag=[]
for line,col in [('ARME +0 ARMURE+0',2),('PARCHEMINS    00',0),('REPAS 00 FAIM 00',1),('FIOLES  0 0 0 0 ',1),('VISION 00 GAZ 00',5),('ROSEE 00  FOR+00',2),('SOL 0 FEU 0 RA 0',0),('DESARME  TOURS 0',3),('CHARME   TOURS 0',3)]:
 assert len(line)==16,line
 bag.extend(ord(c)+col*4096 for c in line)
for i,pno in enumerate([0,3,2,5]):bag[56+i*2]=48+4096*pno
Path("sac.bin").write_bytes(words(bag))
english175=['WEAP +0 ARMOR +0','SCROLLS       00','MEALS 00 HNGR 00','FLASKS  0 0 0 0 ','SIGHT  00 GAS 00','DEW   00  STR+00','SUN 0 FIR 0 RT 0','DISARMED TURNS 0','CHARMED  TURNS 0']
assert all(len(s)==16 for s in english175)
text175=[(v&0xf000)+ord(c) for v,c in zip(bag,''.join(english175))]
text175.extend(0x3000+ord(c) for c in 'POISON 0  FIRE 0')
text175.extend(0x2000+ord(c) for c in 'KNIFE'+'MACE '+'HIDE  '+'PLATE ')
Path('bagen.bin').write_bytes(words(text175))
def label(s,p=1):
 assert len(s)<=40
 return [ord(c)+4096*p for c in s.center(40)]
a=label('',1)
def put(x,s,p):a[x:x+len(s)]=[ord(c)+4096*p for c in s]
put(1,'EGOUTS',2);put(8,'00',0);put(12,chr(1),3);put(15,'00/30',1)
put(22,chr(3),0);put(24,'00',0);put(29,chr(2),2);put(31,'00',2);put(35,'N.',4)
Path('labels.bin').write_bytes(words(a+[32+4096*4]*40))
msg=[
 ('TROUVEZ LA SORTIE   /   B  PLAN',1),
 ('AVANCEZ SUR LE RAT POUR FRAPPER',0),
 ('COUP PORTE',1),('ENNEMI VAINCU    +2 OR',2),
 ('COFFRE   +10 OR   +1 POTION',0),('CE COFFRE EST VIDE',4),('VOUS ATTENDEZ UN TOUR',4),
 ('POTION BUE    +12 PV MAX.',2),('AUCUNE POTION',3),('VIE AU MAXIMUM',1),
 ('VERS L ETAGE INFERIEUR',0),('VERS L ETAGE SUPERIEUR',2),('ENTREE DES EGOUTS',1),
 ('CLE DU SQUELETTE',2),('PORTE OUVERTE',1),('A   OUVRIR LE COFFRE',0),
 ('A   UTILISER LES ESCALIERS',2),('HAUT SAUVER CARTE   BAS CHARGER CARTE',2),
 ('A  REJOUER    B  MENU    C  REPRISE',3),('A OU B   /   MENU PRINCIPAL',2),
 ('MAINTENIR D  /  NOUVELLE GRAINE',3),('VOUS ETES TOUCHE',3)]
msg += [(s,p) for s,p in [
 ('SAUVER SUR CARTE ET EN RAM ?',0),('REPRENDRE SUR CARTE ?',0),
 ('SAUVER EN RAM SEULE ?',0),('REPRENDRE EN RAM ?',0),
 ('CARTE VERIFIEE   /   RAM OK',2),('PARTIE REPRISE   /   CARTE',2),
 ('SAUVEGARDE RAM OK',2),('PARTIE REPRISE   /   RAM',2),
 ('RAM VIDE',3),('CARTE ABSENTE',3),('CARTE NON FORMATEE',3),
 ('AUCUNE PARTIE SUR CARTE',3),('ERREUR CARTE',3),('CARTE PLEINE',3),
 ('CARTE PROTEGEE',3),('DONNEES INVALIDES',3),('ECHEC DE VERIFICATION',3),
 ('POTION DEPOSEE',0),('POTION RECUPEREE',2),('DEPOTS COMPLETS',3),
 ('A CONFIRMER    B ANNULER',1),('GAUCHE SAUVER RAM   DROITE LIRE RAM',1),
 ('RAM OK   /   ECHEC CARTE',0),('SAC   C PUIS C   RAMASSER POTION',2),('SCEAU   3 GARDES   +1 PARCHEMIN',0),('LE SCEAU BLOQUE UNE MORSURE',2)]]
assert len(msg)==48
msg += [
 ('SORTIE VERROUILLEE   /   VAINCRE LE BOSS',3),
 ('CHARGE   /   RECULEZ DE 2 CASES',3),
 ('BOSS  /   IMPACT AU PROCHAIN TOUR',3),
 ('BOSS FRAPPE EN FORCE',3),('BOSS VOUS FRAPPE',3),
 ('BOSS VAINCU   /   CLE ET SOINS',0),
 ('L ANKH VOUS RESSUSCITE   /   20 PV',2),
 ('PIEGE DECLENCHE   /   -4 PV',3),
 ('PIEGE REPERE   /   D POUR DESARMER',0),
 ('PIEGE DESARME',2),('LA FAIM VOUS AFFAIBLIT',3),
 ('COFFRE   /   ANKH ET PROVISIONS',0),
 ('COFFRE   /   EPEE RENFORCEE',0),
 ('COFFRE   /   ARMURE DE MAILLES',0),
 ('BOSS RATE SON ATTAQUE',2),('ACIDE   /   REJOIGNEZ L EAU',3),
 ('BOSS  /   COUP PORTE',1),('LA TANIERE DE GOO',0),
 ('RECHERCHE   /   RIEN EN VUE',4)]
assert len(msg)==67
msg.extend([
 ('SANCTUAIRE   /   A SUR L AMULETTE',0),
 ('AMULETTE   /   D GUIDE VERS LA SORTIE',0),
 ('A  PRENDRE L AMULETTE',0),
 ('A   CONSULTER LA BOUTIQUE',0),
 ('LE PIEDESTAL EST VIDE',4),
 ('MARCHAND A GAUCHE   /   A POUR ACHETER',0),
 ('2 POTIONS ET RATIONS    -15 OR',2),
 ('OR INSUFFISANT OU SAC PLEIN',3),
 ('FRAGMENT TROUVE   /   TROIS A REUNIR',0),
 ('TALISMAN COMPLET   /   GARDE RENFORCEE',2),
 ('QUITTER LA PARTIE POUR LE MENU ?',3),
 ('GUERRIER   /   FORCE AU CONTACT',0),
 ('MAGE   /   PUISSANCE CONTRE LES BOSS',0),
 ('VOLEUR   /   45 OR AU DEPART',0),
 ('CHASSEUSE   /   5 POTIONS AU DEPART',0),
 ('GOO   /   ATTIREZ LE HORS DE L EAU',3),
 ('TENGU    /    TIR A QUATRE CASES',3),
 ('DM 300    /    FUYEZ LE GAZ',3),
 ('ROI NAIN    /    GARDE DES MORTS',3),
 ('YOG   /   BRISEZ LES DEUX POINGS',3),
 ('A JOUER B CARTE C REPRISE D DEFI NON',2),
 ('A JOUER B CARTE C REPRISE D DEFI OUI',3),
 ('D  GUIDAGE   A  MONTER   C  SOIN',2),
 ('A  RETOUR A LA SURFACE',0),
 ('A  MENU    B  MENU',2)])
assert len(msg)==92
msg.append(('REPRISE AUTOMATIQUE   /   RAM',2))
assert len(msg)==93
msg.extend([
 ('DEMONSTRATION   /   IR68',0),
 ('PIXEL DUNGEON   /   OLEG DOLYA',2),
 ('ADAPTATION NEO GEO   /   IR68',0),
 ('DIRECTION  ATTAQUE     A  ACTION',1),
 ('B  PLAN   C  POTION   D  FOUILLE',1),
 ('UN BOUTON POUR REVENIR AU MENU',0),
 ('INSEREZ UNE PIECE',0),
 ('START OU A  JOUER    B  CARTE',2),
 ('CONTINUER   /   PIECE PUIS START',0),
 ('B  FIN DE PARTIE    ',4),
 ('RETOUR AU MENU   /   FIN DU CREDIT',3),
 ('DEMO    /    26 ETAGES    5 GARDIENS',2),
 ('START OU C   REPRENDRE',2),
 ('START POUR RESTER   FIN DANS      S',3),
 ('A  JOUER    B  CARTE    C  REPRISE',1)])
msg.append(('BORNE    /    CREDITS    ',1))
msg.extend([('   IR68    /    NORMAL   GRAINE         ',1),('   IR68    /    DEFI     GRAINE         ',3)])
assert len(msg)==111
for title in ['FLECHETTES','PROJECTILE MAGIQUE','DARDS DU VOLEUR','BOOMERANG']:
 msg.append((' '+title.ljust(20)+('  ' if title!='BOOMERANG' else 'OK')+'  D. --  PV --  ',2))
msg.extend([('AUCUNE CIBLE VISIBLE A PORTEE',3),('PLUS DE FLECHETTES',3),('BAGUETTE EN RECHARGE',3),('TIR REUSSI',2),('A VISER   STICK SAUVEGARDES   B FIN',1),('X CIBLE  STICK   A TIR  C VOIR  B FIN',0),('A OU B   RETOUR AU SAC   C EXAMINER',1)])
assert len(msg)==122
msg.extend([('VOUS AVEZ FAIM   /   SAC  C PUIS A',0),('FAMINE   /   MANGEZ UNE RATION',3),('PLUS DE RATIONS',3),('VOUS ETES ENCORE RASSASIE',1),('RATION CONSOMMEE   /   3 TOURS',2)])
for state,col in [('RASSASIE',2),('FAIM',0),('FAMINE',3)]:
 msg.append(('    RATIONS    --    /    '+state.ljust(13)+' ',col))
msg.extend([('A REPAS  C POTION  D REPOS  B RETOUR',1),('DEJA 99 POTIONS',0)])
assert len(msg)==132
for item in ['POTION DE SOIN','RATION','ANKH','PARCHEMIN DE PLAN']:
 msg.append((' '+item.ljust(20)+'-- OR   RESTE --   ',1))
msg.extend([('STICK CHOISIR   A ACHETER   B SORTIR',0),('ARTICLE EPUISE',3),('PAS ASSEZ D OR',3),('OBJET DEJA PORTE OU SAC PLEIN',3),('POTION ACHETEE',2),('RATION ACHETEE',2),('ANKH ACHETEE',2),('PLAN REVELE    /    B POUR LE VOIR',2)])
assert len(msg)==144
msg.extend([('   NIVEAU --     XP --/--    SAC       ',1),('      NIVEAU SUPERIEUR  --              ',0)])
assert len(msg)==146
msg.extend([('TENGU BONDIT    /    SUIVEZ LE',0),('TENGU LANCE UN PROJECTILE',3),('GAZ ET CHOC   /   RECULEZ DE 2 CASES',3),('GAZ TOXIQUE   -3 PV',3),('LE ROI INVOQUE DEUX MORTS VIVANTS',3),('DEUX POINGS PROTEGENT YOG',3),('RENFORT TOUCHE',0),('RENFORT VAINCU',2)])
assert len(msg)==154
msg.extend([('COFFRE   +4 OR',0),('COFFRE   +4 OR   +1 POTION',2)])
assert len(msg)==156
msg.extend([('REPOS   /   UN PV EN DIX TOURS',2),('REPOS INTERROMPU',1),('VIE AU MAXIMUM',2),('FAMINE   /   MANGEZ AVANT LE REPOS',3),('TROP DANGEREUX POUR SE REPOSER',3),('BLESSE   /   REPOS INTERROMPU',3),('STICK OU BOUTON POUR INTERROMPRE',0)])
assert len(msg)==163
for item in ['ARME','ARMURE']:
 msg.append(('   '+item.ljust(11)+'+--   PARCHEMINS   --    ',2))
msg.extend([('A AMELIORER   D RUNES   B FIN',1),('AUCUN PARCHEMIN DISPONIBLE',3),('NIVEAU MAXIMUM   /   +3',0),('ARME AMELIOREE',2),('ARMURE AMELIOREE',2),('HAUT FIOLES  BAS TOME   G ET D FORGE',0)])
msg.append(('COFFRE   +4 OR   +1 PARCHEMIN',0))
assert len(msg)==172
import itertools
Path("flasks.bin").write_bytes(b"".join(bytes(t) for t in itertools.permutations(range(4))))
for title,palno in [('OR',0),('RUBIS',3),('JADE',2),('AZUR',5)]:
 msg.append(('    FIOLE '+title.ljust(10)+' STOCK --           ',palno))
msg.extend([('GUERISON   /   VIE MAXIMALE',2),('FORCE   /   +1 AU CONTACT',0),('VISION   /   20 TOURS SUR LE PLAN',1),('PURETE   DISSIPE LE GAZ  5 TOURS',2),('AUCUNE FIOLE DE CETTE COULEUR',3),('GUERISON   /   VIE RESTAUREE',2),('FORCE   /   +1 AU CONTACT',0),('VISION   /   ENNEMIS SUR LE PLAN',2),('PURETE   /   PROTEGE DU GAZ',2),('EFFET INCONNU   /   BOIRE POUR SAVOIR',4),('A BOIRE   C ROSEE   D PLANTER   B RETOUR',1),(' RATIONS --  VUE   -- GAZ  -- FORCE -- ',1)])
assert len(msg)==188
msg.extend([('CRABE   /   DOUBLE PAS',3),('SQUELETTE   /   ECLATS   -2 PV',3),('CHAUVE SOURIS   DIAGONALE ET VOL DE VIE',3),('MOINE   /   DESARME DEUX TOURS',3),('SUCCUBE   /   CHARME DEUX TOURS',3),('CHARME   /   ATTAQUE PERDUE',1)])
assert len(msg)==194
msg.extend([('FOUDRE   /   D POUR DESARMER',0),('POISON   /   D POUR DESARMER',0),('FEU   /   D POUR DESARMER',0),('FOUDRE   /   -4 PV',3),('POISON   /   -1 PV DURANT 4 TOURS',3),('EN FEU   /   CHERCHEZ DE L EAU',3),('FEU ETEINT',2)])
Path("pieges.bin").write_bytes(words([ord(c)+0x3000 for c in 'POISON 0   FEU 0']))
assert len(msg)==201
msg.extend([('PUITS DE SANTE   /   A BOIRE',2),('PUITS   /   VIE ET SATIETE RETABLIES',2)])
assert len(msg)==203
msg.extend([('FANTOME   /   A PARLER',2),('RAPPORTE MA ROSE   /   SALLE CENTRALE',0),('LIBERE CET ETAGE DES QUATRE RATS',0),('ROSE SECHEE   /   A RAMASSER',2),('ROSE TROUVEE   /   RETOUR AU FANTOME',2),('CADEAU DU FANTOME   /   ARME +1',0),('CADEAU DU FANTOME   /   ARMURE +1',0),('STICK CHOISIR   A PRENDRE   B RETOUR',1)])
assert len(msg)==211
msg.extend([('TOME   /   BATTEZ TENGU AU NIVEAU 10',0),('MAITRISE DEJA CHOISIE',0)])
paths=[('GLADIATEUR','COUPS CONSECUTIFS +1 A +3'),('BERSERKER','+4 SI VIE AU TIERS'),('MAGE COMBAT','CONTACT RECHARGE'),('SORCIER','+2 PV PAR ENNEMI VAINCU'),('ASSASSIN','+3 CONTRE ENNEMI INTACT'),('COUREUR','UN PAS SUR DEUX SANS RIPOSTE'),('TIREUSE','TIR RENFORCE +2'),('GARDIENNE','HERBE DONNE ARMURE +2')]
Path('voies.bin').write_bytes(words([ord(c)+0x2000 for title,_ in paths for c in title.ljust(12)]))
for title,effect in paths:msg.append((title+' / '+effect,2))
msg.extend([('STICK CHOISIR  A APPRENDRE  B RETOUR',1),('B RETOUR',1)])
assert len(msg)==223
msg.extend([('MIMIQUE   /   ATTENTION AU COFFRE',3),('TUEZ LE MIMIQUE AVANT DE FOUILLER',0),('COFFRE BLOQUE   /   LIBEREZ UNE CASE',1),('MIMIQUE   /   BUTIN ET 6 OR EN BONUS',2)])
assert len(msg)==227
msg.extend([('B PUIS C   GAUCHE ARME  DROITE ARMURE',1),('TOME DE MAITRISE   /   B PUIS C PUIS BAS',2),('FIOLES   /   B PUIS C PUIS HAUT',1),('B   /   DUREE RESTANTE DANS LE SAC',1),('APRES LE COMBAT   /   A SUR LE COFFRE',1)])
assert len(msg)==232
msg.extend([('COURANT D AIR   /   D POUR FOUILLER',0),('PASSAGE SECRET DECOUVERT',2)])
assert len(msg)==234
msg.extend([('HERBE   /   GRAINE DE SOLEIL',2),('HERBE   /   GRAINE DE FEU',0),('HERBE   /   RESERVE DE GRAINES PLEINE',1),('ROSEE   /   VIE RESTAUREE',2)])
assert len(msg)==238
msg.extend([('     GRAINE DE SOLEIL   STOCK --        ',2),('     GRAINE DE FEU      STOCK --        ',0),('PLANTER ICI   /   REPASSER POUR ACTIVER',1),('PLANTE ACTIVE   /   D POUR ARRACHER',3),('PLUS DE GRAINES DE CE TYPE',3),('CHERCHEZ DU SOL NU HORS ARENE',3),('UNE PLANTE EXISTE DEJA',3),('PLANTE EN TERRE   /   ECARTEZ VOUS',2),('PLANTE ARRACHEE',1),('SOLEIL   /   RESTEZ SUR PLACE',2),('FLEUR DE FEU   /   VOUS BRULEZ',3),('UN MONSTRE A PIETINE VOTRE PLANTE',3),('FLEUR DE FEU   /   ENNEMI BRULE',0),('A ICI  C LANCER  D ARRACHER  B RETOUR',1)])
assert len(msg)==252
msg.extend([('CHAUDRON   /   A PREPARER UNE FIOLE',0),('SOLEIL X3   GUERISON    STOCK --        ',2),('FEU    X3   PURETE      STOCK --        ',0),('STICK CHOISIR  A BRASSER  B RETOUR',1),('CHAUDRON EPUISE',4),('IL FAUT TROIS GRAINES IDENTIQUES',3)])
for c in ['OR','RUBIS','JADE','AZUR']:msg.append(('ALCHIMIE   /   FIOLE '+c+' +1',2))
assert len(msg)==262
msg.extend([('     RUNE KA          STOCK   --        ',0),('     RUNE YR          STOCK   --        ',5),('EFFET INCONNU   /   LIRE POUR SAVOIR',4),('TELEPORTATION   /   SALLE LIBRE',2),('CARTOGRAPHIE   PLAN PIEGES ET SECRETS',2),('STICK   A LIRE   C GRAVER   B RETOUR',1),('PLUS DE PARCHEMIN DE CETTE RUNE',3),('PLAN ET SECRETS REVELES  B POUR VOIR',2),('TELEPORTATION',2),('TELEPORTATION IMPOSSIBLE ICI',3)])
assert len(msg)==272
for i,title in enumerate(['FIOLES','RUNES','PLANTATION','AMELIORATION','TOME DE MAITRISE','VISEE','LANCER LE REPOS','PROVISIONS']):
 msg.append(('RACCOURCI '+str(i+1)+'/8   '+title,2))
msg.append(('A OUVRIR  C AIDE  D JOURNAL  B FIN',1))
assert len(msg)==281
for desc in ['RAT   MORSURE','GNOLL   CONTOURNE LES MURS','CRABE   DOUBLE PAS','SQUELETTE   EXPLOSE A SA MORT','CHAUVE SOURIS   VOL DE VIE','MOINE   DESARMEMENT','SUCCUBE   CHARME','MIMIQUE   COFFRE VIVANT','GOO   SE SOIGNE DANS L EAU','TENGU   TIR ET TELEPORTATION','DM 300   GAZ ET CHARGE','ROI NAIN   APPEL DE GARDES','YOG   PROTEGE PAR SES POINGS','GARDE   UN PAS SUR DEUX','POING PUTREFIE   ACIDE','POING DE FEU   TIR A DISTANCE']:
 msg.append((' '+desc.ljust(31)+'PV ---  ',2))
msg.append(('X CIBLE   STICK CHANGER   B RETOUR',1))
assert len(msg)==298
msg.extend([('FABRICANT DE BAGUETTES   A PARLER',0),('POUSSIERE AU SUD DU CENTRE',1),('GRAINE DE BAIE AU SUD DU CENTRE',1),('OBJET DU FABRICANT   A RAMASSER',0),('OBJET TROUVE   RETOUR AU FABRICANT',2),('BAGUETTE DE FEU   +2 DEGATS AU TIR',0),('REPOUSSE   +2 PV A CHAQUE TIR',2),('STICK CHOISIR   A PRENDRE   B RETOUR',1),('FEU   TIRS RENFORCES',0),('REPOUSSE   LES TIRS SOIGNENT',2)])
assert len(msg)==308
pages38=[
 ('FIOLES','4 COULEURS','IDENTIFIER PAR','BOISSON OU CUVE','STICK CHOISIR','A BOIRE  C ROSEE','B ANNULER'),
 ('RUNES','KA OU YR','A LIRE','C GRAVER','ARME EN MAIN','DEFINITIF','B RETOUR'),
 ('PLANTATION','A SUR SOL NU','C LANCER','STICK 1 A 3 PAS','A CONFIRMER','D ARRACHER','B ANNULER'),
 ('AMELIORATION','B C PUIS COTES','A RENFORCER','AVEC PARCHEMIN','C EQUIPEMENT','D RUNES','B RETOUR'),
 ('MAITRISE','BATTEZ TENGU','POUR LE TOME','CHOIX DEFINITIF','STICK CHOISIR','A APPRENDRE','B ANNULER'),
 ('VISEE','X SUR LE PLAN','STICK CHOISIR','A TIRER','C EXAMINER','SANS TIRER','B ANNULER'),
 ('REPOS','10 TOURS PAR PV','SURVEILLEZ','VOTRE FAIM','RISQUE DE COUP','STICK OU TOUCHE','POUR ARRETER'),
 ('PROVISIONS','A MANGER','C DEPOT AU SOL','D REPOS','HAUT FIOLES','BAS TOME','COTES RENFORCER'),
 ('SAUVEGARDE','DANS LE SAC','GAUCHE SAUVE RAM','DROITE LIT RAM','HAUT SUR CARTE','BAS LIT CARTE','A CONFIRMER'),
 ('EXPLORATION','STICK BOUGER','OU FRAPPER','A INTERAGIR','B SAC  C SOIN','D FOUILLE','B LONG RACCOURCI')]
guide38=[]
for n,page in enumerate(pages38,1):
 assert len(page)==7 and all(len(line)<=16 for line in page),page
 msg.append(('GUIDE   '+str(n)+'/20   '+page[0],2))
 for k,line in enumerate(page):
  guide38.extend(ord(c)+4096*(0 if not k else 2 if k>=4 else 1) for c in line.center(16))
msg.append(('STICK PAGE   B OU C RACCOURCIS',1))
more65=[
 ('JARDIN','J SUR LE PLAN','FLEUR SOLAIRE','A RECOLTER','3 SOL ET 1 RA','CHAUDRON PRES','DE L ENTREE'),
 ('BIBLIOTHEQUE','L SUR LE PLAN','A OUVRIR','KA OU YR','A PRENDRE','B ANNULER','UNE SEULE RUNE'),
 ('PENOMBRE','T SUR LE PLAN','VUE A 3 CASES','A ALLUMER','60 TOURS','VUE A 7 CASES','TOR TEMPS RESTE'),
 ('JOURNAL','B LONG PUIS D','SUIVI DE QUETES','STICK POUR VOIR','LES BONUS ACTIFS','B OU D RETOUR','SANS PERDRE TOUR'),
 ('ARMURE ROYALE','APRES LE ROI','B LONG PUIS D','DROITE PUIS A','3 PV MINIMUM','COUT UN TIERS','B POUR ANNULER'),
 ('TECHNIQUES','STICK PUIS A','BOND OU FUMEE','A POUR FRAPPER','FEU OU LAMES','SUR LES MONSTRES','HORS GARDIENS'),
 ('EFFETS','B LONG PUIS D','C DUREES','A CARNET','PUIS A PLANTES','B RETOUR','SANS PERDRE TOUR'),
 ('RAPPEL','B LONG ET HAUT','DERNIERE FIOLE','OU RUNE UTILISEE','A CONFIRMER','B RETOUR','ROSEE INCLUSE')]
extra197=[
 ('EQUIPEMENT','B C GAUCHE C','C CHANGE DE TYPE','STICK CHOISIR','A EQUIPER','COUT UN TOUR','B ANNULER'),
 ('PIEGES','D FOUILLER','X SUR LE PLAN','D DESARMER','MARCHE ARRETEE','RELACHER AVANT','DE TRAVERSER')]
for page in more65+extra197:
 assert len(page)==7 and all(len(line)<=16 for line in page)
 for k,line in enumerate(page):
  guide38.extend(ord(c)+4096*(0 if not k else 2 if k>=4 else 1) for c in line.center(16))
Path('guide.bin').write_bytes(words(guide38))
assert len(msg)==319
msg.extend([('CHOC DANS 2 TOURS   RAYON 2 CASES',0),('CHOC AU PROCHAIN TOUR   RAYON 2 CASES',3)])
assert len(msg)==321
msg.extend([('CLE DE FER   A PRENDRE',0),('COFFRE A SERRURE   A OUVRIR',0),('CLE DE FER   COFFRE AU CENTRE',2),('CLE DANS LA SALLE NORD EST',1),('CLE DANS LA SALLE SUD OUEST',1),('TRESOR   +15 OR',0)])
assert len(msg)==327
msg.extend([('ANNEAU DE TROC   PRIX REDUITS DE 2',0),('ANNEAU DE SATIETE   FAIM RALENTIE',2),('STICK CHOIX   A EQUIPER   B RETOUR',1),('TROC EQUIPE   +15 OR',0),('SATIETE EQUIPEE   +15 OR',2)])
assert len(msg)==332
msg.extend([('FORGERON   A PARLER',0),('OR SOMBRE   A EXTRAIRE',0),('3 FILONS   NORD EST   CENTRE   SUD OUEST',1),('5 MINERAIS   RESTE DEUX FILONS',0),('10 MINERAIS   RESTE UN FILON',0),('15 MINERAIS   RETOUR AU FORGERON',2),('LAME AFFUTEE   +2 AU CONTACT',0),('MAILLE TREMPEE   -2 DEGATS RECUS',2),('STICK CHOISIR   A FORGER   B RETOUR',1),('LAME AFFUTEE',0),('MAILLE TREMPEE',2)])
assert len(msg)==343
msg.append(('Z ENDORMI   SURPRISE +2   B RETOUR',1))
assert len(msg)==344
msg.append((' '+'SCORPION   TIR DE 2 A 5 CASES'.ljust(31)+'PV ---  ',2))
msg.extend([('EN JOUE  DARD 00 PV   CHANGEZ DE CASE   ',3),('DARD DU SCORPION',3),('DARD ESQUIVE',2)])
assert len(msg)==348
msg.extend([('TIR INTERROMPU   SCORPION DESARME',2),('SCORPION   RECHARGE',0)])
assert len(msg)==350
msg.extend([('DIABLOTIN   A PARLER',0),('JETONS REUNIS   RETOUR AU DIABLOTIN',2),('ENCORE UN MOINE   CITE 17 A 19',0),('ENCORE DEUX MOINES   CITE 17 A 19',0),('TROIS JETONS DE MOINES   CITE 17 A 19',1),('LA CITE EST DEJA LIBEREE',2)])
assert len(msg)==356
msg.extend([('ANNEAU MAUDIT   TIR +3   FAIM +1',3),('GARDER TON ANNEAU ET RECEVOIR 40 OR',0),('STICK CHOIX   A ACCEPTER   B RETOUR',1),('ANNEAU LIE   TIR +3   FAIM +1',3),('JETONS VENDUS   +40 OR',0),('ANNEAU MAUDIT   REMPLACEMENT BLOQUE',3),('LIE AU DOIGT   STICK CHOIX   A   B',1)])
assert len(msg)==363
msg.extend([('A ACHAT   B SORTIR   D PURIFIER',1),('LEVER LA MALEDICTION POUR 30 OR',0),('TIR +3   FAIM NORMALE   A OUI   B NON',2),('ANNEAU PURIFIE   TIR +3',2),('PURIFICATION   30 OR NECESSAIRES',3)])
assert len(msg)==368
msg.extend([('JOURNAL   MISSIONS ACCEPTEES',2),('A DEGATS   C EFFETS   B OU D RETOUR',1)])
book58=[
 ('MISSIONS',0),('----------------',4),('ETAGE / OBJECTIF',5),('..............',4),
 ('02 ROSE CENTRE',1),('02 QUATRE RATS',1),('02 AU FANTOME',0),('02 ARME +1',2),('02 ARMURE +1',2),
 ('07 POUSSIERE',1),('07 GRAINE BAIE',1),('07 AU FABRICANT',0),('07 FEU',2),('07 REPOUSSE',2),
 ('12 AU FORGERON',0),('12 UN FILON',1),('12 DEUX FILONS',1),('12 TROIS FILONS',1),('12 LAME +2',2),('12 MAILLE +2',2),
 ('17 AU DIABLOTIN',0),('17 UN MOINE',1),('17 DEUX MOINES',1),('17 TROIS MOINES',1),('17 MARCHE CONCLU',2)]
assert len(book58)==25 and len(msg)==370
book58.extend([('EQUIPEMENT',0),('ARME +0 ARMURE+0',1),('FORGE   AUCUNE',4),('LAME   MELEE +2',2),('MAILLE  GARDE +2',2),
 ('BAGUETTE  NON',4),('FEU   TIR +2',2),('TIR   SOIN +2',2),
 ('ANNEAU   AUCUN',4),('TROC  PRIX -2',0),('SATIETE  FAIM /2',2),('MAUDIT  TIR +3',3),('PURIFIE  TIR +3',5),
 ('FAIM +1 PAR TOUR',3),('BOUTIQUE  30 OR',0),('TIR BONUS +0',1)])
assert len(book58)==41
book58.extend([('A ARMURE ROYALE',2),('ARMURE ROYALE',0),('GUERRIER',1),('MAGE',1),('VOLEUR',1),('CHASSEUSE',1),('COUT    00 PV   ',3),('GARDE +1',2),('AU CONTACT',1),('APRES   00 PV   ',2),('B EQUIPEMENT',1),('PV INSUFFISANTS',3),('3 PV MINIMUM',3)])
msg[369]=('A DEGATS   STICK EQUIPEMENT   B RETOUR',1)
msg.extend([('OBJETS EQUIPES   BONUS PERMANENTS',2),('STICK MISSIONS   B OU D RETOUR',1)])
assert len(book58)==54
book58.extend([('EFFETS EN TOURS',0),('VUE 00  GAZ 00  ',2)])
book58.extend([(s.ljust(12)+'00  ',1) for s in ['POISON','BRULURE','ACIDE','DESARMEMENT','CHARME']])
assert len(book58)==61
book58.append(('IDENTIFICATION',0))
for family in ('OR','RUBIS','JADE','AZUR'):
 for i,label76 in enumerate(('INCONNU','GUERISON','FORCE','VISION','PURETE')):
  book58.append((family.ljust(7)+label76,2 if i else 4))
for family in ('KA','YR'):
 for i,label76 in enumerate(('INCONNU','TELEPORT','PLAN')):
  book58.append((family.ljust(7)+label76,2 if i else 4))
assert len(book58)==88
book58.extend([('HERBIER',0),('SOL 0 FEU 0 RA 0',1),('AUCUNE PLANTE',4),('SOLEIL EN TERRE',2),('FEU EN TERRE',3),('RACINE EN TERRE',0),('ETAGE       00  ',1),('GARDE       00  ',2),('SOIN TOURS  00  ',2),('B RETOUR',1),('ETAGE       --  ',4)])
assert len(book58)==99
book58.append(('02 RAT FETIDE',3))
assert all(len(line)<=16 for line,col in book58)
Path('journal.bin').write_bytes(words([ord(c)+col*4096 for line,col in book58 for c in line.center(16)]))
assert len(msg)==372
msg.extend([('JARDIN SOLAIRE   A RECOLTER',0),('TROIS SOLEILS ET UNE RACINE',2),('LIBERE TROIS PLACES POUR LE SOLEIL',3)])
assert len(msg)==375
msg.extend([('BIBLIOTHEQUE   A CHOISIR',0),('UN SEUL LIVRE   RUNE KA',0),('UN SEUL LIVRE   RUNE YR',5),('STICK CHOIX   A PRENDRE   B RETOUR',1),('RUNE KA AJOUTEE AU SAC',2),('RUNE YR AJOUTEE AU SAC',2)])
assert len(msg)==381
msg.extend([('TORCHE   A ALLUMER POUR 60 TOURS',0),('TORCHE ALLUMEE   60 TOURS',0),('LA TORCHE S ETEINT',3)])
assert len(msg)==384
for j,page in enumerate(more65[:4],11):msg.append(('GUIDE   '+str(j)+'/20   '+page[0],2))
assert len(msg)==388
msg.extend([('ARMURE DE CLASSE   GARDE ACTIVE',2),('B RETOUR A L EQUIPEMENT',1)])
assert len(msg)==390
msg.extend([('BOND   CHOISIS UNE DIRECTION',2),('BOND HAUT   A SAUTER   B RETOUR',1),('BOND BAS   A SAUTER   B RETOUR',1),('BOND GAUCHE   A SAUTER   B RETOUR',1),('BOND DROITE   A SAUTER   B RETOUR',1),('DEUX CASES   COUT UN TIERS DES PV',0),('BOND HEROIQUE',2),('BOND IMPOSSIBLE   VOIE BLOQUEE',3),('TROIS PV MINIMUM',3)])
assert len(msg)==399
msg.extend([('A TERRE EN FUSION   B RETOUR',2),('FEU ET ARRET   COUT UN TIERS DES PV',0),('TERRE EN FUSION   ENNEMIS FIGES',2),('AUCUN ENNEMI ORDINAIRE VISIBLE',3)])
assert len(msg)==403
msg.extend([('FUMEE   CHOISIS UNE DIRECTION',2),('FUMEE HAUT   A SAUTER   B RETOUR',1),('FUMEE BAS   A SAUTER   B RETOUR',1),('FUMEE GAUCHE   A SAUTER   B RETOUR',1),('FUMEE DROITE   A SAUTER   B RETOUR',1),('TROIS CASES   COUT UN TIERS DES PV',0),('FUMEE   DISPARITION',2),('FUMEE   DESTINATION IMPOSSIBLE',3)])
assert len(msg)==411
msg.extend([('A LAMES SPECTRALES   B RETOUR',2),('ARME DE MELEE   COUT UN TIERS DES PV',0),('VOLEE DE LAMES SPECTRALES',2)])
assert len(msg)==414
for j,page in enumerate(more65[4:6],15):msg.append(('GUIDE   '+str(j)+'/20   '+page[0],2))
assert len(msg)==416
msg.extend([('     ROSEE  00 / 10     SOIN  00 PV'.ljust(40),2),('A TOUT BOIRE    B RETOUR',1),('PLUS DE SECOURS SI TU BOIS   A OU B',3),('LA FIOLE DE ROSEE EST VIDE',4),('VIE DEJA AU MAXIMUM',4),('ROSEE   LA FIOLE EST VIDE',2)])
import math
Path('rosee.bin').write_bytes(bytes(min(h,math.ceil(v**math.log10(20)/20*h)) for h in range(30,96,5) for v in range(11)))
assert len(msg)==422
msg.extend([('VUE DES ENNEMIS   GAZ PROTECTION',2),('B OU C   RETOUR AU VOLET PRECEDENT',1)])
assert len(msg)==424
msg.extend([('FIOLES ET RUNES   CETTE PARTIE',2),('B OU C   RETOUR AUX EFFETS',1)])
assert len(msg)==426
for item77 in ['FIOLE OR','FIOLE RUBIS','FIOLE JADE','FIOLE AZUR','RUNE KA','RUNE YR','ROSEE']:
 msg.append(('HAUT  '+item77+'   A OUVRIR   B RETOUR',1))
assert len(msg)==433
for j,page in enumerate(more65[6:],17):msg.append(('GUIDE   '+str(j)+'/20   '+page[0],2))
assert len(msg)==435
msg.extend([('SOLEIL   STICK POUR VISER',2),('FEU   STICK POUR VISER',3),('A LANCER   B RETOUR   PORTEE 3',1),('OBSTACLE OU SOL IMPROPRE',3),('GRAINE LANCEE',2)])
assert len(msg)==440
msg.extend([('     GRAINE DE RACINE   STOCK --        ',0),('RACINE   STICK POUR VISER',0),('RACINE   RESTEZ SUR PLACE',2),('RACINE   CHOC ABSORBE',2)])
assert len(msg)==444
msg.extend([('RACINE   BOUGER BRISE LA GARDE',2),('B OU C   RETOUR AU CARNET',1)])
assert len(msg)==446
msg.extend([('A REPAS +5 PV   C POTION D REPOS B SAC',1),('A REPAS +1 CHARGE C POTION D REPOS B SAC',1)])
assert len(msg)==448
for hero89 in ('GUERRIER','MAGE','VOLEUR','CHASSEUSE'):
 msg.append((('  '+hero89.ljust(10)+'TOURS 00000   GRAINE 00000').ljust(40),2))
msg.extend([('A REJOUER   B MENU   C REPRISE RAM',1),('A OU B   MENU PRINCIPAL',1)])
assert len(msg)==454
for mode93 in ('NORMAL','DEFI'):
 for relic93 in ('NON','OUI'):
  msg.append((('   GARDIENS 0/5   AMULETTE '+relic93+'   '+mode93).ljust(40),2))
assert len(msg)==458
for direction107 in ('DROITE','GAUCHE','BAS','HAUT'):
 msg.append(('PASSAGE SECRET   /   COFFRE '+direction107,2))
assert len(msg)==462
msg.append(('COFFRE   +4 OR   +1 RATION',0))
assert len(msg)==463
msg.append(('PASSERELLE   /   RESTEZ SUR LES PLANCHES',1))
assert len(msg)==464
msg.extend([('A  DESARMER ET PLANTER   B  ANNULER',2),('PIEGE DESARME   /   GRAINE PLANTEE',2)])
assert len(msg)==466
msg.extend([('DECHARGE   /   ENNEMI -4 PV',2),('VENIN   /   ENNEMI -3 PV',2),('FLAMMES   /   ENNEMI -5 PV',2),('PIEGE   /   ENNEMI VAINCU',2)])
assert len(msg)==470
for trap114 in ('FOUDRE','VENIN','FEU'):
 msg.append((trap114+'   D DESARMER OU ATTIRER ENNEMI',3))
assert len(msg)==473
msg.extend([('EAU PROCHE   /   D POUR SE RINCER',2),('RINCE   /   FEU ET ACIDE ETEINTS',2)])
assert len(msg)==475
msg.append(('GOO DANS L EAU   /   +1 PV PAR TOUR',3))
assert len(msg)==476
msg.append(('EAU +2   STICK  A TIR  C VOIR  B FIN',2))
assert len(msg)==477
msg.extend([('DEGATS 00   STICK  A TIR  C VOIR  B FIN'.ljust(40),0),('DEGATS 00  EAU +2  A TIR  C VOIR  B FIN'.ljust(40),0)])
assert len(msg)==479
msg.append(('SCORPION RECULE   UN TOUR DE REPIT'.ljust(40),2))
assert len(msg)==480
msg.extend([('EN JOUE  BOUGEZ OU TIREZ     B RETOUR',3),
 ('RECHARGE  UN TOUR LIBRE      B RETOUR',2),
 ('PEUT RECULER AU CONTACT      B RETOUR',1),
 ('ECLATS A VOTRE PORTEE -2 PV  B RETOUR',3),
 ('HORS DE PORTEE DES ECLATS    B RETOUR',2),
 ('SURVOLE DALLES ET PLANTES    B RETOUR',1),
 ('ENTRAVE PRETE AU CONTACT     B RETOUR',3),
 ('ENTRAVE EN RECHARGE          B RETOUR',1)])
assert len(msg)==488
msg.append(('SQUELETTE ABATTU   ECLATS -2 PV'.ljust(40),3))
assert len(msg)==489
msg.append(('CHAUVE SOURIS   POTION DE SOIN +1'.ljust(40),2))
assert len(msg)==490
msg.append(('BUTIN   UNE RATION DE PLUS'.ljust(40),2))
assert len(msg)==491
msg.extend([('DESARME  1 TOUR   BONUS D ARME SUSPENDU',3),
 ('DESARME  2 TOURS  BONUS D ARME SUSPENDU',3),
 ('CHARME  1 TOUR   EVITEZ LE CONTACT',3),
 ('CHARME  2 TOURS  EVITEZ LE CONTACT',3),
 ('CHARME   TIR BLOQUE   C VOIR  B RETOUR',3)])
assert len(msg)==496
def gear137(desc,col=2):
 assert len(desc)<=32
 return (desc.ljust(32)+'GRADE +0',col)
msg.extend([gear137('ARME INITIALE   DEGATS NORMAUX',0),
 gear137('DAGUE  +2 DE 1 A 6 PV  SINON -1'),
 gear137('MASSE  +2 DES 7 PV  SINON -1'),
 ('EN MAIN   C ARMURES   B RETOUR',1),
 ('A EQUIPER 1 TOUR  C CHANGER  B RETOUR',0),
 ('FERME   COFFRE ENTREE ETAGE 1   B FIN',3),
 ('FERME   COFFRE CENTRAL ETAGE 1   B FIN',3),
 ('ARME EQUIPEE',2),
 ('A RENFORCER  C ARMES  D RUNES  B FIN',1)])
assert len(msg)==505
msg.extend([gear137('ARMURE INITIALE  NEUTRE',0),
 gear137('CUIR  -1 DE 1 A 3  SINON +1'),
 gear137('PLAQUE  -1 DES 4  SINON +1'),
 ('PORTEE   C ARMES   B RETOUR',1),
 ('FERME   COFFRE ENTREE ETAGE 2   B FIN',3),
 ('FERME   COFFRE CENTRAL ETAGE 2   B FIN',3),
 ('ARMURE EQUIPEE',2),
 ('A RENFORCER  C ARMURES  D RUNES  B FIN',1)])
assert len(msg)==513
msg.extend([('DAGUE TROUVEE   B  C  GAUCHE  C',2),
 ('MASSE TROUVEE   B  C  GAUCHE  C',2),
 ('CUIR TROUVE     B  C  DROITE  C',2),
 ('PLAQUE TROUVEE  B  C  DROITE  C',2)])
assert len(msg)==517
msg.extend([('DAGUE -1 AU CONTACT   STICK  B RETOUR',3),
 ('DAGUE +2 AU CONTACT   STICK  B RETOUR',2),
 ('MASSE -1 AU CONTACT   STICK  B RETOUR',3),
 ('MASSE +2 AU CONTACT   STICK  B RETOUR',2)])
assert len(msg)==521
msg.extend([('KA  VAMPIRE   +2 PV PAR MORT AU CONTACT',2),
 ('YR  FOUDRE   +2 SI ENNEMI DANS L EAU',2),
 ('A GRAVER  1 RUNE  DEFINITIF   B RETOUR',1),
 ('ARME DEJA GRAVEE   B RETOUR',3),
 ('RUNE MANQUANTE   B RETOUR',3),
 ('GRAVURE VAMPIRE',2),('GRAVURE FOUDRE',2),
 ('VAMPIRE   VIE RECUPEREE',2)])
assert len(msg)==529
msg.extend([('EN MAIN  VAMPIRE   C ARMURES  B RETOUR',2),
 ('EN MAIN  FOUDRE    C ARMURES  B RETOUR',2),
 ('VAMPIRE   A EQUIPER 1 TOUR   B RETOUR',0),
 ('FOUDRE    A EQUIPER 1 TOUR   B RETOUR',0),
 *((('  '+item.ljust(20)+'STOCK   --').ljust(40),1) for item in ('ARME INITIALE','DAGUE','MASSE')),
 ('DEJA GRAVEE   VAMPIRE   B RETOUR',3),
 ('DEJA GRAVEE   FOUDRE    B RETOUR',3)])
assert len(msg)==538
msg.append(('TELEPORTATION   T SUR LE PLAN',2))
assert len(msg)==539
msg.append(('GUERISON  +00 PV   SOIGNE POISON ACIDE'.ljust(40),2))
assert len(msg)==540
msg.extend([('GAZ ACTIF   CHOC DANS 2 TOURS  RAYON 2',3),('GAZ ACTIF   CHOC AU PROCHAIN TOUR',3)])
assert len(msg)==542
msg.extend([('MANQUE 1 GRAINE    STICK   B RETOUR',3),
 ('MANQUE 2 GRAINES   STICK   B RETOUR',3),
 ('MANQUE 3 GRAINES   STICK   B RETOUR',3)])
assert len(msg)==545
msg.extend([('TUEZ LE RAT FETIDE AU CENTRE',3),(' '+'RAT FETIDE  GAZ A 7 PV'.ljust(31)+'PV ---  ',3)])
assert len(msg)==547
msg.append(('GAZ PARALYSANT   UN TOUR PERDU',3))
assert len(msg)==548
msg.extend([('TIR POUR EVITER LE GAZ   B RETOUR',3),('PLUS DE GAZ   B RETOUR',2)])
assert len(msg)==550
for hp in (58,28):
 for dest in ('EST','OUEST'):
  msg.append((f'BOND {dest} A {hp} PV   B RETOUR',3))
msg.append(('PLUS DE BOND   B RETOUR',2))
assert len(msg)==555
msg.extend([('YOG SANS PROTECTION   B RETOUR',2),('1 POING   DEGATS DIVISES PAR 2',3),('2 POINGS   DEGATS DIVISES PAR 4',3),('ACIDE AU CONTACT   B RETOUR',3),('EAU +1 PV SI NON TOUCHE   B RETOUR',3)])
assert len(msg)==560
msg.append(('ENFLAMME AU CONTACT SAUF DANS L EAU',3))
assert len(msg)==561
msg.extend([('GARDEZ GOO HORS DE L EAU',2),('DANS L EAU   GOO RECUPERE 1 PV',3),('PURETE CONTRE GAZ   CHOC MAINTENU',3),('PURETE POUR EVITER LE GAZ',2),('PROTEGE DU GAZ   ATTENTION AU CHOC',2),('ARMURE -2   VISEZ PENDANT LA CHARGE',3),('CHARGE   ARMURE INACTIVE',2),('AU CONTACT   FRAPPE CHAQUE TOUR',3),('PROCHAIN TOUR   GARDE IMMOBILE',2),('PROCHAIN TOUR   POURSUITE',3)])
assert len(msg)==571
for s in ('GUERRIER   STICK VERS LE RAT POUR TAPER','MAGE   B SAC   A VISER   C EXAMINER','VOLEUR   B PUIS A   A LANCER UN DARD','CHASSEUSE   B A A   BOOMERANG','SUR LE COFFRE   A POUR OUVRIR','B   PLAN ET SAC   B POUR REVENIR','D   FOUILLER LES CASES VOISINES'):
 msg.append((s,2))
assert len(msg)==578
msg.extend([('GAUCHE DROITE   PAS     HAUT BAS   +/-',2),('A   VALIDER      B   ANNULER',1)])
msg.extend(('PAS DE '+str(10**i),0) for i in range(5))
assert len(msg)==585
msg.append(('AMULETTE   LES SURVIVANTS VOUS CHASSENT',3))
msg.extend((f'{n} ENNEMI'+('S' if n>1 else '')+'   D GUIDE   A MONTER   C SOIN',0) for n in range(1,5))
assert len(msg)==590
msg.append(('PIEGE   RELACHEZ ET CONFIRMEZ LE PAS',3))
assert len(msg)==591
for j,page in enumerate(extra197,19):msg.append((f'GUIDE   {j}/20   '+page[0],2))
assert len(msg)==593
msg.extend([('RELACHEZ   UNE SEULE DIRECTION',3),('RELACHEZ   UN SEUL BOUTON',3)])
assert len(msg)==595
msg.extend([(s,3) for s in (
 'POISON  -1 PV   TOURS RESTANTS 0',
 'BRULURE  -1 PV   TOURS RESTANTS 0',
 'ACIDE  -1 PV   TOURS RESTANTS 0',
 'POING DE FEU   TIR  -2 PV',
 'POING DE FEU   CONTACT  -2 PV',
 'POING PUTREFIE   CONTACT  -2 PV',
 'ATTAQUE AU CONTACT',
 'FAMINE  -1 PV',
 'PIEGE DE FEU  -1 PV',
 'PIEGE ELECTRIQUE  -4 PV',
 'POISON ET BRULURE  -2 PV',
 'PIEGE A POISON   4 TOURS',
 '')])
msg.extend([('SIX DERNIERES PERTES DE PV',2),('A OU B   RETOUR AU JOURNAL',1)])
msg.extend([('ATTAQUE MANQUEE',1),('ESQUIVE',2)])
msg.extend([('PIEGE A POISON   B POUR LES EFFETS',3),
            ('POISON  -0 PV   TOURS RESTANTS 00',3),
            ('POISON ET BRULURE  -0 PV',3),
            ('POISON   00 TOURS',3),('COUP ABSORBE',2)])
msg.extend(gear137(s.ljust(8)+'MELEE   0 A 00 PV BLOQ.')
           for s in ('TISSU','CUIR','PLAQUE','MAILLE'))
fx=bytearray(len(msg))
fx[474]=33
fx[466:469]=bytes([39])*3
fx[469]=49
fx[465]=46
fx[462]=37
fx[458:462]=bytes([54])*4
fx[442]=44
fx[439]=46
fx[421]=44
fx[413]=46
fx[409]=46
fx[401]=46
fx[396]=46
fx[269]=44
fx[270]=45
fx[258:262]=bytes([46])*4
fx[245]=44
fx[250]=39
fx[237]=40
fx[233]=54
fx[223]=55
fx[226]=46
fx[207]=46
fx[202]=40
fx[194:197]=bytes([44])*3
fx[197:200]=bytes([39])*3
for code,effect in {2:36,3:49,4:37,7:40,14:34,21:36,26:46,27:46,28:43,39:43,40:43,46:37,47:48,49:44,51:38,52:36,53:46,54:47,55:39,56:44,57:46,59:37,60:37,61:37,62:45,63:47,64:36,68:43,73:37,75:43,76:47}.items():fx[code]=effect
fx[171]=46
fx[181:185]=bytes([40])*4
fx[168:170]=bytes([46,46])
fx[154:156]=bytes([37,37])
fx[146:154]=bytes([47,45,38,39,49,44,36,49])
fx[140:144]=bytes([37,37,37,46])
fx[126]=50;fx[122]=44;fx[123]=44
fx[269]=51;fx[245]=52;fx[270]=53
fx[199]=57;fx[248]=57;fx[250]=57;fx[468]=57
fx[197]=58;fx[466]=58
fx[335:338]=bytes([59])*3
fx[409]=60
assert max(fx)<=60
Path('fxmap.bin').write_bytes(fx+bytes(len(fx)%2))
Path('zones.bin').write_bytes(b''.join(words([0x2000+ord(c) for c in name.ljust(6)]) for name in ['EGOUTS','PRISON','GROTTE','CITE','ENFER','MARCHE','TEMPLE']))
from english import strings,pages,journal
assert len(journal)==len(book58)
for i,(s,col) in enumerate(book58):
 if i in (26,40,47,50,55,56,57,58,59,60,89,94,95,96):
  digits=lambda text:[k for k,c in enumerate(text.center(16)) if c=='0']
  assert digits(s)==digits(journal[i]),(i,s,journal[i])
Path('journalen.bin').write_bytes(words([ord(c)+col*4096 for line,(_,col) in zip(journal,book58) for c in line.center(16)]))
Path('guideen.bin').write_bytes(words([ord(c)+4096*(0 if not k else 2 if k>=4 else 1) for page in pages for k,line in enumerate(page.split('|')) for c in line.center(16)]))
Path('zonesen.bin').write_bytes(words([0x2000+ord(c) for name in ('SEWERS','PRISON','CAVES','CITY','HALLS','MARKET','TEMPLE') for c in name.ljust(6)]))
assert set(strings)==set(range(len(msg)))
for i,t in strings.items():
 old=msg[i][0].center(40)
 assert len(t)<=40,(i,t)
 if i in (345,416,448,449,450,451,477,478,539):
  zeros=lambda text:[k for k,c in enumerate(text.center(40)) if c=='0']
  assert zeros(old)==zeros(t),(i,old,t)
 if '--' in old:
  assert [j for j in range(39) if old[j:j+2]=='--']==[j for j in range(39) if t.center(40)[j:j+2]=='--'],(i,old,t)
Path('english.bin').write_bytes(b''.join(words(label(strings[i],p)) for i,(s,p) in enumerate(msg)))
Path('englishcontrols.bin').write_bytes(words(label('A ACTION  B BAG  C HEAL  D SEARCH',4)+label('A CONTINUE',4)))
Path('messages.bin').write_bytes(b''.join(words(label(*v)) for v in msg))
Path('controls.bin').write_bytes(words(label('A ACTION  B SAC  C SOIN  D FOUILLE',4)+label('A  CONTINUER',4)))
def crc_entry(i):
 for _ in range(8): i=(i>>1)^(0xedb88320 if i&1 else 0)
 return i
crc_rows=list(range(256))
with Path('crc.bin').open('wb') as stream:
 for _ in range(4):
  crc_rows=list(map(crc_entry,crc_rows))
  stream.write(struct.pack('<256I',*crc_rows))
