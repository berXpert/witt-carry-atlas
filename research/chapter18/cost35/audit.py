"""Compare sparse counts with the previous DP and sample against the older pullback."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

f = run_path('../cost33/forms.py')
for l in (1,2):
    for g in (1,2):
        x,y=f['cached']((),0,l,g,0,())
        print(l,g,x.trits(),y.trits())

gate = [list(map(int,r.split()[1:])) for r in Path('counts.txt').read_text().splitlines()]
dp = Path('../cost34/gates.txt').read_text().splitlines()[-5:]
assert gate[0][:-1]==list(map(int,dp[0].split()[3:]))
for row,line in zip(gate[1:4],dp[1:4]):
    assert [sum(row),row[1],sum(row)-row[1]]==list(map(int,line.split()))
assert not any(gate[-1])
depths=Counter()
with open(sys.argv[1]) as stream:
    for line in stream:
        if line.startswith('delay'):break
        w,s,g,d=line.split()
        depths[int(d)]+=1
assert 2*sum(depths.values())==sum(row[0] for row in gate[1:])
print('representatives',sorted(depths.items()))
seen=Counter()
with open(sys.argv[2]) as stream:
    for line in stream:
        w,s,g,d,k,x,y,end=line.split()
        key=(int(d),int(g),int(k))
        seen[key]+=1
        if seen[key]<=2:
            test=f['make'](w,int(s),int(g),int(d))
            assert test[:4]==(int(d),int(k),x,y)
print('retained',sum(seen.values()),'sampled',sum(min(n,2) for n in seen.values()))
