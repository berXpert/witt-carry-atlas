"""Exact exponents and toy identities for the moving-class audit."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("assertions required")

Ymin, tau, mu = Q(1998,1000), Q(99,100), Q(81,10)
inv_v, inv_u = tau/12, 19*tau/20
assert 16+Q(1,2000) < Ymin*tau*mu
assert Ymin*inv_v > Q(16,100) and 2*inv_u == Q(1881,1000)
assert max(tau, (1+tau)/2)+tau/1000 < Q(996,1000)
assert max(2-Q(2,100), Q(2,100)+2*inv_u, 2-Q(16,100)) < Ymin
assert Q(2,10)<Ymin*tau and Q(1,10)<Q(16,100)
assert 17**4 < 100000 and Q(2,1000000)/Q(1,2000) == Q(4,1000)
print("exponents", Ymin*tau*mu, Ymin*inv_v, 2*inv_u)

# Finite check of the auxiliary squarefree factor and centered Selberg square.
def divisors(primes):
    return [prod(p for p,bit in zip(primes,bits) if bit)
            for bits in product((0,1),repeat=len(primes))]

def rate(p):
    roots = sum(1 for x in range(p) if
                ((27*x**8-18*x**4+24*x**2-1)*(243*x**8-648*x**6+54*x**4-1))%p==0)
    return Q(1+(p-1)*roots,p*p)

primes = [47,59,61,71,83]
D = divisors(primes)
P = 47*61
g = {p:rate(p) for p in primes}
def density(d):
    return prod(g[p] for p in primes if d%p==0)

def mass(d,ps):
    return prod(g[p] if d%p==0 else 1-g[p] for p in ps)

extra = [p for p in primes if P%p==0]
weights = {d:mass(d,extra) for d in divisors(extra)}
assert sum(weights.values())==1
# Deliberately nonuniform base multiset so both remainders need checking.
values = [1,59,59*71,83**2,71*83,1]
for q in D:
    u = prod(p for p in extra if q%p==0)
    v = q//u
    lhs = sum(w for a in values for d,w in weights.items() if (a*d)%q==0)
    assert lhs-density(q)*len(values) == density(u)*(sum(a%v==0 for a in values)-density(v)*len(values))

def h(d):
    return prod(g[p]/(1-g[p]) for p in primes if d%p==0)
def sign(d):
    return (-1)**sum(d%p==0 for p in primes)
for R in (60,100,3000,5000,10**10):
    active = [d for d in D if d<=R]
    G = sum(h(d) for d in active)
    coef = {e:sign(e)*sum(h(d) for d in active if d%e==0)/density(e)/G for e in active}
    assert coef[1]==1 and max(map(abs,coef.values()))<=1
    assert sum(mass(a,primes)*sum(coef[e] for e in active if a%e==0)**2 for a in D)==1/G
print("32 remainder identities and 5 Selberg square checks passed")
chapter = Path(__file__).resolve().parents[1]
out = subprocess.check_output([sys.executable,"-B",str(chapter/"family10/bound.py")])
assert out == (chapter/"family22/bounds.txt").read_bytes()
print(out.decode(),end="")
