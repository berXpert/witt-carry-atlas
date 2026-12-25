"""Independent modular ghost generator with the pilot bit-mask elimination."""
from ranks import pivots
from ties.check import cube as packed_cube

def cube(f,m,limit):
    return list(packed_cube(f,m)[:limit])


def rows(n, limit):
    def descend(res):
        if len(res)==1:
            yield bytes(res[0])
            return
        for b in range(3):
            y=[b]+res[0][1:]
            out=[]
            for j,h in enumerate(res[1:],1):
                m=3**(j+1)
                y=cube(y,m,limit)
                f=h.copy()
                for i in range(1,min(len(h),len(y))):
                    f[i]-=y[i]
                assert all(v%3==0 for v in f)
                out.append([(v%m)//3 for v in f])
            yield from descend(out)
    powers=[1,1]
    res=[]
    for j in range(1,n+2):
        m=3**(j+1)
        powers=cube(powers,m,limit)
        f=[0]+powers[1:3**j]
        assert all(v%3==0 for v in f)
        res.append([(-v%m)//3 for v in f])
    yield from descend(res)


if __name__=='__main__':
    for n in range(1,8):
        table=list(rows(n,3**n+16))
        assert len(table)==3**n
        p=pivots(table,n,'numeric')
        missing=sorted(set(range(max(p)+1))-set(p))
        print(n,len(p),max(p)+1,missing,flush=True)
