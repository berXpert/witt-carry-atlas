"""Predict and independently check the order and sign after opposed contributions."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from itertools import product
from pathlib import Path
import re
from subprocess import Popen, PIPE

from run_boundary import classify, fold, mu


def first_survivor(c):
    """Return (f, j, coefficient) for the first nonzero entry of the two polynomials."""
    a = m = int(c[0])
    assert len(c) >= 4 and len(c)%2 == 0 and not mu(c)
    # At indices 2*j and 2*j+1 store the U and T coefficients of z^j.
    E, V = [0, 0], [0, 0]
    for i in range(1, len(c)//2):
        b, h, nxt = map(int, c[2*i-1:2*i+2])
        m = (m-b)%3
        V += [0, 0]
        E += [0, 0]
        for n in range(len(V)-1, 1, -1):
            V[n] = (V[n] - a*b*V[n-2] + h*m*E[n-2])%3
        V[2] = (V[2]+b-h*m*m)%3
        V[3] = (V[3]+h*m)%3
        E = [(e-a*nxt*v)%3 for e,v in zip(E,V)]
    for n,x in enumerate(E):
        if x:
            return 1+n%2, n//2, x
    raise AssertionError(('both polynomials vanished', c))


def ratio(c):
    if len(c) == 2:
        return Fraction(19,16), int(c[0]), None
    f,j,x = first_survivor(c)
    return Fraction(37,32)-Fraction(1,16*f*3**j),x,f


def predict(w):
    rs = list(re.finditer('[12]+',w))
    assert classify(rs) == 'opposed', w
    i = next(i for i,r in enumerate(rs) if not mu(r[0]))
    s,c,r = [m[0] for m in rs[i-1:i+2]]
    weight = fold(rs)[0]
    rho,x,f = ratio(c)
    if f is None:
        sign = x
    else:
        sign = int(c[0])*x*(-int(s[0]) if f == 1 else 1)%3
    if i+2 < len(rs):
        sign = mu(rs[-1][0])
    assert (rho*weight).denominator == 1
    return s,c,r,weight,int(rho*weight),sign,rho


def check(proc,w,d,sign):
    print(w,d,1,file=proc.stdin,flush=True)
    row = proc.stdout.readline().strip()
    assert len(row) == d+1 and row == '0'*d+str(sign), (w,d,sign,row[-20:])


def cases(depth):
    for n in range(8,depth+1):
        for letters in product('012',repeat=n):
            w = ''.join(letters)
            if w.count('0') >= 2 and classify(list(re.finditer('[12]+',w))) == 'opposed':
                yield w


def audit(proc, words, export=None):
    counts = Counter()
    rows = []
    for w in words:
        s,c,r,weight,d,sign,rho = predict(w)
        check(proc,w,d,sign)
        counts[rho,sign] += 1
        if 9*weight < 8*d and 6*d < 7*weight:
            rows.append([w,s,c,r,weight,d,1 if sign==1 else -1,str(rho)])
    if export:
        with export.open('w',newline='') as dest:
            out = csv.writer(dest,lineterminator='\n')
            out.writerow(['word','left','middle','right','weight','order','coefficient','ratio'])
            out.writerows(rows)
    print('Ghost checks',sum(counts.values()),'inside interval',len(rows))
    for rho in sorted({r for r,_ in counts}):
        print(rho,'+1',counts[rho,1],'-1',counts[rho,2],flush=True)


def centers(k):
    for bits in product('12',repeat=2*k-1):
        c = '1'+''.join(bits)
        if not mu(c):
            yield c


def representatives(k):
    for j in range(1,k+1):
        for c in centers(j):
            yield '120'+c+'021'


def context_tests():
    # Exercise an earlier crossing, a later crossing, longer outside runs,
    # an extra gap, trailing zeros, and both possible signs of the left head.
    for c in ('11','1212','1222','122111'):
        for left,right in [('120120','021'),('120','021012'),('210','0210010'),
                           ('210120','021012'),('120','01112'),('11110','021')]:
            yield left+c+right


def blocks():
    for n in (1,3,9,27,81):
        for f,block in enumerate(('111121','111111'),1):
            assert first_survivor('11'+block*n)[:2] == (f,n)
    print('Repeated blocks passed through 81 copies (recurrence only)')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fast',required=True,help='Compiled fast_suffix binary')
    p.add_argument('--depth',type=int,default=10)
    p.add_argument('--csv',type=Path)
    p.add_argument('--centers',type=int,default=0,help='Test all centers beginning with 1 up to this many pairs')
    p.add_argument('--formal',type=int,default=0,help='Recurrence only, up to this many pairs')
    p.add_argument('--extra',action='store_true',help='Test varied contexts and two longer centers')
    p.add_argument('--large',action='store_true',help='Verify one word through degree 53944')
    a = p.parse_args()
    blocks()
    with Popen([a.fast],stdin=PIPE,stdout=PIPE,text=True) as proc:
        audit(proc,cases(a.depth),a.csv)
        if a.centers:
            audit(proc,representatives(a.centers))
        if a.extra:
            audit(proc,context_tests())
            audit(proc,['1201211111211021','1201222122222021'])
        if a.large:
            audit(proc,['12012211221122111021'])
    for k in range(1,a.formal+1):
        counts = Counter(ratio(c)[0] for c in centers(k))
        print('Recurrence only',2*k,sum(counts.values()),{str(r):counts[r] for r in sorted(counts)})
