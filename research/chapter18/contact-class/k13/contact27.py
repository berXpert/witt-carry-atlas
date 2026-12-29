"""Run with PYTHONPATH=k13:k12:k11:k10:k9:k8:k7:k5. Absolute input indices."""
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import json
import contact25,contact


@lru_cache(None)
def table():
    return json.loads(Path(__file__).with_name('table.json').read_text())


def save(A,B):
    return table()['keys'][contact.measure(A,B)]


def decode(saved,t,legacy=False):
    old,hits=table()['states'][saved]
    if len(t)!=18 or legacy or set(t)-set('12'):
        return contact25.decode(old,t,legacy)
    if t in hits:
        r,c=hits[t]
    else:
        x,*a=map(int,table()['series'][saved[:6]])
        for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
            a[0]=(a[0]+p)%3
            d=[-q*a[0]*v for v in a]
            d[0]+=p
            for j in range(1,len(a)):
                a[j]=(a[j]-sum(d[i]*a[j-1-i] for i in range(j)))%3
        if not a[0]:
            return 'nontie'
        for i in range(14):
            c=(a[i+1]-a[0]*a[i]-(i==0))*x**i%3
            if c:
                r=-3**(13-i)
                break
        else:
            raise AssertionError('missing silent suffix')
    u=Fraction(r,1594323)
    return u,c,(9+u)/378


def decode_all(saved,t):
    """Include eleven units. Keep decode() on the archived K13 stop list."""
    if len(t)!=2 or set(t)-set('12'):
        return decode(saved,t)
    # K8 reports negative offsets on its own scale 3^10.
    result=contact.negative(table()['series'][saved[:6]],t)
    if result=='nontie':
        return result
    if result is None:
        raise AssertionError('unexpected silent eleven-unit word')
    r,c=result
    u=Fraction(r,3**10)
    return u,c,(9+u)/378
