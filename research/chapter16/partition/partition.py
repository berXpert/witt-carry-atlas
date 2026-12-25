"""Finite-horizon output and continuation certificates through length 13."""
import contextlib,io
from itertools import product, combinations
from pathlib import Path
from math import gcd
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'cover'))
from forecast import fit,language,first,neg

def tables():
    with contextlib.redirect_stdout(io.StringIO()):
        F=first(language())
        tab=[fit(F,13,k)[2] for k in (False,True)]
    states=[[[int(a) for a in row.split()[:5]] for row in lines.splitlines()[1:]] for lines in tab]
    return F,states

def run(T,w):
    q=0
    for x in w[3:]:q=T[q][int(x)+2]
    return q

def data(folder):
    F,T=tables()
    live={x[:i] for x in F for i in range(3,len(x)+1)}
    data={}
    for n in range(3,14):
        width=3**(n-3)
        with (folder/f'atlas{n}').open() as f:
            g={i:tuple(map(int,line.split())) for i,line in enumerate(f)
               if i//width in {17,22}}
        assert len(g)==2*width
        for digits in product('012',repeat=n-3):
            w='122'+''.join(digits)
            a=g[int(w,3)]
            b=g[int(neg(w),3)]
            t=tuple(run(U,w) for U in T)
            assert all(U[q][1]==(w in F) for U,q in zip(T,t))
            data[w]=(t,w in live,a+b)
    return data

def norm(a):
    g=gcd(*a)
    return tuple(x//g for x in a)


def minimum(D, labels, marker):
    dead='1220'
    assert dead not in labels
    traces={w:{v[len(w):]:labels[v] for v in labels if v.startswith(w)}
            for w in set(labels)|{dead}}
    def different(x,y):
        k=13-max(len(x),len(y))
        for s in traces[x].keys() | traces[y].keys():
            if len(s)>k:
                continue
            a,b=traces[x].get(s),traces[y].get(s)
            if a!=b and (marker or 'accept' in (a,b) or None not in (a,b)):
                return True
        return False
    reps=[]
    assign={}
    for w in sorted(traces,key=lambda x:(len(x),x)):
        for i,r in enumerate(reps):
            if not different(w,r):
                assign[w]=i
                break
        else:
            assign[w]=len(reps)
            reps.append(w)
    assert all(different(x,y) for x,y in combinations(reps,2))
    transitions=[[assign.get(w+c,assign[dead]) for c in '012'] for w in reps]
    for w in D:
        q=0
        for c in w[3:]:
            q=transitions[q][int(c)]
        output=labels.get(reps[q])
        if marker or w in labels:
            assert output==labels.get(w)
        else:
            assert output!='accept'
    return len(reps)

def report(D):
    live=[w for w in D if D[w][1]]
    P=[w for w in live if D[w][0][0]!=15]
    F=set(live)-set(P)
    assert (len(D),len(P),len(F))==(88573,133,47)
    def conflict(w,v):
        return any((w+s in F)!=(v+s in F) for x in (w,v)
                   for t in F if t.startswith(x)
                   for s in [t[len(x):]] if len(s)<=13-max(len(w),len(v)))
    pairs=[(x,y) for x,y in combinations(P,2) if conflict(x,y)]
    print('profile minimum with_marker matched_pairs matched_histories')
    for name,f in features.items():
        L={w:f(D[w][2]) for w in P}
        H={w:tuple(L[w[:i]] for i in range(3,len(w)+1)) for w in P}
        matched=[(x,y) for x,y in pairs if H[x]==H[y]]
        labels={**L,**dict.fromkeys(F,'accept')}
        print(name,minimum(D,labels,False),minimum(D,labels,True),
              sum(L[x]==L[y] for x,y in pairs),len(matched))
    print("raw8 matched histories, shortest distinguishing suffix")
    for x,y in matched:
        s=min((w[len(t):] for t in (x,y) for w in F if w.startswith(t)
               and ((x+w[len(t):] in F)!=(y+w[len(t):] in F))),
              key=lambda s:(len(s),s))
        print(x,y,s)
    for k,model in enumerate('AB'):
        print(model,"state all live all(d/ratio/de/shape4/raw4/shape8/raw8) distinct_counts_live")
        for q in range(32):
            rows=[(ok,z) for t,ok,z in D.values() if t[k]==q]
            def counts(only_live):
                return '/'.join(str(len({f(z) for ok,z in rows if ok or not only_live}))
                                for f in list(features.values())[1:])
            print(model,q,len(rows),sum(ok for ok,z in rows),counts(False),counts(True))

features={'live':lambda a:True,'d':lambda a:a[0],'ratio':lambda a:norm(a[:2]),
          'de':lambda a:a[:2],'shape4':lambda a:norm(a[:4]),'raw4':lambda a:a[:4],
          'shape8':norm,'raw8':lambda a:a}

if __name__=='__main__':
    report(data(Path(sys.argv[1])))
