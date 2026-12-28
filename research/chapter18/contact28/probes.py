"""Exact coordinate searches within the stated windows."""
from itertools import combinations
from compare import study
from initial import initial


def minimum(samples):
    # Each mask records every coordinate distinguishing one required pair.
    required = {frozenset(j for j,(a,b) in enumerate(zip(x,y)) if a!=b)
                for x,y in samples}
    assert required and all(required)
    for n in range(1,8):
        sol = [t for t in combinations(sorted(set.union(*map(set,required))),n)
               if all(r.intersection(t) for r in required)]
        if sol:
            return sol
    raise AssertionError('no solution through seven readings')


def probes():
    s = list(initial(33))
    assert len(s)==13
    labels = [a for t in s[:2] for a,b in t]
    assert all(t==s[1] for t in s[1:])
    assert len({x[:-1] for x in labels})==60 and len(set(labels))==64
    sol = minimum(combinations(labels,2))
    print('unlabelled',len(s),[tuple(18+j for j in t) for t in sol])
    assert len(sol)==7 and len(sol[0])==7
    for i in range(32):
        a,b = labels[i],labels[32+i]
        assert a[11:13]!=b[11:13]
    assert labels[0][:12]==labels[32][:12]

    # Compare the actual path observations, not just the zero flag.
    states = list(initial())
    targets = study()
    targets.extend([targets[-1]]*(len(states)-len(targets)))
    def samples():
        for i in range(32):
            for a,b in combinations(range(len(states)),2):
                if targets[a][i]!=targets[b][i]:
                    x,y=states[a][i]
                    u,v=states[b][i]
                    yield x+y,u+v
    sol = minimum(samples())
    assert len(sol)==12 and (11,12) in sol
    def name(i):
        return 'A'+str(18+i) if i<27 else 'B'+str(36+i-27)
    print('known units',[(name(i),name(j)) for i,j in sol])


if __name__=='__main__':
    probes()
