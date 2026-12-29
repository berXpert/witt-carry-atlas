"""Compare both approaches wherever the unprefixed history remains."""
from pathlib import Path
env={}
exec(Path('restart.py').read_text().split('stats=Counter()')[0],env)
exec(Path('post.py').read_text().split('plans={}')[0])
inputs={}
for line in open(sys.argv[2]):
    z,p,t,A,B=line.split()
    if z=='0':inputs[int(p),t]=bytes(map(int,A)),bytes(map(int,B))
prior={(w,s,k):lower for w,s,k,d,lower in env['histories']()}
stats=Counter()
for w,s,k in jobs():
    if (w,s,k) not in prior:continue
    h,e,m=plan(w,s,k)
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    assert evaluate(inputs[key],e,m)==(-1,0)
    lower=prior[w,s,k]
    assert lower==2*k+1
    end,hit,c=env['check'](w,s,k,0,lower)
    assert hit<0 or hit>=2*k+3645*3**(h-2)
    stats[h,end,hit,c]+=1
assert sum(stats.values())==64
for key,n in sorted(stats.items()):print(*key,n)
