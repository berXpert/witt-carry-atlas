"""Check the compressed calculation against full D5 jets at zero initial zeros."""
from concurrent.futures import ThreadPoolExecutor
from evaluate import vector, np, sys, silent
from build import compute
from rows import graph, extend, head
from prefix import norm


def check(line):
    w,r,i,t,sx,*v=line.split()
    a,b=compute(w[:15])
    x,s,h,c,e,H=graph(*extend(a,b,2187,w[15:],13122),6561)
    assert (int(r),int(i),int(t),int(sx))==(h,*head(e),x*s%3)
    assert head(H)==(int(i),-int(t)*x*s%3)
    if v:
        z=vector(int(i),v)
        full,l,_,_=norm(e,H,6561,len(z))
        assert l==int(i)+(4374 if int(i)<8000 else 2916)
        assert np.array_equal(full,z)
    return bool(v)


if __name__=='__main__':
    with open(sys.argv[2]) as f:
        rows=[next(f) for _ in range(268)]
    assert [u.split()[0] for u in rows]==silent(17)
    with ThreadPoolExecutor(4) as pool:
        assert sum(pool.map(check,rows))==212
    print('268 depth and head checks, 212 normalized residuals')
