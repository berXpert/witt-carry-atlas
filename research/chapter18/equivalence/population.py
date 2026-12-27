"""Enumerate the incoming edges without aligning the local parameter."""
from collections import deque
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from zlib import compress

audit = run_path(str(Path(__file__).resolve().parents[1]/"spectra/audit.py"))


def mul(a,b,n=81):
    out=[0]*n
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:n-i]):
                out[i+j]+=x*y
    return [x%3 for x in out]


def measurements(t,a,p):
    g=[t*x%3 for x in a]
    e=[((t*p[i//3] if i%3==0 else 0)-c)%3 for i,c in enumerate(mul(g,g))]
    assert g[0] and not any(e[:54])
    return (t,*g,*e[54:])


def contact(row):
    g,e=row[1:82],row[82:-1]
    square=mul(g,g)
    fifth=mul(mul(square,square),g)
    h=mul(fifth,square)
    for k,c in enumerate(e):
        h[3*k]+=c
    for k,c in enumerate(mul(fifth,e,27)):
        h[54+k]+=c
    j=next(i for i,c in enumerate(h) if c%3)
    return 648+j, (1 if -g[0]*h[j]%3==1 else -1)


def population():
    graph, parents, _=audit["load"]()
    assert [i for i,r in enumerate(graph) if r[:2]==(162,244)]==[1095]
    incoming={i for i,r in enumerate(graph) if 1095 in r[3:]}
    assert {graph[i][:2] for i in incoming}=={
        (d,162) for d in (84,90,108,126,132,135,137,141,145)}
    assert not any(r[2] in incoming for r in graph)
    assert [i for i in incoming if graph[i][0]==108]==[709]
    assert graph[709][3:]==(1095,1095)
    live={709}
    todo=[709]
    for j in todo:
        todo.extend(parents[j]-live)
        live.update(parents[j])
    m=audit["native_machine"]()(242)
    def key(i,rows):
        return i,compress(b"".join(map(bytes,rows)),1)
    seen={key(0,m.root)}
    queue=deque([(0,m.root,"")])
    readings={}
    count=0
    while queue:
        i,rows,w=queue.popleft()
        kids=m.step(rows)
        assert m.labels(rows,kids)==tuple(min(243,d) for d in graph[i][:2])
        if i==709:
            p=m.lift(rows[0])[108:135]
            for b in (1,2):
                a=m.lift(kids[b][0])[162:243]
                readings.setdefault((*measurements(p[0],a,p),b),w+str(b))
                count+=1
        for b,j in enumerate(graph[i][2:]):
            if j in live:
                k=key(j,kids[b])
                if k not in seen:
                    seen.add(k)
                    queue.append((j,kids[b],w+str(b)))
        assert len(seen)<1500000
    print("live",len(live),"states",len(seen),"edges",count,"classes",len(readings))
    digest="\n".join("".join(map(str,r)) for r in sorted(readings))
    print("population sha256",sha256(digest.encode()).hexdigest())
    return readings


if __name__=="__main__":
    rows=population()
    print("support",[i for i in range(110) if any(r[i] for r in rows)])
    print("signed",sorted(set(map(contact,rows))))
