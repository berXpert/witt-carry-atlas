"""Track the changed corrections in normalized units of 3^(N-2)."""
import sys
sys.path.insert(0,'../contact29')
from domain import rows, projection, values
from tails import orient, slots, check_loop
from collections import Counter


def state(prefix):
    a,b=slots(prefix)
    return tuple(a[:4]),tuple(b[:4])


def cycle(start,tail):
    prefix=start
    seen={}
    base=None
    changes=[]
    while True:
        x,y=state(prefix)
        w=prefix+tail
        t=projection(w)
        if base is None:
            base=t
        assert all(sorted(a)==sorted(b) for (_,a),(_,b) in zip(t,base))
        delta=tuple((t[k][0]-base[k][0])%3 for k in (27,45,51))
        key=(x,y,delta)
        if key in seen:
            return seen[key],len(seen)-seen[key],changes
        seen[key]=len(seen)
        changes.append(delta)
        prefix+=orient(y[0],'2211')
        assert len(seen)<100



def all_tables():
    from domain import selections
    from contextlib import redirect_stdout
    from io import StringIO
    for sign in (1,2):
        check_loop(sign)
    states=rows()
    assert len(set(states))==6 and all(a==states[5] for a in states[5:])
    result=[{} for _ in range(64)]
    counts=Counter()
    changes_by_type=Counter()
    example=None
    with redirect_stdout(StringIO()):
        paths=list(selections())
    for i,w,n,quiet in paths:
        if n==6:
            changes=[(0,0,0)]
        else:
            a,b,changes=cycle(w[:-12],w[-12:])
            assert (a,b)==(0,3)
        t=projection(w)
        base=[dict(values(s[70*i:70*i+70],t)) for s in states[:6]]
        path_hits=[]
        for j,delta in enumerate(changes):
            suffix=w[5:-12]+orient(slots(w[:-12])[1][0],'2211')*j+w[-12:]
            hits=[]
            for v in base:
                out=v.copy()
                for k,x in zip((27,45,51),delta):
                    out[k]=(out.get(k,0)+x)%3
                hits.append(min(((k,x) for k,x in out.items() if x),default=(52,0)))
            counts[n+2*j]+=1
            path_hits.append(tuple(hits[:2]))
            if len(set(hits[1:]))>1:
                print('failure',w,j,hits)
                raise ValueError
            for z in (0,1):
                result[z*32+i//16][suffix]=hits[z]
        if n>=7:
            changed=len(set(path_hits))>1
            changes_by_type[quiet,changed]+=1
            if changed and example is None:
                example=w,path_hits
    print("path counts",sorted(counts.items()))
    print("negative silence, changed",sorted(changes_by_type.items()))
    print("first change example",example)
    return result
