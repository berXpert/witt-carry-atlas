"""Ternary minors of the two-slot tables and odd suffix witness families."""
import sys
from extract import HERE, CHAPTER, earlier, opposite, split, interpolate
sys.path.insert(0, str(CHAPTER/'cuts31'))
from verify import certificate


def rank(m):
    return len(certificate(m, False)[1])


def plus(m,n,sign=1):
    return [[(x+sign*y)%3 for x,y in zip(a,b)] for a,b in zip(m,n)]


def summary(u,v):
    a,b,r = rank(u),rank(v),rank(u+v)
    return a,b,r,a+b-r,rank(plus(u,v)),rank(plus(u,v,-1))


def witness(n, m):
    # Arbitrary j-1 leading exponents, then all squares.
    j = (n-1)//2
    repeat = n-2*j
    step = 3**repeat
    k = 3**(j-1)
    assert len(m[0]) == k*step
    w = [interpolate(r, n-1-j)[step-1::step] for r in m]
    # Representatives with first trit 1 are the last k in the frozen row order.
    start = len(m)-k
    order = list(range(start,len(m))) + list(range(start))
    selected = certificate(list(zip(*(w[i] for i in order))),False)[1]
    base = [i for i in selected if i<k]
    extra = [order[i] for i in selected if i>=k]
    lost = sorted(set(range(start,len(m)))-set(order[i] for i in base))
    assert len(lost)==k-rank(w[start:])
    assert len(selected)==rank(w)
    det = 0
    if len(selected)==k:
        minor = [w[order[i]] for i in selected]
        det = certificate(minor)[0]
    return (k, len(selected), k-len(base), lost, extra, det)


def report(n,rows):
    u,v = opposite(n,rows)
    print(n,'opposite U V stack intersection plus minus',*summary(u,v))
    if n>=12:
        x,y = split(rows)
        def quotient(m):
            return plus(m[1:],[m[0]]*(len(m)-1),-1)
        print(n,'constant quotient',*summary(quotient(x),quotient(y)))
        f = [[(v-1)%3 for v in r] for r in x]
        print(n,'intercept',rank(f),'with varying digit',rank(quotient(x))+1)
        if n==13:
            print(n,'intercept first 486',rank([r[:486] for r in f]))
    for label,m in [('U',u),('V',v)]:
        print(n,label,'columns rank first-defect omitted extra det',*witness(n,m))


if __name__=='__main__':
    assert __debug__
    for n in range(3,14):
        rows = earlier(n) if n<12 else (HERE/f'pairs{n}.txt').read_text().splitlines()
        report(n,rows)
