from score import load,here
from forecast import neg
import sys
sys.path.insert(0,str(here.parent/'predict'))
from candidates import bound,load as census
t=census(sys.argv[1],13)
t.update(load(sys.argv[2]))
checks=load(sys.argv[3])
vs={l.split()[0] for l in (here/'familycheck.txt').read_text().splitlines() if ' outside ' in l}
assert len(vs)==2 and set(checks)==vs|{neg(v) for v in vs}
for w,(d,e,k) in checks.items():
    D,E,p,q=t[w]
    m=max(p,q)
    print(w,d,m,k,bound(t,w,1),bound(t,w,2))
    assert (d,e)==(D,E)==(5832,11664) and 2*d<m<4*d
    assert k>2*d+m and bound(t,w,1)>=8*d and bound(t,w,2)>=12*d
