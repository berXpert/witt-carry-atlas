"""Compare extra raw coefficients in fixed word coordinates on silent histories."""
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')


def jets(w):
    a,b = check_output([sys.argv[1]],input=w+' 13121 2\n',text=True).split()
    assert len(a)==len(b)==13122
    return a[6561:8748]+b[10935:13122]


def name(j):
    return 'A'+str(6561+j) if j<2187 else 'B'+str(10935+j-2187)


def search(pairs,values):
    need = (1<<len(pairs))-1
    masks = {}
    for i,col in enumerate(zip(*values)):
        bits = sum(1<<j for j,(a,b) in enumerate(pairs) if col[a]!=col[b])
        if bits:
            masks.setdefault(bits,i)
    print('conflicts',len(pairs),'distinct nonzero masks',len(masks))
    for d in range(1,5):
        for test in combinations(masks,d):
            v = 0
            for m in test:
                v |= m
            if v==need:
                print('minimum',d,*(name(masks[m]) for m in test))
                return
    raise AssertionError('need wider search')


path = Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).with_name('ghost')/'rows.txt'
rows = [line.split() for line in path.read_text().splitlines() if int(line.split()[4])>=32805]
assert len(rows)==56
with ThreadPoolExecutor(6) as pool:
    values = list(pool.map(jets,[r[0] for r in rows]))
for k in (7,4):
    for target in ((4,),(5,),(4,5)):
        pairs = [(i,j) for i,j in combinations(range(len(rows)),2)
                 if rows[i][1:3]==rows[j][1:3] and rows[i][3][:2*k]==rows[j][3][:2*k]
                 and any(rows[i][t]!=rows[j][t] for t in target)]
        print('pairs',k,'targets',*target)
        search(pairs,values)
table = {}
for (_,x,s,p,h,t),a in zip(rows,values):
    key = x,s,p[:8],a[0]+a[162]
    assert table.setdefault(key,(h,t))==(h,t)
print('x s first_four_pairs A6561_A6723 h trit')
for key,value in sorted(table.items()):
    print(*key,*value)


def decode(x,s,p,u,v):
    # p holds four pairs. The sparse decoder has already reported silence.
    normalized = ''.join(str(x*int(c)%3) for c in p)
    if normalized=='02011100':
        return 32814,1
    if normalized=='20110000':
        return 32808,1
    assert normalized=='0210011'+str(x*s%3)
    if u:
        return 32805,3-x
    r = x*v%3
    return (32856 if r==2 else 32832),(x*s*(1 if r==1 else -1))%3


for (x,s,p,uv),(h,t) in table.items():
    assert decode(int(x),int(s),p,*map(int,uv))==(int(h),int(t))
