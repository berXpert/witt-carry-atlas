"""Arithmetic-only extension followed by the signed comparison on six rank-three rows."""
import csv
import json
import sys
from math import prod, isqrt
from fractions import Fraction as Q

from sample import here, inputs, encode
from atlas import M, h, height, ratio, i, j, val
from lattice import prime, support, descent, add, mul


def table(name):
    data = [json.loads(line) for line in (here/name).read_text().splitlines()]
    assert [r[0] for r in data] == [d for d,_ in inputs()]
    return {d:row for d,*row in data}


def det(A):
    (x,y,z),(u,v,w),(a,b,c) = A
    return x*(v*c-w*b) + y*(w*a-u*c) + z*(u*b-v*a)


def reductions(d, pts, l):
    # Obtain three independent evaluations modulo l on the given points.
    basis = {}
    selected = []
    for p in range(4*l-1,5001,4*l):
        if d%p == 0 or not prime(p) or (p+1)%(l*l)==0:
            continue
        if any(z.denominator%p==0 for P in pts for z in P):
            continue
        images = [mul((p+1)//l,tuple(z.numerator*pow(z.denominator,-1,p)%p
                                     for z in P),d,p) for P in pts]
        if not any(images):
            continue
        P = next(V for V in images if V)
        assert mul(l,P,d,p) is None
        # The image has prime order l. Enumerate all its elements.
        line = {None:0}
        V = P
        for t in range(1,l):
            line[V] = t
            V = add(V,P,d,p)
        assert len(line)==l and V is None
        values = [line[V] for V in images]
        row = values
        for k in range(3):
            if row[k]==0:
                continue
            if k in basis:
                row = [(a-row[k]*b)%l for a,b in zip(row,basis[k])]
            else:
                basis[k] = [(z*pow(row[k],-1,l))%l for z in row]
                selected.append([p,values])
                break
        if len(basis)==3:
            assert det([v for _,v in selected])%l
            return selected
    raise ValueError((d,l))


def lattice(d,pts):
    aux = next(p for p in (7,19,31,43,67) if prime(p) and d%p and p%4==3 and (p+1)%3)
    assert d%3 and aux
    bounds = []
    for x,y in pts:
        a = (x*x+d*d)**2/(4*y*y)
        assert a>d and a.numerator%2 and a.denominator%2==0
        k = 1
        while 4*a.numerator**3 >= d**(3*k):
            k += 1
        bounds.append(k)
    upper = isqrt((64*prod(bounds)-1)//27)
    witnesses = {l:reductions(d,pts,l) for l in range(3,upper+1) if prime(l)}
    return aux,bounds,upper,witnesses


def regulator(d,pts):
    h.A = -d*d
    c = ratio*pow(d*d*pow(4,-1,M),i-j,M)%M
    logs,diag = zip(*map(height,pts))
    assert all(z%3==0 for z in logs)
    H = [[0]*3 for _ in range(3)]
    for k,P in enumerate(pts):
        H[k][k] = diag[k]
        for l in range(k):
            V = pts[l]
            plus,f = height(h.add(P,V))
            minus,g = height(h.add(P,(V[0],-V[1])))
            assert (logs[k]+logs[l]-plus)%h.M == (logs[k]-logs[l]-minus)%h.M == 0
            assert (f+g-2*diag[k]-2*diag[l])%h.M==0
            H[k][l] = H[l][k] = (f-diag[k]-diag[l])*pow(2,-1,h.M)%h.M
    B = det(H)%h.M
    def mixed(a):
        return det([[H[k][l]-a*logs[k]*logs[l] for l in range(3)] for k in range(3)])%h.M
    Z = (mixed(1)-B)%h.M
    assert mixed(-1)==(B-Z)%h.M
    assert B%27 == Z%81 == 0 and B and Z
    x,y = B//27,Z//81*pow(c,-1,M)
    scale = pow(h.log_unit(Q(4))//3,-3,M)
    return list(logs),[H[k][l] for k in range(3) for l in range(k,3)],c,B,Z,[
        (2*x+6*y)*scale%M,(2*x-2*y)*scale%M]


def arithmetic():
    models = table("models.jsonl")
    for d,pts in inputs():
        r,N,bad,R = models[d]
        D = d if d%4==1 else 4*d
        assert len(pts)==r==3 and N==(32 if d%2 else 16)*d*d
        assert bad==[[p,2 if p==2 and d%2 else 4] for p in support(d)]
        tam = prod(a for _,a in bad)
        dim,two = descent(d,pts)
        assert (dim,two)==(5,1)
        aux,K,upper,witness = lattice(d,pts)
        logs,H,c,B,Z,computed = regulator(d,pts)
        assert computed==R, (d,computed,R)
        k = Q(tam,8)
        prediction = [h.residue(k*w)%M for w in R]
        yield dict(d=d,source="rank3",rank=r,D=D,local_sign=1 if D%3==1 else -1,
                   period_divisor=1 if D==d else 2,conductor=N,bad_factors=bad,tam=tam,
                   torsion=4,sel2_dim=dim,sha2_order=two,basis=encode(pts),aux=aux,
                   height_bounds=K,index_bound=upper,reductions=json.dumps(witness),
                   basis_index=1,logs14=logs,heights14=H,frob10=c,B14=B,Z14=Z,
                   R_plus=R[0],R_minus=R[1],prefactor=k,predicted_unit=k,
                   pred_plus=prediction[0],pred_minus=prediction[1])


def compare(rows):
    layers,analytic = table("layers.jsonl"),table("integral.jsonl")
    for z in rows:
        d = z["d"]
        (lp,_,_,_,ap),(lm,_,_,_,am) = layers[d]
        X,Y,a,b = analytic[d]
        x,y = z["R_plus"],z["R_minus"]
        assert [ap,am]==[a%9,b%9]
        assert (val(a),val(b))==(val(x),val(y))
        s = min(val(x),val(y))
        assert s<=2 and min(val((Z//j)%M) for Z,j in [(z["B14"],27),(z["Z14"],81)]) == s
        g = 3**s
        assert (a*y-b*x)%(M*g)==0
        pivot = 0 if val(x)==s else 1
        u = ((a,b)[pivot]//g)*pow((x,y)[pivot]//g,-1,M//g)%(M//g)
        assert [a,b]==[z["pred_plus"],z["pred_minus"]] and u==z["predicted_unit"]
        yield dict(d=d,source=z["source"],rank=3,local_sign=z["local_sign"],
                   central=0,lambda_plus=lp,lambda_minus=lm,absolute_trits=10,
                   R_plus=x,R_minus=y,A_plus=a,A_minus=b,vR_plus=val(x),vR_minus=val(y),
                   vA_plus=val(a),vA_minus=val(b),content_v3=s,pivot=("+","-")[pivot],
                   unit_trits=10-s,unit_modulus=M//g,unit=u,prefactor=z["prefactor"],
                   basis_index=1,sel2_dim=5,sha2_order=1,
                   sha3_input="Castella" if s==2 else "CM",full_sha_order="open")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    rows = list(arithmetic())
    if sys.argv[1:]==["compare"]:
        with (here.parent/"twistatlas/atlas.csv").open() as f:
            old = list(csv.DictReader(f))
        assert len(old)==88
        rows = sorted(old+list(compare(rows)), key=lambda z:int(z["d"]))
        assert len({int(v["d"]) for v in rows})==94
    elif sys.argv[1:]!=["arithmetic"]:
        raise SystemExit("use arithmetic or compare")
    out = csv.DictWriter(sys.stdout,fieldnames=rows[0].keys(),lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
