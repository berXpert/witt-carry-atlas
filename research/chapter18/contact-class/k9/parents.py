"""Strict signed outputs at four parents. Run in contact-class."""
import sys
sys.path[:0]=['k8','k7','k5']
from verify import run,read,group
from data import slots,words
from sparse import rows,depth
from collections import Counter
from pathlib import Path
import contact
import subprocess

P=('1211111121222','1211112121222','2122221212111','2122222212111')
if not __debug__:
    raise RuntimeError('enable assertions')


def test(strings,path,exe,ghost):
    T=Path(strings).read_text().split()
    assert len(T)==len(set(T))==10108
    G=group([w for w in T if w[:13] in P],11)
    assert len(G)==4
    D=read(path,G,968,1944)
    hits={}
    for p,g in G.items():
        v=run(exe,D[p],g,11)
        for w,(a,b) in v.items():
            assert a==b and a[1]
            hits[w]=tuple(a)
    assert len(hits)==24
    print('23-unit silent tests',len(hits)*968)
    extra=['12111111111212112122112','12111121111212112122112']
    def raw(prefixes,k):
        data=''.join(f'{w} {k} 2\n' for w in prefixes)
        out=subprocess.check_output([ghost],input=data.encode()).splitlines()
        return dict(zip(prefixes,[line.split() for line in out]))
    keys=raw(sorted({w[:9] for w in (*P,*extra)}),647)
    def saved(w):
        a,b=keys[w[:9]]
        return contact.save(bytes(map(int,a.decode())),bytes(map(int,b.decode())))
    assert saved(extra[0])==saved(extra[1]) and extra[0][9:]==extra[1][9:]
    controls=raw([w[:11] for w in extra],1943)
    assert set(extra)<=set(T)
    for w,expected in zip(extra,([459,1],[243,2])):
        a,b=controls[w[:11]]
        row=a[486:1458]+b[972:]
        assert depth(rows(*slots(w))[0]) is None
        assert run(exe,[row,row],[w],11)[w][0]==expected
        print('K8 split',w,saved(w),expected)
    for n in (2,4,6,8,10):
        counts=Counter()
        depth_only=common=0
        for t in words(n):
            v=[]
            for p in P:
                w=p+t
                A,B=slots(w)
                out=None
                if B[0]:
                    c=rows(A,B)[0]
                    j=depth(c)
                    if j is not None:
                        out=(-3**(len(w)//2-j),c[j])
                    elif n==10:
                        out=hits[w]
                    else:
                        u,s,_=contact.decode(saved(p),p[9:]+t)
                        out=(int(u*3**(len(w)//2)),s)
                    if n==10:
                        assert (j is None)==(w in hits)
                        if j is None:
                            assert out[1]==(1,2,2,1)[P.index(p)]
                v.append(out)
            sign=v[0]!=v[3] or v[1]!=v[2]
            trit=v[0]!=v[1] or v[2]!=v[3]
            counts[2*sign+trit]+=1
            pairs=[(v[0],v[3]),(v[1],v[2])]
            depth_only+=int(all((a is None and b is None) or
                                (a is not None and b is not None and a[0]==b[0])
                                for a,b in pairs))
            common+=int(all(a is not None and a==b for a,b in pairs))
        print(n,[counts[j] for j in range(4)],depth_only,common)
    for w,u in sorted(hits.items()):
        t=w[13:]
        if w[:13] in P[2:]:
            t=t.translate(str.maketrans('12','21'))
        assert u[0]==hits[P[0]+t][0]
        if w[:13]==P[0]:
            print(w[13:],*u)


if __name__=='__main__':
    test(*sys.argv[1:])
