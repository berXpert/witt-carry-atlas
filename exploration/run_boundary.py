"""Check the signed 9/8 rule and the polynomial comparison below 7W/6."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ternary' / 'pairs'))
from ghost import responses

def H(n):
    return 2 * 3**(n//2) if n%2 else 4 * 3**(n//2-1) if n else 1

def mu(r):
    b = int(r[0])
    return (-b if len(r)%2 else b - sum(map(int,r[1::2]))) % 3

def paired(left,right):
    return (left.end()+1 == right.start() and
            len(left[0])%2 == len(right[0])%2 == 0)

def classify(rs):
    """Closed test for 8d=9W. Also distinguish the two ways to miss it."""
    zeros = [i for i,r in enumerate(rs) if not mu(r[0])]
    if not zeros:
        return 'weight'
    i = zeros[0]
    left = i > 0 and paired(rs[i-1],rs[i])
    right = i+1 < len(rs) and paired(rs[i],rs[i+1])
    if len(zeros) > 1:
        return 'double' if zeros == [i,i+1] and right else 'higher'
    if left and right:
        return 'opposed' if mu(rs[i+1][0]) == int(rs[i][0][0]) else 'reinforced'
    return 'single' if left or right else 'higher'

def fold(rs):
    weight,c,e = 1,2,0
    before = None
    for i,r in enumerate(rs):
        z = 0
        if i and paired(rs[i-1],r):
            z = -int(rs[i-1][0][0])*before**2
        m = mu(r[0])
        weight *= H(len(r[0]))
        before,c,e = c, m*c*c%3, (m*e*e+z)%3 if m*c == 0 else 0
    return weight,c,e

def check_order(word,d,rs,stats,lc=None):
    weight,c,e = fold(rs)
    label = classify(rs)
    assert bool(e) == (label in ('single','double','reinforced')), word
    assert d >= weight and (d==weight) == bool(c), (word,d,weight,c)
    assert c or 8*d >= 9*weight, (word,d,weight)
    assert (8*d==9*weight) == bool(e), (word,d,weight,e)
    if lc is not None and (c or e):
        assert lc == (c or e), (word,d,lc,c,e)
    if not (c or e) and 6*d < 7*weight:
        assert label == 'opposed', word
        stats['inside open interval'] += 1
    stats[label] += 1

def power(a,n,cap):
    # In characteristic three, raise to 2 or 4 and then apply Frobenius.
    q = 1
    while n%3 == 0:
        n //= 3
        q *= 3
    assert n in (2,4)
    row = a[:cap//q+1]
    while n > 1:
        result = [0]*len(row)
        terms = [(i,x) for i,x in enumerate(row) if x]
        for i,x in terms:
            for j,y in terms:
                if i+j >= len(row):
                    break
                result[i+j] = (result[i+j]+x*y)%3
        row = result
        n //= 2
    out = [0]*(cap+1)
    out[::q] = row
    return out

def check_window(w,stats):
    rs = list(re.finditer('[12]+',w))
    weight,_,_ = fold(rs)
    cap = (7*weight-1)//6
    rows = list(responses(w,cap))[:len(w)+1]
    actual = rows[-1]
    if not rs:
        expected = rows[0]
    else:
        r = rs[-1]
        expected = [(x*mu(r[0]))%3 for x in power(rows[r.start()],H(len(r[0])),cap)]
        if len(rs)>1 and paired(rs[-2],r):
            s = rs[-2]
            crossing = power(rows[s.start()],H(r.end()-s.start()),cap)
            expected = [(x-int(s[0][0])*y)%3 for x,y in zip(expected,crossing)]
    assert actual == expected, (w,weight,cap)
    # cap+1 here is only a lower bound if the whole window is zero.
    d = next((i for i,x in enumerate(actual) if x),cap+1)
    check_order(w,d,rs,stats,actual[d] if d<=cap else None)

def stream(path,depth):
    stats = Counter()
    count = 0
    overlap = Counter()
    last_word = None
    with open(path) as data:
        for line in data:
            word,d,coeffs = line.split()
            word = '' if word == '-' else word
            assert len(word)<=depth and re.fullmatch('[012]*',word)
            assert last_word is None or last_word < word, word
            last_word = word
            assert 0<int(d)<=3**(len(coeffs)-1), word
            rs = list(re.finditer('[12]+',word))
            check_order(word,int(d),rs,stats)
            if classify(rs) == 'opposed':
                check_window(word,overlap)
            count += 1
    assert count == (3**(depth+1)-1)//2
    print('Order stream',count,stats)
    print('Recomputed opposed windows',overlap)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--window-depth',type=int,default=6)
    parser.add_argument('--stream',type=Path)
    parser.add_argument('--stream-depth',type=int,default=12)
    args = parser.parse_args()
    if args.stream:
        stream(args.stream,args.stream_depth)
    counts = Counter()
    for length in range(args.window_depth+1):
        for digits in product('012',repeat=length):
            check_window(''.join(digits),counts)
    print('Polynomial windows',(3**(args.window_depth+1)-1)//2,counts)
