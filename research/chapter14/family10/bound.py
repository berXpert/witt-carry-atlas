"""Outward integer bounds for the dimension-two DHR threshold."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def ceildiv(a, b):
    return -(-a // b)


# H_n - log n - 1/n < gamma < H_n - log n.
# log 10 = 2 atanh(9/11), with a geometric bound on the tail.
x = Q(9, 11)
log10 = 2 * sum(x**i / i for i in range(1, 101, 2))
tail = 2 * x**101 / (101 * (1 - x*x))
H = sum(Q(1, i) for i in range(1, 10001))
assert Q(5771, 10000) < H - 4*(log10+tail) - Q(1, 10000)
assert H - 4*log10 < Q(5773, 10000)


def exp20(t):
    return sum(t**i / factorial(i) for i in range(21))


assert Q(2536, 100) < 8*exp20(Q(11542, 10000))
assert 8*(exp20(Q(11546, 10000)) + 2*Q(2**21, factorial(21))) < Q(2539, 100)

# Grid spacing 1/n, value unit 1/P. Bounds for sigma conditional
# on being in the initial F = 1/sigma range.
n, P = 1000, 10**14
lo = [P*100*i*i // (2539*n*n) for i in range(2*n+1)]
hi = [ceildiv(P*100*i*i, 2536*n*n) for i in range(2*n+1)]
for i in range(2*n, 11*n):
    lo.append(lo[i] + (lo[i]-hi[i+1-2*n])*(2*i+1)//(i*i))
    hi.append(hi[i] + ceildiv((hi[i]-lo[i-2*n])*(2*i+1), i*i))

# t^2 F(t) >= 29 from t=4 on. F(t) <= 1+16/t^2 from
# t=4 to alpha, then propagate by (t^2 F)' <= 2t.
assert 29*hi[4*n] < 16*P
for i in range(4*n, 11*n):
    assert lo[i]*((i+1)**2 + 16*n*n) >= P*(i+1)**2

# f(12) from below. On each grid cell combine left t and
# a lower bound for F(t-1) using its right endpoint.
lower = 0
for i in range(43*n//10, 12*n):
    j = i+1-n
    fmin = P*P//hi[j] if j <= 4*n else max(P, 29*n*n*P//(j*j))
    lower += 2*i*fmin
f = Q(lower, (12*n)**2 * P)

# F(t) decreasing, kernel increasing. Use opposite endpoints.
upper = 0
for i in range(3*n//5, 11*n):
    fmax = ceildiv(P*P, lo[i]) if i < 4*n else P+ceildiv(16*n*n*P, i*i)
    # 1/(12-(i+1)/n) - 1/(12-3/5)
    upper += ceildiv(fmax*(5*(i+1)-3*n), 57*(12*n-i-1))
integral = Q(upper, n*P)
threshold = Q(81, 10)*Q(20, 19) - 1 + 2*integral/f
assert f > Q(957,1000) and integral < Q(2044,1000)
assert threshold < Q(11794,1000)
for name, value in [('f lower', f), ('integral upper', integral), ('threshold upper', threshold)]:
    print(name, float(value))
