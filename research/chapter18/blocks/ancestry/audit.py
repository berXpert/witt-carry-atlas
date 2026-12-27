"""Verify the supplied data, prefix projections and ancestry. See README.md."""
import sys,hashlib
from collections import Counter
from pathlib import Path
from predict import slots,project,flip,quiet,forecast,line
from insertion import exhaustive

def data(fname):
    return {w:dict(tuple(map(int,t.split('='))) for t in terms)
            for w,*terms in map(str.split,open(fname))}
def diff(a,b):
    return min((k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)),default=None)
def stretch(d,f):
    return {k*f:v for k,v in d.items()}
def parent(w):
    A,B=slots(w[:-2])
    x,s=A[0],B[0]
    assert s
    for i,(a,b,c,d) in enumerate(zip(A,B,A[1:]+[0],B[1:]+[0])):
        if (s*a+(x*s*(x*a+s*b) if i else 0)+x*c+s*d)%3:
            return -3**(len(A)-i-1)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    if len(sys.argv)==1:sys.argv.append('./short_ghost.py')
    for row in open('frozen.sha256'):
        h,p=row.split()
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
    print('insertion certificate',exhaustive())
    wide,leaders={},{}
    for j,count in [(8,268),(9,928),(10,3028)]:
        n=3**(j-6)
        rows={w:list(map(int,r)) for w,*r in map(str.split,open(f'census{j}.txt'))}
        wide[j]=d=data(f'wide{j}.txt')
        assert len(rows)==count
        assert set(d)=={w for w,(s,r,h,c) in rows.items() if r>=27*n}
        assert max(r for _,r,_,_ in rows.values())==51*n
        if j==10:
            raw=''.join(' '.join(map(str,[w,*r[:3]]))+'\n' for w,r in sorted(rows.items()))
            assert hashlib.sha256(raw.encode()).hexdigest()=='d19d15e0e9fb7c727de25abf039bdd750b5e10b12df12b78350a5ecce6f5b75c'
        leaders[j]=[]
        for w,L in d.items():
            A,B=slots(w)
            assert quiet(A,B) and project(w)[2]==L
            s,r,h,c=rows[w]
            assert s==B[0] and r==min(L) and h==s*A[0]*L[r]%3 and c==-L[r]%3
            if r==51*n:
                assert c==2 and parent(w)==-27*n
                leaders[j].append(w)
        print('level, wide, records',j,len(d),len(leaders[j]))
    old=leaders[8]
    print('word prefix_offset deletion_start_zero_based old_record first_scaled_difference')
    starts=[]
    for w in leaders[9]:
        assert w[:-2] not in old
        dels=[(i,w[:i]+w[i+2:]) for i in range(18) if w[:i]+w[i+2:] in old]
        starts+=dels
        diffs={diff(wide[9][w],stretch(wide[8][u],3)) for u in old}
        assert diffs==({1455} if dels else {1431})
        print(w,parent(w),*(dels[0] if dels else ('-','-')),min(diffs))
    assert len(starts)==4 and all(i==0 for i,_ in starts)
    for w in old:
        t=w[:-12]+('2211' if w[-1]=='2' else '1122')+w[-12:]
        assert t in leaders[10] and diff(wide[10][t],stretch(wide[8][w],9))==4347
    for w,L in wide[8].items():
        t=w if w[-1]=='2' else flip(w)
        i,j=int(t[6]),int(t[10])
        a,b=((1+i-j)%3,-j%3) if t.startswith('11') else (-j%3,0)
        assert (L[243] if 243 in L else 0,L.get(405,0),L.get(459,0))==(a,a,b)
    pred=data('predicted.txt')
    assert pred.keys()==dict(forecast(10)).keys()
    assert {w for w,L in pred.items() if min(L)==4131}==set(leaders[10])
    errors=Counter(diff(v,wide[10][w]) for w,v in pred.items())
    assert errors=={4293:36,4347:8,4365:4}
    print('first forecast errors',errors)
    print('all checks passed')
