"""Classify variable signatures and emit maximal prefixes for each property."""
from data import generate
from orbit import reduce_pair,neg
from collections import defaultdict,Counter


def raw(e,y):
    for w in range(1,82):
        yield w,e[:81+w],{y[81]},y[82:81+(w+2)//3],{y[81]}


def linear(e,y):
    opts=[(e,y),(neg(e),neg(y))]
    for w in range(1,82):
        m=min(a[:81+w] for a,b in opts)
        vals={(b[82:81+(w+2)//3],b[81]) for a,b in opts if a[:81+w]==m}
        t=min(vals)[0]
        yield w,m,{z for v,z in vals},t,{z for v,z in vals if v==t}


def tangent(e,y):
    return reduce_pair(e,y,False)


def census(G,how):
    nodes=defaultdict(set)
    for sig in sorted(G):
        it=[how(e,y) for e,y in G[sig]]
        for w in range(1,82):
            child=defaultdict(set)
            joint=defaultdict(set)
            rows=[]
            for g in it:
                i,m,V,t,P=next(g)
                assert w==i
                rows.append((g,m))
                child[m]|=V
                joint[m,t]|=P
                if len(V)>1:nodes[sig,m].add('S')
                if len(P)>1:nodes[sig,m].add('B')
            good={m for m,v in child.items() if len(v)>1}
            if not good:break
            pure={m for (m,t),v in joint.items() if len(v)>1}
            assert pure<=good
            for m in good:nodes[sig,m].add('V')
            for m in pure:nodes[sig,m].add('P')
            it=[g for g,m in rows if m in good]
    return nodes


def group(x):
    G=defaultdict(list)
    for (sig,e),Y in x.items():
        for y in Y:G[sig].append((e,y))
    return G


def run(x):
    G=group(x)
    assert len(G)==226 and len(x)==27408 and sum(map(len,G.values()))==28128
    assert len({(s,e[:111]) for s,e in x})==6374
    reports={}
    for how in (raw,linear,tangent,reduce_pair):
        nodes=census(G,how)
        counts=Counter()
        terminal={k:v.copy() for k,v in nodes.items()}
        for (sig,e),tags in nodes.items():
            w=len(e)-81
            if w>1:
                prev=(sig,e[:-1])
                assert tags<=nodes[prev]
                terminal[prev]-=tags
            for a in tags:counts[w,a]+=1
            if 'P' in tags and sig[1]=='1':counts[w,'E']+=1
        cols='VPSBE'
        print(how.__name__,len({sig for sig,e in nodes}),cols,flush=True)
        reports[how.__name__]=counts
        for w in range(1,82):
            print(w,*(counts[w,t] for t in cols))
        for (sig,e),tags in sorted(terminal.items()):
            if tags:
                print(''.join(sorted(tags)),sig,len(e)-81,
                      ','.join(str(i+1134)+'='+str(c) for i,c in enumerate(e) if c) or '-')
    return reports


if __name__=='__main__':
    run(generate())
