"""Check split loops independently on the affine basis and signed graph."""
from pathlib import Path
exec(Path('loop46.py').read_text().split("assert path('21')")[0])
for n in (1,2,3,5,9,12):
    paths=['21'*a+'1121'+'12'*(n-a) for a in range(n+1)]
    assert all(path(s)==set(range(40,44)) for s in paths)
    m=2*n
    for i in range(-1,2*m):
        a=[(0,0)]*m
        if i>=0:a[i//2]=(1-i%2,i%2)
        out=[value(s,a) for s in paths]
        for h in range(1,n+1):
            for k in range(h):
                t=h-k
                d=1
                while t%3==0:
                    t//=3
                    d*=3
                x,y=out[h],out[k]
                assert x[:2*d-1]==y[:2*d-1]
                assert tuple((b-a)%3 for a,b in zip(x[2*d-1],y[2*d-1]))==(t%3,)*2
    print(n,len(paths),2*max(3**i for i in range(3) if 3**i<=n))
