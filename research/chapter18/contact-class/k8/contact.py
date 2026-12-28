"""Nine-unit readout. From contact-class use PYTHONPATH=k8:k7:k5."""
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import json
import decoder

Acols=(216,234,240,*range(242,255))
Bcols=(378,396,402,405,408,411,414)
four=(57,16,49,64,31,6,26,23,31,64,39,34,6,27,68,25,65,35,30,20,64,14,48)
five={1:1,10:3,0:9,22:27,13:50,21:81,14:47,15:194,11:31,20:204}


def measure(A,B,extended=True):
    x=int(A[162])
    r=[-int(B[324])%3]
    for i in range(1,5):
        y=x**i*int(B[405-81//3**i])
        r.append((y-sum(x**(j+1)*int(A[243-81//3**j])*r[i-j]
                        for j in range(1,i+1)))%3)
    cols=five if extended else dict(enumerate(four))
    values={i:int(A[Acols[i]] if i<16 else B[Bcols[i-16]]) for i in cols}
    f=[sum(c//3**j%3*values[i] for i,c in cols.items())%3
       for j in range(5 if extended else 4)]
    return ''.join(map(str,[x,*r,*f]))


@lru_cache(None)
def table():
    return json.loads(Path(__file__).with_name('table.json').read_text())


def save(A,B,extended=True):
    """Use decoder.decode for extended=False, contact.decode otherwise."""
    return table()['five' if extended else 'four'][measure(A,B,extended)]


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
    for i in range(11):
        c=(r[i+1]+s*r[i]-(i==0))*x**i%3
        if c:
            return -3**(10-i),c
    return None


def decode(saved,t,legacy=False):
    """Set legacy=True to retain K7's K2 eligibility at 21 units."""
    old,hits=table()['states'][saved]
    if legacy or len(t)!=12:
        return decoder.decode(old,t)
    if set(t)-set('12'):
        raise ValueError('expected unit pairs')
    result=negative(table()['series'][saved[:6]],t)
    if result=='nontie':
        return result
    r,c=result or hits[t]
    u=Fraction(r,59049)
    return u,c,(9+u)/378
