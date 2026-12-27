"""Transport the measured windows of initial ties across t -> t^3."""
from collections import defaultdict, deque
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from runpy import run_path
import zlib

here = Path(__file__).resolve().parent
api = run_path(str(here.parent/"paths/scan.py"))
audit, first, power = api["audit"], api["first"], api["power"]


def states(graph,parents,machine,scale,small_cap=134):
    targets={i for i,r in enumerate(graph) if r[:2]==(54,108)} if scale==1 else {709}
    stack=list(targets)
    live=set(targets)
    for i in stack:
        stack.extend(parents[i]-live)
        live.update(parents[i])
    cap=81*scale-1 if scale==3 else small_cap
    m=machine(cap)
    def key(i,rows):
        return i,zlib.compress(b"".join(map(bytes,rows)),1)
    seen={key(0,m.root)}
    todo=deque([(0,m.root,"")])
    n=0
    while todo:
        i,rows,w=todo.popleft()
        kids=m.step(rows)
        assert m.labels(rows,kids)==tuple(min(cap+1,x) for x in graph[i][:2])
        if scale==3 and i==709:
            p=m.lift(rows[0])[108:135]
            s=p[0]
            for b in (1,2):
                n+=1
                a=m.lift(kids[b][0])[162:243]
                g=bytes(s*x%3 for x in a)
                e=bytes(((s*p[j//3] if j%3==0 else 0)-x)%3
                        for j,x in enumerate(power(a,2,3)))
                yield (s,g,e),w+str(b)
        for b,j in enumerate(graph[i][2:]):
            if j not in live:
                continue
            child=kids[b]
            if scale==1 and j in targets:
                n+=1
                nxt=m.step(child)
                a=m.lift(child[0])
                s=(m.lift(nxt[0][0])[108]-a[108])%3
                g=bytes(s*x%3 for x in a[54:81])
                e=bytes(s*x%3 for x in m.lift(nxt[s][0])[108:small_cap+1])
                yield (s,g,e),w+str(b)
            k=key(j,child)
            if k not in seen:
                seen.add(k)
                todo.append((j,child,w+str(b)))
        assert len(seen)<1200000
    print(scale,"states",len(seen),"incoming",n,flush=True)


def contact(g,e):
    # Strip t^(36D) from H and compute through relative degree 9D-1.
    n=len(g)
    p,q=power(g,7,3),power(g,5,3)
    v=[0]*(3*n)
    v[::3]=e
    for i in range(n):
        v[2*n+i]+=p[i]+sum(q[r]*e[i-r] for r in range(i+1))
    j,c=first(v)
    return 6*n+j,first([-g[0]*c])[1]


def spectrum(k,g,e):
    # [t^(378k+i)]H for offsets i=0,18k,24k,26k. In scale three
    # the next possible offset 80 follows all four tested slots.
    assert k in (1,3)
    assert {i for i,x in enumerate(g) if x} <= {0,18*k,24*k,26*k,80}
    assert {i for i,x in enumerate(e) if x} <= {18*k,24*k,26*k,80}
    u,v,w,z=(g[i*k] for i in (0,18,24,26))
    r,s,t=(e[i*k] for i in (18,24,26))
    extra=e[80] if k==3 else 0
    for j,c in zip((216,234,240,242),(u+r,v+s+u*r,w+t+u*s,z+extra+u*t)):
        if c%3:
            return k*j,first([-u*c])[1]
    raise ArithmeticError("four slots silent")


def costs(inputs,goals=("order","signed")):
    names=("trigger","g54","g72","g78","g80","E126","E132","E134")
    if len(inputs[0][0])==9:
        names+=("valuation",)
    ids=tuple(range(len(names)))
    for goal in goals:
        items=tuple((x,y if goal in ("signed","joint") else y[:1]) for x,y in inputs)
        for size in range(len(ids)+1):
            good=[]
            for subset in combinations(ids,size):
                table={}
                for x,y in items:
                    if table.setdefault(tuple(x[i] for i in subset),y)!=y:
                        break
                else:
                    good.append(subset)
            if good:
                print(goal,"fixed",size,[[names[i] for i in q] for q in good])
                break
        @lru_cache(None)
        def depth(group):
            if len({items[i][1] for i in group})==1:
                return 0
            best=len(ids)+1
            for a in ids:
                partition=defaultdict(list)
                for i in group:
                    partition[items[i][0][a]].append(i)
                if len(partition)>1:
                    best=min(best,1+max(depth(tuple(v)) for v in partition.values()))
            return best
        print(goal,"adaptive",depth(tuple(range(len(items)))))


def main():
    graph,parents,_=audit["load"]()
    machine=audit["native_machine"]()
    population=[]
    for k in (1,3):
        rows={}
        for key,w in states(graph,parents,machine,k):
            rows.setdefault((key,w[-1]),w)
        print("windows with digit",len(rows))
        for ((s,g,e),b),word in rows.items():
            j,c=contact(g,e)
            assert (j,c)==spectrum(k,g,e) and j%k==0
            readings=(s,g[0],g[18*k],g[24*k],g[26*k],e[18*k],e[24*k],e[26*k])
            full=readings+((g[80],e[80]) if k==3 else (0,0))
            population.append((k,readings,full,(j//k,c),b,word))
    for kind in ("four","sampled","full"):
        keys=defaultdict(dict)
        for k,readings,full,y,b,w in population:
            key=readings[:4]+readings[5:6] if kind=="four" else readings if kind=="sampled" else full
            keys[key].setdefault((k,b,*y),w)
        overlap=[v for v in keys.values() if len({x[0] for x in v})==2]
        print(kind,len(keys),"shared",len(overlap))
        for part in ((1,),(2,),(2,3)):
            bad=[v for v in overlap if len({tuple(x[i] for i in part) for x in v})>1]
            print(part,len(bad),bad[:1])
    assert len({x for _,x,*_ in population})==len({f for _,_,f,*_ in population})
    costs([(x,y) for _,x,_,y,_,_ in population])
    print("g54 g72 g80 E126 E132 J/k coefficient scales")
    decoder=defaultdict(set)
    for k,x,_,y,_,_ in population:
        decoder[tuple(x[i] for i in (1,2,4,5,6))].add((*y,k))
    for key,values in sorted(decoder.items()):
        assert len({v[:2] for v in values})==1
        print(*key,*next(iter(values))[:2],*sorted(v[2] for v in values))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
