# Why the last internal flag rank rises from one to two

Use the [direct cancellation flag](../origin/cost.md) and put the
last ternary digit opposite the preceding digits. Each row has the
three flag values for final digits 0, 1 and 2. Here is the distribution.

| Length | 000 | 011 | 010 | 001 | Rank |
|---:|---:|---:|---:|---:|---:|
| 6 | 146 | 97 | 0 | 0 | 1 |
| 7 | 370 | 355 | 2 | 2 | 2 |
| 11 | 31,262 | 27,407 | 190 | 190 | 2 |
| 12 | 98,286 | 78,169 | 346 | 346 | 2 |

Through length twelve the flag first needs a nontrivial wire here
at seven digits. Exactly one bit of wire cost per unit length
suffices from then through twelve, even though the digit is ternary.

## Arithmetic of the two new rows

Apply the [growth transitions](../../../exploration/growth.md) on
paths before a first exceptional zero, including the tested zero
extension. Such a zero gives no tie. At a unit-ending prefix with
orders x,h either sign gives a tie precisely when $2h=3x$.
Thus only a prefix ending in zero can split the two signs.

For that prefix write $z=v0$, $x=d(z)$ and $h=e(v)$. A unit
extension has first order $2x$ and second response
$C(z)+bA(z)^4+O(t^{5x})$. If $3h<4x$ the cube of $B(v)$
dominates. If $3h>4x$ the fourth power dominates. Equality gives
one cancellation at this degree, so only the other sign gives a tie.
Indeed when v ends in a unit, $C(z)$ agrees with $B(v)^3$
below $9Q(v)/2$. For unequal orders $x=\min(d(v),h)\le Q(v)$,
so this comparison extends past $4x$. For equal orders only agreement through $3h$
is needed and $Q(v)=h$. When v ends in zero or is empty the
agreement through $6x$ follows from the zero-to-zero bound.
Thus precisely **$3e(v)=4d(v0)$** creates a new row.

For example take v = 12011 with orders (18,24), so that
$d(120110)=18$ and $3\cdot24=4\cdot18$. The two last signs
now have different flag values. The [replay](last.py) tests the
row criterion independently against each actual signed order
through length twelve. [Output](last.txt) includes the first split
prefix. The all-length upper bound remains conditional on control
of exceptional zeros.
