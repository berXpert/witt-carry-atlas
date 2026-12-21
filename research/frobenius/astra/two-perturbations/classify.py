"""Predict the first term of (B-A^3)(1+s) after two substitutions."""
from fractions import Fraction as F
from itertools import combinations, product


def signed(c):
    return (c+1) % 3 - 1


def single_zero(k, h, before, initial, even_sum):
    """One zero output at h. All parameters are residues or integer lifts."""
    q = 3**k
    if h % 2:
        return 4*q, -initial
    c = signed(before**2 * (initial-even_sum))
    return (16*q//3, c) if c else (6*q, -1)


def single(k, h, digit):
    """Single input change. Positions start at 1."""
    if digit == '0':
        return 6*3**k, -1
    return single_zero(k, h, h//2+1, -1 if h == 2*k else 1, k-h//2)


def double_zero(k, i, j):
    """Output zeros at i,j, corresponding to input changes 2 then 0."""
    q = 3**k
    u, v = i//2, j//2
    l = v-u
    active = u % 3 != 2
    lam = F(5, 3) + F(3**((u+1)//3), 3**u) if u >= 5 and not active else F(2)
    if j % 2:
        if i % 2:
            return 8*q//3, -1
        if not l:
            return (8*q//3 if active else 2*q*lam), -1
        return (32*q//9 if active and (1-l) % 3 else 4*q), -1

    t = k-v
    if i % 2:
        if j == i+1:
            m, r, c = F(2, 3), F(5), -1
        elif (1-(j-i-1)//2) % 3 == 0:
            return 4*q, -1
        else:
            m, r, c = F(8, 9), F(9, 2), -1
    elif active:
        m = F(8, 9)
        beta = signed(2-l)
        if t == 1:
            return (16*q//3, -beta) if beta else (50*q//9, -1)
        r = F(25, 4) if beta == -1 else F(6)
        c = 1 if beta == 1 else -1
    else:
        if u == 2:
            m = F(4, 3) if l % 3 else F(38, 27)
        else:
            m = 2*lam/3
        r, c = 6/m, -1

    if t == 0:
        return 4*m*q, -1
    if (t-1) % 3:
        return 4*m*q, signed(1-t)
    blocks = (t-1)//3
    if blocks and r == 5:
        r = F(137, 27)
        blocks -= 1
    if r > 5:
        r = 5+(r-5)/9**blocks
    return r*m*q, c


def predict(k, i, j, changes):
    if not (1 <= i < j <= 2*k and changes in ('00','02','20','22')):
        raise ValueError((k, i, j, changes))
    if changes == '02':
        return 6*3**k, -1
    if changes == '00':
        return single_zero(k, j, 1+2*(i//2)-j//2, -1 if j == 2*k else 1, k-j//2)
    if changes == '22':
        return single_zero(k, i, 1+i//2, -1 if j == i+1 else 1,
                           k-i//2-2*(j % 2 == 0))
    order, sign = double_zero(k, i, j)
    assert int(order) == order
    return int(order), sign


def cases(k):
    for i, j in combinations(range(1, 2*k+1), 2):
        for a, b in product('02', repeat=2):
            word = '1'*(i-1)+a+'1'*(j-i-1)+b+'1'*(2*k-j)+'2'
            yield word, i, j, a+b
