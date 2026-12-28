# A smaller residual at 57 units

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` · [Forecast](prediction.md)

Of the [192 words](../cost40/pending.txt), 128 have a first hit
in the new window. The [64 remaining words](pending.txt) have no
initial zeros. Exactly 32 begin with each of `211112122112211`
and `211122122112211`. All are silent strictly below $3K$.
This is a local calculation. The alternating inclusive lower
bound 118055546249062 remains open as an upper bound.

| Previous starts | h | First lattice index | Trit | Cases |
|---|---:|---:|---:|---:|
| Zero only | 6 | 1458 | 2 | 32 |
| Zero only | 7 | 1944 | 2 | 32 |
| Zero only | 6 or 7 | pending | 0 | 32 each |
| All 403 | 7 | 1458 | 1 | 25792 |

## The last open interval

Use the [cycle 39 dilation](../cost39/README.md#dilation-and-the-exposed-coefficients)
$2K+3^{h-1}j$ with $1458\le j<2187$. Write $M=n/2$ for the
input midpoint, $A_+,B_+$ for the strictly positive parts of
the stripped series, $T=B_++a\ell A_+$ and $z=B_0-a$.
In the first output at midpoint offset d below M use
$$
 e_x[d]=-b[T^2+za A_+^2]_{M+d}.
$$
In the second, at offset $d=2M+j$ below $3M$, use
$$
 e_y[d]=-a[A_+^2]_{M+d/3}+bz[T-a A_+^2]_j.
$$
A nonintegral index gives zero. These follow by expanding the
[original errors](../cost30/README.md#corrections-through-twice-the-first-cutoff).
The least positive degree is $2M/3$, so a product of three
positive factors is outside the first square window. The
shifted fourth power contributing to the second error has
only the constant of its cubed factor in range. The response
bounds used in cycle 39 hold up to the same exclusive cuts.

At stage one take $M=2187$, first offset $(4374+j)/3$ and
second offset $4374+j$. Stage two has $M=6561$ and first
offset $4374+j$. Its input midpoint arrays through 2186 use
the linear pair map plus the full preceding first error.
The preceding second error starts at 2187. Weight only the
tied routes from the earlier plan. Other routes can enter at
$3K$, which is excluded.

[The main calculation](window.py) keeps the old linear terms.
In the main squares a sparse slot i is short of the midpoint
by $3^{8-i}$ lattice units. In the adjusted shifted input and
propagated first error use $3^{7-i}$. Two such gaps give a
contribution at 2187 minus their sum. One gap gives a midpoint
reading beginning at 2187 minus that gap, with dilation as in
the pair map. Only slots from two onward give new midpoint
products in the main squares. Their local midpoint offsets at
stage two are at most 728, below the preceding first error.
Thus that error enters only through the old slot-one multiplier.

## Precision and controls

Both [guards](../cost40/README.md#coupled-precision) vanish
on every pending word. For the 403 starts it suffices to check
1458. The direct X,Y indices there reach 648 and 1944.
The first guard cancels the row-13 uncertainty at 1377,
the second at 1215. The new products there read only the
midpoint constants. Row-13 B is available through 1377 by
cubing and the shift by 972. A positive factor times an
unknown cannot enter since $1139+486>1377$.

For unprefixed words use direct row-15 integer ghosts through
absolute degree 13121. The first midpoint array through 728
suffices since the old unshifted coefficient of denominator
one vanishes, and the new shifts start at 1458. The second
array ends at 2186. Both the direct and reduced inputs agree
on every combined unprefixed coefficient. We rely on direct
inputs beyond 1458 because new shifted terms can expose
uncertain first-array entries. [Independent square expansion](audit.py)
checks the 139968 coefficients in ordinary degrees, sharing
the route weights, sparse inputs and row-15 ghosts. It sets
the unused high X entries to zero consistently.

The [upstream numerical ledger](../cost38/ledger.py) still
has $40a+4<45a-1<54a$ throughout the 15 rows, with $a\ge27$.
Restoring divisions preserves the strict inequalities in the
[earlier comparison](../cost36/ledger.md#sparse-descent) under
its derivative hypotheses. At depth zero the new readings are
below $3K\le4782969<3^{20}$. The inherited expense
$160\cdot3^{22}+8\cdot3^{21}$ is below 6213449802586.
The numerical audit does not reprove the upstream response
inequalities or handle the additional routes at equality.

## Replay

From this directory with Python 3.9+, C++17, GMP and pkg-config.
Existing scale-13 rows can be reused. Output columns are the
number of positive starts per word, h, index (−1 for silence),
trit and count.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ../scale13/rows.py "$d/rows"
python3 -B inputs.py "$d/rows" >"$d/data"
python3 -B ghost.py >"$d/direct"
python3 -B window.py "$d/direct" "$d/data" 2>"$d/pending" | diff -u results.txt -
diff -u pending.txt "$d/pending"
python3 -B audit.py "$d/direct"
python3 -B ../cost38/ledger.py | diff -u ../cost38/ledger.txt -
~~~
