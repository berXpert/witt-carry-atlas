"""C14.195. Rational Richert margins, cleaned cells and marked-pair costs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("enable assertions")

L,V,h,mu,J = map(Q, ("1.63","9",".70","9.60","3.40"))
band = list(map(Q,(".0004",".0006",".0008",".0010",".1801",".1802")))
b = sum(band)
z,w = L/V,L*(V-h)/V
assert Q(52,81)*Q(2,3)==Q(104,243)
assert b==Q(".3631") and L+b+Q(".0001")<Q("1.998")
assert L*mu>Q("15.64") and band[-1]<z<w<Q("1.89")
assert Q("1.89")+Q(".02")<2 and Q("7.82")>8-Q(".1801")
assert mu*V/(V-h)-1+J<13
print("level slack, size slack, z and w powers",Q("1.998")-L-b,L*mu-Q("15.64"),z,w)

# J is the chosen Richert cutoff. The integral comparison J_* < J is C14.196.
def bound(size, doubles):
    return J + (size - 4*doubles)/w + 2*doubles

side = [int(bound(Q("7.82"),i)) for i in range(2)]
whole = [int(bound(Q("15.64"),i)) for i in range(3)]
assert side==[8,7] and whole==[13,13,12]
assert 8-Q(".0005")-b>6
print("side caps",*side,"product caps",*whole)

# Model log sizes. Window exponents .0001 per side, prescribed bands at
# midpoints and middle doubles of exponent 2.01. Only inequalities are tested.
sizes = [8-sum(map(Q,t)) for t in ((".0001",".0003",".0005",".18005"),
                                   (".0001",".0007",".0009",".18015"))]

def min_cost(m,d,S):
    t = m-2*d
    average = (S-2*d*Q("2.01"))/t
    assert average>z
    return t*max(0,1-average/w)

counts = Counter()
inside = Counter()
outside = Counter()
worst = Q(0)
for a,b,d,e in product(range(1,10),range(1,10),range(2),range(2)):
    if a<=2*d or b<=2*e:
        continue
    if a>side[d] or b>side[e] or a+b>whole[d+e]:
        continue
    r = 2+a+b-d-e
    assert 4<=r<=15 and (-1)**r==(-1)**(a+b)*(-1)**(d+e)
    assert (r==4)==(a==b==1 and d==e==0)
    cost = min_cost(a,d,sizes[0])+min_cost(b,e,sizes[1])
    worst = max(worst,cost)
    assert cost<J
    counts[d,e]+=1
    capped = a+b<=9 and max(a,b)<=6
    assert capped or r>=9
    (inside if capped else outside)[r]+=1
    even = 1+(-1)**r
    assert even*(6-r)<=4*(r==4)
    assert even*(6-r)*(14-r)<=40*(r==4)
    assert even*prod(i-r for i in range(6,15,2))==7680*(r==4)

assert counts==Counter({(0,0):58,(0,1):37,(1,0):37,(1,1):22})
assert sum(inside.values())==76 and sum(outside.values())==78
print("cells by d,e",*[counts[x] for x in product(range(2),repeat=2)])
print("r",*range(4,16))
print("inside",*[inside[r] for r in range(4,16)])
print("outside",*[outside[r] for r in range(4,16)])
print("largest model cost",worst)
