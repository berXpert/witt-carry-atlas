"""Check the exit list using integer cross-products only. No imports from the search."""
from itertools import product
import csv
if not __debug__:raise RuntimeError('Run with assertions on')
patterns=[]
with open('exits.csv') as f:
    for r in csv.DictReader(f):
        w=r['pattern']
        assert w[0]=='E' and set(w)<=set('EF')
        patterns.append(w)
        # Bound x by two pairs (numerator,denominator) for the cylinder.
        ends=[(4,1),(28,5)]
        for c in w[::-1]:
            u,v=(8,3) if c=='F' else (28,6)
            ends=[(p+u*q,v*q) for p,q in ends]
        # Current x' = (A + Bx)/x after an initial reciprocal step.
        A,B=27,0
        assert all(9*q<2*p<12*q for p,q in ends)
        route=r['inverse_steps_between_swaps'].split()
        assert 1<=len(route)<22
        for block in route:
            k=int(block[1:])
            assert k>0 and block[0] in 'FE'
            c,m=(16,2**(k-1)) if block[0]=='F' else (18,2**k)
            for p,q in ends:
                n=A*q+B*p
                assert 4*p<n<6*p
                assert (3*n<16*p) if c==16 else (3*n>16*p)
                assert 2*p<=m*(c*p-3*n)<4*p
            A,B=3*m*A,3*m*B+8-c*m
        assert (A,B)==(int(r['A']),int(r['B']))
        d=int(r['divisor'])
        assert d in (32,64)
        for p,q in ends:
            n=A*q+B*p
            assert 9*p<2*n<12*p
            assert 0<n<d*q
        # X=a/b with a=4 mod 8 and b odd. Test all permitted residues.
        for a in range(4,d,8):
            for b in range(1,d,2):
                assert (A*b+B*a)%d==0
seen=0
for s in product('EF',repeat=15):
    w='E'+''.join(s)
    assert any(pattern in w for pattern in patterns),w
    seen+=1
print('Verified',len(patterns),'patterns covering',seen,'itineraries')
