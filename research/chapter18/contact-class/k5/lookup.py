"""Self-contained nine-unit decoder for the K5 sample. See README for cuts."""
import json
from fractions import Fraction
from pathlib import Path
from functools import lru_cache


def key(x,r,values):
    """R through degree four. Values A216,A251,A252,A253,A254,B408,B414."""
    a,b,c,d,e,f,g = values
    return ''.join(str(int(t)%3) for t in (x,*r[:5],a,c-b,e-d+b,f-d-b,g-d))


def measure(A,B):
    """A and B indexed by absolute degree through 254 and 416 respectively."""
    x=int(A[162])
    r=[-int(B[324])%3]
    if x not in (1,2):
        raise ValueError('missing nine-unit first sign')
    for i in range(1,5):
        y=x**i*int(B[405-81//3**i])
        r.append((y-sum(x**(j+1)*int(A[243-81//3**j])*r[i-j]
                        for j in range(1,i+1)))%3)
    return key(x,r,[int(A[i]) for i in (216,251,252,253,254)]+[int(B[i]) for i in (408,414)])


@lru_cache(None)
def tables():
    here = Path(__file__).resolve().parent
    return (json.loads((here/'lookup.json').read_text()),
            json.loads((here.parent/'k2/signed.json').read_text()))


@lru_cache(None)
def choices(name):
    readings = tables()[0]['readings']
    return tuple(sorted({v for k,v in readings.items() if k[:6]==name}))


def store(observation):
    """Six ratio/sign trits followed by a two-trit local index."""
    name=observation[:6]
    i=choices(name).index(tables()[0]['readings'][observation])
    assert i<9
    return name+str(i//3)+str(i%3)


def decode(observation,suffix):
    """Return (normalized offset r/M, C trit, J/d), or a domain message."""
    if len(suffix)%2 or set(suffix)-set('12'):
        raise ValueError('expected complete unit pairs')
    lookup,k2 = tables()
    name = observation[:6]
    number = (choices(name)[int(observation[6:],3)] if len(observation)==8
              else lookup['readings'][observation])
    q,early = lookup['outputs'][number]
    if len(suffix) in (4,6,8):
        m = 81*3**(len(suffix)//2)
        if suffix in early:
            r,c = early[suffix]
        else:
            x = int(name[0])
            R = list(map(int,lookup['series'][name]))
            for p,b in zip(map(int,suffix[::2]),map(int,suffix[1::2])):
                R[0]=(R[0]+p)%3
                z = -R[0]
                den = [(p+b*z*R[0])%3]+[b*z*t%3 for t in R[1:]]
                for i in range(1,len(R)):
                    R[i]=(R[i]-sum(den[k]*R[i-1-k] for k in range(i)))%3
            s = -R[0]%3
            if not s:
                return 'nontie'
            for i in range(len(R)-1):
                c = (R[i+1]+s*R[i]-(i==0))*x**i%3
                if c:
                    r = -m//3**i
                    break
            else:
                raise AssertionError('missing silent result')
        offset = Fraction(r,m)
    else:
        for i in range(0,len(suffix),2):
            q=k2['states'][q][1][k2['alphabet'].index(suffix[i:i+2])]
        out = k2['states'][q][0]
        if out is None:
            return 'outside domain'
        r,c=out
        offset=Fraction(r,729)
    return offset,c,(9+offset)/378


if __name__=='__main__':
    import sys
    print(decode(*sys.argv[1:]))
