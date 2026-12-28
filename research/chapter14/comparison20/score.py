"""Score the frozen history forecasts, with archived controls."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction
from math import fsum, isclose
from pathlib import Path
from predict import read_rows

HERE = Path(__file__).resolve().parent


def archived(n, bound):
    rows = []
    with (HERE.parent / "comparison19/roots.csv").open() as f:
        for row in csv.reader(f):
            if int(row[0]) != n:
                continue
            b,c,r,s,rank = map(int,row[1:6])
            count, logs, hits = row[6:9] if bound == 3 else row[9:]
            mu = float(logs)*{13:35.61576562720535,103:38.20914661947759}[n]
            for p in b,c:
                mu *= (p-1)/(p-(16 if p==61 else 4))
            rows.append(((b,c),rank==4,int(count),mu,int(hits)))
    assert len(rows)==196
    return rows


def fresh():
    hits, fractions = Counter(), set()
    with (HERE / "hits.csv").open() as f:
        for row in csv.reader(f):
            n,b,c,r,s,m = map(int,row)
            assert Fraction(m,n) not in fractions
            fractions.add(Fraction(m,n))
            hits[n,b,c,r,s,m] += 1
    rows = defaultdict(list)
    trials = defaultdict(Counter)
    for n,b,c,r,s,rank,size,m0,d,N,mu in read_rows():
        assert d==(6 if n==13 else 18)*11*23*b*c
        assert 6*n<=m0<6*n+d and (m0-r*n)%b==(m0-s*n)%c==0
        assert (m0-4*n)%11==(m0-5*n)%23==m0%(d//(253*b*c))==0
        assert N==(20_000_000_000-m0)//d+1
        y = 0
        for m in range(m0,20_000_000_001,d):
            y += hits.pop((n,b,c,r,s,m),0)
            trials[n][m] += 1
        rows[n].append(((b,c),rank==4,N,mu,y))
    assert not hits
    for n,t in trials.items():
        print("trial multiplicity",n,sorted(Counter(t.values()).items()))
        # Count overlap with archived histories via divisibility by their marks.
        old = [47,59,61,71,83,107,131,167]
        overlap = 0
        for m in t:
            B = 243*m**8-648*m**6*n**2+54*m**4*n**4-n**8
            if sum(B%p==0 for p in old)>=2:
                overlap += 1
        print("distinct numerators and archive overlaps",n,len(t),overlap)
        assert len(rows[n])==1024
        assert sum(y for _,_,_,_,y in rows[n])=={13:137,103:57}[n]
        assert sum(y for _,rank,_,_,y in rows[n] if rank)=={13:87,103:37}[n]
    return rows


def score(label, rows):
    by = defaultdict(list)
    for row in rows:
        by[row[0]].append(row)
    def summary(g):
        m = fsum(v[3] for v in g)
        full = fsum(v[3] for v in g if v[1])
        return m, full/m, sum(v[4] for v in g), sum(v[4] for v in g if v[1])
    M, p, Y, F = summary(rows)
    B = W = 0
    for g in by.values():
        m,q,y,f = summary(g)
        B += (q-p)*(y-Y*m/M)
        W += f-q*y
    assert isclose(F-p*Y,B+W,abs_tol=1e-10)
    pair_count = len(by)
    print(label,pair_count,len(rows),sum(v[2] for v in rows),
          *(f"{x:.6f}" for x in (M,p,Y,F,F/Y,B,W,p*(Y-M),F-p*M)))
    return M,p,Y,F,B,W


if __name__ == "__main__":
    for n in (13,103):
        for bound in (3,20):
            data = archived(n,bound)
            print("archive",n,bound)
            M,p,Y,F,B,W = score("all",data)
            a = score("without61",[v for v in data if 61 not in v[0]])
            b = score("with61",[v for v in data if 61 in v[0]])
            mix = (b[1]-a[1])*(b[2]-Y*b[0]/M)
            assert isclose(a[4]+b[4]+mix,B) and isclose(b[5],W)
            print("mix term",mix)
    for n,data in fresh().items():
        print("fresh",n)
        sizes = Counter(v[0] for v in data)
        full = {v[0] for v in data if v[1]}
        low = {v[0] for v in data if not v[1]}
        score("all",data)
        score("mixed",[v for v in data if v[0] in full & low])
        for k in (16,64):
            score(f"{k} roots",[v for v in data if sizes[v[0]]==k])
