"""Check the sign, inclusive error terms, and every shift of the difference."""
from csv import DictReader
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys

from census import lead, trits
from prefixes import specs


def read_checked(table, root, driver):
    """Verify archived bytes, then replace the smaller origin rows by fresh replays."""
    origin = {}
    total = replayed = 0
    with table.open() as stream:
        for item in DictReader(stream, delimiter='\t'):
            a, b, c, n = (int(item[k]) for k in ('a','b','center','inclusive_cap'))
            m, h = (a+b-2)//6, (a+1)//6
            assert (a,b) == (6*h-1,6*(m-h)+3) and c in (0,1)
            w = '1'*a+'2'+'1'*b+'2'
            data = (root/f'{a}-{b}-{c}').read_bytes()
            assert w == item['word'] and len(data) == n+1 and not data.strip(b'012')
            assert sha256(data).hexdigest() == item['sha256']
            q = 3**(3*m+1)
            assert n == 16*q//3
            total += len(data)
            if c:
                assert lead(data) == (n,1)
                continue
            if m <= 3:
                fresh = trits(driver,w,0,n)
                assert data == fresh
                replayed += len(data)
                data = fresh
            assert lead(data) == (5*q+2*3**m,-1)
            origin[m,h] = data[5*q:]
    assert len(origin) == 10 and total == 69961556
    print('Authenticated trits', total, 'freshly recomputed at zero',replayed)
    return origin


def unit_correction(row, scale):
    """P = -1 + p. Return p through relative shift scale."""
    assert len(row) >= scale+1 and row[0] == 50
    p = {i:row[i]-48 for i in range(1,scale+1) if row[i] != 48}
    assert all(k >= 2*scale//3 for k in p)
    return p


def correction_product(t, p, gamma, r):
    out = [0]*(gamma*r+1)
    for shift,x in p.items():
        for k in range((gamma*r-shift)//gamma+1):
            out[shift+k*gamma] += x*(t[k]-48)
    return out


def check_step(t, p, gamma, r, actual, error):
    # (-1+p)^5 = -1-p at this precision. Use the full input, including constant.
    predicted = correction_product(t,p,gamma,r)
    for i,x in enumerate(t):
        predicted[i*gamma] += x-48
        if 3*i <= r:
            predicted[3*i*gamma] -= x-48
    # predicted is the negative of the normalized expression
    predicted[-1] -= error
    assert bytes(48+(-x)%3 for x in predicted) == actual


def inspect(h, source, direct_d):
    r = 3**(3*h-1)
    def get(key, start):
        data = (source/f'{h}-{key}').read_bytes()
        assert len(data) == specs(h)[key][1]+1 and not data.strip(b'012')
        assert data[:start] == b'0'*start
        return data[start:]
    p = unit_correction(get('P',2*r),r)
    t = get('T',5*r)
    qq = get('Q',6*r)
    u = unit_correction(qq,3*r)
    assert p.get(2*r//3,0) == h%3 and u.get(2*r,0) == (h-1)%3
    # Q = P^3 - t^(2r) P^4 through 3r, with P=-1+p.
    expected = {3*k:x for k,x in p.items()}
    expected[2*r] = (expected.get(2*r,0)-1)%3
    for k,x in p.items():
        # At H=2 both contributions reach degree 648.
        expected[2*r+k] = (expected.get(2*r+k,0)+x)%3
    assert u == {k:x for k,x in expected.items() if x}
    if h == 1:
        assert t[:4] == b'2011'
    else:
        d = 3**(h-1)
        assert t[:3*d+1] == b'0'*(2*d)+b'1'+b'0'*(d-1)+b'1'
    c = t[0]-48
    error = (c*c-1)%3
    check_step(t,p,1,r,get('S',15*r),error)
    check_step(t,u,3,r,direct_d,-error)

    # [t^(18r)](E_(j+1)^+ + O_(j+1)^2 - R^3)
    old = get('V',12*r)
    square = sum((x-48)*(y-48) for x,y in zip(qq,reversed(qq)))
    assert (old[-1]-t[r]+square)%3 == 2

    # -P^16 T^3 = (-1+p) T^3 through r.
    profile = correction_product(t,p,3,r//3)
    for i in range(r//3+1):
        profile[3*i] -= t[i]-48
    profile[-1] += 1-c*c
    print('fork',h,'r',r,'K',p.get(2*r//3,0),u.get(2*r,0),
          'local S D errors',error,(-error)%3,'endpoint',profile[-1]%3,flush=True)
    return [(2*r+i,x%3) for i,x in enumerate(profile) if x%3]


def main(driver, table, root, source):
    rows = read_checked(table,root,driver)
    pieces = {h:inspect(h,source,rows[h,h]) for h in range(1,5)}
    count = total = 0
    for m in range(2,5):
        L = 3**m
        for h,j in combinations(range(1,m+1),2):
            G, r = 3**(m-h+1), 3**(3*h-1)
            cap = G*r
            a, b = rows[m,h],rows[m,j]
            assert cap < len(a) == len(b)
            diff = [(i,(b[i]-a[i])%3) for i in range(cap+1) if b[i] != a[i]]
            assert diff == [(k*(G//3),x) for k,x in pieces[h]]
            offset = 2*3**(m+2*h-1)
            assert diff[:2] == ([(6*L,1),(8*L,1)] if h == 1 else
                                [(offset+2*L,2),(offset+3*L,2)])
            print('M H J',m,h,j,'cap',cap,'hits',len(diff),'first two',diff[:2])
            total += cap+1
            count += 1
    print('Profiles',count,'shifts including endpoints',total)


if __name__ == '__main__':
    main(sys.argv[1],*map(Path,sys.argv[2:]))
