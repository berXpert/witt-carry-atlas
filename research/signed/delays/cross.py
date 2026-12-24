"""Audit both primitive layers, the signed residual ideals, and the two height minima."""
from ast import literal_eval
from csv import DictReader
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root / "atlas"))
sys.path.insert(0, str(root / "unit-tests"))
from audit import kernel, path, solve
from heights import h, height, read
from symbols import divide


def v(n):
    assert n
    i = 0
    while not n % 3:
        n //= 3
        i += 1
    return i


def degrees():
    data = {}
    for table in ("atlas/atlas.csv", "unit-tests/comparison.csv"):
        with (root / table).open() as f:
            for row in DictReader(f):
                d = int(row["d"])
                assert d not in data
                data[d] = (int(row["lambda_plus"]), int(row["lambda_minus"]))
    assert len(data) == 74 and max(max(pair) for pair in data.values()) == 10
    return data


def layers(d, table):
    D, weights = kernel(d)
    result = []
    for n in (1,2):
        b = 3**(n+1)
        theta = [sum(s*sum(table[i] for i in path(a*D+u*b, b*D)) for u,s in weights)
                 for a in (pow(4,j,b) for j in range(3**n))]
        assert sum(theta) == 0
        # Opposite factor at n=2 is Phi_3. Result has degree <= 6.
        p = [-a for a in theta] if n == 1 else divide(theta,1)
        assert len(p) == 1+2*3**(n-1) and sum(p) == 0
        result.append(p)
    return result


def tower(data):
    table = solve()
    zeros = []
    for d in sorted(data):
        p,q = layers(d, table)
        assert any(q)
        if not any(p):
            zeros.append(d)
        if min(data[d]) > 2:
            print("scaled first layer", d, p)
    assert zeros == [299,323,731,1073,1178]
    print("primitive zeros in 74 twists, order 3", zeros, "order 9 []")


def comparison(data):
    rows = {}
    for folder in ("quartic","unit-tests"):
        for row,pts in read(root/folder/"replay.txt"):
            rows[row[0]] = row,pts
    assert set(rows) == set(data)
    double = {d for d,pair in data.items() if min(pair)>2}
    assert double == {323,674,866,1195,1217,1633,1649,1745,1858}
    jets = {}
    for line in (here/"higher.txt").read_text().splitlines():
        d,u,w,q = literal_eval(line)
        jets[d] = u,w,q
        row = rows[d][0]
        assert [u[0],w[0]] == row[3] and [u[1],w[1]] == row[6] and q[0] == row[8]
        assert q == [(a*w[0]-b*u[0]) % 729 for a,b in zip(u[1:],w[1:])]
    assert set(jets) == double | {265,1003}
    for d in sorted(double):
        (a,c),(b,e),[q] = jets[d]
        assert v(a) < 6 and v(b) < 6 and v(q) < 6
        s = min(v(a),v(b))
        print("d, v(a), v(b), s, v(q2)", d,v(a),v(b),s,v(q))
        if d == 323:
            assert (s,v(q)) == (1,2)
        elif d == 1858:
            assert (s,v(q)) == (2,3) and c%3 and e%3
            assert ((-a*pow(c,-1,81))%81,(-b*pow(e,-1,81))%81) == (9,63)
        else:
            assert v(q) == s == (2 if d == 1745 else 1)
    traces = (root/"fourtrits/replay.txt").read_text().splitlines()
    for d,line in zip((265,1003),[s for s in traces if s.startswith("det W")],strict=True):
        u,w,q = jets[d]
        assert [x%3**(5-j) for j,x in enumerate(q)] == literal_eval(line[line.index("["):])
        print("d, centered slopes mod 243",d,u[1]*pow(u[0],-1,243)%243,w[1]*pow(w[0],-1,243)%243)
    for d in (1745,1858):
        row,(p,q) = rows[d]
        h.A = -d*d
        (l,a),(t,c),(_,f) = map(height,(p,q,h.add(p,q)))
        b = (f-a-c)*pow(2,-1,h.M)%h.M
        Y = (a*c-b*b)%h.M
        Z = (2*b*l*t-c*l*l-a*t*t)%h.M
        assert v(Y) == 4 and v(Z) == (6 if d==1745 else 5)
        assert v(Y) < h.N and v(Z) < h.N
        assert min(map(v,row[4])) == min(v(Y)-2,v(Z)-3) == 2
        print("d, Y, Z mod", h.M, d,Y,Z,"valuations",v(Y),v(Z))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    sample = degrees()
    tower(sample)
    comparison(sample)
