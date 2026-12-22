"""Three zero outputs. Input positions are one-based. See proof.md for tests."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from subprocess import check_output


def sign(x):
    return (x + 1) % 3 - 1


def word(k, i, j, h):
    if not 1 <= i < j < h <= 2*k:
        raise ValueError((k, i, j, h))
    return '1'*(i-1)+'2'+'1'*(j-i-1)+'0'+'1'*(h-j-1)+'0'+'1'*(2*k-h)+'2'


def H(n):
    return (2 if n % 2 else 4)*3**((n-1)//2)


def L(j):
    return (9, 21, 27)[j % 3]*9**(j//3)


def leading(row):
    # A signed lower bound with coefficient 0 denotes an unresolved jet.
    for a, t in enumerate(row):
        if t:
            return 2*a, sign(t)
    return 2*len(row), 0


def power(row, e):
    # Base 2^32 slots. Only e=2,3,5. Cube by substitution.
    if e == 3:
        return bytes(row[a//3] if a % 3 == 0 else 0 for a in range(len(row)))
    assert e in (2, 5) and len(row) <= 1_000_001
    def packed(x):
        return int.from_bytes(b''.join(bytes((a, 0, 0, 0)) for a in x), 'little')
    def reduced(v):
        b = (v % (1 << (32*len(row)))).to_bytes(4*len(row), 'little')
        return bytes(int.from_bytes(b[a:a+4], 'little') % 3 for a in range(0, len(b), 4))
    sq = reduced(packed(row)**2)
    return sq if e == 2 else reduced(packed(sq)*packed(power(row, 3)))


def diff(x, y, c=1):
    assert len(x) == len(y)
    return bytes((a-c*b) % 3 for a, b in zip(x, y))


class Uncertified(Exception):
    pass


def require(ok, msg):
    if not ok:
        raise Uncertified(msg)


@dataclass(frozen=True)
class Tail:
    k0: int        # first terminal position covered is 2*k0+1
    scale: F
    r: F           # low, residual (after removing c U^2), or high
    s: int
    c: int = 0
    tie: tuple | None = None

    def at(self, k):
        l = k-self.k0
        if l < 0:
            raise ValueError(k)
        if not l and self.tie:
            return self.tie
        r, s = self.r, self.s
        if r > 4:
            c = sign(self.c-l)
            if c:
                r, s = 4, c
            elif r >= 5:
                blocks = l//3
                if blocks and r == 5:
                    r, blocks = F(137, 27), blocks-1
                r = 5+(r-5)/9**blocks
        d = 3**(l+1)*self.scale*r
        assert int(d) == d and s in (-1, 1)
        return int(d), s


class Classifier:
    def __init__(self, centered):
        self.centered = centered

    @lru_cache(maxsize=32)
    def rows(self, w, cap):
        require(len(w) <= 23 and 2 <= cap <= 2_000_000, ('driver limit', w, cap))
        raw = check_output([self.centered, w or '-', str(cap)])
        assert len(raw) == 4*(1+cap//2)
        return tuple(bytes(a-48 for a in raw[j::4]) for j in range(3))

    def exact(self, k, i, j, h):
        w = word(k, i, j, h)
        cap = min(6*3**k, 2_000_000)
        while True:
            d, s = leading(self.rows(w, cap)[2])
            if s:
                return d, s
            require(cap < 2_000_000, ('unresolved terminal', w, cap))
            cap = min(2*cap, 2_000_000)

    def history(self, w, n, m, kind):
        # Minimum order needed at each old split, by all future comparisons.
        # w has length n-1. Unit signs are irrelevant for these lower bounds.
        zeros = {a for a, c in enumerate(w, 1) if c != '1'}
        bounds = {0: 1}
        for a in range(1, n):
            need = F(0)
            for l in range(7):
                for side in (0, 1):
                    if kind == 'low':
                        target = (7, 12)[side]
                    elif kind == 'middle':
                        target = (9, 15)[side]
                    elif side:
                        target = 18 if l else 21
                    elif l == 0 or (l == 1 and a == n-1):
                        target = 9
                    else:
                        target = 11
                    b = n+2*l+side-a
                    cost = 3**b if a in zeros else L(b-1)
                    need = max(need, m*target*3**l/cost)
            d = min(bounds[t]*(3**(a-t-1) if t in zeros else H(a-t))
                    for t in range(a))
            if d < need:
                cap = max(2, (int(need)+1)//2*2)
                d = leading(self.rows(w[:a-1], cap)[0])[0]
            require(d >= need, ('old split', a, d, need))
            bounds[a] = d
        for l in range(7):
            for side in (0, 1):
                target = {'low': (7, 12), 'middle': (9, 15),
                          'high': (11 if l else 9, 18 if l else 21)}[kind][side]
                require(L(n+2*l+side-1) >= target*m*3**l, 'direct cost')

    @lru_cache(maxsize=None)
    def certify(self, i, j, h):
        k0 = (h+1)//2+1
        n = 2*k0
        w = word(k0, i, j, h)[:-2]
        cap = (12 if h % 2 else 8)*3**(h//2)
        x = self.rows(w, cap)[0]
        y = self.rows(w+'1', cap)[0]
        dx, sx = leading(x)
        dy, sy = leading(y)
        m = min(F(dx, 2), F(dy, 3))
        require((dx == 2*m and sx) or (dy == 3*m and sy), 'short pair')
        if dy < 4*m:
            require(sy, 'short low')
            self.history(w, n, m, 'low')
            return Tail(k0, m, dy/m, sy)
        require(dx == 2*m and sx and cap >= 4*m, 'short anchor')
        c = sy if dy == 4*m else 0
        d, s = leading(diff(y, power(x, 2), c)) if c else (dy, sy)
        require(s and 4*m < d < 7*m, ('residual', d, s, m))
        r = d/m
        if r < 5:
            self.history(w, n, m, 'middle')
            return Tail(k0, m, r, s, c)
        require(c == 0 and sx == -1, 'high entry')
        self.history(w, n, m, 'high')
        p = self.rows(w[:-1], cap)[0]
        dp, sp = leading(p)
        if dp*9 < 11*m:
            require(dp == m and sp and leading(diff(x, power(p, 2), -1))[0] >= 3*m,
                    'old correction')
        if r == 5:
            require(dp == m and sp == s and cap*3 >= 17*m and
                    leading(diff(y, power(p, 5)))[0]*3 > 17*m, 'weight five')
        tie = None
        if r >= 6:
            tie = (int(18*m), 1 if r > 6 else -1)
            if r == 6 and s == -1:
                e, t = leading(diff(y, power(x, 3)))
                tie = (3*e, t) if e < 7*m and t else self.exact(k0, i, j, h)
        return Tail(k0, m, r, s, tie=tie)

    def predict(self, k, i, j, h):
        word(k, i, j, h)
        if k == (h+1)//2:
            return self.exact(k, i, j, h)
        return self.certify(i, j, h).at(k)
