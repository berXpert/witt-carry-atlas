"""Enumerate the disjoint panel independently and compare every plane."""
from ast import literal_eval
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")

here = Path(__file__).resolve().parent
old = here.parent / "family23"
primes = [p for p in range(37,998) if all(p%i for i in range(2,p))]
edges = list(combinations(range(4),2))


def read(file):
    return [literal_eval(line) for line in file.read_text().splitlines()]


def forms(m,n):
    return (27*m**8-18*m**4*n**4+24*m**2*n**6-n**8,
            243*m**8-648*m**6*n**2+54*m**4*n**4-n**8)


def population():
    # Enumerate denominators by numerator, reversing the GP scan.
    c = next(i for i in range(2783) if (4*i-1)%121==(5*i-1)%23==0)
    for X in (8000,16000,32000):
        box = []
        for m in range(13*X+1,14*X+1):
            if m%6:
                continue
            n0 = 7 + 12*((c*m-7)*pow(12,-1,2783)%2783)
            for n in range(X+1+(n0-X-1)%33396,2*X+1,33396):
                if gcd(m,n)!=1:
                    continue
                A,B = forms(m,n)
                assert n%12==7 and (m-4*n)%121==(m-5*n)%23==0
                assert A%11==B%23==0 and gcd(A,B)==1
                if A%121 and B%529:
                    box.append((n,m,A,B))
        for n,m,A,B in sorted(box):
            yield X,m,n,A,B


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))%3


def pf(v):
    a,b,c,d,e,f = v
    return (a*f-b*e+c*d)%3


def projective(k):
    return [x for x in product(range(3),repeat=k) if next((i for i in x if i),0)==1]


def digits(v):
    return ''.join(map(str,v))


def support(v):
    return 6-v.count(0)


def graph(v):
    degree = [0]*4
    for x,(i,j) in zip(v,edges):
        if x:
            degree[i]+=1
            degree[j]+=1
    return digits(sorted(degree,reverse=True))


def decomposition(v):
    a,b,c,d,e,f = v
    m = [(x+1)%3-1 for x in (a*f,-b*e,c*d)]
    h = sum(bool(x) for x in m)
    base = 4*(h==0)+36*(not any(v))+2*(h==2)+(h==3)
    signed = ((h==3)-2*(h==2))*sum(x*y for x,y in combinations(m,2))
    return base,signed


fresh = read(here/'panel.txt')
prior = read(old/'panel.txt')
expected = list(population())
assert len(expected)==len(fresh)
assert not ({(r[1],r[2]) for r in fresh} & {(r[1],r[2]) for r in prior})
for row,(X,m,n,A,B) in zip(fresh,expected):
    v = [p for p in primes if A*B%p==0]
    assert row[:4]==[X,m,n,v]
    if not v or len(v)%2 or any(A*B%(p*p)==0 for p in v):
        assert len(row)==4
        continue
    assert row[4]%2==0 and 2<=row[4]<=len(v)+2
    if row[4]<len(v)+2:
        assert len(row)==5
        continue
    a,b,k,d,z,P,e,Q,f = row[5:]
    for F,mark,ps,es,num in [(A,11,P,e,a),(B,23,Q,f,b)]:
        assert ps==sorted(set(ps)) and len(ps)==len(es) and min(es)>0
        assert F==mark*prod(p**j for p,j in zip(ps,es))
        assert len(set(ps)-set(v))==num and num>0
        assert any(p not in v and j%3 for p,j in zip(ps,es))
    assert k==a+b-2 and 0<=d<=k and (k-d)%2==0 and z==(3**d-1)//2+3*(k%2)

prior_counts = {tuple(r[:3]):r[3:] for r in read(old/'planes.txt')}
matrices = read(here/'entries.txt')
entries = {tuple(r[:4]):r[4:] for r in matrices}
assert len(entries)==len(matrices)
planes = [w for w in projective(6) if pf(w)==0]
assert len(planes)==130 and len(set(map(graph,planes)))==7
assert [sum(support(w)==s for w in planes) for s in range(1,7)]==[6,24,32,12,48,8]
for T in product(range(3),repeat=6):
    assert sum(decomposition(T))==4*(pf(T)==0)+36*(not any(T))
lines = projective(4)
print('panel,group,key,measure,rows,tests,value,3hits_minus_tests')
for panel,rows in [(23,prior),(24,fresh)]:
    groups = defaultdict(list)
    for X in (8000,16000,32000):
        stages = Counter()
        for row in rows:
            if row[0]!=X:
                continue
            stages['eligible']+=1
            if len(row)==4:
                stages['empty' if not row[3] else 'odd' if len(row[3])%2 else 'repeat']+=1
            elif len(row)==5:
                stages['singular']+=1
            else:
                stages['scored']+=1
                if row[7]==4:
                    stages['order4']+=1
        for key in ('eligible','empty','odd','repeat','singular','scored','order4'):
            print(panel,'stage',X,key,stages[key],'','','',sep=',')
    for row in rows:
        if len(row)!=14 or row[7]!=4:
            continue
        X,m,n,v,r,a,b,k,d,z = row[:10]
        mask,T = entries.pop((panel,X,m,n))
        assert 0<=mask<16 and len(T)==6 and set(T)<={0,1,2}
        M = [[0]*4 for _ in range(4)]
        for x,(i,j) in zip(T,edges):
            M[i][j],M[j][i] = x,-x%3
        kernel = [i for i,w in enumerate(lines,1) if not any(dot(w,u) for u in M)]
        hits = [int(dot(T,w)==0) for w in planes]
        H = sum(hits)
        assert z==len(kernel)==4*(pf(T)==0)+36*(not any(T))==sum(decomposition(T))
        assert 27*z==40+4*(3*H-130)
        if panel==23:
            assert [H,kernel]==prior_counts.pop((X,m,n))
        for key in ('all',f'window/{len(v)}',f'split/{a}/{b}',f'joint/{len(v)}/{a}/{b}',f'box/{X}'):
            groups[key].append((hits,T))
    for key,G in sorted(groups.items()):
        N = len(G)
        stats = {'success':sum(pf(T)!=0 for _,T in G),'zero':sum(not any(T) for _,T in G),
                 'base':sum(decomposition(T)[0] for _,T in G),
                 'signed':sum(decomposition(T)[1] for _,T in G)}
        assert stats['base']+stats['signed']==4*(N-stats['success'])+36*stats['zero']
        for label,value in stats.items():
            print(panel,'matrix',key,label,N,'',value,'',sep=',')
        totals = defaultdict(list)
        for j,w in enumerate(planes):
            count = sum(h[j] for h,T in G)
            for name in ('all',f'size/{support(w)}',f'graph/{graph(w)}'):
                totals[name].append(count)
            if key=='all':
                totals['test/'+digits(w)].append(count)
                totals['mask/'+digits(int(x!=0) for x in w)].append(count)
        for name,values in sorted(totals.items()):
            tests = N*len(values)
            print(panel,'plane',key,name,N,tests,sum(values),3*sum(values)-tests,sep=',')
assert not prior_counts and not entries
