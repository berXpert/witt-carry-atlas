"""Frozen comparison on fresh boxes and independent archived-panel audit."""
from ast import literal_eval
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')
here = Path(__file__).resolve().parent
root = here.parent
window = [p for p in range(37,998) if all(p%i for i in range(2,p))]


def rows(path):
    for line in path.read_text().splitlines():
        yield literal_eval(line)


def fractions(extra):
    # Independently reverse the progression: for fixed m solve for n.
    c = next(i for i in range(2783) if (4*i-1)%121==(5*i-1)%23==0)
    for X in ((128000,) if extra else (4000,64000)):
        box = []
        for m in range(13*X+1,14*X+1):
            if m%6:
                continue
            for n in range(X+1+(c*m-X-1)%2783,2*X+1,2783):
                if gcd(m,n)!=1 or (X==64000 and n%36!=1) or (extra and n%360!=1):
                    continue
                A = 27*m**8-18*m**4*n**4+24*m*m*n**6-n**8
                B = 243*m**8-648*m**6*n*n+54*m**4*n**4-n**8
                assert (m-4*n)%121==(m-5*n)%23==0
                assert A%11==B%23==0 and gcd(A,B)==1
                if A%121 and B%529:
                    box.append((n,m,A,B))
        for n,m,A,B in sorted(box):
            yield X,m,n,A,B


def restrict(M,I):
    return [[M[i][j] for j in I] for i in I]


def reduce3(M,block=None):
    # With block specified, use only leading pivots to return its Schur complement.
    R = [r[:] for r in M]
    d = 0
    for j in range(len(M) if block is None else block):
        limit = len(M) if block is None else block
        k = next((k for k in range(d,limit) if R[k][j]),None)
        if k is None:
            assert block is None
            continue
        R[k],R[d] = R[d],R[k]
        for i in range(d+1,len(M)):
            f = R[d][j]*R[i][j]
            R[i] = [(x-f*y)%3 for x,y in zip(R[i],R[d])]
        d += 1
    return d if block is None else [r[d:] for r in R[d:]]


def alternating(M):
    # Solve u_i M_ij = -u_j M_ji on each connected component.
    u = {}
    for i in range(len(M)):
        if i in u:
            continue
        u[i] = 1
        todo = [i]
        while todo:
            j = todo.pop()
            for k,v in enumerate(M[j]):
                if v and k not in u:
                    u[k] = (-u[j]*v*M[k][j])%3
                    todo.append(k)
    assert all(u.values())
    T = [[v*u[i]%3 for v in row] for i,row in enumerate(M)]
    assert all((T[i][j]+T[j][i])%3==0 for i,j in product(range(len(M)),repeat=2))
    return T


def score(T):
    a,b,c,d,e,f = [T[i][j] for i,j in combinations(range(4),2)]
    fixed = bool(a and f and not (b or d))
    # Radical of the leading triple paired with the last column.
    adaptive = bool((d*c-b*e+a*f)%3)
    assert fixed <= adaptive == (reduce3(T)==4)
    return Counter(rows=1,fixed=int(fixed),adaptive=int(adaptive),early=int(not (a or b or d)))


def archived():
    from runpy import run_path
    archive = run_path(str(root/'family27/check.py'))['archive']
    totals = defaultdict(Counter)
    for key,a,M,d in archive():
        I = [i for i in range(6) if i not in (a-1,5)]
        c = score(restrict(M,I))
        assert c['adaptive']==(d==0)
        totals['all'].update(c)
        if a==3:
            totals[key[0]].update(c)
            totals['balanced'].update(c)
    assert totals['balanced']==Counter(rows=353,fixed=19,adaptive=231,early=13)
    assert totals['all']==Counter(rows=781,fixed=35,adaptive=494,early=29)
    print('archive rows fixed adaptive early')
    for key in [23,24,25,26,'balanced','all']:
        print(key,*(totals[key][k] for k in ('rows','fixed','adaptive','early')))


