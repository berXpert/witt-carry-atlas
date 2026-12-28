"""Exact last-pair-sensitive extrema. Reuse §35 path counts."""
from pathlib import Path
source=Path('trits40.py').read_text().split('        best,k=')[0]
exec(source+'''
        best,k=max((score(*spec[k]),k) for k in range(size//9,size))
        assert max(score(*f) for f in spec[1:])>=best
        digits=[k//3**j%3 for j in range(2*m)]
        # Check the affine pullback for this extremizer on a basis and zero.
        for z,p in product(range(3),units):
            w=(z-p)%3
            e=int(bool(w))
            offset=digits[0]*(p-e*w)
            pull=[]
            for j in range(m):
                a,b=digits[2*j:2*j+2]
                c=digits[2*j+2] if j<m-1 else 0
                pull.extend([a+p*b+p*(1+e)*c,b+e*c])
            for i in [0]+[3**j for j in range(2*m)]:
                y=trans[z,w][i]
                assert sum(t*(y//3**j%3) for j,t in enumerate(digits))%3==(
                    offset+sum(t*(i//3**j%3) for j,t in enumerate(pull)))%3
        # Sum the squares on each coset of a low-frequency subspace.
        for r in range(m):
            d=9**r
            bound=d*sum(sum(hist[i::d])**2 for i in range(d))
            for i in range(d,size,d):
                assert sum(u*u-u*v+v*v for u,v in spec[i:i+d])<=bound
        print(l,m,N,total,''.join(map(str,digits)),best,
              f'{best/(3*total):.6f}',flush=True)
''')
for m in range(1,6):test(m,round(5.32685*m))
