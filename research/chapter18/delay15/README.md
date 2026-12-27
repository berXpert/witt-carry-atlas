# Propagation of the delayed unit response

Base `b4810d5ca3b3c35392f92867cccf99505c653878` · [Prediction](prediction.md) · [Delay checks](expected.txt) · [Final-word checks](endpoint.txt)

**The two sharp examples extend indefinitely.** Start with
`2111e21`, where e is either unit, and append r pairs alternating
22, 11, beginning with 22. Append 212 for even r or 121 for odd r.
The first response has order $8d+1$ and leading coefficient $-1$,
where $d=54\cdot3^r$. The new scalar correction at $6d$ cancels
from the comparison. The correction at $9d$ is essential.

For digit recovery append one arbitrary unit j, then four copies
of a unit k. At $m=81\cdot3^r$ the first noncube degree of the
final discrepancy is
$$
 N_r=418m/3+4.
$$
Changing only the last digit to $-k$ makes the discrepancy a cube
through that degree, with the same trigger k. Thus trigger and
[discrepancy class](../cohomology/README.md) alone require an
inclusive endpoint at least $N_r$ for any family containing both
words. Equality as a sufficient endpoint for entire initial-zero
families is known here only at [r = 0](../scale12/README.md)
and [r = 1](../scale13/README.md).

| r | d | Delay order | Two offsets | Lower bound |
|---:|---:|---:|---|---:|
| 0 | 54 | 433 | 271 + 327 | 11290 |
| 1 | 162 | 1297 | 811 + 975 | 33862 |
| 2 | 486 | 3889 | 2431 + 2919 | 101578 |
| 3 | 1458 | 11665 | 7291 + 8751 | 304726 |

At r = 2 the original words `2111121221121211111` and
`2111121221121211112` give trigger 1 and classes
$2t^{101578}$ and zero through 101578 by direct integer ghosts.

## When does the delay propagate?

More generally let P consist of any initial zeros and an odd
number $n\ge7$ of units, ending at a tie with orders $(d,2d)$,
$d=2\cdot3^{(n-1)/2}$. Write $\sigma$ for its second leading sign.
Use signs as digits, with $-1$ represented by 2. Define
$$
 D(P)=P\,(-\sigma)\,\sigma\,(-\sigma),\qquad
 P'=P\,(-\sigma)\,(-\sigma).
