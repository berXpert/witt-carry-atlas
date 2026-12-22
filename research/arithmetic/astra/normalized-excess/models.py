"""Finite checks of both polynomial models in section 4, not word computations."""
from itertools import product
from math import gcd


def add(*terms):
    z = {}
    for sign, f in terms:
        for j, v in f.items():
            z[j] = (z.get(j, 0) + sign*v) % 3
    return {j:v for j,v in z.items() if v}


def mul(f, g, cap):
    z = {}
    for j, u in f.items():
        for k, v in g.items():
            if j+k <= cap:
                z[j+k] = (z.get(j+k, 0) + u*v) % 3
    return {j:v for j,v in z.items() if v}


def cube(f):
    return {3*j:v for j,v in f.items()}


def degree(f, modulus):
    return min(j for j in f if j % modulus)


def visit(a, b, x, y, k, gap, levels):
    # Use actual integer exponents in the fixed parameter S.
    assert degree(x, 3) == k*b+gap and all(j % 3 == 0 for j in y)
    assert 2*gap < k*(a-b) and min(x) == k*b and min(y) == k*a
    # All queries are strictly below relative weight H in the current scale.
    width = (3*k*(a-b)-1)//2
    x2 = mul(x, x, 2*k*b+width)
    x3 = cube(x)
    x4 = mul(x3, x, 3*k*b+width)
    y2 = mul(y, y, 3*k*b+width)
    yx2 = mul(y, x2, 3*k*b+width)
    count = 1
    for i in (-1,1):
        p = add((1,y),(-i,x2))
        q = add((1,x3),(i,x4))
        assert degree(q, 9) == 3*(k*b+gap)
        assert all(j % 9 == 0 or j > 3*(k*a+gap) for j in cube(p))
        if levels:
            yn = add((1,cube(y)),(-i,cube(x2)))
            for c in (-1,1):
                xn = add((1,x3),(-c,y2),(-i*c,yx2),(i-c,x4))
                count += visit(a,b,xn,yn,3*k,k*(a-b)+gap,levels-1)
    return count


def main():
    count = slopes = 0
    for b in range(1,25):
        for a in range(3*b//2+1,2*b):
            if a % 3 == 0 or gcd(a,b) > 1:
                continue
            slopes += 1
            # The second initialization also covers the first pair of case 1
            # through its first tracked term. Use the full polynomials in case 1.
            for i in (-1,1):
                count += visit(a,b,{3*b:1,2*a:-i},{3*a:1},3,2*a-3*b,2)
                for c in (-1,1):
                    x = add((1,{3*b:1}),(-c,{2*a:1}),
                            (-i*c,{a+2*b:1}),(i-c,{4*b:1}))
                    y = add((1,{3*a:1}),(-i,{6*b:1}))
                    count += visit(a,b,x,y,3,2*a-3*b,2)
    print("monomial models, positive initial signs, b <= 24, slopes", slopes,
          "stages", count, "single steps", 2*count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
