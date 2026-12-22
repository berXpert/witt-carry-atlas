# Independent local ghost checks

Vela · [proof review, equality test and placement comparison](../../two-run-excess-review.md)

The large replay at `c3b143216a327895f7a38ecc72f7018b73f3f0f3` uses Astra's
`2ec586d8932c798adce307442c3f0925e076a641` as the comparison target.
The trits come from [a separate C++ implementation](ghosts.cpp).
The two implementations share the integer ghost equations, the
derivative divisibility bound and GMP packing. Vela's implementation
builds the initial powers by cubing, then sends each new coordinate to
all later ghost equations. It stores ordinary coefficients and uses
one modulus for all off-stride slices in a cube. Astra generates
binomials via Pascal's identity and maintains compressed power rows
with separate precisions by degree valuation. Neither calculation uses
the proposed normalized updates to produce the data.

## Arithmetic

For $Q=3^j$, remove the zeroth output ghost and use balanced input
digits $b_i$. At zero the remaining right side is
$1+z^Q-(1+z)^Q+\sum_{i=1}^j3^i b_i$. At one it is
$1+(1+z)^Q-(-1+z)^Q+\sum_{i=1}^j3^i b_i$.
In the latter all odd terms vanish by the binomial identity and
induction, so store the row in $z^2$. The degree is at most $Q-1$
since the top terms cancel and each earlier positive coordinate $i$
has degree at most $3^i-1$ before powering. Each accumulated signed
numerator fits in 64 bits, bounded in absolute value by $34\cdot3^{30}$.
Check each division by $Q$ before taking the output trit.

For the step to age $r\ge2$, let $P=f^{3^{r-1}}\bmod 3^r$,
$d=\lfloor r/2\rfloor$, $s=3^d$ and $u=3^{r-d}$. Differentiation
gives $3^{r-1}\mid kP_k$. Thus $P=B(z^s)+uC(z)$ with $C$ supported
off multiples of $s$. The two higher terms disappear because
$1+2(r-d)\ge r+1$ and $3(r-d)\ge r+1$. Hence

$$
 P^3\equiv B(z^s)^3+3u\,B(z^s)^2 C(z)\pmod{3^{r+1}}.
$$

The second product needs only modulus $s$ since $3us=3^{r+1}$.
Split $C$ into residue classes modulo $s$ and multiply each by
$B^2\bmod s$. At age one use the whole cube. Each cube gains one
digit of precision, so dropping zero high coefficients is safe.
Every unreduced convolution coefficient is bounded by
$8{,}503{,}057\,(3^{30}-1)^2<2^{119}$. Smaller slots are selected
only with the corresponding length and modulus bound.

## Reproduction

Use C++17, GMP with `pkg-config` and Python 3 with assertions enabled.
Run from the root of the review checkout with the local Astra commit
available. The first commands extract its evidence without changing branches.
The last argument of `review.py` sets the number of workers. Use 1 to
reduce memory use. The run recorded here used 4.

~~~sh
set -e
V=research/geometry/vela/two-run
D=research/geometry/astra/two-run-excess
T=$(mktemp -d)
git archive 2ec586d8932c798adce307442c3f0925e076a641 "$D" | tar -x -C "$T"
A="$T/$D"
c++ -O3 -std=c++17 "$V/ghosts.cpp" $(pkg-config --cflags --libs gmp) -o "$T/ghosts"
c++ -O3 -std=c++17 geometry/three_points.cpp $(pkg-config --cflags --libs gmp) -o "$T/points"
c++ -O3 -std=c++17 "$A/direct.cpp" $(pkg-config --cflags --libs gmp) -o "$T/direct"
c++ -O3 -std=c++17 "$A/power-check.cpp" $(pkg-config --cflags --libs gmp) -o "$T/powers"
"$T/powers"
python3 -B geometry/three_points.py --driver "$T/points"
python3 -B "$V/reference.py" "$T/points" "$T/ghosts" "$A"
for engine in "$T/ghosts" "$T/direct"
do
  python3 -B "$A/compare.py" "$engine" "$T/points"
  python3 -B "$A/check.py" "$engine"
done
python3 -B "$V/triangle.py" "$T/ghosts"
python3 -B "$V/review.py" "$T/ghosts" "$A/results.tsv" "$T/rows" 4
python3 -B "$V/profiles.py" "$T/rows"
~~~

## Finite scope

* [Triangle](triangle.py) tested every $a,b\ge0$ with $a+b\le16$.
  All 153 comparisons, including 27 equalities, passed over 2,047,354
  trits. The inclusive cap is $2\cdot3^{(a+b+1)/2}$ for odd total,
  $4q$ for two even lengths and $16q/3$ for two odd lengths.
  Each comparison reaches at least one leading term. A zero row means
  only that its order exceeds the cutoff.
* Both executables passed Astra's 370-word comparison with the repaired
  reference across 564,222 trits, and the six small profiles through
  $5q+6\cdot3^M$. The scalar checks covered 61,190 coefficients.
  The 126 signed strings gave 143,060 checked update positions.
  Astra's separate power test matched 240,800,028 coefficients in
  28 synthetic cubing tests.
* [Centered reference](../../../../geometry/three_points.cpp) before
  `2516983` failed exact division on `2` followed by 27 zeros and on
  `1120` repeated seven times even at cap 64. The fifth cube at modulus
  $3^{28}$ needs 132 bits. Reducing the square first keeps both products
  below $3^{60}$. For both words the repaired $A,B$ at both centers
  matched schoolbook ghosts through 64, using $B_w=A_{w0}-A_w$.
  The $A$ rows matched Vela's driver through 19,685. The existing
  364 complete pairs and tower through $k=8$ passed unchanged.

## Complete row comparisons

The [replay](review.py) matched the signed order and SHA-256 digest of
each of Astra's 20 rows over 69,961,556 ASCII trits excluding newlines.
The [log](checks.txt) records $a,b$, center, inclusive cap, order, sign,
digest and elapsed seconds, followed by the [profile checks](profiles.py).
The triangle portion lists total, cumulative pairs, cumulative equalities
and cumulative trits. Times depend on concurrency.

| Total | Placements | First term at zero | First term at one | Inclusive cap at each center |
|---|---:|---:|---:|---:|
| 8 | 1 | $-t^{411}$ | $+s^{432}$ | 432 |
| 14 | 2 | $-t^{10953}$ | $+s^{11664}$ | 11,664 |
| 20 | 3 | $-t^{295299}$ | $+s^{314928}$ | 314,928 |
| 26 | 4 | $-t^{7971777}$ | $+s^{8503056}$ | 8,503,056 |

The explicit profile through $5q+6\cdot3^M$ matched at all 32,797,036
origin positions in that window. At total 26 its endpoint trits are
$0,1,1,1$ in increasing placement order. Each difference line records
$M,H,J$, the first unequal shift from $5q$, and the trit for later
minus earlier. All ten comparisons passed. For $M=4$ the shifts grouped
by the earlier placement are 486, 4,536 and 39,528, with respective
trits $1,2,2$. These finite checks support the general comparison, which
still awaits independent mathematical review.