$$
The prefix $P'$ has orders $(3d,6d)$ and second sign $-\sigma$.
If the first response at $D(P)$ has order l and coefficient c,
the first response at $D(P')$ obeys

| Input | Output order | Output coefficient |
|---|---|---|
| $l<8d$ | $3l$ | c |
| $l=8d$ | $24d$ | $-c$ |
| $l=8d+1$ | $24d+1$ | c |
| $l>8d+1$ | $>24d+1$ | unresolved |

In particular the $+1$ delay propagates in both directions along
this specified transition. The [short seed calculation](../cost14/README.md)
supplies $l=433,c=-1$ for both starts from the responses at
`211` through 12 and 18, using the preceding orders and signs.
No later seed data are required for the induction.

## Uniform auxiliary window

Use $A_i,B_i,C_i$ for the first, second and auxiliary responses
after i units, counting the initial zeros separately. For any such
unit path the [pair induction](../support/README.md) gives
$\operatorname{ord}A_n=d$, $\operatorname{ord}B_n\ge2d$ and
first sign constant on odd indices. Even indices immediately after
an odd index have first order at least twice that odd order and
second order three times the odd order. Then
$$
 C_n=A_n^3+A_{n-3}^{27}+O(20d/3),\qquad
 C_{n+1}=A_{n+1}^3+A_{n-2}^{27}+O(10d).
$$
Here $O(a)$ denotes terms of absolute order at least a.

For the [rational ghost comparison](../../chapter16/transfer/README.md#notation-and-precision)
the preceding orders at backward positions 0,1,2 are bounded
below by $(2d/3,d/3,2d/9)$ and $(d,2d/3,d/3)$ respectively.
In the two strict windows this requires powers at most 9,19,29.
The [scalar check](../cost14/check.py) shows that the only costs
modulo $3\mathbf Z_{(3)}$ are $-T^9/3$ at position zero and
$-T^{27}$ at position two, for either digit and corresponding
input T. The next two bounds are at least
$81d/9,189\cdot2d/27$ in the first case and
$81\cdot2d/9,189d/9$ in the second. On each parity the minimum
order falls by a factor of three every two steps while the
[unit multiplier](../../../lean/WittCarryAtlas/Ternary/ScalarTripling.lean)
grows by at least three. At the seed digit the preceding order one
still exceeds the continued lower bound. Earlier zeros have
multiplier $3^{j+1}$ at position j, and the empty-root bound
takes the smaller of this and the unit multiplier, both sufficient.

The position-zero cost enters with a minus sign in the ghost
difference. Its contribution cancels the divided third power of
the second response. For the respective order bounds $r=2d/3,d$,
[Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
gives agreement with $T^3$ below $4r$. Indeed the preceding
second orders are d and at least $2d$, and the scales P in the
lemma are $2d,3d$. Choose agreeing lifts there. Cubing and dividing
by three preserves agreement below $10r$ modulo
$3\mathbf Z_{(3)}$ by the binomial expansion. The divided ninth
power of the first response lies outside either window. This leaves
the stated position-two term.

## The weighted comparison with both corrections retained

Multiply responses and subsequent digits by $\sigma$ just once
for the following calculation. The [unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
are equivariant under simultaneous sign reversal. Let
$x=\sigma A_n$, $y=\sigma B_n$, $f=y-x^2$, and
$\lambda=\operatorname{lc}x$. Sparse support gives
$\operatorname{ord}f\ge7d/3$ and the first gap in x has length
at least $d/3$. Write
$$
 h=\sigma A_{n-3}^{27},\qquad T=\sigma A_{n-2}^{27}.
$$
Then $\operatorname{ord}h\ge6d$ and T starts at $9d$ with
coefficient $\lambda$ because odd first signs agree.

In this orientation the next digit is $-1$. Its responses are
$$
 L=f-x^2,\qquad Z=x^3-x^4+x^5+x^6+h+O(6d+2).
$$
The sixth power collects $-x^2y^2-x^4y$ to this precision.
The oriented first response u at $D(P)$ satisfies
$$
 u=L^3+L^4+(Z-L^2)^2+O(8d+2)
   = f^3-x^7+O(7d+1).
$$
The first equality follows by appending $+1,-1$. Instead append
$-1$ to get $P'$, whose oriented responses are
$$
 X=Z+L^2,\qquad W=L^3-L^4+T+O(9d+2).
$$
These have orders $3d,6d$ and oriented signs $\lambda,-1$.
In particular $D(P')$ appends $+1,-1,+1$ in the same orientation.
With $R=W-X^2$, the first response v there satisfies
$$
 v=R^3-R^4-(X^3+X^4+X^5+R^2)^2+O(24d+2).
$$
Indeed the next two auxiliary cubes are valid below $18d,27d$
by the same bound at scale $3d$. The factors require X through
$6d+1$, W through $9d+1$, and the expression inside the square
through $15d+1$.

Expansion with weights $3,7,18,27$ on $x,f,h,T$ gives
$$
 v\equiv u^3-(f^3+x^7)x^9u+x^{17}f^3-x^{15}T
 \pmod{t^{24d+2}} .
$$
[check.py](check.py) verifies the polynomial identity through
weight 72. Weight 73 has order at least $24d+d/3$.
The correction h drops out for **every** value of that weight.
At the third scale it could have first entered at 972.
The only T term is $-x^{15}T$.

If $l<8d$, $u^3$ leads uniquely. Otherwise
$[t^{7d}]f^3=\lambda$. The last two terms both start with
$t^{24d}$ before subtraction. Neither has a term at $24d+1$
by Frobenius and the gap in x. Omitting T would introduce a false
obstruction at $24d$. Finally $-(f^3+x^7)x^9$ starts at $16d$
with coefficient 1. At $l=8d$ the two remaining terms therefore
add to twice the oriented leading coefficient. At $l=8d+1$
only the linear term contributes. Undoing the common sign gives
the table.

## From the delay to a class

For the stated starts, $m=3d/2$ and the delay has first order
$D=16m/3+1$. Immediately before the delay digit i the raw
responses A,B have orders $2m,4m$ with first sign 1.
By the [derivative bound](../differential10/README.md),
$h(B)\ge17m/3-1>D$, where now $h(F)=\operatorname{ord}(tF')$.
Differentiating $U=B-iA^2$ of first term $-t^D$ gives
$h(A)=10m/3+1$ and first noncube coefficient $-i$.

After the arbitrary digit j the first response has leading term
$t^{6m}$ and first noncube coefficient $-1$ at $6m+h(A)$
by the unit expansion $A^3+iA^4+A^5-jU^2+O(12m)$.
The second response is
$U^3+jU^4+A_n^{27}+O(20m)$ by the even auxiliary window
above at odd depth $3d=2m$. Thus it starts at $3D$ with
coefficient $-1$ and its derivative has no contribution in
Euler degrees below $20m$, since $4D>20m$.

The [last-two-pair argument](../cost14/README.md#why-a-single-delay-gives-both-offsets)
now applies at every r. The two offsets are $h(A)$ and $4m+3$,
with sum below $8m$. The comparison has coefficient 1 and
the two [class maps](../compose/README.md) multiply it by $-k$
and shift its degree by $108m$. The intermediate degree
$42m+h(A)+4m+3$ stays strictly below $51m-1$.
This proves the stated lower bound. No upper bound at the third
or later scales follows from this family alone.

## Replay

From this directory use Python 3, C++17 and GMP.

~~~sh
set -eo pipefail
c++ -std=c++17 -O3 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/delay15-ghost
python3 -B check.py /tmp/delay15-ghost | diff -u expected.txt -
c++ -std=c++17 -O3 endpoint.cpp $(pkg-config --cflags --libs gmp) -o /tmp/delay15-end
/tmp/delay15-end | python3 -B endpoint.py | diff -u endpoint.txt -
~~~

Besides the weighted certificate, the checks compare the transition
on all 80 seven-unit ties, measure both seeds through four delays,
and evaluate two fixed final words through 101578. The fixed wrapper
uses 19 digits and two padding slots, with packed convolution bound
$2^{17}3^{44}<2^{128}$. These are research arguments and checks
outside Lean.
