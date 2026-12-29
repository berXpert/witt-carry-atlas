"""Rational slack audit independent of grid propagation, C14.192."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")

# level, maximum band product power, size, mu, V, h, lower cutoff,
# common rounded penalty upper bound from the two checked grids, cap
cases = [
    ("low", "1.992 .0044 16 8.035 11 .60 .18 3.488937 11"),
    ("narrow", "1.3445 .6524 15.348 11.42 8 .53 .168 3.761106 15"),
    ("narrow-rough", "1.3445 .6524 15.348 11.42 4.79 1.34 .28 6.982456 22"),
    ("original", "1.336 .660 16 11.98 4.77 1.30 .28 7.377679 23"),
]
area = 2-4*Q(".0005")
eps = Q(".0001")
print("family level-saving size-slack threshold-slack")
for name,values in cases:
    L,b,size,mu,V,h,z,J,R = map(Q,values.split())
    saving = (area-L-b-eps)/2-eps
    gap = R-(mu*V/(V-h)-1+J)
    assert saving >= Q(".0004") and L*mu>size and gap>0
    assert 0<L<2 and V>Q("4.27") and 0<h<V-1
    assert L/V>z and L*(V-h)/V<Q("1.89")
    print(name,saving,L*mu-size,gap)
    if name=="low":
        assert J<Q("3.49")
        w = L*(V-h)/V
        for power,excluded in [(8,8),(16,12)]:
            assert Q("3.49")+power/w<excluded
            print("gap below",excluded,excluded-Q("3.49")-power/w)
assert Q("1.89")+Q(".02")<2
assert 16-Q(".652")==Q("15.348")
