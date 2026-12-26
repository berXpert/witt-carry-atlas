# Two cuts and a witness for the first capacity jump

Base `0bd679ca31f6d7133ccf098f25177ccd6ec6448f`. Written reduction and
finite checks. Use the [binary capacity model](../capacity/README.md),
including the constant coordinate, distinct informative degrees,
and retention of the Chapter 15 pivots. **The last two pivots with the
constant already certify the optimum from five through fifteen bits.**
This concerns rank and cost. Two readings do not recover the word.

## Four local tests

Let $m\ge4$, $s=\lceil m/2\rceil$. At cut j let $R_j$ be the rank
with prefix rows and the output on the right, and $S_j$ the rank with
suffix columns and the output on the left. At site i the rank product is
$P_i=\prod_{j<i}R_j\prod_{j\ge i}S_j$ over cuts zero through m.
Put $L=2^{s-1}$ and $H=1+2^{m-1-s}$. It suffices to certify

$$
R_{s-1}=L,\qquad S_{s-1}>L,\qquad R_s>H,\qquad S_s=H.
$$

One may certify any of these on a subset of the outputs. Projection
can only lower rank, and the two equalities reach the ambient bounds.
For the last equality the pivot functions of the suffix have the form
$a(v)+c b$ where b is the final bit and v the other suffix
digits, by triangularity.

Full prefix row rank propagates to all earlier cuts by fixing the next
digit in any putative dependence. Full suffix span propagates to every
later cut by fixing further prefix digits in the functions just described.
Therefore $R_j=2^j$ for $j<s$ and $S_j=1+2^{m-1-j}$ for $s\le j<m$,
with $S_m=1$. The product at s is

$$
P_s=2^{s(s-1)/2}\prod_{k=0}^{m-s-1}(1+2^k).
$$

Moving a digit changes either rank by at most a factor two by horizontal
versus vertical concatenation. Hence
$S_j\ge S_{s-1}/2^{s-1-j}>R_j$ for $j<s$. For $s<j<m$,
$R_j\ge R_s/2^{j-s}>2^{m-1-j}$, so integrality gives $R_j\ge S_j$.
The latter inequality also holds at m. Since $P_{i+1}/P_i=R_i/S_i$,
the optimum is unique at s, and every site beyond s has product at
least $P_s(H+1)/H$.

## An explicit extra degree at every qualifying length

By the [derivative argument](../capacity/proof.md), a degree fits at
no cost exactly when its last-bit difference depends only on the first
s bits. Let K count all such informative degrees. The minimum product
for $K+1$ readings retaining the pivots is exactly
$$
 P_s(H+1)/H.
$$

Indeed any such set includes a failing degree, increasing $S_s$ by
at least one. This proves the lower bound for placements through s,
and the pivot product alone proves it for placements beyond s.

For attainment, use all K qualifying degrees and include
$$
 D=2^m-2^{s+1}-(m-s-1).
$$
This is the previous level's Chapter 15 degree for digit $s+1$.
Read it now. Its last-bit difference is the previous response at D,
hence $X_{s+1}+g(X_1,\ldots,X_s)$ in the binary field. This makes
the reading informative and excludes it from K. At cut s each new
row modulo the pivot span equals the same nonzero class $b X_{s+1}$.
After one more digit its derivative becomes constant on each remaining
suffix. Thus $S_s$ increases by exactly one, no later cut grows,
and the earlier prefix ranks are already full. This witness does
not require searching degrees or computing K.

## Finite results

Pairs of ranks below use the constant and the last two pivots.
At four bits those give $R_2=3$ and the full pivots give $R_2=4$.
The last pivot with the constant alone attains $S_s=H$ throughout,
but misses $R_{s-1}$ by one at 7, 11 and 13 bits.

| m | s | $R_{s-1},S_{s-1}$ | $R_s,S_s$ | Optimum product | Product at K+1 |
|---:|---:|---:|---:|---:|---:|
| 11 | 6 | 32, 33 | 25, 17 | 150405120 | 159252480 |
| 12 | 6 | 32, 62 | 49, 33 | 4963368960 | 5113774080 |
| 13 | 7 | 64, 65 | 49, 33 | 317655613440 | 327281541120 |
| 14 | 7 | 64, 127 | 97, 65 | 20647614873600 | 20965270487040 |
| 15 | 8 | 128, 129 | 97, 65 | 2642894703820800 | 2683554622341120 |

The four conditions remain unproved at general length. These checks
give no count K or minimum distance at the new lengths.

## Replay

From the repository root with Python 3, g++ and GMP:

```sh
g++ -O3 -std=c++17 research/chapter16/binarycuts/pivots.cpp -lgmp -o /tmp/binp
python3 research/chapter16/binarycuts/check.py /tmp/binp 15
```

The [extractor](pivots.cpp) uses the [residual recurrence](../high/README.md)
with prime two and [GMP packed powers](../ancestry/scan.cpp). It
retains all degrees below $2^i$ for coordinate i and checks every
division by two. Squaring gains one bit of congruence precision.
At the final digit the change is the preceding response, whose top
degree $2^m-1$ has coefficient one, checked at every prefix. Only
the final pivot lies this low. The [driver](check.py) uses eight
prefix jobs, checks triangularity and bijectivity, and eliminates
over the binary field by XOR. [Output](results.txt) lists m, site,
single-pivot left rank, four two-pivot ranks, both products and D.
