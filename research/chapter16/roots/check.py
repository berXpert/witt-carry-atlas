"""Check signed extensions using atlas1 through atlas12."""
from pathlib import Path
from collections import Counter
import sys

A = {n: [tuple(map(int, line.split())) for line in
         (Path(sys.argv[1])/f'atlas{n}').read_text().splitlines()]
     for n in range(1, 13)}
def word(n, i):
    return ''.join(str(i//3**j%3) for j in reversed(range(n)))

def rank(words,j):
    """Sparse elimination over F3. The inverse of each nonzero pivot is itself."""
    rows={}
    for s in words: rows.setdefault(s[:j],{})[s[j:]]=1
    basis={}
    for v in rows.values():
        while v:
            b=min(v)
            if b not in basis:
                basis[b]=v
                break
            w=basis[b]
            c=w[b]*v[b]
            v={i:t for i in v.keys()|w.keys() if (t:=(v.get(i,0)-c*w.get(i,0))%3)}
    return len(basis)

neg = str.maketrans('12','21')
V = {}
for n in range(1, 13):
    T = {}
    for i, (m,e,p,q) in enumerate(A[n]):
        if not i%3 or e != 2*m:
            continue
        s = word(n, i)
        T[s] = m,p,q
        if n > 10:
            continue
        b = 1 if p>q else 2
        f = A[n+2][9*i+3-b][4-b]
        if n<=8:
            g = A[n+4][81*i+12*b][0]
        elif max(p,q)<3*m:
            assert f<7*m
            g = f
        elif s[-2]=='0' and s[:-2] in V:
            a,F,G = V[s[:-2]]
            assert m==2*a
            g = 8*a+G if f==7*m else 7*m
        else:
            assert f==7*m
            g = f
        V[s] = m,f,g
    count = Counter()
    flags = [[], []]
    for s,(m,p,q) in T.items():
        if s.lstrip('0')[0]=='2':
            continue
        t = s.translate(neg)
        M,Q,P = T[t]
        if n<=10: assert m==M and (p>q)==(P>Q)
        if (p,q)!=(P,Q):
            assert s.startswith('122')
            count['reversal']+=1
            flags[0].extend([s,t])
        if n<=10 and V[s]!=V[t]:
            print('source',s,T[s],(M,P,Q),V[s],V[t])
            count['fg']+=1
        if s[-2:-1]=='0' and s[:-2] in V:
            a,F,G=V[s[:-2]]
            _,H,J=V[t[:-2]]
            i=int(s[:-2],3)
            fast=2 if A[n-2][i][2]>A[n-2][i][3] else 1
            useF=int(s[-1])==fast
            assert (min(p,q),max(p,q))==(4*a,F if useF else 6*a)
            assert ((p,q)!=(P,Q))==(useF and F!=H)
            if (F!=H if useF else G!=J):
                count['highF' if useF else 'highG']+=1
                flags[1].extend([s,t])
                assert s.startswith('122')
    print(n,dict(count))


    if n in (9,11):
        print('ranks', n, [[rank(words,j) for j in range(1,n)] for words in flags])

print('Zero before the final sign')
cases = Counter()
for n in range(3,13):
    for i,(m,e,p,q) in enumerate(A[n]):
        if not i%3 or i//3%3 or e!=2*m:
            continue
        u = i//9
        x,h,P,Q = A[n-2][u]
        assert m==2*x
        k = max(p,q)
        if u%3:
            assert 3*h>=4*x
            if h==2*x:
                cases['generated']+=1
                continue
            if 3*h==4*x:
                assert 3*k<13*x
                cases['boundary']+=1
            elif h>2*x:
                assert k==6*x
                cases['above']+=1
            else:
                assert k==3*h
                cases['between']+=1
        else:
            if n>3:
                v=u//3
                d,j,_,_=A[n-3][v]
                assert not (v%3 and 3*d==4*j)
            assert k<=6*x
            cases['zero']+=1
        if n<=10:
            _,f,g=V[word(n,i)]
            assert max(f,g)<=7*m
print(sorted(cases.items()))
