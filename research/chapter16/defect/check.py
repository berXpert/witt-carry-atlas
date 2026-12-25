"""Central baseline spaces and fixed-square determinants over F3."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'late'))
from check import rank, determinant


def test(n):
    t=[bytes(map(int,row)) for row in Path(sys.argv[1]+str(n)).read_text().splitlines()]
    assert len(t)==3**n and all(len(row)==n and max(row)<=2 for row in t)
    a=(n-1)//2
    b=n-1-a
    q=3**a
    assert all(r[-1]==(t[i-i%3][-1]-i%3)%3 for i,r in enumerate(t))
    for j in sorted({a,b}):
        N=3**j
        width=3**(n-j)
        base=t[::width]
        y=bytes(r[-1] for r in base)
        early=[bytes(r[i] for r in base) for i in range(a+1)]
        W=[bytes([1])*N]
        for k in range(3,width,3):
            tail=t[k::width]
            W.append(bytes((r[-1]-s[-1])%3 for r,s in zip(tail,base)))
            for i in range(a+1):
                assert all((r[i]-s[i]-tail[0][i]+base[0][i])%3==0
                           for r,s in zip(tail,base))
        dim=rank(W)
        u=min(N,1+width//3)
        codim=rank(W+early)-dim
        possible=rank(W+early+[y])==dim+codim
        print(n,j,u,dim,codim,int(possible))
        if n not in (3,7):
            assert dim==u or (dim==u-1 and not possible)
        else:
            assert dim==u-1 and possible and codim==1
            for v in product(range(3),repeat=a+1):
                baseline=bytes((r[-1]+sum(x*z for x,z in zip(r,v)))%3 for r in base)
                form=(1+sum(v) if n==3 else sum(v[1:]))%3
                assert rank(W+[baseline])==u-int(form==0)
                h=bytes((r[-1]+sum(x*z for x,z in zip(r,v)))%3 for r in t[::3])
                M=[h[i:i+q] for i in range(0,len(h),q)]
                assert determinant(M)%3==(form if n==3 else v[3]*form%3)
    if n==7:
        left=list(map(int,'200112212200221112101021111'))
        right=list(map(int,'120111020010221222121200121'))
        assert sum(left)%3==sum(right)%3==0
        assert [sum(x*t[i*81][j] for i,x in enumerate(left))%3 for j in range(4)]==[0,2,2,2]
        assert sum(x*t[i*3][3] for i,x in enumerate(right))%3==2
        M=[bytes(t[81*i+3*j][-1] for j in range(q)) for i in range(q)]
        assert rank(M)==26
        assert all(sum(left[i]*M[i][j] for i in range(q))%3==0 for j in range(q))
        assert all(sum(right[j]*M[i][j] for j in range(q))%3==0 for i in range(q))
    h=bytes((r[-1]+r[1])%3 for r in t)
    for j in range(1,n):
        width=3**(n-j)
        assert rank(h[i:i+width] for i in range(0,len(h),width))==min(3**j,1+width//3)


if __name__=='__main__':
    for n in range(3,11):
        test(n)
