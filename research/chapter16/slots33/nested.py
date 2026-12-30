"""Find one common set of prefix ancestors for both parity chains."""
from itertools import combinations
from panel import HERE, earlier, opposite, interpolate, certificate


def family(n,rows):
    j=(n-1)//2
    copies=3**(j-3)
    step=3**(n-2*j)
    u,v=opposite(n,rows)
    return [[interpolate(r,n-1-j)[step-1::step] for r in m[-13*copies:]] for m in [u,v]]


def det(rows,seed):
    copies=len(rows)//13
    minor=[r for i in seed for r in rows[i*copies:(i+1)*copies]]
    d, piv=certificate(minor,False)
    return d if len(piv)==len(minor) else 0


if __name__=='__main__':
    assert __debug__
    allseeds=list(combinations(range(13),9))
    sets=[allseeds,allseeds]

    allm = []
    for n in range(7,14):
        rows = earlier(n) if n<12 else (HERE/f'pairs{n}.txt').read_text().splitlines()
        matrices = family(n,rows)
        allm.append(matrices)
        for i in range(2):
            sets[i]=[s for s in sets[i] if det(matrices[i],s)]
        common=sorted(set(sets[0]) & set(sets[1]))
        print(n, 'surviving sets U V both',len(sets[0]),len(sets[1]),len(common),flush=True)
        if n==11:
            frozen=common
            assert len(frozen)==4
    for seed in sorted(set(frozen+sets[0]+sets[1])):
        print('parents',*seed,'U',*(det(m[0],seed) for m in allm),
              'V',*(det(m[1],seed) for m in allm))
