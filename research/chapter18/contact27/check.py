"""Pull the entire graph row to nine units. Offsets are in units of 3^(N-2)."""
from seeds import rows
from collections import Counter
from pathlib import Path
import sys
sys.path[:0] = ['../contact25', '../blocks']
import predict as p
from tails import paths


def projection(word):
    A,B = p.slots(word[:9])
    x = A[0]
    history = []
    for a,b in zip(map(int, word[9::2]), map(int, word[10::2])):
        history.append((A,B,a,b))
        A,B = p.advance(A,B,a,b)
    s = B[0]
    d = len(history)-2
    assert s and d >= 4
    U,V = {0:-x,1:s},{0:s,1:x}
    errors = {}
    for i in reversed(range(len(history))):
        A,B,a,b = history[i]
        z = (B[0]-a)%3
        P = A[1:]
        W = [(v+a*x*u)%3 for u,v in zip(P,B[1:])]
        assert min(U, default=d)+i >= d and min(V, default=d)+i+1 >= d
        # Only the first three square offsets lie at or below 51.
        for j,r in enumerate((27,45,51)):
            c = P[0]**2 if not j else -P[0]*P[j]
            f = W[0]**2 if not j else -W[0]*W[j]
            l = z if not j else W[j-1]
            p.add(errors,r,U.get(d-i,0)*(-a*b*z*c-b*f) +
                  V.get(d-i-1,0)*(-a*c+b*z*l))
        U,V = p.row_back(U,V,a,b,z,x)
    assert min(U,default=d+1)>d and min(V)==d
    terms = [[] for _ in range(52)]
    for start,row in ((0,U),(18,V)):
        for k,c in row.items():
            m = 3**(k-d)
            for r in range(0,52,m):
                terms[r].append((start+r//m,c))
    return [(errors.get(i,0),t) for i,t in enumerate(terms)]


def values(data, terms):
    return tuple((i,v) for i,(c,t) in enumerate(terms)
                 if (v:=(c+sum(data[j]*a for j,a in t))%3))


def candidates():
    pairs = {x:list(paths(x)) for x in (1,2)}
    for i,w in enumerate(p.words(9)):
        A,B = p.slots(w)
        for j,level in enumerate(pairs[A[0]]):
            for z,t in level:
                if z == B[0] and p.quiet(*p.slots(w+t)):
                    yield i,w+t,j


def check(states):
    print('states',len(states),len(set(states)))
    assert len(states)==27 and len(set(states))==6
    assert all(a==states[5] for a in states[5:])
    winners = [set(line.split()[-1] for line in Path('../contact26/expected.txt').read_text().splitlines()
                   if line.startswith('set '+str(i))) for i in '01']
    hist = Counter()
    latest = Counter()
    lost = set()
    for i,w,j in candidates():
        t = projection(w)
        assert len(t)==52
        seq = [values(a[70*i:70*i+70],t) for a in states]
        for z,v in enumerate(seq):
            assert v and (v[0][0]==51)==(w in winners[int(z>0)]), (w,z,v)
            if v[0][0]==51:
                assert v[0][1]==1
        hist[j+6,seq[0][0][0],seq[1][0][0]] += 1
        for name,ds in [('full',seq),('hit',[v[0] for v in seq]),('order',[v[0][0] for v in seq])]:
            last = max((z for z in range(1,len(ds)) if ds[z]!=ds[z-1]),default=0)
            latest[name,last] += 1
        if w in winners[0]-winners[1]:
            lost.add(w)
            c = int(w[7])
            assert seq[0] == ((51,1),)
            assert all(v==((18,c),(36,c),(51,1)) for v in seq[1:])
            print('loss',w,c)
            # Terms of the linear row that change when z goes from 0 to 1.
            for k in (6,12,18):
                parts = []
                for pos,u in t[k][1]:
                    q = i*70+pos
                    v = u*(states[1][q]-states[0][q])%3
                    if v:
                        parts.append(('A' if pos<18 else 'B',pos if pos<18 else pos-18,v))
                print(k,*parts)
    assert lost == winners[0]-winners[1]
    assert sum(hist.values()) == 1504
    assert latest['hit',0]+latest['hit',1]==1504
    for k,count in sorted(hist.items()):
        print('N, old, new, count',*k,count)
    print(sorted(latest.items()))


if __name__=='__main__':
    check(rows())
