"""Verify boot hashes, complete routes and the archived M206 reference outputs."""
if not __debug__:
    raise SystemExit("Assertions required")
from pathlib import Path
from collections import Counter
import hashlib,sys,re
evidence=Path(sys.argv[1])
manifest=(evidence/'scenarios.txt').read_text().splitlines()
assert len(set(manifest))==len(manifest)==311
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
images=sorted(evidence.glob('*.png'))
(evidence/'Runs.tsv').write_text('\n'.join(routes)+'\n')
rows=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in images)
(evidence/'captures.sha256').write_text(rows)
outputs=('bilan.txt','Runs.tsv','captures.sha256')
digests={key:hashlib.sha256((evidence/key).read_bytes()).hexdigest() for key in outputs}
for key,digest in digests.items():
    print(digest, key)
print(len(images), 'PNG')
reference=Path(__file__).with_name('expected.sha256')
expected={name:digest for digest,name in
          (row.split('  ',1) for row in reference.read_text().splitlines())}
assert digests==expected, [name for name in outputs if digests[name]!=expected.get(name)]
print(f'M206 OK: 311 scenarios, 16 routes, {len(images)} PNG')
