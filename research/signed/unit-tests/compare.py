"""Compare masked raw jets, moments and the independent height pairs."""
import csv
import sys
from ast import literal_eval
from heights import base, verify

sys.path.insert(0, str(base.parent / "criterion"))
from criterion import predict, val


def det(u,v):
    return (u[0]*v[1]-u[1]*v[0]) % 729


def records(name):
    return [literal_eval(line) for line in (base / name).read_text().splitlines()]


def check():
    old = list(verify(base.parent / "quartic/replay.txt"))
    new = list(verify(base / "replay.txt"))
    assert len(old) == 38 and len(new) == 36
    with (base.parent / "atlas/atlas.csv").open() as f:
        atlas = {int(d): list(map(int,(i,j,a,b))) for d,i,j,_,_,a,b in list(csv.reader(f))[1:]}
    layers = records("layers.txt")
    assert len(layers) == 38 and [r[0] for r in layers[:36]] == [r[0] for r in new]
    lower = {d:(i,j,a,b,y) for d,i,j,a,b,y in layers[:36]}
    extra = {d:(a,b) for d,a,b in layers[36:]}
    assert set(extra) == {1745,1858}
    logs = records("moments.txt")
    assert [r[0] for r in logs] == [386,731,323] + list(lower)
    data = {d:(M,Z,q) for d,M,Z,q in logs}
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("d,lambda_plus,lambda_minus,s,vQ,vD_primitive,leading_digit,plus_layer,minus_layer,smaller_term,gain,scalar_mod,modulus".split(","))
    for d,k,H,A,R,J,C,D,Q,B in old + new:
        N = (32 if d%2 else 16)*d*d
        q, digit, i, j = predict(N,A,J)
        assert q == val(Q) < 6 and digit == Q//3**q % 3
        assert det(A,R) == 0 and det(C,R) == D and det(C,A) == Q
        s = min(map(val,A))
        assert s == min(map(val,R)) <= 2 and val(D) == q
        if d in lower:
            lp,lm,a,b,y = lower[d]
            assert [a,b,y] == [z%9 for z in (*A,J[1])]
            if d in extra:
                assert tuple(z%27 for z in A) == extra[d]
            else:
                assert min(val(a),val(b)) < 2
        else:
            lp,lm,a,b = atlas[d]
            assert A[0]%27 == a and A[1]%27 == b
        if d in data:
            M,Z,observed = data[d]
            assert observed == Q and A == [z%729 for z in M]
            assert (Z[0]*M[1]-Z[1]*M[0]+M[0]*M[1]*pow(10,-1,2187))%2187 == 3*Q
            h = (H[0]-3*pow(4,-1,729)) % 729
            assert pow(4,2*h,2187)*N*N % 2187 == 1
            for z,a0,c,offset in zip(Z,M,C,(11,19)):
                assert (80*z-240*c-(30*h*h+offset)*a0) % 2187 == 0
        pivot = next(t for t in (0,1) if val(R[t]) == s)
        modulus = 3**(6-s)
        u = A[pivot]//3**s * pow(R[pivot]//3**s,-1,modulus) % modulus
        assert u == (4*k if d==1513 else k) % modulus and u%3
        assert [u*r%729 for r in R] == A
        if d not in lower:
            continue
        x = det(J,A)
        w = (Q-x)%729
        label = "raw" if val(x)<val(w) else "conductor" if val(x)>val(w) else "equal"
        out.writerow([d,lp,lm,s,q,q-s,digit,2*i+1,2*j,label,q-min(val(x),val(w)),u,modulus])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    check()
