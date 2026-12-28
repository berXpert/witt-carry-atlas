"""Exact diagonal path counts and all single linear observables."""
from pathlib import Path
exec(Path('signed38.py').read_text().split('paths=')[0])

def fourier(a):
    # Represent u+v omega by two integers, omega^2 = -1-omega.
    b=[(x,0) for x in a]
    d=1
    while d<len(a):
        for i in range(0,len(a),3*d):
            for j in range(i,i+d):
                (u,v),(x,y),(s,t)=b[j],b[j+d],b[j+2*d]
                b[j]=(u+x+s,v+y+t)
                b[j+d]=(u-y+t-s,v+x-y-s)
                b[j+2*d]=(u+y-x-t,v-x+s-t)
        d*=3
    return b

def test(m,N):
    size=9**m
    def code(X,Y):
        return sum((X[j]+3*Y[j])*9**(j-1) for j in range(1,m+1))
    trans={}
    for z in range(3):
        jets=[((1,)+tuple(k//9**j%3 for j in range(m)),
               (z,)+tuple(k//9**j//3%3 for j in range(m))) for k in range(size)]
        for p in units:
            w=(z-p)%3
            trans[z,w]=[code(*low['walk'](jet,((p,w or 1),))) for jet in jets]
    for l in units:
        a=[0]*(size*12)
        for ((X,Y),v,(i,j)),word in low['initial'](seeds,l,m):
            if any(v) and i==j!=0:
                idx=4*(Y[0]*l%3)+lines.index(split(scale(v,l))[0])
                a[idx*size+code(scale(X,l),scale(Y,l))]+=1
        assert sum(a)==4
        for _ in range(N):
            b=[0]*len(a)
            for i in range(12):
                for h in rows[4*i]:
                    dest=h//4*size
                    link=trans[i//4,h//16]
                    for k,c in enumerate(a[i*size:(i+1)*size]):
                        if c:b[dest+link[k]]+=c
            a=b
        hist=[sum(a[k::size]) for k in range(size)]
        total=sum(hist)
        full=sum(abs(size*c-total) for c in hist)
        def score(u,v):
            return max(abs(2*u-v),abs(2*v-u),abs(u+v))
        spec=fourier(hist)
        assert spec[0]==(total,0)
        best,k=max((score(*spec[k]),k) for k in range(1,size))
        digits=[k//3**j%3 for j in range(2*m)]
        counts=[0]*3
        for i,c in enumerate(hist):
            counts[sum(t*(i//3**j%3) for j,t in enumerate(digits))%3]+=c
        assert best==max(abs(3*c-total) for c in counts)
        print(l,m,N,total,''.join(map(str,digits)),*counts,
              f'{full/(2*size*total):.6f}',f'{best/(3*total):.6f}',flush=True)

for m in range(1,6):test(m,round(5.32685*m))
