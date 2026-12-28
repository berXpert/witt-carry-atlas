from multiprocessing import Pool
from jets import *
import sys

def head(h):
    return next((756+i for i,a in enumerate(h) if a and i%3),864)


def law(b,a,c,p,q):
    x,z=3-b,(b-a)%3
    s=(z-p)%3
    assert s
    l=(a-c*z*z)%3
    r=s*(p-q)%3
    alpha=s*(z*l+r+1)%3
    beta=((r+1)*s*l+(s*q+1)*z*l-r)%3
    assert alpha or beta
    return (0,alpha*x%3) if alpha else (108,beta)


def inspect(batch):
    n,rows=batch
    result=Counter()
    heads=set()
    for i in range(256):
        w=''.join(str(1+int(k)) for k in format(i,'08b'))
        b,a,c=map(int,w[-3:])
        raw=rows[1944*i:1944*(i+1)]
        A,B,R=parent(raw[:648],raw[648:1296],raw[1296:])
        assert A[0]==3-b and B[0]==(b-a)%3
        if B[0]:
            t=graph(A[:108],B[:108],B[0])
            assert val(t)==(36 if b==c else 0)
            heads.add((b==c,head(t)))
        for p,q in product((1,2),repeat=2):
            if p==B[0]:continue
            h,f=project(A,B,R,p,q)
            k,v=law(b,a,c,p,q)
            assert val(h)==val(f)==k and h[k]==f[k]==v
            delta=val(sub(h,f))
            assert delta>=162 and (delta>162)==((B[0]-p)%3==3-b)
            result[w[-3:]+str(p)+str(q),2268+k,v,2268+delta]+=1
    return result,heads


def batches(path):
    with open(path,'rb') as src:
        i=0
        while raw:=src.read(1944*256):
            assert len(raw)==1944*256
            yield i,raw
            i+=1
        assert i==320


def main(path):
    result=Counter()
    heads=set()
    with Pool(3) as pool:
        for batch,(r,h) in enumerate(pool.imap(inspect,batches(path))):
            result.update(r); heads.update(h)
            if not batch%40:print('batch',batch,file=sys.stderr)
    assert sum(result.values())==320*32*24
    assert len({w for w,k,v,d in result})==24
    for same in (False,True):
        print('visible heads, b=c',same,sorted(i for j,i in heads if j==same))
    for (w,k,v,d),n in sorted(result.items()):print(w,k,v,d,n)

if __name__=='__main__':main(sys.argv[1])
