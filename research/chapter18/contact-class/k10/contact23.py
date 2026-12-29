"""Use PYTHONPATH=k10:k9:k8:k7:k5. small=True requires zero or one initial zero."""
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import json
import four,contact


@lru_cache(None)
def table():
    return json.loads(Path(__file__).with_name('table.json').read_text())


def save(A,B,small=False):
    mode='small' if small else 'all'
    key=(contact if small else four).measure(A,B)
    return mode,table()[mode][key]


def decode(saved,t,legacy=False):
    mode,key=saved
    old,hits=table()[mode+'States'][key]
    if len(t)!=14 or legacy or set(t)-set('12'):
        return contact.decode(old,t,legacy)
    if t not in hits:
        x,*a=map(int,table()['series'][key[:6]])
        for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
            a[0]=(a[0]+p)%3
            d=[-q*a[0]*v for v in a]
            d[0]+=p
            for j in range(1,len(a)):
                a[j]=(a[j]-sum(d[i]*a[j-1-i] for i in range(j)))%3
        if not a[0]:
            return 'nontie'
        for i in range(12):
            c=(a[i+1]-a[0]*a[i]-(i==0))*x**i%3
            if c:
                r=-3**(11-i)
                break
        else:
            raise AssertionError('missing silent suffix')
    else:
        r,c=hits[t]
        if not c:
            return 'offset >= 729'
    u=Fraction(r,177147)
    return u,c,(9+u)/378
