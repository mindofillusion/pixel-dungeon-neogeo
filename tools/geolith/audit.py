"""Verify boot hashes, complete routes and the archived M200 reference outputs."""
if not __debug__:
    raise SystemExit("Assertions required")
from pathlib import Path
from collections import Counter
import hashlib,sys,re
evidence=Path(sys.argv[1])
manifest=(evidence/'scenarios.txt').read_text().splitlines()
assert len(set(manifest))==len(manifest)==281
known={f:hashlib.sha256((evidence/f).read_bytes()).hexdigest() for f in ('demo.neo','duel.neo','arcade.neo')}
results={}
for row in (evidence/'bilan.txt').read_text().splitlines():
    case,exitcode=row.rsplit(' ',1)
    results[case]=int(exitcode)
assert list(results)==manifest,([x for x in manifest if x not in results],len(results))
bad=[key for key,v in results.items() if v]
assert not bad,bad
types=Counter()
runs=[]
routes=['scenario\tphase\tfloor\ttile\thp\tgold\tpotions\tkeys\tamulet\tframe']
for case in manifest:
    test,*args=case.split()
    log=(evidence/(case.replace(' ','-')+'.log')).read_text(errors='replace')
    assert log and 'Traceback' not in log and 'AssertionError' not in log,case
    variant='arcade.neo' if 'arcade' in args else 'duel.neo' if 'duel' in args else 'demo.neo'
    expected=known[variant]
    if test=='options':
        image=bytearray((evidence/'arcade.neo').read_bytes())
        for i,v in enumerate([1,1,int('mute' in args),1]):
            image[4096+((512+22+i)^1)]|=v<<4
        expected=hashlib.sha256(image).hexdigest()
    boot=re.findall(r'^boot +\d+ +([a-f0-9]{64})',log,re.M)
    assert boot and set(boot)=={expected},(case,boot,expected)
    assert not re.search(r'errors [1-9]',log),case
    types[(variant,args[0])]+=1
    if re.search(r'^DESCENTE 1 ',log,re.M) and re.search(r'^RETOUR 1 ',log,re.M):
        marks=re.findall(r'^(DESCENTE|RETOUR) (\d+) pos (\d+) hp (\d+) or (\d+) potions (\d+) cles (\d+) amulette (\d+) frames (\d+)$',log,re.M)
        assert [row[:2] for row in marks]==[('DESCENTE',str(i)) for i in range(1,26)]+[('RETOUR',str(i)) for i in range(26,0,-1)],case
        assert all(r[6:8]==('5','1') for r in marks[25:]),case
        assert re.search(r'^OK 26 profondeurs, 5 cles, amulette, surface \d+$',log,re.M),case
        routes.extend('\t'.join((case,*row)) for row in marks)
        runs.append(case)
print('Verified',len(results),'cases',types)
print('Runs with floor 1 in both directions',len(runs),runs)

assert len(runs)==16
def check(filename, expected):
    digest=hashlib.sha256((evidence/filename).read_bytes()).hexdigest()
    print(filename,digest)
    assert digest==expected,filename

check('bilan.txt','4660ffe90fc4115dcec4db355f13559890ec53acc85aa236449370b77b5dad9d')
(evidence/'Runs.tsv').write_text('\n'.join(routes)+'\n')
check('Runs.tsv','379933ff7b3534337854acdc0b0fe8b6dc376aceb22a70a42eddcf0ab96b59e3')
images=sorted(evidence.glob('*.png'))
assert len(images)==1834,len(images)
rows=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in images)
(evidence/'captures.sha256').write_text(rows)
check('captures.sha256','232bada61bf4b80848009890328e3fdc9dec110051f1fda9c31ccf0051d18146')
print('M200 OK: 281 scenarios, 16 routes, 1834 PNG')
