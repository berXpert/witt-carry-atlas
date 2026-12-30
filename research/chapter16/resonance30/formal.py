"""Two formal jets which defeat a universal raw order bound on free inputs."""
N = 48


class Jet:
    def __init__(self, coeffs):
        if isinstance(coeffs, int):
            coeffs = [coeffs]
        self.v = [v % 3 for v in coeffs[:N]] + [0] * max(N-len(coeffs), 0)

    def __add__(self, b):
        if isinstance(b, int):
            b = Jet(b)
        return Jet([x+y for x, y in zip(self.v, b.v)])

    __radd__ = __add__

    def __mul__(self, b):
        if isinstance(b, int):
            return Jet([b*x for x in self.v])
        v = [0]*N
        for i, x in enumerate(self.v):
            if x:
                for j in range(N-i):
                    v[i+j] += x*b.v[j]
        return Jet(v)

    __rmul__ = __mul__

    def __pow__(self, k):
        y = Jet(1)
        for _ in range(k):
            y = y*self
        return y

    def order(self):
        return next((j for j, x in enumerate(self.v) if x), N)


def probe(m, a, b, c, M, u):
    tau = (a+c) % 3
    B = (tau+u)*M**2
    X = B+(-a)*M**2
    J = X+(-c)*M**2
    assert M.order() == m and X.order() == 2*m and X.v[2*m] == c%3
    S = M**3+a*M**4+M**5+(-b)*X**2
    E = X**3+b*X**4+(-c)*S**2
    assert S.order() == 3*m and E.order() >= 9*m
    print('formal m', m, 'j', J.order(), 'E vanishes below', 9*m)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    t = Jet([0, 1])
    # 7/3. Solve the normalized equation one coefficient at a time.
    a, b, c = 1, -1, 1
    M = Jet(0)
    D = a+(-b)*(c+t)**2
    for k in range(3, 9):
        L = M*D+M**2
        P = t**3+c*L+(-c)*L**2+b*M**2*(c+t)**4
        # c*D has constant -1.
        M += P.v[k]*t**k
    probe(3, a, b, c, M, t)
    # 5/2. Use the branch y = 1, sigma = 1.
    probe(2, -1, -1, -1, t**2, t+t**3)
