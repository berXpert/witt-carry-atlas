"""RR8 full observation table to stdout, distribution and RR6 check to stderr."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

RR6=run_path(str(Path(__file__).resolve().parents[2]/'rr6/decoder/check.py'))
OFF=RR6['OFF']
ABC=tuple((o,j) for o in (6561,10935) for j in OFF)


def action(k,c):
    # Off-diagonal entries of t -> t(1+c t^k), in the RR6 basis.
    terms=defaultdict(list)
    for i,(origin,j) in enumerate(ABC):
        n=origin+j
        d=1
        while n%(3*d)==0:
            d*=3
        r=(27-j)//(k*d)
        if k>8:
            assert r==0
        for m in range(1,r+1):
            a=comb(n//d,m)*pow(c,m,3)%3
            if a:
                target=ABC.index((origin,j+k*d*m))
                terms[target].append((i,a))
    return dict(terms)


def transform(q,terms):
    r=list(q)
    for i,updates in terms.items():
        r[i]=(r[i]+sum(q[j]*v for j,v in updates))%3
    return tuple(r)


def orbit(initial):
    states=initial.copy()
    assert not action(9,1)
    for k in range(1,9):
        new=states.copy()
        for c in (1,2):
            terms=action(k,c)
            for (q,h,t),n in states.items():
                new[transform(q,terms),h,t]+=n
        states=new
        assert sum(states.values())==sum(initial.values())*3**k
    return states


def head_table(states):
    table={}
    for (q,h,t),n in states.items():
        assert q not in table
        hh,_,tt=RR6['decode'](q[:15],q[15:])
        assert (hh,tt)==(h,t)
        table[q]=(h,t,n)
    return table


def report(*args):
    print(*args,file=sys.stderr)


def sheet(q):
    # Coordinates within the two large parallel affine spaces.
    x=q[0]
    assert q[:5]==(x,3-x,x,0,0) and q[15:20]==(x,0,x,0,0)
    assert q[20]==0 and q[21]==3-x
    delta=(q[5]-q[22])%3
    assert delta in (1,2)
    exceptions={8:x,11:-q[22]%3,14:(-q[23]-x)%3}
    for i in range(6,15):
        assert (q[i]+q[i+15])%3==exceptions.get(i,0)
    return x,delta,q[22:30]


def main():
    lines=[l for l in RR6['ROWS'].read_text().splitlines() if int(l.split()[4])>=32805]
    assert len(lines)==56
    initial,witness=Counter(),Counter()
    with ThreadPoolExecutor(6) as pool:
        for w,x,s,h,c,a,b in pool.map(RR6['parent'],lines):
            u,v=RR6['jet'](a,6561),RR6['jet'](b,10935)
            RR6['certify'](u,v,x,s,h,c)
            if h==32808:
                sheet(u+v)
            for e in (1,2):
                q=tuple(z*pow(e,o+j,3)%3 for z,(o,j) in zip(u+v,ABC))
                t=c*pow(e,h,3)%3
                initial[q,h,t]+=1
                for abc in product(range(3),repeat=3):
                    f=(e,*abc)
                    r=RR6['move'](u,6561,f)+RR6['move'](v,10935,f)
                    witness[r,h,t]+=1
    full=orbit(initial)
    assert sum(full.values())==56*13122 and sum(witness.values())==56*54
    assert witness.keys()<=full.keys()
    tab,old=head_table(full),head_table(witness)
    flats=defaultdict(set)
    assert {q for q in tab if tab[q][0]!=32808} <= old.keys()
    for q,(h,t,n) in sorted(tab.items()):
        if h==32808:
            x,d,z=sheet(q)
            assert t==1 and n==4
            flats[x,d].add(z)
        print(''.join(map(str,q)),h,t,n)
    report('total, distinct, RR6, missing',sum(full.values()),len(tab),len(old),len(tab)-len(old))
    for x,d in product((1,2),repeat=2):
        assert len(flats[x,d])==3**8
        report('32808 x,delta,free tuples',x,d,len(flats[x,d]))
    for x,s in product((1,2),repeat=2):
        sector={q:v for q,v in tab.items() if (q[0],q[15])==(x,s)}
        report('signs',x,s,'distinct',len(sector),'RR6',len(sector.keys()&old.keys()))
        for h,t in sorted({(h,t) for h,t,n in sector.values()}):
            counts={q:n for q,(hh,tt,n) in sector.items() if (h,t)==(hh,tt)}
            report(' ',h,t,'points',len(counts),'RR6',len(counts.keys()&old.keys()),
                   'multiplicities',sorted(Counter(counts.values()).items()))


if __name__=='__main__':
    main()
