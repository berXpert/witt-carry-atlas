"""A finite block classifier fitted at the first eighteen-digit family cutoff."""
from itertools import product
from pathlib import Path

def select(w):
    if len(w)!=18 or w[:3] not in ('120','210') or set(w[3:])-set('12'):
        return False
    tail=w[6:]
    if w[3]==w[4]:
        if (w[0]=='2' or w[3]=='1') and tail in ('212211211211','212211211212','212211221121'):
            return True
        return (w[0]=='2' or w[3]=='2') and tail in ('121122112212','121122122121','121122122122')
    return ((w[3:6]=='122' and tail in ('112211211212','112211221121'))
            or (w[:6]=='210211' and tail in ('221122112212','221122122121')))

for K in (8892,8910):
    assert sorted(Path(f'pairs16-{K}').read_text().splitlines())==sorted(Path(f'pred16-{K}').read_text().splitlines())
E={w for row in open('pairs18-26784') for w in row.split()[:2]}
accepted={p+''.join(t) for p in ('120','210') for t in product('12',repeat=15) if select(p+''.join(t))}
assert accepted==E and len(E)==42
assert sum(w[3]==w[4] for w in E)==36
print('18-digit family: 42 endpoints, 36 with digits 4 and 5 equal')

# One checksum, repeated r times. Each short difference meets its support once.
supports=[set(map(int,line.split()[2].split(','))) for line in open('pairs18-26784')]
S={26568,26649,26784}
assert all(len(d&S)==1 for d in supports)
assert all(d in supports for d in [{26784},{26244,26568},{26406,26649}])
for r in (1,2,3):
    assert min(len(d)+r for d in supports)==r+1
print('one three-input sum protects all 27 pairs when repeated once per loss')
assert sorted(Path("pairs18-26784").read_text().splitlines()) == Path(__file__).with_name("pairs.txt").read_text().splitlines()
assert all(u[:12]==v[:12] for u,v,t in map(str.split,open("pairs18-26784")))
