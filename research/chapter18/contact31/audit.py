"""Compare direct projection with the correction recurrence and the older prefix."""
from wide import *
from periods import rows
from tails import check_loop


def moving():
    states=list(seeds())
    assert len(states)==27 and len(set(states))==6 and all(t==states[5] for t in states[5:])
    states=states[:6]
    prior=rows()
    assert len(prior)==27
    for a,b in zip(states,prior):
        assert b==b''.join(x+y[:52] for x,y in a)
    hits=Counter()
    failures=Counter()
    example='1211122112211112111121222'
    seen=False
    for s in (1,2):check_loop(s)
    for i,w,n,quiet in paths():
        if n==6:continue
        v=w
        ds=[]
        for j in range(4):
            D,U,V,d=correction(v,14)
            key=[{k-d:a for k,a in row.items()} for row in (U,V)]
            if j==0:base=key
            assert key==base
            ds.append(D)
            v=insert(v)
        a,b,c,g=ds
        delta=[(y-x)%3 for x,y in zip(a,g)]
        second=[(x+y+z)%3 for x,y,z in zip(a,b,c)]
        assert delta==[0,0]+[(-x)%3 for x in second[:-2]]
        h=next((j for j,k in enumerate(delta,1) if k),0)
        failures[h]+=1
        assert not any(delta[:4])
        first=next((j for j in range(3) if a[j]!=b[j] or a[j]!=c[j]),None)
        moving_at=[]
        for z,st in enumerate(states):
            L=linear(*st[i],U,V,d)
            jets=[combine(L,t) for t in ds]
            def hit(v):
                return next(((j,t) for j,t in enumerate(v[:52]) if t),(52,0))
            readings=list(map(hit,jets))
            match=first is not None and not any(jets[0][:(27,45,51)[first]])
            assert match==(len(set(readings))>1)
            if match:
                assert not quiet
                assert first in (0,1)
                assert sorted(v[(27,45)[first]] for v in jets[:3])==[0,1,2]
                moving_at.append(z)
            if w==example and not z:
                seen=True
                trial=w
                for j in range(10):
                    y=combine(L,correction(trial,7)[0])
                    print('example',j,'through53',next(((i,t) for i,t in enumerate(y[:54]) if t),None),'h5..7',y[54:])
                    if j%3==0:
                        assert not any(y[:54]) and y[54]==(1+j//3)%3
                    trial=insert(trial)
        if moving_at:
            kind={(0,):'zero',tuple(range(1,6)):'positive',tuple(range(6)):'both'}
            hits[(27,45)[first],kind[tuple(moving_at)]]+=1
    assert seen and sum(hits.values())==134 and sum(failures.values())==5376
    print('moving',sorted(hits.items()))
    print('first difference after three insertions, 0 means none through h14',sorted(failures.items()))


if __name__=='__main__':
    moving()
