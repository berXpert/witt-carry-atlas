"""Common ancestor sets for square minors of the two-slot stack."""
from itertools import combinations, product
from panel import HERE, earlier, opposite, interpolate, certificate


def joint(n,rows):
    j = (n-1)//2
    step = 3**(n-2*j)
    copies = 3**(j-3)
    def columns(r):
        c = interpolate(r,n-1-j)
        return [c[b+i] for b in range(0,len(c),step) for i in (step-2,step-1)]
    return [[columns(r) for r in m[-13*copies:]] for m in opposite(n,rows)]


def det(blocks,seed):
    copies = len(blocks[0])//13
    rows = [r for m in blocks for i in seed for r in m[i*copies:(i+1)*copies]]
    assert len(rows)==len(rows[0])
    d,piv = certificate(rows,False)
    return d if len(piv)==len(rows) else 0


def sweep(stop):
    words = [x for x in product(range(3),repeat=3) if x<tuple(-a%3 for a in x)]
    complements = {tuple(i for i,x in enumerate(words) if sum(a*b for a,b in zip(x,y))%3):y
                   for y in words}
    assert len(complements)==13
    live = {s:[] for s in combinations(range(13),9)}
    for n in range(7,stop+1):
        rows = earlier(n) if n<12 else (HERE/f'pairs{n}.txt').read_text().splitlines()
        blocks = joint(n,rows)
        retained = {}
        for seed,trace in live.items():
            d = det(blocks,seed)
            if d:
                retained[seed]=trace+[d]
        live = retained
        print(n,'joint',len(live),'line complements',len(live.keys() & complements.keys()),flush=True)
    for seed,trace in live.items():
        print('parents',*seed,'det',*trace,'normal',complements.get(seed))


if __name__=='__main__':
    assert __debug__
    sweep(13)
