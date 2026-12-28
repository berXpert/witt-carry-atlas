"""From genuine nine-unit coefficients to the K7 saved state and response."""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
import json
from lookup import decode as previous

# a249,b414,a252,a240,a253,a251,a254,a250,b408
columns = [1,3,9,27,2,29,81,125,128]


def observe(A,B):
    x=int(A[162])
    r=[-int(B[324])%3]
    for i in range(1,5):
        y=x**i*int(B[405-81//3**i])
        r.append((y-sum(x**(j+1)*int(A[243-81//3**j])*r[i-j]
                        for j in range(1,i+1)))%3)
    v=[A[249],B[414],A[252],A[240],A[253],A[251],A[254],A[250],B[408]]
    f=[sum((c//3**j%3)*int(a) for c,a in zip(columns,v))%3 for j in range(5)]
    return ''.join(map(str,[x,*r,*f]))


@lru_cache(None)
def table():
    return json.loads(Path(__file__).with_name('table.json').read_text())


def save(A,B):
    return table()['inputs'][observe(A,B)]


def negative(series,t):
    x,*r=map(int,series)
    for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
        r[0]=(r[0]+p)%3
        d=[-q*r[0]*a for a in r]
        d[0]+=p
        for j in range(1,len(r)):
            r[j]=(r[j]-sum(d[i]*r[j-1-i] for i in range(j)))%3
    s=-r[0]%3
    if not s:
        return 'nontie'
    for i in range(10):
        c=(r[i+1]+s*r[i]-(i==0))*x**i%3
        if c:
            return -3**(9-i),c
    return None


def decode(saved,t):
    old,hits=table()['states'][saved]
    if len(t)!=10:
        return previous(old,t)
    if set(t)-set('12'):
        raise ValueError('expected unit pairs')
    answer=negative(table()['series'][saved[:6]],t)
    if answer=='nontie':
        return answer
    r,c=answer or hits[t]
    u=Fraction(r,19683)
    return u,c,(9+u)/378
