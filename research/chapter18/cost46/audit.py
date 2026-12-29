"""Cross-check exposed 2K tests against direct restarts, keeping the better cutoff."""
from boundary import coefficients
from words import *
from collections import Counter
import sys
d=Path(sys.argv[1])
prior={}
s=Path('../cost45/restart.py').read_text().split('def prior_stops')[0]
exec(s.replace("Path('pending.txt')","Path('../cost45/pending.txt')").replace("open(sys.argv[1])","open(sys.argv[1]+'/old')"),prior)
now={}
exec(Path('restart.py').read_text().split('stats=Counter()')[0].replace('open(sys.argv[1])',"open(sys.argv[1]+'/direct')"),now)
inputs={}
for line in (d/'inputs').open():
    z,p,t,A,B=line.split()
    if z=='0':inputs[int(p),t]=tuple(map(int,A)),tuple(map(int,B))
results={}
counts=Counter()
for w,s,k,depth,g in flagged():
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    h,tags,f=coefficients(w,s,k,depth)
    trit=f(*inputs[key])
    if depth==0:
        end,hit=prior['check'](w,s,k)
        if hit==-1 and end<2*k:
            end,hit,c=now['check'](w,s,k,depth,end+1)
        elif hit==2*k:
            counts['old hit']+=1
    else:end,hit,c=now['check'](w,s,k,depth,k)
    if end>=2*k:
        assert (hit==-1 or hit>=2*k) and bool(trit)==(hit==2*k)
        counts['cross-checked']+=1
    else:
        assert hit==-1
        counts['new hit' if trit else 'longer silence']+=1
    results[w,s,k,depth]=trit
left=[]
for line in Path('left.txt').read_text().splitlines():
    w,s,k,depth,end=line.split()
    v=results.get((w,int(s),int(k),int(depth)))
    if v:continue
    limit=max(int(end),2*int(k) if v==0 else 0)
    left.append(f'{w} {s} {k} {depth} {limit}')
print(sorted(counts.items()),'remaining',len(left))
Path(sys.argv[2]).write_text(''.join(line+chr(10) for line in left))
