# K6 · Four linear readings at nine units

Paper III research note · [Forecast](prediction.md) · [K5](../k5/README.md) · [Roadmap](../ROADMAP.md)

**Theorem with finite checks.** Allow any number of initial zeros
followed by nine units, then a continuation by unit pairs. Take
the [K1 entrance](../README.md) and the [K5 domain](../k5/README.md#1-domain-and-use).
This includes every tie and the nontie test at 13, 15 and 17 units,
then [K2 eligible stops](../k2/README.md) from 21 units on with
the K2 recognition convention. Exclude 19 units and interior zeros.
Return the offset r/M, the centered C trit and hence
$J/d=(9+r/M)/378$. At the sharp common inclusive surplus 11
(A through 254, B through 416), supply the signed sparse ratio
for free. The minimum additional costs in word coordinates are

| Model | Trit cost |
|---|---:|
| Fixed individual coefficients | 7 |
| Fixed linear forms over the entire cut | **4** |
| Arbitrary storage after measurement | 2 |

A single map must work before the suffix is known and across all
ratio fibers. The ratio includes x and is determined here through
degree four. The seven coordinates of K5 alone need five linear
forms. Access to other coefficients strictly helps. This is a
statement about the ancestor. [D6](../../duality/ROADMAP.md#d6-results)
measures simultaneous projected jets at the stop. The ancestor
can forget distinctions visible there, including D6's twelve zero
classes at thirteen units. No intrinsic cohomological realization
or Lean verification of these minima is claimed.

## Decoder and proof of optimality

From the contact-class directory, with k5 and k6 on the Python path,
use the following on genuine A,B indexed by absolute degree.

~~~python
import json
from pathlib import Path
from linear import observe
from lookup import decode
table = json.loads(Path('k6/table.json').read_text())
saved = table[observe(A,B)]
answer = decode(saved,suffix)
~~~

[Observe](linear.py) reads x, five ratio trits and four further
trits. In order use A at 216,234,240,242 through 254 and B at
378,396,402,405,408,411,414. The four entries in each column
are the base-three digits, least significant first, of

~~~
43 79 5 54 16 19 74 58 16 49 0 0 31 57 29 7 | 28 74 71 5 31 51 45
~~~

A search by simulated annealing suggested this map. Verification
uses only its entries. The [table](table.json) sends 940 observed
keys to 175 saved states including their ratio keys. Each stores
the six supplied trits and a two-trit local index.

Group by the 118 signed ratios. By [K5's separation check](../k5/README.md#2-what-the-ratio-leaves-undecided)
two distinct local indices in one group disagree on a common
qualifying continuation. Form all such measurement differences
in the 186 coefficients of the two stripped rows. Exactly the
23 positions listed above vary on these differences. Divide each
difference by its first nonzero entry. The 3,648 distinct directions
all have nonzero image. The zero-run proof below ensures that the
same labeled measurements suffice forever. In particular K5's
precision, coordinate and unrestricted storage lower bounds still
apply by restriction, and their upper bounds persist.

For necessity, use the rows of [this basis](basis.txt). The
[replay](linear.py) verifies invertibility and recomposition of
every direction. Exactly 1,362 directions lie in the span of
the first fifteen rows. The first three already contain all
13 projective directions there, so a successful map to three
trits is invertible on this triple. Postcompose to make the images
the standard basis. Now process the remaining rows in order.
For each direction d with last nonzero index k, exclude the value
$$
 L_k=-d_k\sum_{j<k}d_j L_j
$$
since $d_k^{-1}=d_k$. These exclusions are exact for constraints
supported so far. The [search](lower.cpp) branches over every
remaining value in the 27-element target. Its [counts](lower.txt)
fall from 241,317 admissible restrictions at dimension fourteen
to zero at fifteen. Thus even the restricted problem is impossible.
The basis ordering affects runtime only.

## Removing the zero bound

The forecast of a missing key or conflict failed. Use the
[complete transition](../../decoder/deep.py) through degree 647.
Read A at a node and B by subtracting A from the zero-child read
modulo three. The [zero chain](rows.py) at 319 has exactly the
same complete state as at 320. Determinism covers every longer
run, including all subsequent children. For each of 512 unit
strings the set of measurement rows through surplus 11 already
occurs for z from 0 through 4. There are 1,240 (string,row)
pairs. That alone would leave open whether the answers change.

The [verification](verify.py) checks the full sparse ratio and
K2 state (including the zero versus positive initialization) and
all silent suffix lists against the old lookup. K4 gives the
remaining negative answers. The early silent counts per zero
state are 4, 56 and 268. All 104,960 cases reduce to 37,060 distinct
(full stripped row, suffix) tests. [Direct propagation](stops.cpp)
reproduces every first hit and sign. The [controls](controls.py)
also read back K5's triple, all four [D6 signs](../../duality/orbit6/README.md)
and both [D5 boundary pairs](../../duality/orbit5/README.md#5-why-the-thresholds-are-sharp).

### Why degree 647 suffices for the answer check

Strip by $2m,4m$. For the next units p,q set $y=b-pa^2$.
By the [pair windows](../../realize/README.md#two-unit-steps)
the child below $6m$ is
$$
 X=a^3+t^{2m}(pa^4-qy^2)+t^{4m}a^5,\qquad
 W=y^3+qt^{4m}y^4.
$$
All lengths here are exclusive. At m = 81 take 324 terms of each
input. This gives 486 exact terms at eleven units. Pad with zeros
to 703 and compute 1189 terms at thirteen units. The X error
begins at or above $486+486=972$, the W error at or above 1458
by cubing and the fourth-power shift. Thus surplus 243 is safe.
At each subsequent scale m, surplus e propagates to the same
surplus since an input error of order $m+e$ affects no term
below $3m+e$ for $e\le3m$.

For answers reaching offset 243 the replay checks that the stop
is at seventeen units and the third appended pair has $qz=-1$,
where $z=b(0)-p$ at thirteen units. Here m = 729. Write $\Delta$
for the a error, of order at least 972. Since $a-x,b-b(0)$ start
at or above 486 by the sparse gap, the y error below 1458 is
$px\Delta$. The change in $pa^4-qy^2$ there is
$px(1+qz)\Delta=0$. Thus both child errors start at or above
2916, enough for length $2187+460$. Surplus 460 now propagates.
This cancellation justifies only the cases where it is checked.

Finally for $0\le r<\min(M/3,460)$ the [K5 H formula](../k5/README.md#4-arithmetic-and-verification)
multiplied by xs gives
$$
 C_r=2x a_{M+r}+s b_{M+r}
 +[3\mid r](s a_{M+r/3}+x b_{M+r/3}).
$$
Products of two positive terms start at $4M/3$. Every test hits
in this range, and the replay checks the stronger precision
condition whenever needed. For later stops K2 supplies its own
unbounded continuation theorem with cutoff $15M+54M/729$.

## Polynomial length for two simultaneous centers

At width m any two prescribed [K5 centers](../k5/probes.md)
of distinct constants can be realized with $O(m^4)$ positive
pairs. This gives the same maximum length bound in K5's optimal
probe families. The worst prescribed pair needs $\Omega(m)$
by counting $3\cdot9^m$ possibilities against four letters.

Use K5's matrices Q and K, leading respectively by $-bvE$ and
$-vF$ on a nonzero constant b. Both preserve constants and Q
fixes the entire zero fiber. Construct words leading at odd
degree d by either E or F, and at even degree by $H=[E,F]$,
up to nonzero scalars. Start with Q,K. For even d split into
two odd parts as near halves as possible and bracket E with F.
For odd d above one split into even and odd parts and bracket H
with the requested type. The leading bracket occurs at the sum
of degrees and $[H,E]=2E$, $[H,F]=-2F$. Every bracket fixes
the zero fiber since at least one child does and both preserve
it. Only the degree-one F seed needs exemption.

Each child degree is at most $d/2+1$, hence after
$\lceil\log_2 d\rceil$ levels any unfinished degree is at most
three. Two further levels suffice. A commutator uses four child
occurrences so signed length is $O(d^2)$. Use E at odd and H
at even degrees. Their changes at b are nonzero multiples of
$-b^2,-2b$ respectively. Powers zero through two thus prescribe
coefficients successively while fixing the other fiber after
translation to zero. Translate the constants to the clear pair
and steer each as in K5. Total signed length is $O(m^3)$.

Q and K have constant signed cost in the original letters.
Each letter cubed preserves each fiber and has matrix I modulo v
there, because its constant action is translation. Raising this
matrix to the least power of three greater than m gives I modulo
$v^{m+1}$ by Frobenius on I plus a single matrix. Hence each
inverse costs $O(m)$ positive letters. [Checks](probes.py)
exercise the resulting positive loops on all ratios through width
four, including both nonzero constants, then rerun K5's shortest
distances and signed and unsigned identifications. The shortest
worst-case length remains open.

## Replay

From research/chapter18/contact-class with Python 3.9+, NumPy,
C++17 and assertions enabled. Allow several minutes and 110 MB
for the row file. Optionally append the path of K5's generated
rows.json to verify.py to cross-check all 2,560 initial rows
against integer ghosts.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
python3 -B k6/rows.py "$tmp/rows" | diff -u k6/rows.txt -
c++ -O3 -std=c++17 k6/stops.cpp -o "$tmp/stops"
python3 -B k6/verify.py "$tmp/rows" "$tmp/stops" | diff -u k6/verify.txt -
python3 -B k6/linear.py "$tmp/rows" "$tmp/instance" "$tmp/table"
cmp "$tmp/table" k6/table.json
python3 -B k6/controls.py "$tmp/rows"
c++ -O3 -std=c++17 k6/lower.cpp -o "$tmp/lower"
"$tmp/lower" < "$tmp/instance" | diff -u k6/lower.txt -
python3 -B k6/probes.py | diff -u k6/probes.txt -
~~~
