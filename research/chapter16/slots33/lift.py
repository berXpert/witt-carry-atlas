"""Construct kernel witnesses and pass them to earlier cuts, without changing n."""
from itertools import product
from hashlib import sha256
import sys
from extract import HERE, CHAPTER, opposite, split
sys.path.insert(0, str(CHAPTER/'slotsreview'))
from audit import Elimination, linear


def reps(j):
    return [x for x in product(range(3),repeat=j) if x<tuple(-a%3 for a in x)]


def targets(s):
    for i in range(s):
        yield bytes(i==j for j in range(s)) + bytes(s)
    for i in range(s):
        a = bytes(i==j for j in range(s))
        yield a + bytes((-v)%3 for v in a)


def build(n):
    rows = (HERE/f'pairs{n}.txt').read_text().splitlines()
    u,v = opposite(n,rows)
    j = (n-1)//2
    s,w = len(u),len(u[0])
    M = list(map(bytes,zip(*(u+v))))
    goal = list(targets(s))
    # A relation ending at the appended row -target expresses it in M.
    proof = Elimination(M+[bytes(-x%3 for x in y) for y in goal],track=True)
    Z = [z[:w] for z in proof.relations if any(z[w:])]
    assert len(Z)==2*s
    assert [linear(z,M) for z in Z]==goal
    print(n,'reverse then forward',s,'each, suffix width',w,
          'sha256',sha256(b''.join(Z)).hexdigest())
    indices = {x:i for i,x in enumerate(reps(j))}
    raw = split(rows)
    for k in range(j-1,0,-1):
        # Put all intervening digits at zero. Rebuild the earlier row
        # differences from raw evaluations, retaining every later suffix.
        pairs = [(int(''.join(map(str,x)),3),int(''.join(str(-a%3) for a in x),3))
                 for x in reps(k)]
        stride = 3**(j-k)
        block = [bytes((a-b)%3 for a,b in zip(m[x*stride],m[y*stride]))
                 for m in raw for x,y in pairs]
        earlier = list(map(bytes,zip(*block)))
        choose = [indices[x+(0,)*(j-k)] for x in reps(k)]
        small = [Z[offset+i] for offset in (0,s) for i in choose]
        assert [linear(z,earlier) for z in small]==list(targets(len(choose)))
        print(n,'earlier cut',k,'each',len(choose))
    return Z


if __name__=='__main__':
    assert __debug__
    for n in (12,13):
        build(n)
