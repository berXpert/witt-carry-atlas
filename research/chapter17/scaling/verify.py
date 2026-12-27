"""Independent verification of the circuit certificates over the two families."""
from util import *
from collections import Counter
import json
if not __debug__:raise RuntimeError('Assertions required')
base=Path(__file__).resolve().parent
sizes={6:(8,6,6),8:(52,72,94),10:(11,31,18),12:(16,21,41),14:(12,31,65),16:(116,335,827),18:(4,9,14),20:(290,1102,3185)}
cutoffs=[34,104,328,990,2970,8892,26784,80136]
names=json.loads((base/'circuits.json').read_text())
def flag(s):return (int(s[3])-sum(map(int,s[4::2])))%3!=0
def checktable(n):
    A,x,y,w=read(n)
    assert np.bincount(w,minlength=4).tolist()==[0,*sizes[n]]
    assert max(A)==cutoffs[n//2-3] and np.all((x!=y).any(0))
    words={};pairs=set()
    lines=(DATA/f'{n}.tsv').read_text().splitlines()[1:]
    if n in (12,16,20):J,B=context(n)
    for t,row in enumerate(lines):
        i,j,u,v=row.split()
        assert i<j and flag(i)!=flag(j) and (i,j) not in pairs
        pairs.add((i,j))
        for s,d in ((i,u),(j,v)):
            assert s[:3] in ('120','210') and len(s)==n and set(s[3:])<={'1','2'}
            assert len(d)==len(A) and set(d)<={'0','1','2'}
            if n in (12,16,20):d+=B[t].tobytes().hex()
            assert words.setdefault(s,d)==d
    if n in (12,16,20):
        assert len(B)==len(w) and set(A).isdisjoint(J) and max(J)<=max(A)
        assert B.min()>=0 and B.max()<=2
    # A pair of singleton axes with both signed two-axis directions
    # excludes every affine triple even on the whole window.
    delta=x-y
    S=np.flatnonzero((delta[w==1]!=0).any(0))
    obstacles=[(A[i],A[j]) for i,j in combinations(S,2)
               if set((delta[w==2,i]*delta[w==2,j])%3)>={1,2}]
    assert bool(obstacles)==(n in (8,10,12,16,20))
    print('length',n,'words in ledger',len(words),'pairs',len(w),'affine obstructions',len(obstacles))
    return A,x,y,w
def check(label,F,G,w):
    hit=(np.array(F).T-np.array(G).T)%3!=0
    assert hit.shape==(len(w),3)
    scores=[w+hit[:,:i].sum(1) for i in range(1,4)]
    assert all(np.all(s>i) for i,s in enumerate(scores,1))
    print(' ',label,'prefix minima',[int(min(s)) for s in scores], 'final distance counts 4/5/6',np.bincount(scores[2],minlength=7)[4:].tolist())
def small(n,X):
    def col(*ks):return [X[i] for i in ks]
    if n==6:return [X[33]+X[34]]*3
    if n==8:
        a,b,c,d=col(81,96,102,104)
        g=(b-d)*(a-c+d)
        return [b+c-d,g-b+d,g-b+d]
    if n==10:
        a,b,c,d=col(306,312,326,328)
        return [a+c+d,a+c-d,-a+b+c+d*d]
    if n==12:
        a,b,c,d,e=col(972,984,988,990,978)
        g=(a+b)*d
        h=(b-d)*(d+e)
        return [a+b+c+d+g,a+b+c+h,-a+b+c-g+h]
    if n==14:
        a,b,c,d,e=col(2916,2970,2952,2961,2964)
        return [a+b+c,a-b-c+d+e,a-b-c+d-e]
    if n==18:return [X[26568]+X[26649]+X[26784]]*3
def twelve(X,mode):
    a,b,c,d=[X[i] for i in (972,984,988,990)]
    if mode=='context':
        g=(d+X[954])*(b-d+X[729]+X[954])
        return [a-b+c+g,-a-b+c+g,a-b-c+d+g]
    if mode=='four-quadratic':
        t=(d-c)*(d+c);u=(a+b)*d;v=b*(b+d)
        z=a+b+d+u+t
        return [a-b+d+t,z-b+v,z]
    g=d*(a+b+d);h=(a-b+d)*(g-a-b)
    return [a+b+c+d+g,c+d+h,c-b+g+h]
def evaluate(C,X):
    t=np.array([X[i] for i in C['axes']],dtype=np.int64)
    def lin(bits):
        assert len(bits)==len(t) and set(bits)<={'0','1','2'}
        return np.array(list(map(int,bits)))@t%3
    q=[lin(u)*lin(v)%3 for u,v in C['first']]
    t=np.vstack([t,q])
    return [(lin(l)+sum(lin(u)*lin(v) for u,v in P))%3 for l,P in C['outputs']]
for n in sizes:
    A,x,y,w=checktable(n)
    X=dict(zip(A,x.T));Y=dict(zip(A,y.T))
    if n not in (16,20):check('active',small(n,X),small(n,Y),w)
    if n in (12,16,20):
        J,B=context(n)
        X.update(zip(J,B.T));Y.update(zip(J,B.T))
    if n==12:
        for mode in ('context','four-quadratic','four-cubic'):check(mode,twelve(X,mode),twelve(Y,mode),w)
    for name,C in names.items():
        if n!=C['n']:continue
        if 'context' not in name:assert C['axes']==A
        q=len(C['first']);p=sum(len(P) for l,P in C['outputs'])
        print(' ',name,'products',q+p,'depth',1+int(p>0),'inputs',len(C['axes']))
        check(name,evaluate(C,X),evaluate(C,Y),w)
print('PASS')
