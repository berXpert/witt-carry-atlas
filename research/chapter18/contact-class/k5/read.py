from cut import *
import numpy as np


def covers(supports):
    sets = []
    for s in sorted(supports,key=lambda s:(len(s),sorted(s))):
        if not any(t<=s for t in sets):
            sets.append(s)
    def dfs(left,used):
        nonlocal best
        if not left:
            if len(used)<best:
                best=len(used)
                solutions.clear()
            if len(used)==best:
                solutions.add(tuple(sorted(used)))
            return
        if len(used)>=best:
            return
        for i in sorted(left[0]):
            dfs([s for s in left if i not in s],used|{i})
    best = 100
    solutions = set()
    dfs(sets,set())
    return sorted(solutions)


def analyze(rows):
    bad,groups=measure(rows)
    labels = {w:(r['q'],r['early']) for w,r in rows.items()}
    for m in range(9):
        bins = defaultdict(set)
        for (x,r),g in groups.items():
            bins[x,r[:m+1]].update(labels[w] for w in g)
        print('ratio width',m,'keys',len(bins),'max labels',max(map(len,bins.values())))
    cols = [(k,i) for k,n in [('a',243),('b',405)] for i in range(n-81,n+12)]
    values = np.array([[r[k][i] for k,i in cols] for r in rows.values()],dtype=np.int16)
    idx = {w:i for i,w in enumerate(rows)}
    a,b = zip(*[(idx[u],idx[v]) for u,v in bad])
    D = np.unique((values[list(a)]-values[list(b)])%3,axis=0)
    active = np.flatnonzero(D.any(axis=0))
    cols = [cols[i] for i in active]
    D = D[:,active]
    supports = {frozenset(np.flatnonzero(d)) for d in D}
    assert frozenset() not in supports
    solutions = covers(supports)
    print('active',cols,'directions with signs',len(D),'minimum',len(solutions[0]),'solutions',len(solutions))
    for s in solutions[:3]:
        print([cols[i] for i in s])
    print('forced',[cols[i] for i in range(len(cols)) if frozenset([i]) in supports])
    for s in solutions[:3]:
        print('distinct compressed rows',len(np.unique(D[:,s],axis=0)))
    return D,cols,solutions


from itertools import product
from lookup import key,decode,measure as observation
from sparse import depth,rows as sparse
from fractions import Fraction


def linear(D,cols,solutions):
    assert len(solutions)==1
    s=solutions[0]
    assert [cols[i] for i in s]==[('a',216),('a',251),('a',252),('a',253),('a',254),('b',408),('b',414)]
    # Full ambient lower bound: a 3-space whose every direction conflicts.
    u,v,w = np.zeros((3,D.shape[1]),dtype=np.int16)
    u[15]=v[13]=1
    forbidden=set(map(tuple,np.vstack((D,-D%3)).tolist()))
    def combos(w):
        return {tuple((i*u+j*v+k*w)%3) for i,j,k in product(range(3),repeat=3) if i or j or k}
    for a in product((1,2),repeat=5):
        w[[0,1,7,10,14,19]]=(1,*a)
        if combos(w)<=forbidden:
            print('three-dimensional obstruction',w.tolist())
            break
    else:
        raise AssertionError
    P=D[:,s]
    forbidden=set(map(tuple,np.vstack((P,-P%3)).tolist()))
    def extend(basis,span,candidates):
        if len(basis)>=3:
            raise AssertionError('larger avoiding kernel')
        for i,a in enumerate(candidates):
            new=[tuple((c+k*d)%3 for c,d in zip(y,a)) for y in span for k in (1,2)]
            if any(y in forbidden for y in new):
                continue
            extend(basis+[a],span+new,[b for b in candidates[i+1:] if b.index(1)<a.index(1)])
    safe=[a for a in product(range(3),repeat=7) if a not in forbidden and next((t for t in a if t),0)==1]
    print('safe projective directions',len(safe))
    extend([],[(0,)*7],safe)
    assert all(key(1,(0,)*5,row)[6:]!='00000' for row in P)


def build(rows,out):
    D,cols,S=analyze(rows)
    linear(D,cols,S)
    series,readings,outputs = {},{},[]
    names = {}
    for word,row in rows.items():
        w=word.lstrip('0')
        x,r=ratio(*slots(w),9)
        code=key(x,r,[row[k][i] for k,i in (cols[j] for j in S[0])])
        assert observation(row["a"],row["b"])==code
        name=code[:6]
        assert series.setdefault(name,''.join(map(str,r)))==''.join(map(str,r))
        value=(row['q'],dict(row['early']))
        if value not in outputs:
            outputs.append(value)
        assert readings.setdefault(code,outputs.index(value))==outputs.index(value)
        names[word]=code
    print('lookup',len(series),len(readings),len(outputs))
    Path(out).write_text(json.dumps(dict(series=series,readings=readings,outputs=outputs),
                                    sort_keys=True,separators=(',',':'))+'\n')
    return names


def verify(rows,names):
    # Load the committed table, including its K2 residuals.
    from lookup import tables,store,choices
    lookup,_=tables()
    for w,code in names.items():
        saved=store(code)
        assert len(saved)==8 and choices(saved[:6])[int(saved[6:],3)]==lookup['readings'][code]
        q,early=lookup['outputs'][lookup['readings'][code]]
        assert q==rows[w]['q']
        assert early=={k:list(v) for k,v in rows[w]['early']}
        for suffix,(r,c) in early.items():
            assert decode(code,suffix)[:2]==(Fraction(r,81*3**(len(suffix)//2)),c)
    for name in lookup['series']:
        w=next(w for w,k in names.items() if k[:6]==name)
        for n in (4,6,8):
            for t in product('12',repeat=n):
                suffix=''.join(t)
                a,b=slots(w.lstrip('0')+suffix)
                result=decode(names[w],suffix)
                if not b[0]:
                    assert result=='nontie'
                else:
                    C=sparse(a,b)[0]
                    i=depth(C)
                    if i is None:
                        assert result[0]>=0
                    else:
                        assert result[:2]==(Fraction(-1,3**i),C[i])
    for w in ('11122','12211','012211'):
        full=w+'1112211221212111'
        i=len(w)+4
        print('K4 decoder',names[full[:i]],full[i:],decode(names[full[:i]],full[i:]))


if __name__=='__main__':
    rows=json.loads(Path(sys.argv[1]).read_text())
    names=build(rows,sys.argv[2])
    verify(rows,names)
