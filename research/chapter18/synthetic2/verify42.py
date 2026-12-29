"""Reconcile §37 aggregate maxima and all-later-time bounds."""
from pathlib import Path
from fractions import Fraction
old=[line.split() for line in Path('moving41.txt').read_text().splitlines()]
rows=[list(map(int,line.split())) for line in Path('moving42.txt').read_text().splitlines()]
assert len(rows)==12
for i,(l,m,n,total,v,b,d) in enumerate(rows):
    assert (l,m,n)==(1+i%2,1+i//2,round(5.32685*m))
    if m<=5:
        assert [l,m,n,total,v]==list(map(int,old[i][:4]+old[i][5:6]))
    assert 0<Fraction(v,3*total)<=Fraction(b,3*d)<=Fraction(2,3)
    if m==6:assert Fraction(b,3*d)<Fraction(19,1000)
    print(l,m,f'{v/(3*total):.8f}',f'{b/(3*d):.8f}')
