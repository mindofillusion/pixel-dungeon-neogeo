"""Audit local des cartouches produites par ce port. Python 3, sans BIOS."""
from pathlib import Path
import hashlib
import struct
import sys

GAME_ID=0x684f
SIZES=(1048576,131072,131072,1048576,0,1048576)
def check(data):
    if data[:4]!=b'NEO\x01' or len(data)!=4096+sum(SIZES):
        raise ValueError('NEO header or file size')
    if struct.unpack_from('<6I',data,4)!=SIZES:
        raise ValueError('P S M V1 V2 C sizes')
    title=data[44:76].split(b'\0')[0].decode('ascii')
    if not title or data[77:81]!=b'IR68':
        raise ValueError('title or publisher')
    p=data[4096:4096+SIZES[0]]
    raw=bytearray(len(p))
    raw[::2],raw[1::2]=p[1::2],p[::2]
    if raw[256:264]!=b'NEO-GEO\0' or struct.unpack_from('>2I',raw)!=(0x10f300,0xc00402):
        raise ValueError('P1 magic, stack or reset vector')
    game=struct.unpack_from('<I',data,40)[0]
    bios,size=struct.unpack_from('>HI',raw,0x108)
    if game!=bios or game!=GAME_ID or size!=SIZES[0]:
        raise ValueError(f'ID neo={game:04X} P1={bios:04X} expected={GAME_ID:04X}, P1 size={size}')
    if any(raw[i:i+2]!=b'\x60\x00' for i in (0x30000,0x30004,0x30008)):
        raise ValueError('engine entry points')
    return title

if __name__=='__main__':
    if len(sys.argv)<2:raise SystemExit('python3 audit194.py FILE.neo [FILE.neo ...]')
    shared=None
    for filename in sys.argv[1:]:
        data=Path(filename).read_bytes()
        title=check(data)
        # Ces variantes d'une même révision partagent le graphisme, les sons et les messages.
        digest=hashlib.sha256(data[4096+0x40000:]).hexdigest()
        if shared is not None and shared!=digest:raise ValueError('inconsistent resources')
        shared=digest
        print(hashlib.sha256(data).hexdigest(),title,len(data),f'ID {GAME_ID:04X}')
    print('shared',shared)
