"""Direct tangent substitutions on Cycle 39 parents and their child hits."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'kj3'/'review'))
from check import equal, expand, fit, parent


def matches(w, z, k, bases, free, expected):
    signs,P,hits,_,j1 = parent(w)
    target,Q,answers,_,j2 = parent(z)
    assert signs==target==(2,1,k) and {j1,j2}=={108,109}
    assert [d for d,_ in hits]!=[d for d,_ in answers]
    degrees = (2268+k,648+k,324+k)
    assert all(X[0]==Y[0] for X,Y in zip(P,Q))
    assert all((k+i)%3==0 for i in free)
    units = []
    for base,goal in zip(bases,expected):
        b = 'HEA'.index(base)
        unit = fit(P[b],Q[b],degrees[b],free)
        assert unit[0]==1
        units.append(unit)
        print('fit',base,'U',''.join(map(str,unit)))
        cuts = []
        for X,Y,d,name in zip(P,Q,degrees,'HEA'):
            Z = expand(X,d,unit)
            projected = bytes(v if (d+i)%3 else 0 for i,v in enumerate(Z))
            m = equal(projected,Y)
            cuts.append(k+m)
            if m<len(Y):
                print(name,'first mismatch',d+m,projected[m],Y[m])
        assert tuple(cuts)==goal and cuts[b]==324
        print('exclusive H E A',*cuts)
    assert len(units)==len(expected)==2
    assert equal(*units)==max(min(a,b) for a,b in zip(*expected))-k
    return expected


def below(p,q):
    return all(x<=y for x,y in zip(p,q))


def complement(boxes):
    # Membership is constant between consecutive boundary planes.
    edges = [sorted({0,325}|{p[i]+1 for p in boxes}) for i in range(3)]
    unexcluded = 0
    minima = []
    for cell in product(*(zip(e,e[1:]) for e in edges)):
        p = tuple(a for a,b in cell)
        if any(below(p,q) for q in boxes):
            continue
        if not any(below(q,p) for q in minima):
            minima.append(p)
        size = 1
        for a,b in cell:
            size *= b-a
        unexcluded += size
    print('unexcluded',unexcluded,'minimal triples',*minima)
    assert unexcluded==312652


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    boxes = matches('21121012212','012212012211',190,'HE',{},
                    [(324,311,298),(311,324,298)])
    boxes += matches('011122012211','011211012212',191,'HE',{1:2},
                     [(324,310,299),(310,324,299)])
    boxes += matches('011111012212','011122012211',191,'EA',{1:2},
                     [(299,324,310),(299,310,324)])
    complement(boxes)
    print('additional E,A controls')
    matches('12212012212','12212012211',190,'EA',{2:1},
            [(298,324,307),(298,307,324)])
    matches('12111012212','12111012211',188,'EA',{4:1},
            [(296,324,305),(296,305,324)])
