# Two cancellations at 57 units

Cycle 40 · base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` ·
[Prediction](prediction.md) · [Second guard](guard.md)

The [192 pending words](pending.txt) are unchanged through
lattice index **1457 inclusive**. Every one has a nonzero
nonlinear adjustment at 1215, cancelled by the other readings.
The 128 unprefixed-only words and the 64 words recurring on
all 403 starts give 25,920 silent cases. The local comparison
still gives no sharp upper bound. The [alternating lower
bound](../delay15/README.md) remains 118055546249062.

## Cross terms

Keep the [cycle 39 conventions](../cost39/README.md#local-correction).
At index $j=1458-3^{8-k}$ for $3\le k\le8$ add the following
terms in the first and second errors respectively, before
multiplying by the route weights and restoring the sign.
Take slots beyond the list to be zero.

$$
 b(t_2t_k+za u_2u_k),\qquad
 a u_2u_k+bza u_1u_{k-1}.
$$

At the second stage add to its first error the additional term
$b(t_1 a\ell+za u_1)$ times the preceding stage's
$b(t_1t_{k-1}+za u_1u_{k-1})$.
Indeed, after removing products with slot one in the main
squares, the remaining products below the cutoff must use
slot two, since twice slot three is $26n/27$ and the cutoff
is $17n/18$. Pairing two with k gives the stated j by the
same dilation as the slot-two square. In the adjusted shifted
input and propagated first error the threshold is instead
$5n/6$, below twice slot two. Pairing one with $k-1$ gives
the same j. Distinct factors have multiplicity $2=-1$.
The positive support starts at $n/3$, so no other products
with midpoint entries enter these corrections below the cuts.
At 1458 new products with slot two and a midpoint can enter.

## Coupled precision

The [reduction](../scale13/precision.md) gives row 11 through
652. Thus row 13 A is known through $486+652=1138$
(the term shifted by 972 needs only 166). B is known through
1376 by cubing and the term shifted by 972. In row 15 the
direct reads of X,Y go through 647 and 1943 from the midpoint.
The [first guard](../cost39/README.md#dilation-and-the-exposed-coefficients)
kills the common uncertainty of A at $729+t$ on direct
routes at t and $3t$. Its product with a positive slot cannot
enter since $1139+486>729+647$.

Write p,q for digits 14,15 and z for the second constant at
row 15. The shifted fourth power in Y uses the adjusted row-13
input through $1943-729=1214$. Up to $j=1229$ it needs only
1138. The first correction array uses no denominator one,
and the second array through 1229 reads the cubed input
through 1138. Beyond this point the possible extra dependence
on $A[729+t]$ for $410\le t\le485$ occurs at $j=3t$.
Write $C(X,d),C(Y,d)$ for the summed unshifted multipliers at
denominator d in [the plan](../cost39/next.py). After removing
$p\ell$, the coefficient is

$$
 qz y_h+(1+qz) C(X,3)+C(Y,1).
$$

The three summands come from the shifted fourth power, the
first correction array and the cubed adjusted input in the
second correction array. The fourth power sees only the
constant of its cubed factor on an unknown. All further
dilations read below the uncertainty. The [audit](cross.py)
requires $qz=1$ and vanishing of this expression for every
path advanced through 1457. It checks through 1229 otherwise.

## Replay

From this directory with Python 3.9+, C++17, GMP and pkg-config,
reuse the scale-13 rows or generate them first.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ../scale13/rows.py "$d/rows"
python3 -B inputs.py "$d/rows" >"$d/data"
python3 -B ghost.py >"$d/direct"
python3 -B cross.py "$d/direct" "$d/data" | diff -u pending.txt -
diff -u ../cost39/pending.txt pending.txt
~~~

The integer ghosts use $13122(3^{18}-1)^2<2^{96}$.
All combined trits in the tested windows agree on the 640
unprefixed controls. Both calculations use the same correction
law. Across 206,464 prior cases the first hits are still 180,480
at zero and 64 at 729. Positions are below $3K$ and use the
[existing local derivative budget](../cost38/README.md#local-derivative-comparison).
A full upstream comparison and later hits remain necessary.
