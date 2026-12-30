"""Two neighboring cuts on the regular ternary hexagon, degrees 2 to 16."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.chapter16.polygon26.check import rank, response, valuation


def kernels(data):
    # Use order (digit 1, digit 6, other digit). Positions are zero based.
    def row(other, a, b, j):
        for digits in product("012", repeat=3):
            w = list(digits)
            w.insert(other, str(j))
            yield from data[str(a)+"".join(w)+str(b)][2:17]

    # A common vector h and a second vector u in the two-digit space.
    # The four positions 4,5,7,8 denote 11,12,21,22.
    h = (1,1,2,2)
    for name, other, u, basis in [
        ("561", 3, (1,0,2,0), ((1,0,0,0,0,0), (0,1,0,0,0,1), (0,0,1,0,2,2))),
        ("612", 0, (1,1,0,0), ((0,1,0,0,2,1), (0,0,0,0,1,0), (0,0,2,0,0,1))),
    ]:
        # Each relation is h tensor first triple + u tensor second triple.
        rows = [[list(row(other,a,b,j)) for j in range(3)] for a,b in product((1,2), repeat=2)]
        for v in basis:
            for col in range(len(rows[0][0])):
                assert sum((h[i]*v[j]+u[i]*v[j+3])*rows[i][j][col]
                           for i in range(4) for j in range(3)) % 3 == 0
        span = {tuple(sum(x*y for x,y in zip(c,t)) % 3 for t in zip(*basis))
                for c in product(range(3),repeat=3)}
        assert len(span)==27
        # Some h tensor j is killed, but no nonzero j kills the whole plane.
        assert any(any(v[:3]) and not any(v[3:]) for v in span)
        zero = (0,0,0)
        assert not any(v+zero in span and zero+v in span
                       for v in product(range(3),repeat=3) if v!=zero)
        stabilizers = []
        for a,b,c,d in product(range(3),repeat=4):
            if all(tuple((r*x+s*y)%3 for r,s in ((a,b),(c,d))
                         for x,y in zip(v[:3],v[3:])) in span for v in basis):
                stabilizers.append((a,b,c,d))
        assert stabilizers==[(a,0,0,a) for a in range(3)]
        print(name, "kernel size",len(span),"scalar stabilizers",len(stabilizers))


def prices():
    # Units 1/125 in order marked two, five, seven, thirteen.
    for i,q in enumerate(((5,5,-1,-5),(5,5,-1,20),(-5,-5,4,-5))):
        for k in (0,1,3):
            bound = (26,27,24)[i] if k==3 else 3**k
            for v in range(bound,125):
                x,y,z,w = (valuation(p,v) for p in (2,5,7,13))
                for m in range(x+1):
                    if k==3 and i==2 and v==24 and m!=3:
                        continue
                    if k==3 and i!=2 and v in (26,28,32) and m>{26:0,28:1,32:3}[v]:
                        continue
                    surcharge = sum(a*b for a,b in zip(q,(m,y,z,w)))
                    assert v**125 * 3**max(0,-surcharge) >= 3**(125*k+max(0,surcharge)), (i,k,v,m)
    assert 2**125 >= 3**20 and 13**125 >= 3**80 and 125**3 > 27**4
    print("integer prices passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = {w:bytes(response(w)) for w in map("".join,product("012",repeat=6))}
    for k, expected in [(1,[3]*6),(2,[9]*6),(3,[27]*4+[24,24]),
                        (4,[46,55,35,40,43,53]),(5,[39,34,39,39,39,39])]:
        got = [rank(data,2,16,j,k) for j in range(6)]
        assert got==expected
        print("cyclic",k,*got)
    antipodal = []
    for i in range(3):
        order = [i,i+3]+[j for j in range(6) if j%3!=i]
        permuted = {"".join(w[j] for j in order):row for w,row in data.items()}
        antipodal.append(rank(permuted,2,16,0,2))
    assert antipodal == [9]*3
    print("antipodal",*antipodal)
    previous = [rank(data,2,15,j,3) for j in range(6)]
    assert previous == [27,27,27,27,22,23]
    print("previous",*previous)
    kernels(data)
    prices()
