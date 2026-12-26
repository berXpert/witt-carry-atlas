"""Make exact numerical predictions on the remaining first-failure roots."""
from forecast import ROOTS,SHORT,LONG,neg
from pathlib import Path
from itertools import product


def orders(s,d,m):
    if s=='0201':return 8*d,12*d+m
    if m<3*d:
        if s=='0122':return 12*d,14*d+m
        if s=='2201':return 12*d,17*d+m
        if s=='2211':return 18*d,20*d+m
        if s in ('1001','1002'):return 4*m,5*m
        if s in ('1111','1122','1211','1222'):return 18*d,15*d+3*m
    else:
        if s in ('1001','1002'):return 12*d,6*d+3*m
        if s in ('1011','1012','1021','1022'):return 18*d,9*d+3*m
    return 0,0


def rows(extra):
    for line in (Path(__file__).parents[1]/'predict/results.txt').read_text().splitlines():
        w,_,*data=line.split()
        if len(w)!=13:continue
        d,D,p,q,P,Q,onset,fresh=map(int,data)
        if not onset or (extra and ('0' in w or w in ROOTS)) or (not extra and w not in ROOTS):continue
        assert (p<q)!=(P<Q) and d==D
        for digs in product('012',repeat=4):
            tail=''.join(digs)
            s=neg(tail) if p<q else tail
            yield w+tail, *orders(s,d,max(p,q)),*orders(s,D,max(P,Q))


def forecast():
    for w,a,b,c,d in rows(True):
        yield w,int(a>0),0


if __name__=='__main__':
    for r in rows(True): print(*r)
