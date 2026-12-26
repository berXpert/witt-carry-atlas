"""Predict the two surviving stems without using the twenty-digit ledger."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter/'fourth'))
import derive
from check import add, beta, formal, cube, identity, multiply, power, seeds, sum_terms


def state(w):
    b = 2
    h = c = j = l = u = v = 0
    for p,q in zip(map(int,w[4::2]),map(int,w[5::2])):
        g = (b-p)%3
        f = (p-q*g*g)%3
        b,h,c,j,l,u,v = (g,(h+g*f)%3,(c+q*g*g)%3,(j+g*(f*u+q*g*h))%3,
                         (l+g*(f*v+q*g*c))%3,(u+f)%3,(v+q*g)%3)
    return b,h,c,j,l,u,v


def tests(w):
    b,h,c,j,l,u,v = state(w)
    assert b==2 and h==1
    return (c+1)%3,(j-u-1)%3,(l-v-c)%3


def digit_selection():
    words = [p+''.join(t) for p in ('1202','2102') for t in product('12',repeat=8)]
    pool = [w for w in words if state(w)[:2]==(2,1)]
    pure = set(pool)
    counts = [len(pool)]
    for i in range(3):
        pool = [w for w in pool if tests(w)[i]==0]
        counts.append(len(pool))
    assert counts==[68,22,10,4]
    print('successive populations',counts)
    print('last four stems',*pool)
    return pure,set(pool)


def low(w):
    C,J,L = tests(w)
    coeffs = {0:-1,18:C,21:J,24:L} if w.startswith('210') else {
        0:-1,18:C,21:-J,22.5:-C-J,24:L+J}
    return {78732+int(54*k):x%3 for k,x in coeffs.items() if x%3}


def source(root):
    if (root/'s8').exists():
        yield from seeds(root,8)
    else:
        for t in product(('120','210'),*['12']*5):
            word = ''.join(t)
            yield word,*derive.ghost(word,288)


def lift(a,b,d,h,p,q):
    ca,cb = 4*d+h,7*d+h
    a2 = multiply(a,a,2*d+h)
    a3 = power(a,3,ca)
    x = add(2*d+h,(1,b),(-p,a2))
    x3 = power(x,3,cb)
    return (add(ca,(1,a3),(p,multiply(a3,a,ca)),(1,multiply(a3,a2,ca)),
                (-q,multiply(x,x,ca))),
            add(cb,(1,x3),(q,multiply(x3,x,cb))))


def split_terms(w,P,a,b):
    for i,d,h in [(8,72,144),(10,216,216)]:
        a,b = lift(a,b,d,h,int(w[i]),int(w[i+1]))
    z = add(1728,(1,b),(-2,power(a,2,1728)))
    derive.K = 80190
    terms = []
    for key in [(81,18),(102,9),(123,0),(96,12),(117,3)]:
        value = derive.evaluate({key:P[key]},a,z,648,(1080,1728))
        terms.append(value.get(80190,0))
    print(w,'80190 contributions',*terms,'sum',sum(terms)%3)
    return sum(terms)%3


def main(root):
    pure,final = digit_selection()
    new = sum_terms(165,(1,formal(1,'211211')),(-1,formal(1,'221121')))
    old = cube(identity(2,1))
    forecasts = {}
    seen = set()
    for word,a,b in source(root):
        z = add(288,(1,b),(-beta(word),power(a,2,288)))
        for suffix in product('12',repeat=4):
            w = word+''.join(suffix)
            if beta(w)!=2:
                continue
            derive.K = 80595
            P = derive.pullback(w+'11',new,648)
            R = sum_terms(497,(1,P),(1,old))
            def evaluate(poly):
                q = derive.pullback(w,poly,216)
                q = derive.pullback(w[:10],q,72)
                return derive.evaluate(q,a,z,72,(216,288))
            delta = evaluate(P)
            assert (evaluate(R)=={78732:2}) == (w in pure)
            if w in pure:
                assert {k:x for k,x in delta.items() if k<=80028}==low(w)
            if w in final:
                assert all(k<=80028 or k>=80190 for k in delta)
                assert split_terms(w,P,a,b)==delta.get(80190,0)==int(w.startswith('120'))
                seen.add(w)
                print(w,'first four',*sorted(delta)[:4])
            forecasts[w] = sorted(delta)[:4]
    assert seen==final and len(forecasts)==352
    print('second degree on pure stems',sorted(Counter(forecasts[w][1] for w in pure).items()))
    for name,group in [('other',set(forecasts)-pure),('pure before final four',pure-final),
                       ('120 finalists',{w for w in final if w.startswith('120')}),
                       ('210 finalists',{w for w in final if w.startswith('210')})]:
        print(name,len(group),'latest fourth',max(forecasts[w][3] for w in group))


if __name__=='__main__':
    main(Path(sys.argv[1]))
