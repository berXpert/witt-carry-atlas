"""Three-zero position formulas. Some classes need a single centered prefix."""
from fractions import Fraction as F
from classify import Tail, sign


def position(i, j, h):
    """Return initial (order, sign) and Tail, or None outside the two even tables."""
    if not 1 <= i < j < h:
        raise ValueError((i,j,h))
    if h % 2:
        return None
    u, v = i//2, j//2
    gap = v-u
    active = u % 3 != 2
    lam = F(5,3)+F(3**((u+1)//3), 3**u) if u >= 5 and not active else F(2)
    q = 3**v
    k0 = h//2+1
    if j == h-1:
        m, s = F(4*q, 3), -1
        if i % 2 == 0:
            if gap == 0:
                if active:
                    s = sign(u+1)
                else:
                    m = lam*q
            elif active and (1-gap) % 3:
                m, s = F(16*q, 9), sign(1-gap)
            else:
                m = 2*q
        return (int(4*m), -1), Tail(k0, m, F(5), s)
    if j % 2:
        return None

    values = seed(i,j)
    if values is None:
        return None
    a, r, s = values
    l = (h-j-2)//2
    b, phase = divmod(l, 3)
    m = 2*a*q*3**l
    if b and r == 5:
        r = 5+F(2,27*9**(b-1))
    elif b and r > 5:
        r = 5+(r-5)/9**b

    if not phase:
        z, c, first, t = F(6), 1, F(6), -1
    elif phase == 1:
        z, c = F(6), -1
        if not b and r == 5:
            first, t = F(41,6), -1
        elif not b and r > 5:
            first, t = F(13,2), 1
        else:
            first, t = 4+r/2, s
    else:
        first, t = F(6), 1
        if r < 5:
            z, c = 4+r/2, s
        elif not b:
            z, c = F(13,2), -1
        else:
            z, c = 4+(30+3*r)/18, -s
    assert int(m) == m and int(3*first*m) == 3*first*m
    return (int(4*m), -1), Tail(k0, m, z, c, tie=(int(3*first*m), t))

def seed(i, j):
    u, v = i//2, j//2
    gap = v-u
    active = u % 3 != 2
    lam = F(5,3)+F(3**((u+1)//3), 3**u) if u >= 5 and not active else F(2)
    if i % 2:
        if j == i+1:
            a, r, s = F(2,3), F(5), -1
        elif (j-i-1)//2 % 3 == 1:
            return None
        else:
            a, r, s = F(8,9), F(9,2), -1
    elif active:
        beta = sign(2-gap)
        a = F(8,9)
        r = F(25,4) if beta == -1 else F(6)
        s = 1 if beta == 1 else -1
    else:
        a = 2*lam/3 if u != 2 or gap % 3 else F(38,27)
        r, s = 6/a, -1

    return a, r, s


def odd(i, j, h, prefix=None):
    """All odd h. For the early adjacent case supply (order bound, sign)
    of g_(j+1) through 2*3^(j//2), with sign zero if beyond this precision.
    Return (shortest order, sign), then a Tail for all longer endings.
    Low scales here may differ from the canonical certificate.
    """
    if not 1 <= i < j < h or h % 2 != 1:
        raise ValueError((i,j,h))
    k0 = (h+1)//2+1
    def uniform(d, s=-1):
        # d is the order of g_(h+2)
        assert d == int(d)
        return (int(3*d), s), Tail(k0, F(d), F(3), s)

    if j % 2:
        initial = position(i,j,j+1)[1].scale
        return uniform(4*initial*3**((h-j-2)//2))
    early = i%2 and ((j-i-1)//2)%3 == 1
    q = 3**(j//2)
    if h == j+1:
        if early:
            if prefix is None:
                raise ValueError('need prefix through degree 2Q')
            d, c = prefix
            if d <= 2*q and not c:
                raise ValueError('short prefix')
            return uniform(min(2*d,4*q), 1 if d == 2*q else -1)
        return uniform(position(i,j,j+2)[1].scale)
    l = (h-j-3)//2
    if early:
        return uniform(8*q*3**l)
    m, r, s = seed(i,j)
    N = m*q*3**l
    if l % 3:
        return uniform(8*N)
    if l and r == 5:
        r = 5+F(2,27*9**(l//3-1))
    elif l and r > 5:
        r = 5+(r-5)/9**(l//3)
    if r < 6:
        return uniform(2*r*N)
    beta = sign(2-(j-i)//2)
    if beta == 1:
        return (int(75*N/2), -1), Tail(k0, 9*N, F(25,6), -1, -1)
    return (int(36*N), -1), Tail(k0, 9*N, F(49,12), -1 if beta == 0 else 1, 1)


def separated(i,j,h,prefix):
    """Remaining even h. prefix is the signed leading term of g_h through B."""
    B = cutoff(i,j,h)
    d, c = prefix
    if d <= B and not c:
        raise ValueError('short prefix')
    k0 = h//2+1
    p = min(d, B)
    base = min(4*p,3*B), 1 if 4*p == 3*B else -1
    if 4*p == 3*B:
        assert j%2 and (h-j-3)%6 == 0
        b = (h-j-3)//6
        if not b:
            r, s = F(38,9), 1
        else:
            v = 0
            while b % 3 == 0:
                v += 1
                b //= 3
            r, s = 4+(1-F(1,3**(3**v)))/9, sign(b)
        return base, Tail(k0,F(p),r,s,-1)
    r = F(3*B,p)
    assert 3 <= r < 6 and r != 5
    return base, Tail(k0,F(p),r,-1)


def cutoff(i,j,h):
    if j%2:
        d = position(i,j,j+1)[1].scale
        return int(2*d*3**((h-j-1)//2))
    assert seed(i,j) is None
    return 4*3**(h//2-1)


def classify(i,j,h,driver=None):
    """Complete position reduction. The optional driver is a Classifier instance."""
    if not 1 <= i < j < h:
        raise ValueError((i,j,h))
    def prefix(end,cap):
        from classify import leading
        if driver is None:
            raise ValueError(f'need a centered driver through degree {cap}')
        w = '1'*(i-1)+'2'+'1'*(j-i-1)+'0'+'1'*(end-j)
        return leading(driver.rows(w,cap)[0])
    if h%2:
        early = i%2 and j%2 == 0 and (j-i)%6 == 3
        data = prefix(j,2*3**(j//2)) if early and h == j+1 else None
        return odd(i,j,h,data)
    result = position(i,j,h)
    if result is not None:
        return result
    B = cutoff(i,j,h)
    if j % 2 and (h-j-3) % 6 == 0 and position(i,j,j+1)[1].scale == F(16*3**(j//2),9):
        # The old pair is at weight 9/2 with negative sign.
        return separated(i,j,h,(3*B//4,-1))
    return separated(i,j,h,prefix(h-1,B))
