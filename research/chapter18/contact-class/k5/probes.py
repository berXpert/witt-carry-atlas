"""Check the paired inverse action and construct shortest probes."""
import sys
sys.path.insert(0,'k4')
from future import update,alphabet
from itertools import product,combinations
from collections import deque, Counter

if not __debug__:
    raise RuntimeError("enable assertions")


def center(s,m):
    # (v-s)/(1+sv)
    c = [-s%3]
    for i in range(m):
        c.append(((i==0)-s*c[-1])%3)
    return tuple(c)


def check(m):
    keys = list(product(range(3),repeat=m+1))
    inverse = [{update(r,*map(int,p)):r for r in keys} for p in alphabet]
    assert all(len(d)==len(keys) for d in inverse)
    start = tuple(sorted(center(s,m) for s in (1,2)))
    words = {start:''}
    todo = deque([start])
    while todo:
        pair = todo.popleft()
        for p,d in zip(alphabet,inverse):
            dest = tuple(sorted(d[t] for t in pair))
            if dest not in words:
                words[dest]=p+words[pair]
                todo.append(dest)
    assert len(words)==3*9**m
    print('width',m,'paired orbit',len(words),'distance histogram',sorted(Counter(len(w)//2 for w in words.values()).items()))

    def family(signed):
        # Group by the tail of the parent, varying its constant first.
        parents = [r for tail in product(range(3),repeat=m-1) for r in
                   [(a,)+tail for a in range(3)]]
        need = 1 if signed and m!=2 else 2
        leaves = [r+(j,) for j in range(need) for r in parents]
        if len(leaves)%2:
            leaves.append(parents[0]+(1,))
        return [words[tuple(sorted(pair))] for pair in zip(leaves[::2],leaves[1::2])]

    for signed in (False,True):
        suffixes = family(signed)
        # Direct forward observations for every ratio, including unknown sign.
        points = set(keys)
        prefixes = {'':{r:r for r in points}}
        def push(w):
            if w not in prefixes:
                before = push(w[:-2])
                prefixes[w]={r:update(t,*map(int,w[-2:])) for r,t in before.items()}
            return prefixes[w]
        def read(r,x):
            if not r[0]:
                return None
            s = -r[0]%3
            for k in range(m):
                a = (s*r[k]+r[k+1]-(k==0))%3
                if a:
                    return (k,x**k*a%3) if signed else k
            return 'clear'
        values = {tuple(read(push(w)[r],x) for w in suffixes) for r in keys for x in (1,2)}
        assert len(values)==len(keys)*(2 if signed and m>=2 else 1)
        print('signed',signed,'probes',len(suffixes),'max pairs used',max(map(len,suffixes))//2,'distinct',len(values))


if __name__=='__main__':
    for m in range(1,5):
        check(m)
