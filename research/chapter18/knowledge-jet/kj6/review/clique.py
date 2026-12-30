"""Check 28 pairwise incompatible feature points using direct integer ghosts."""
from itertools import combinations
from pathlib import Path
from subprocess import check_output
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'review'))
from audit import compose, divide, graph, val

OFFSETS = (111,114,116,117,119)
POINTS = """
00000 11112 22221 00221 22112 11000 21200
01021 01212 21121 20212 02012 10121 12100
12021 02200 10012 20100 12012 02221 22100
01200 11021 21112 20001 10210 12212 02121
""".split()


def weight(d):
    w = 1
    while d%(3*w)==0:
        w *= 3
    return w


def normalize(E,A):
    e,a = [bytes(i*v%3 for i,v in enumerate(X)) for X in (E,A)]
    assert val(e)==val(a)==191
    T = divide(e[191:],a[191:],120)
    assert all(i+4*weight(324+i)>=120 for i,c in enumerate(T) if c)
    candidates = []
    for first in range(3):
        U = bytearray([1,first])
        for i in range(2,6):
            c = compose(E[191:192+i],839,U)[i]
            U.append(-839*E[191]*c%3 if (839+i)%3 else 0)
        G = compose(E[191:197],839,U)
        assert all(not c or (839+i)%3==0 for i,c in enumerate(G) if i)
        candidate = compose(T,324,U[:4])
        assert candidate==compose(T,324,U)
        candidates.append(candidate)
    return min(candidates)


def read(w):
    assert len(w) in (11,12) and w[:-11] in ("","0")
    assert w[-6]=="0" and set(w[-11:-6]+w[-5:]) <= {"1","2"}
    b,a,_,p,_ = map(int,w[-5:])
    x,s = 3-b,(b-a-p)%3
    assert s
    request = f'{w} 971\n'+''.join(f'{w}{3-s}{j} 2915\n' for j in (1,2))
    first,left,right = check_output([sys.argv[1]],input=request,text=True).splitlines()
    _,E,A = graph(first,324,x,s)
    hits = []
    for row in (left,right):
        H = graph(row,972,x,3-s)[0]
        i = val(H)
        hits.append((6804+i,H[i]))
    return (x,s,191,E[191]),tuple(hits),normalize(E,A)


def direction(a,b):
    v = bytes((x-y)%3 for x,y in zip(a,b))
    assert any(v)
    return min(v,bytes(-x%3 for x in v))


def code(v):
    return ''.join(map(str,v))


def conflicts(rows):
    for (w,(key,hit,A)),(z,(k,h,B)) in combinations(rows.items(),2):
        if key!=k or [d for d,_ in hit]==[d for d,_ in h]:
            continue
        diff = direction(A,B)
        if all(not c or i in OFFSETS for i,c in enumerate(diff)):
            yield bytes(diff[i] for i in OFFSETS),w,z


def required():
    C = [bytes(map(int,p)) for p in POINTS]
    assert len(set(C))==28>3**3
    dirs = {direction(a,b) for a,b in combinations(C,2)}
    assert len(dirs)==64
    return dirs

if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    words = Path(__file__).with_name('words.txt').read_text().split()
    rows = {w:read(w) for w in words}
    assert len(rows)==42
    print('word | x s k c | children | all nonzero normalized offsets and trits')
    for w,(key,hits,T) in rows.items():
        print(w,'|',*key,'|',*hits,'|',*((i,c) for i,c in enumerate(T) if c))
    witnesses = {v:(w,z) for v,w,z in conflicts(rows)}
    print('offsets',*OFFSETS)
    print('points',*POINTS)
    print('direction | parent pair')
    for v in sorted(required()):
        print(code(v),'|',*witnesses[v])
    print('verified 378 pairs, 64 directions, 42 parents, 84 children')
