"""Retrospective audit of all four archived panels. Python 3.9+."""
from ast import literal_eval
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parent.parent
V = tuple(range(6))
edges = list(combinations(V, 2))
quads = list(combinations(V, 4))
pairs = list(combinations(range(3), 2))


def support(M, order=V):
    return ''.join(str(int(bool(M[order[i]][order[j]]))) for i,j in edges)


def terms(M, Q):
    i,j,k,l = Q
    return (M[i][j]*M[k][l]%3, -M[i][k]*M[j][l]%3, M[i][l]*M[j][k]%3)


def tests(M):
    out = {}
    for q in quads:
        t = terms(M,q)
        for i,j in pairs:
            if t[i] and t[j]:
                out[q,i,j] = int(t[i] == t[j])
    return out


def model(a):
    # The last vector of each side is minus the sum of its predecessors.
    # Normalize both lists of nonzero radical coefficients to ones.
    K = [i for i in V if i not in (a-1,5)]
    P = [[int(i==j)-int(i==(a-1 if j<a else 5)) for j in K] for i in V]
    cases = defaultdict(list)
    for t in product(range(3), repeat=6):
        H = [[0]*4 for _ in range(4)]
        for (i,j),v in zip(combinations(range(4),2),t):
            H[i][j],H[j][i] = v,-v
        R = [[sum(x*y for x,y in zip(row,col)) for col in zip(*H)] for row in P]
        M = [[sum(x*y for x,y in zip(row,col))%3 for col in P] for row in R]
        ok = bool(sum(terms(M,K))%3)
        cases[support(M)].append((ok,tests(M)))
    return cases


def graph(M):
    unique = any(sum(map(bool,terms(M,q)))==1 for q in quads)
    clique = any(all(M[i][j] for i,j in combinations(C,2)) for C in combinations(V,5))
    return unique or clique


def read(path):
    for line in path.read_text().splitlines():
        yield literal_eval(line)


def index(rows):
    data = {}
    for key,value in rows:
        assert key not in data
        data[key] = value
    return data


def archive():
    matrices = index((tuple(r[:4]),r[-1]) for d in ('comparison26','family26')
                     for r in read(root/d/'support.txt'))
    upper = index((tuple(r[:4]),r[-1]) for d in ('family24','family25','family26')
                  for r in read(root/d/'entries.txt'))
    for panel in range(23,27):
        for row in read(root/f'family{panel}'/'panel.txt'):
            if len(row)!=14 or row[7]!=4:
                continue
            X,m,n,window,_,a,b,k,d,z,A,e,B,f = row
            key = (panel,X,m,n)
            M,T = matrices.pop(key),upper.pop(key)
            mult = [v for p,v in zip(A+B,e+f) if p not in window]
            assert a+b==len(mult)==6 and all(v==1 for v in mult)
            assert all(M[i][j] in (0,1,2) and (M[i][j]+M[j][i])%3==0 for i,j in product(V,repeat=2))
            for side in (range(a),range(a,6)):
                assert any(all(sum(M[i][j]*c for j,c in zip(side,w))%3==0 for i in V)
                           for w in product((1,2),repeat=len(side)))
            K = [i for i in V if i not in (0,a)]
            assert list(map(bool,T)) == [bool(M[i][j]) for i,j in combinations(K,2)]
            a0,b0,c0,d0,e0,f0 = T
            assert bool((a0*f0-b0*e0+c0*d0)%3)==(d==0)
            assert d in (0,2,4) and z==(3**d-1)//2
            assert all(bool(sum(terms(M,[i for i in V if i not in (u,v)]))%3)==(d==0)
                       for u,v in product(range(a),range(a,6)))
            assert (d==4)==(not any(map(any,M)))
            yield key,a,M,d
    assert not matrices and not upper


def audit():
    cases = {a:model(a) for a in range(1,6)}
    groups = defaultdict(Counter)
    witnesses = {}
    seen = defaultdict(set)
    by_label = defaultdict(set)
    event = defaultdict(Counter)
    first_hit = {}
    exact = {}
    for key,a,M,d in archive():
        if a==3:
            panel = key[0]
            event[panel]['total'] += 1
            if M[0][1] and M[3][4] and not M[0][3] and not M[1][3]:
                assert not M[2][3] and graph(M) and d==0
                event[panel]['hit'] += 1
                first_hit.setdefault(panel,key[1:])
        g = support(M)
        options = cases[a][g]
        outcomes = {ok for ok,_ in options}
        signs = tests(M)
        assert (d==0,signs) in options and graph(M)==(outcomes=={True})
        status = 'forced' if graph(M) else 'zero' if d==4 else 'singular'
        if len(outcomes)==2:
            status = 'miss' if d==0 else 'control'
            canon = min(support(M,p+q) for p in permutations(range(a))
                        for q in permutations(range(a,6)))
            # Select the first eligible two-term quartet using only its support.
            h = {q:sum(map(bool,terms(M,q))) for q in quads
                 if sum(i<a for i in q)==a-1}
            chosen = next(q for q in h if h[q]==2)
            i,j = [i for i,v in enumerate(terms(M,chosen)) if v]
            assert all(t[chosen,i,j]==ok for ok,t in options)
            first = tuple(i for i in V if i not in (0,a))
            assert h[first] in (2,3)
            tag = f'class/{a}/{canon}'
            groups[tag][status] += 1
            groups[tag]['three'] += h[first]==3
            seen[tag].add(g)
            by_label[a,g].add(d==0)
            exact.setdefault((a,g,status),(*key,''.join(map(str,chosen)),*terms(M,chosen)))
        for tag in ('all',f'panel/{key[0]}',f'split/{a}/{6-a}'):
            groups[tag][status] += 1
    assert groups['all']==Counter(forced=419,miss=75,control=81,singular=204,zero=2)
    print('group forced miss control singular zero')
    for tag,c in sorted(groups.items()):
        if not tag.startswith('class/'):
            print(tag,*(c[s] for s in 'forced miss control singular zero'.split()))
    print('class miss control canonical_three distinct_graphs')
    for tag,graphs in sorted(seen.items()):
        c = groups[tag]
        assert c['miss'] and c['control']
        print(tag,c['miss'],c['control'],c['three'],len(graphs))
    possible = {(a,g) for a,c in cases.items() for g,opts in c.items()
                if len({ok for ok,_ in opts})==2}
    assert set(by_label)==possible
    print('ambiguous labels, both outcomes observed',len(possible),
          sum(len(v)==2 for v in by_label.values()))
    print('AABB analogue: panel total hit first_X first_m first_n')
    for panel,c in sorted(event.items()):
        print(panel,c['total'],c['hit'],*first_hit[panel])
    for tag,graphs in sorted(seen.items()):
        a = int(tag.split('/')[1])
        g = min(g for g in graphs if len(by_label[a,g])==2)
        for status in ('miss','control'):
            witnesses[tag,g,status] = exact[a,g,status]
    print('class labeled_graph outcome panel X m n quartet af -be cd')
    for (tag,g,status),key in sorted(witnesses.items()):
        print(tag,g,status,*key)


if __name__ == '__main__':
    audit()
