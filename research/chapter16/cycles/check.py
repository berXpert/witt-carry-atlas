"""Collapse orientation and compute the bipartite double cover."""
from collections import defaultdict, Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ties.check import samples, rank, order


def components(g):
    unseen=set(g)
    while unseen:
        a=min(unseen)
        colors={a:0}
        todo=[a]
        odd=False
        while todo:
            v=todo.pop()
            for u in g[v]:
                if u in colors:
                    odd |= colors[u]==colors[v]
                else:
                    colors[u]=1-colors[v]
                    todo.append(u)
        unseen.difference_update(colors)
        yield sorted(colors),sum(len(g[v]) for v in colors)//2,odd


def analyze(n):
    counts=Counter()
    for w,A,B,P,M in samples(n,160 if n<=7 else 400):
        a,b=order(P),order(M)
        if a!=b:
            counts[a,b]+=1
    edges=set(counts)
    g=defaultdict(set)
    lone={(a,b) for a,b in edges if (b,a) not in edges}
    print("unpaired",sorted(lone))
    fullrank=rank(edges)
    edges=edges-lone
    for a,b in edges: g[a].add(b)
    C=list(components(g))
    deficit=sum(2*(m-len(v)+1)-odd for v,m,odd in C)
    assert deficit==len(edges)-rank(edges)
    print(n,len(g),len(edges)//2,len(C),sum(o for v,m,o in C),deficit,len(edges)+len(lone)-fullrank)
    for v,m,o in C:
        if m>=len(v):
            print(' ',v,m,'odd' if o else 'bipartite')


if __name__=='__main__':
    for n in range(1,9):
        analyze(n)
