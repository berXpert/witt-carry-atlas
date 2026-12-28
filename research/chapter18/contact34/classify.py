"""Quotient by full eligible continuations, with finite separating probes."""
import sys
sys.path.insert(0, '../contact33')
from cost import cases, observations
from wide import insert, slots
from collections import defaultdict
from itertools import combinations
from functools import lru_cache

TASKS = 'negative offset offset+negative signed signed+negative guarded-offset guarded-signed'.split()


def value(task, q, o, t):
    return {'negative': q, 'offset': o, 'offset+negative': (o,q),
            'signed': (o,t), 'signed+negative': (o,t,q),
            'guarded-offset': (True,o) if q else False,
            'guarded-signed': (o,t) if q else False}[task]


def groups(xs):
    rows = defaultdict(list)
    for i,x in enumerate(xs):
        rows[x].append(i)
    return list(rows.values())


def expand(row):
    # All pairwise distinctions occur by the third visit to residue zero.
    result = {}
    for (w,r),(q,o,t) in row.items():
        for j in ([0] if len(w)==16 else ([0,3,6] if r==0 else [r])):
            u=w
            for _ in range(j):
                u=insert(u)
            assert u not in result
            if o=='variable':
                assert r==0
                result[u]=(q,*{0:(54,1),3:(54,2),6:(55,1)}[j])
            else:
                result[u]=(q,o,t)
    return result


def cover(goal, witnesses):
    # Keep one representative of each maximal separation mask.
    masks = [m for m in witnesses if not any(m!=n and m&n==m for n in witnesses)]
    by_bit = {1<<i:[m for m in masks if m>>i&1]
              for i in range(goal.bit_length()) if goal>>i&1}

    @lru_cache(None)
    def opt(g):
        if not g:
            return ()
        b=min((b for b in by_bit if b&g),key=lambda b:len(by_bit[b]))
        return min(((witnesses[m],)+opt(g&~m) for m in by_bit[b]),
                   key=lambda a:(len(a),max(map(len,a)),sum(map(len,a)),a))
    return opt(goal)


def solve(d,rows,task):
    pairs=list(combinations(d,2))
    probes={}
    goal=0
    for w in sorted(rows[d[0]],key=lambda w:(len(w),w)):
        out={i:value(task,*rows[i][w]) for i in d}
        m=sum(1<<k for k,(i,j) in enumerate(pairs) if out[i]!=out[j])
        if m:
            probes.setdefault(m,w)
            goal|=m
    best=cover(goal,probes)
    r=0
    for w in probes.values():
        for k,(i,j) in enumerate(pairs):
            if value(task,*rows[i][w])!=value(task,*rows[j][w]):
                r|=1<<k
        if r==goal:
            break
    limit=len(w)
    shorter=cover(goal,{m:u for m,u in probes.items() if len(u)<=limit})
    if len(shorter)==len(best):
        best=shorter
    return best,(limit-4)//2,len(shorter)


def main(T):
    blocks=groups(frozenset(x) for x in T)
    assert list(map(len,blocks))==[24,24,16]
    rows=[expand(x) for x in T]
    for i,j in combinations(range(64),2):
        assert rows[i].keys()==rows[j].keys() or rows[i].keys().isdisjoint(rows[j])
    for d,b in zip(blocks,(2,1,0)):
        for i in d:
            word=''.join(str(1+int(c)) for c in format(i%32,'05b'))
            assert slots(word)[1][0]==b
    assert all(rows[i].keys()==rows[d[0]].keys() for d in blocks for i in d)
    print('domain',blocks)
    for i,j in [(0,1),(14,46),(4,32)]:
        print('example',i,j,next(((w,rows[i][w],rows[j][w])
              for w in sorted(rows[i],key=lambda w:(len(w),w)) if rows[i][w]!=rows[j][w]),None))
    for task in TASKS:
        full=groups(frozenset((w,value(task,*v)) for w,v in row.items()) for row in T)
        probes=[]
        print(task,len(full),'fixed-word zero pairs separated',
              sum(not any(i in d and i+32 in d for d in full) for i in range(32)))
        print('classes',full)
        for d in blocks:
            best,n,small=solve(d,rows,task)
            n6=len(groups(frozenset((w,value(task,*v)) for w,v in rows[i].items()
                                    if len(w)==16) for i in d))
            print('domain',d[0],'classes N6/full',n6,sum(c[0] in d for c in full),
                  'min N cap',n,'count capped/free',small,len(best),*best)
            probes.extend(best)
        signatures=groups(tuple(value(task,*x[w]) if w in x else None for w in probes) for x in rows)
        assert signatures==full


if __name__=='__main__':
    main(observations(list(cases())))
