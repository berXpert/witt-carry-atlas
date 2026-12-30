"""Extend a fixed nine-dimensional space of odd tests with one two-term row."""
from itertools import combinations
from nested import HERE, earlier, family, certificate


def seeds():
    for keep in combinations(range(13), 8):
        for a,b in combinations([i for i in range(13) if i not in keep], 2):
            for sign in (1, -1):
                yield keep,a,b,sign


def minor(rows,seed):
    keep,a,b,sign = seed
    copies = len(rows)//13
    test = [r for i in keep for r in rows[i*copies:(i+1)*copies]]
    for t in range(copies):
        x,y = rows[a*copies+t],rows[b*copies+t]
        test.append([(u+sign*v)%3 for u,v in zip(x,y)])
    d,pivots = certificate(test,False)
    return d if len(pivots)==len(test) else 0


def sweep(stop):
    live = {s:[] for s in seeds()}
    assert len(live)==25740
    for n in range(7,stop+1):
        rows = earlier(n) if n<12 else (HERE/f'pairs{n}.txt').read_text().splitlines()
        for m in family(n,rows):
            retained = {}
            for s,trace in live.items():
                d = minor(m,s)
                if d:
                    retained[s] = trace + [d]
            live = retained
        print(n,'simultaneous',len(live),flush=True)
    for (keep,a,b,sign),d in live.items():
        print('keep',*keep,'mix',a,'+' if sign==1 else '-',b,'U',*d[::2],'V',*d[1::2])


if __name__=='__main__':
    assert __debug__
    sweep(13)
