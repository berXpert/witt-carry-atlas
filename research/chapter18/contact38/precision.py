"""Compare tied parents with fixed first and second signs, both legal last digits."""
import sys
from abstract import law,product

def read(path):
    groups={}
    with open(path,'rb') as f:
        for z in range(320):
            for x in product((1,2),repeat=5):
                w=''.join(map(str,x))+'0'
                for b,a,c,p,q in product((1,2),repeat=5):
                    s=(b-a-p)%3
                    if not s:continue
                    H=f.read(324)
                    assert len(H)==324
                    key=b,s,a,c,p,q
                    table=groups.setdefault(key,{})
                    if H not in table:
                        table[H]='0'*z+w+''.join(map(str,(b,a,c,p,q)))
        assert f.read()==b''
    assert len(groups)==24
    return groups


def endpoint(groups,projected,signed):
    tests=[]
    for (b,s,a,c,p,q),table in groups.items():
        hits=tuple(law(b,a,c,p,q,3-s,j) for j in (1,2))
        if not signed:hits=tuple(k for k,v in hits)
        for H,w in table.items():
            if projected:H=bytes(0 if not j%3 else t for j,t in enumerate(H))
            tests.append((b,s,H,w,hits))
    def conflict(n):
        d={}
        for b,s,H,w,hits in tests:
            v,prev=d.setdefault((b,s,H[:n]),(w,hits))
            if prev!=hits:return v,w,prev,hits
    lo,hi=0,325
    while hi>lo+1:
        m=(lo+hi)//2
        if conflict(m):lo=m
        else:hi=m
    print('projected',projected,'signed',signed,'endpoint',2268+lo if lo!=324 else None,*conflict(lo))


if __name__=='__main__':
    g=read(sys.argv[1])
    print(sum(map(len,g.values())))
    for p in (False,True):
        for s in (False,True):endpoint(g,p,s)
