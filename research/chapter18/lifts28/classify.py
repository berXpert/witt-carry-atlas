"""Transport the full raw family to the 24 chosen representatives."""
from pathlib import Path
from collections import Counter,defaultdict
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'lifts25'))
from stabilizer import starts,step,first,envelope
from witness import targets,digits
from words import generate


def images(e,y,m):
    de=envelope(e,1134)
    dy=envelope(y,324)
    def descend(a,b,h):
        j=min(first(de,h,162),162)
        if a[:j]!=m[:j]:return
        if j==162:
            assert first(dy,h,108)>=108
            yield b
        else:
            for c in range(3):
                yield from descend(step(a,1134,h,c),step(b,324,h,c),h+1)
    return frozenset(v for a,b,_ in starts(e,y) for v in descend(a,b,2))


def vec(**coeff):
    a=bytearray(27)
    for name,c in coeff.items():a[int(name[1:])-405]=c%3
    return bytes(a)


def lin(*terms):
    return bytes(sum(c*a[i] for c,a in terms)%3 for i in range(27))


A=vec(e405=1)
P=vec(e414=1,e426=1)
Q=vec(e423=1,e429=1)


def orbit_shape(sig,orbits):
    s=int(sig[0])
    if len(orbits)==1:
        assert len(orbits[0]) in (2,3)
        assert len({a[1:] for a in orbits[0]})==1
        return
    assert sig in ('1110000','2110000')
    for z in (a for o in orbits for a in o if a[0]==1):
        base=lin((1,z),(-1,A))
        model={frozenset(lin((1,base),(a,A),(b,P),(-s*a*i,Q)) for a in (1,2) for b in range(3))
               for i in range(2)}
        if model==set(orbits):return
    raise AssertionError(sig)


def run(words):
    histogram=Counter()
    prior=(root/'lifts27/expected.txt').read_text()
    for sig,m,sparse,single in targets():
        orbits=defaultdict(list)
        for (k,e,y),w in words.items():
            if k!=sig:continue
            V=images(e,y,m)
            if V:orbits[V].append(w)
        points=set().union(*orbits)
        assert len({a[:81] for a in points})==1
        assert len(points)==sum(map(len,orbits))
        assert all(images(m,min(V),m)==V for V in orbits)
        kind='single' if single else 'distinct'
        histogram[kind,tuple(sorted(map(len,orbits)))]+=1
        print(sig,kind,sparse)
        for V,W in sorted(orbits.items(),key=lambda z:min(z[0])):
            print(len(W),W[0],*(digits(a[81:]) for a in sorted(V)))
        if single:
            orbit_shape(sig,[frozenset(a[81:] for a in V) for V in orbits])
        else:
            lines=prior.split(sig+' '+sparse+'\n')[1].split('optimal')[0].splitlines()
            assert {digits(min(V)[81:]):len(W) for V,W in orbits.items() if len(V)==1}=={
                a:int(n) for a,n,_ in map(str.split,lines)}
            assert len(lines)==len(orbits)
    for key,n in sorted(histogram.items()):print(*key,n)


if __name__=='__main__':
    run(generate())