def fresh(detail,extra):
    data = list(rows(here/('extra.txt' if extra else 'panel.txt')))
    expected = list(fractions(extra))
    assert len(data)==len(expected)
    old = {tuple(r[1:3]):len(r) for r in rows(root/'family22/panel.txt')}
    overlap = [r for r in data if tuple(r[1:3]) in old]
    assert len(overlap)==(0 if extra else 255)
    assert all(r[0]==4000 for r in overlap)
    assert sum(len(r)==15 and old[tuple(r[1:3])]==14 for r in overlap)==(0 if extra else 13)
    counts = defaultdict(Counter)
    by_size = defaultdict(Counter)
    tails = defaultdict(Counter)
    if detail:
        print('X,m,n,window,A,B,repeat_excess,full_rank,nullity,status,fixed,adaptive,tailA,tailB,tail_rank,entry')
    for row,(X,m,n,A,B) in zip(data,expected):
        W = [p for p in window if A*B%p==0]
        assert row[:4]==[X,m,n,W]
        C = counts[X]
        C['eligible'] += 1
        reason = ('empty' if not W else 'odd' if len(W)%2 else
                  'repeat' if any(A*B%(p*p)==0 for p in W) else None)
        if reason:
            assert len(row)==4
            C[reason] += 1
            continue
        l = len(W)+2
        if row[4]!=l:
            assert len(row)==5 and 2<=row[4]<l and row[4]%2==0
            C['singular'] += 1
            continue
        C['scored'] += 1
        a,b,k,d,z,P,E,Q,F,M = row[5:]
        ex = []
        for N,mark,ps,es,num in [(A,11,P,E,a),(B,23,Q,F,b)]:
            assert ps==sorted(set(ps)) and len(ps)==len(es) and min(es)>0
            assert mark*prod(p**j for p,j in zip(ps,es))==N
            vals = [j for p,j in zip(ps,es) if p not in W]
            assert len(vals)==num
            ex.extend(vals)
        assert k==a+b-2 and len(M)==a+b and z==(3**d-1)//2+3*(k%2)
        assert all(len(r)==a+b and set(r)<={0,1,2} for r in M)
        T = alternating(M)
        rank = reduce3(T)
        assert rank==k-d and rank%2==0
        active = [[i for i in side if ex[i]%3] for side in (range(a),range(a,a+b))]
        assert all(active)
        assert reduce3(restrict(T,[i for i in range(a+b) if i not in [s[-1] for s in active]]))==rank
        rep = sum(ex)-len(ex)
        C['repeated_rows'] += int(rep>0)
        status = 'short'
        result = ['-']*6
        if min(map(len,active))>=2:
            I = active[0][:2]+active[1][:2]
            c = score(restrict(T,I))
            # Pair the last raw row with a generator in the original column basis.
            raw = restrict(M,I)
            generators = [v for v in product(range(3),repeat=3) if any(v) and
                          all(sum(x*y for x,y in zip(v,w))%3==0 for w in raw[:3])]
            assert len(generators)==(26 if c['early'] else 2)
            assert c['adaptive']==(len(generators)==2 and
                                   sum(x*y for x,y in zip(generators[0],raw[3]))%3!=0)
            C.update(c)
            J = [i for i in range(a+b) if i not in I]
            r = len(J)
            status = 'no_deletion' if min(map(len,active))==2 else 'deletable'
            result = [c['fixed'],c['adaptive'],a-2,b-2,'-','-']
            G = tails[a-2,b-2]
            G.update(c)
            G['repeated'] += int(rep>0)
            if status=='deletable':
                for size in (r,'all'):
                    Bc = by_size[X,size]
                    Bc.update(c)
                    for method in ('fixed','adaptive'):
                        Bc[method+'_pass'] += c[method]*(d==0)
            if c['adaptive']:
                assert status=='deletable'
                R = reduce3(restrict(T,I+J),4)
                assert R==alternating(R) and reduce3(R)==rank-4
                drop = {s[-1] for s in active}
                H = restrict(R,[i for i,j in enumerate(J) if j not in drop])
                assert reduce3(H)==rank-4 and len(H)==r-2
                result[4] = rank-4
                G['success'] += int(d==0)
                C['success'] += int(d==0)
                assert d or r%2==0
                if r==2:
                    assert d==0
                if r==4:
                    result[5] = H[0][1]
                    assert bool(H[0][1])==(d==0)
        C[status] += 1
        if detail:
            print(X,m,n,len(W),a,b,rep,l+rank,d,status,*result,sep=',')
    if detail:
        return
    keys = 'eligible empty odd repeat singular scored repeated_rows short no_deletion deletable rows fixed adaptive early success'.split()
    print('X',*keys)
    for x,C in [*counts.items(),('all',sum(counts.values(),Counter()))]:
        assert C['eligible']==sum(C[j] for j in ('empty','odd','repeat','singular','scored'))
        assert C['rows']==C['no_deletion']+C['deletable']
        assert C['scored']==C['short']+C['rows']
        print(x,*(C[j] for j in keys))
    print('height r rows fixed adaptive fixed_pass adaptive_pass')
    for x in counts:
        for r in list(range(2,1+max((j for i,j in by_size if i==x and j!='all'),default=1)))+['all']:
            print(x,r,*(by_size[x,r][j] for j in ('rows','fixed','adaptive','fixed_pass','adaptive_pass')))
    print('tail_A tail_B rows fixed adaptive early repeated success')
    for (a,b),G in sorted(tails.items()):
        print(a,b,*(G[j] for j in ('rows','fixed','adaptive','early','repeated','success')))


if __name__=='__main__':
    assert set(sys.argv[1:]) <= {'--detail','--extra'}
    if len(sys.argv)==1:
        archived()
    fresh('--detail' in sys.argv,'--extra' in sys.argv)
