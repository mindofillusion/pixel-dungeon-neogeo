"""Bruitages de l'archive fournie. Encodage hors ligne avec le pilote IR68 R31."""
from pathlib import Path
import os,sys,struct,subprocess,runpy
root=Path(os.environ['PD_ASSETS'])
encode=runpy.run_path(str(Path(sys.argv[1])/'ir68_audio.py'))['encode_pcm']
sounds="step water door_open click hit gold blast trap drink death descend item alert miss unlock zap shatter bones eat read plant teleport secret mimic ghost burning lightning rocks puff".split()
assert len(sounds)<=29, 'IR68 R31 accepts 29 ADPCM-A commands, IDs 32 through 60'
m=bytearray(Path("driver.bin").read_bytes())
assert len(m)<=0x700
m.extend(bytes(0x800-len(m)))
v=bytearray()
table=[]
for i,name in enumerate(sounds):
 pcm=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(root/f'snd_{name}.mp3'),'-ac','1','-ar','7042','-f','u8','-'])
 peak=max(abs(x-128) for x in pcm)
 assert peak>1
 gain=min(2,(42 if i in (0,1,3) else 83)/peak)
 pcm=bytes(128+round((x-128)*gain) for x in pcm)
 data=encode(pcm)
 start=len(v)//256
 v.extend(data)
 struct.pack_into('<HH',m,0x740+4*i,start,len(v)//256-1)
 table.append(f'{32+i} {name} {start} {len(v)//256-1} {len(data)}')
assert len(v)<=0x80000
Path("m1.bin").write_bytes(m)
Path("v1.bin").write_bytes(v)
Path("effects.txt").write_text('Commande nom début fin octets\n'+'\n'.join(table)+'\n')
print('ADPCM-A',len(v),'octets',len(sounds),'effets')
