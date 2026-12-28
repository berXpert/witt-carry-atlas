from collections import Counter
from initial import paths, p, projection, values
from seeds import rows


def selections():
    levels={x:list(paths(x)) for x in (1,2)}
    for i,w in enumerate(p.words(9)):
        A,B=p.slots(w)
        for j,level in enumerate(levels[A[0]]):
            for z,t in level:
                if z==B[0]:
                    yield i,w+t,6+j,p.quiet(*p.slots(w+t))


def study():
    states=rows()
    assert len(states)==27 and all(t==states[5] for t in states[5:])
    counts=Counter()
    examples={}
    target=[[[] for i in range(32)] for z in range(6)]
    for i,w,n,quiet in selections():
        terms=projection(w)
        hits=[]
        for z,data in enumerate(states[:6]):
            v=values(data[70*i:70*i+70],terms)
            h=v[0] if v else (52,0)
            hits.append(h)
            target[z][i//16].append(h)
        order=[h[0] for h in hits]
        def last(a):
            return max((z for z in range(1,6) if a[z]!=a[z-1]),default=0)
        k=(n,quiet,last(order),last(hits),max(order)==52)
        assert hits[1:]==[hits[1]]*5
        counts[k]+=1
        examples.setdefault(k,(w,hits))
    assert sum(counts.values())==8192
    for k,v in sorted(counts.items()):
        print(k,v,*([examples[k]] if k[-1] else []))
    return target


if __name__=='__main__':
    study()
