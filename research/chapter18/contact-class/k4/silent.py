"""From contact-class with a K1 ghost executable."""
import sys
sys.path[:0]=['.','k3','../blocks']
from scan import ghosts,graph,head,collect,pairs,filtration
from predict import slots,quiet,words
from collections import defaultdict,Counter


def test():
    from replay import probe,ghost
    for w,z,r,c in [('11122',0,18,2),('12211',0,27,1),('12211',1,18,1)]:
        a,b = ghost('0'*z+w,33)
        assert probe(z,w+'1112211221212111')==(r,c,r)
        print('K1 triple',z,w,a[27],a[29],r,c)
    m = 729
    silent = ['0'*z+w for w in words(13) if quiet(*slots(w)) for z in range(5)]
    assert len(silent)==20
    rows = {}
    for w,a,b in ghosts(silent,6*m-1):
        r = graph(a[2*m:],b[4*m:],m)
        assert r[2]>=15*m
        rows[w] = r
        print(w,r[:3],'offset',r[2]-15*m,'C',r[0]*r[1]*r[5][r[2]-14*m]%3,
              'heads',head(r[3]),head(r[4]))
    for name,key in [('fixed H',lambda r:r[:2]+(r[4],)),
                     ('heads',lambda r:r[:2]+(head(r[3]),head(r[4]))),
                     ('residual',lambda r:filtration(r,m))]:
        left = pairs(rows,key)
        print(name,len(left),left[:2])
    signed = {w:(x,s,x*s*H[d-14*m]%3,e,h,H) for w,(x,s,d,e,h,H) in rows.items()}
    assert {r[2] for r in rows.values()}=={10962}
    for name,key in [('fixed H',lambda r:r[:2]+(r[4],)),
                     ('heads',lambda r:r[:2]+(head(r[3]),head(r[4]))),
                     ('residual',lambda r:filtration(r,m))]:
        left = pairs(signed,key)
        assert len(left)==(0 if name=='fixed H' else 50)
        print('signed',name,len(left),left[:2])
    print('signed signatures',Counter(filtration(r,m) for r in rows.values()))
    print('parents',sorted(set(w.lstrip('0')[:-2] for w in silent)))
    data = collect(9)[1]
    groups = defaultdict(list)
    for w,r in data.items():
        groups[r[:2]+(r[5],)].append(w)
    dup = [g for g in groups.values() if len(g)>1]
    print('parent ties',len(data),'groups',len(groups),'duplicate fibers',len(dup),dup[:2])
    parents = {w[:-2] for w in silent}
    print('tied parents',len(parents & data.keys()))
    assert len(groups)==6720 and parents<=data.keys()


if __name__=='__main__':
    test()
