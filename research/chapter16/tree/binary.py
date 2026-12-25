"""Follow every branch for two rounds below eight small-delay failures."""
from branches import neg,roots
from pathlib import Path
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'predict'))
from candidates import load,bound

def seeds(folder):
    t=load(folder,12)
    for w,(d,D,p,q,P,Q) in roots():
        if 3*max(p,q)>=7*d:continue
        assert (d,D,max(p,q),max(P,Q))==(972,972,2043,2055)
        assert min(p,q)==min(P,Q)==2*d and (p<q)!=(P<Q)
        for z in [w,neg(w)]:assert bound(t,z,0)>=4*d and bound(t,z,1)>=7*d
        yield w,'1' if p<q else '2'

def step(words):
    return {w+a+s:neg(a) for w,a in words.items() for s in '12'}

base=dict(seeds(sys.argv[1]))
assert len(base)==8
words=step(step(base))
assert len(words)==32
for w,a in sorted(words.items()):print(w,a,8748,18387,18495)
if len(sys.argv)>2:
    targets={z for w in words for z in [w,neg(w)]}
    t={}
    for l in subprocess.check_output([sys.argv[2],'17','18500'],input='\n'.join(sorted(targets))+'\n',text=True).splitlines():
        w,d,e,p,q=l.split()
        assert (int(d),int(e))==(8748,17496)
        t[w]=(int(p),int(q))
    assert set(t)==targets
    for w,a in words.items():
        for z,b,m in [(w,a,18387),(neg(w),neg(a),18495)]:
            assert t[z]==((17496,m) if b=='1' else (m,17496))
    print('Verified all 32 pairs, gap 108')
