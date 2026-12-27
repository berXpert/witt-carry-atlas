"""Quick check of all saved tables. Full regeneration is in replay.sh."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction
from hashlib import sha256
from predict import flip
from theorem import S
import sys
if not __debug__:raise SystemExit('enable assertions')
for p in ['frozen.sha256','second.sha256','third.sha256','rows.sha256']:
    for entry in Path(p).read_text().splitlines():
        h,name=entry.split()
        assert sha256(Path(name).read_bytes()).hexdigest()==h, name

def classify(w,r,c):
    at=51*3**(len(w)//2-6)
    assert c in (1,2) and 0<=r<=at
    if r==at:assert c==1
    return r==at
def power(w):
    return w[:-12]+('2211' if w[-1]=='2' else '1122')+w[-12:]
bases=Path('seeds.txt').read_text().split()
original={w:(int(r),-int(c)%3) for w,s,r,h,c in map(str.split,open('old10.txt'))}
leads={};saved={}
print('level silent runner_up maximum matches')
for j in range(10,15):
    hist=Counter()
    leaders=set()
    last=''
    for w,r,c in map(str.split,open('quiet%d.txt'%j)):
        r=int(r);c=int(c)
        assert len(w)==2*j+1 and last<w
        last=w
        if classify(w,r,c):leaders.add(w)
        if j==10:assert original[w]==(r,c)
        hist[r]+=1
    print(j,sum(hist.values()),sorted(hist)[-2],max(hist),len(leaders))
    leads[j]=leaders
    if j>=12:assert leaders=={power(w) for w in leads[j-2]}
assert leads[10]=={w for w in bases if len(w)==21}
for cut in [False,True]:
    result=Counter()
    best={}
    for k,a,b,d,w,r,c in map(str.split,open('cuts.txt' if cut else 'alignments.txt')):
        k,r,c=int(k),int(r),int(c)
        assert a in bases and len(w)==len(a)+2*k
        if cut:
            pos=int(b)
            assert w==a[:pos]+d+a[pos:]
            key=('anywhere',k)
        else:
            t=a if a[-1]=='2' else flip(a)
            v=t[:-12]+b+'1'+d[0]+'211'+d[1]+'121222'
            assert w==(v if a[-1]=='2' else flip(v))
            key=('main' if d=='12' else 'changed',k)
        assert saved.setdefault(w,(r,c))==(r,c)
        hit=classify(w,r,c)
        if not cut:
            assert hit==(b=='2211'*(k//2) and d=='12')
        if not hit:
            ratio=Fraction(r,51*3**(len(w)//2-6))
            if key not in best or ratio>best[key][0]:best[key]=(ratio,w)
        result[key,'silent']+=1
        result[key,'equal']+=hit
    for group in (['anywhere'] if cut else ['main','changed']):
        print(group,'pairs tested silent equal best_miss_as_fraction_of_target')
        for k in range(1,7):
            key=(group,k)
            total=4**k*({'main':28,'changed':84,'anywhere':sum(len(w)+1 for w in bases)}[group])
            print(k,total,result[key,'silent'],result[key,'equal'],best.get(key,('-',))[0])
for j in range(10,15):
    for w,r,c in map(str.split,open('quiet%d.txt'%j)):
        if w in saved:assert saved[w]==(int(r),int(c))
print('distinct silent words across insertion tests',len(saved))
print('checks passed')
