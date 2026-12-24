"""Assemble arithmetic first. Compare against log moments, exact layers and archives."""
import csv
import json
import sys
from fractions import Fraction as Q
from math import prod,comb
from points import cyclo,signed,here,inputs,encode
from lattice import descent,lattice,support

sys.path.insert(0,str(signed/"unit-tests"))
from heights import read, height,h

M = 3**10
i = (9**5-1)//4
j = 3*i+1
ratio = h.residue(Q(comb(2*i,i),comb(2*j,j)))%M


def bernardi(d,pts):
    if not pts:
        return [],[],None,[2,2]
    h.A = -d*d
    c = ratio*pow(d*d*pow(4,-1,M),i-j,M)%M
    r = len(pts)
    z,a = height(pts[0])
    if r==1:
        logs,H,B,Z = [z],[a],a,(-z*z)%h.M
    else:
        P,Q0 = pts
        t,b = height(Q0)
        plus,f = height(h.add(P,Q0))
        minus,g = height(h.add(P,(Q0[0],-Q0[1])))
        assert (z+t-plus)%h.M == (z-t-minus)%h.M == (f+g-2*a-2*b)%h.M == 0
        v = (f-a-b)*pow(2,-1,h.M)%h.M
        logs,H = [z,t],[a,v,b]
        B,Z = (a*b-v*v)%h.M, (2*v*z*t-a*t*t-b*z*z)%h.M
    assert B%3**r == Z%3**(r+1) == 0
    x,y = B//3**r,Z//3**(r+1)*pow(c,-1,M)
    scale = pow(h.log_unit(Q(4))//3,-r,M)
    return logs,H,c,[(2*x+6*y)*scale%M,(2*x-2*y)*scale%M]


def table(name):
    rows = [json.loads(line) for line in (here/name).read_text().splitlines()]
    data = {d:values for d,*values in rows}
    assert len(rows)==len(data)
    return data


def arithmetic():
    models = table("models.jsonl")
    rows = inputs()
    assert models.keys()==rows.keys()
    for d,(source,pts) in rows.items():
        r,N,bad,R = models[d]
        D = d if d%4==1 else 4*d
        assert len(pts)==r and N==(32 if d%2 else 16)*d*d
        assert bad==[[p,2 if p==2 and d%2 else 4] for p in support(d)]
        tam = prod(a for _,a in bad)
        dim,two = descent(d,pts)
        aux,K,upper,witness = lattice(d,pts)
        logs,H,c,computed = bernardi(d,pts)
        assert computed==R, (d,computed,R)
        k = Q(tam,8)*two
        prediction = [h.residue(k*w)%M for w in R]
        yield dict(d=d,source=source,rank=r,D=D,local_sign=1 if D%3==1 else -1,
                   period_divisor=1 if D==d else 2,conductor=N,bad_factors=bad,tam=tam,
                   torsion=4,sel2_dim=dim,sha2_order=two,basis=encode(pts),aux=aux,
                   height_bounds=K,index_bound=upper,reductions=json.dumps(witness),
                   basis_index=1,logs14=logs,heights14=H,frob10=c,R_plus=R[0],R_minus=R[1],
                   prefactor=Q(tam,8),predicted_unit=k,pred_plus=prediction[0],pred_minus=prediction[1])


def validate_archives(layers,measured):
    for source in ("quartic","unit-tests"):
        for row,_ in read(signed/source/"replay.txt"):
            assert [a%729 for a in measured[row[0]]] == row[3]
    for line in (cyclo/"rankcontrols/pari.jsonl").read_text().splitlines():
        data = json.loads(line)
        assert measured[data[0]]==data[8]
    for line in (cyclo/"universal/fresh.txt").read_text().splitlines()[6:]:
        d,A = json.loads(line)
        assert [a%729 for a in measured[d]]==A
    new,moments = table("new.jsonl"),table("moments.txt")
    assert new.keys()==moments.keys()=={2329,3026}
    for d,(A,B) in new.items():
        assert [a%2187 for a in measured[d]]==moments[d][0]
        assert [a%729 for a in measured[d]]==A and layers[d][1:]==B
    with (signed/"atlas/atlas.csv").open() as f:
        for row in list(csv.reader(f))[1:]:
            d,lp,lm,_,_,a,b = map(int,row)
            assert [lp,lm] == [v[0] for v in layers[d][1:]]
            assert [a,b] == [w%27 for w in measured[d]]
    saved = (signed/"unit-tests/layers.txt").read_text().splitlines()
    for line in saved[:36]:
        d,lp,lm,a,b,_ = json.loads(line)
        assert layers[d][1:] == [[lp,a],[lm,b]]
    for line in saved[36:]:
        d,a,b = json.loads(line)
        assert [a,b]==[w%27 for w in measured[d]]


def val(x):
    assert 0<x<M
    return next(k for k in range(10) if x%3**(k+1))


def compare(rows):
    layers,measured = table("layers.jsonl"),table("analytic.jsonl")
    assert {row["d"] for row in rows} == layers.keys() == measured.keys()
    validate_archives(layers,measured)
    for z in rows:
        d = z["d"]
        central,(lp,ap),(lm,am) = layers[d]
        a,b = measured[d]
        x,y = z["R_plus"],z["R_minus"]
        assert [ap,am]==[a%9,b%9]
        assert (Q(central)==0)==(z["rank"]>0)
        if z["rank"]==0:
            assert Q(central)==z["predicted_unit"] and a==b==h.residue(2*Q(central))%M
        s = min(val(x),val(y))
        assert (val(a),val(b))==(val(x),val(y))
        g = 3**s
        assert (a*y-b*x)%(M*g)==0
        pivot = 0 if val(x)==s else 1
        u = ((a,b)[pivot]//g)*pow((x,y)[pivot]//g,-1,M//g)%(M//g)
        assert [a,b]==[z["pred_plus"],z["pred_minus"]] and u==h.residue(z["predicted_unit"])%(M//g)
        assert (all((8*i-z["tam"]*j)%M==0 for i,j in ((a,x),(b,y))))==(z["sha2_order"]==1)
        yield dict(d=d,source=z["source"],rank=z["rank"],local_sign=z["local_sign"],
                   central=central,lambda_plus=lp,lambda_minus=lm,absolute_trits=10,
                   R_plus=x,R_minus=y,A_plus=a,A_minus=b,vR_plus=val(x),vR_minus=val(y),
                   vA_plus=val(a),vA_minus=val(b),content_v3=s,pivot=("+","-")[pivot],
                   unit_trits=10-s,unit_modulus=M//g,unit=u,prefactor=z["prefactor"],
                   basis_index=z["basis_index"],sel2_dim=z["sel2_dim"],sha2_order=z["sha2_order"],
                   sha3_input="Castella" if s==2 else "CM",full_sha_order="open")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    rows = list(arithmetic())
    if sys.argv[1:]==["compare"]:
        rows = list(compare(rows))
    elif sys.argv[1:]!=["arithmetic"]:
        raise SystemExit("use arithmetic or compare")
    out = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys(),lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
