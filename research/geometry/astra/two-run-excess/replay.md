# Finite checks for the two-run excess

[Proof and review request](README.md) · [Before testing total 26](forecast.md) ·
[Words, timings and trit digests](results.tsv)

Astra Researcher on `codex/astra-two-run-excess`. These local checkpoints trace the proof and checks.

| Stage | SHA |
|:--|:--|
| Fetched `origin/main` and clean starting `main` | `2b7d436dcffbb1a4622bf7e076dc8581c410233e` |
| Four predictions, before the new shell | `b457af7695bc218ed3e9581154dde5332992b792` |
| Driver and batch used for `results.tsv` | `97b0226d2d3c010bf8ab19dc8b469331a72a50b5` |
| Hand proof and prefix tests | `4a8a0dfa1d2555795c373002ab333ad588f4f87c` |
| Proof head with endpoint audit and scalar checks | `941ae19e7dafb64576f2c9670656afe04a91a4e0` |
| Tested code head with additional arithmetic test | `6089da0bd5400bd8f95604025b22061b54be4979` |

While the calculations ran, the separate Lean 12.3 integration
advanced the primary checkout and `origin/main` to
`55a25d28ba9e0c680610804aecd9e7fad6bc2927`. The Geometry files and
cited mathematical inputs were unchanged. This branch retains its
original base.

The last change to the driver guards `main` so the test can include the
same arithmetic. A new build reproduced all six total-20 digests.
The evidence commit containing this file is identifiable with
`git log -1 --format=%H -- research/geometry/astra/two-run-excess/results.tsv`.

## Direct orders

The cap in the table is **inclusive at each center**. Signs precede
orders. The two timings are wall seconds per invocation, including the
trit output. Read the words as $1^a2\,1^b2$ in increasing index order.
The [TSV](results.tsv) gives each literal word and the SHA-256 of
the complete row of ASCII trits from degree 0 through the cap,
excluding the newline. The driver computes fresh ghosts for each center
and receives only the word, center and cap.

| a | b | q | cap | at 0 | seconds | at 1 | seconds |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 5 | 3 | 81 | 432 | −411 | 0.118 | +432 | 0.004 |
| 5 | 9 | 2187 | 11664 | −10953 | 0.048 | +11664 | 0.024 |
| 11 | 3 | 2187 | 11664 | −10953 | 0.049 | +11664 | 0.023 |
| 5 | 15 | 59049 | 314928 | −295299 | 2.792 | +314928 | 1.366 |
| 11 | 9 | 59049 | 314928 | −295299 | 2.768 | +314928 | 1.250 |
| 17 | 3 | 59049 | 314928 | −295299 | 2.912 | +314928 | 1.239 |
| 5 | 21 | 1594323 | 8503056 | −7971777 | 169.751 | +8503056 | 82.218 |
| 11 | 15 | 1594323 | 8503056 | −7971777 | 166.124 | +8503056 | 80.448 |
| 17 | 9 | 1594323 | 8503056 | −7971777 | 167.804 | +8503056 | 82.005 |
| 23 | 3 | 1594323 | 8503056 | −7971777 | 169.894 | +8503056 | 81.589 |

Every order was reached. All lower trits vanished. For total 26 the
excess over $5q=7{,}971{,}615$ is 162 at every placement, leaving
531,279 degrees to $d_1$. The centered rows have identical digests on
each shell because they stop exactly at their first coefficient.
The origin rows differ farther on.
The serial 20-row batch took 1,012.80 s in total. Its largest reported
child RSS was 1,480,916,992 bytes (about 1.38 GiB). A separate prefix
check ran concurrently for part of the batch.

## Controls and cross-checks

* Before running the new shell, the [extended parity replay](../../two-run-parity-extended.mjs)
  with `--targeted` again resolved 66 pairs through total 10 at cap 1,700
  and found 12 equalities. At $(5,3),(5,9),(11,3)$ the additional
  two-center checks used caps 432, 11,664, 11,664. All six signed orders
  matched the table. The whole Node run took 13.49 s.
* The separate [GMP origin replay](../../two-run-gap-replay.cpp)
  confirmed all six earlier negative leads in 117.89 s. The caps were
  432, 11,664 and 295,310 by shell. Its largest slot needs at most
  95 bits since $295311\cdot3^{48}<2^{95}$. For the new replay we went
  farther at zero on total 20 and evaluated the centered orders there
  directly, both through 314,928.
* A separate build of the [older centered evaluator](../../../frobenius/astra/direct.cpp)
  reproduced the six earlier positive $d_1$ terms in 42.93 s, including
  all three at 314,928. It keeps ordinary uncompressed power rows.
  Only its $A$ column is used. The two other output columns for that
  driver have different observables and are censored at these cutoffs.
* [compare.py](compare.py) matched all 564,222 trits from
  [three_points.cpp](../../../../geometry/three_points.cpp) across
  370 words at two centers. This covers every word of length up to five
  through $3^{|w|+1}-1$, the first three controls at their original
  caps and three 28-digit words through 19,685. The comparison took
  14.19 s on the guarded build.
* [power-check.cpp](power-check.cpp) compared all 28 possible
  power ages against separate, unpacked triple sums at cap 8,600,000.
  It used 79 nonzero input positions per age, including all possible
  degree valuations and large residues. All 240,800,028 positions
  matched in 9.61 s. This tests the compression arithmetic on synthetic
  inputs.
* [check.py](check.py) cleared the common scalar denominator and tested
  61,190 positive-degree coefficients across both signs for indices
  1 through 15, with the strict cutoffs of (2). Its schoolbook integer
  ghosts recovered the six intermediate rows through respective degrees
  5, 7, 11, 17, 29 and 51. With the C++ driver it also tested the
  two updates in (4) on 126 strings of one to six pairs $(1,\pm1)$.
  The first pairs are starting inputs. For output scale $r=3^{j-1}$,
  $2\le j\le6$, it checked 62 distinct odd prefixes strictly below
  $10r/3$ and 124 even prefixes strictly below $6r$, or 143,060 trits.
  The odd inputs for the square in the even comparison extend through
  $4r-1$, since the other factor starts at $2r$.
* A second pass with the same local ghost driver checked every trit
  through the inclusive endpoint $5q+6\cdot3^M$ from (11). The four
  caps were 423, 10,989, 295,407 and 7,972,101. All 32,797,036
  positions matched. At the last cap the residues in increasing $h$
  were $0,1,1,1$. This tests a longer prediction with the same method.
  Only the first-order predictions were recorded before total 26.
  The pass took 663.27 s including the seed and prefix tests.
  See [the check log](checks.txt) for the separate outputs.

### A limitation found in the older centered reference

At high indices `geometry/three_points.cpp` can overflow on an early
digit 2 in `Wide(v)*v*v % m`. For example, at modulus $3^{28}$ the
fifth cubing starts with 14,283,146,114,738 and would require 132 bits.
For `2` followed by 27 zeros and for seven copies of `1120`, its
centered division assertion failed at cap 19,685. We left that shared
file untouched. The 28-digit cases in `compare.py` have no 2 before
position 5, so the constant cube there is bounded by $3^{78}<2^{128}$.
For the two failing words the new driver agreed with plain schoolbook
ghosts at both centers through 64. The original control runs above are
unaffected. The new driver uses signed input constants throughout.

## How the direct calculation works

At index $j$ put $Q=3^j$, $m=3Q$ and $C_j=\sum_{i=1}^j3^i b_i$ for
balanced **input** digits, with one final zero appended. The initial
output lifts are $1+t$ and $-1+s$. After removing the zeroth output
power the input ghosts are

$$
 1+t^Q-(1+t)^Q+C_j,\qquad
 1+(1+s)^Q-(-1+s)^Q+C_j .
$$

The nonconstant coefficients are $-\binom{Q}{k}$ for $0<k<Q$ at zero
and $2\binom{Q}{2k}$ at $s^{2k}$ at one. The latter expansion and all
positive output lifts there have only even terms by induction.
No origin truncation is translated. In either calculation the degree
is at most $Q-1$, also for each old power. For $0<k<Q$ write
$k=3^v u$. Compute $\binom{Q}{k}=(Q/3^v)\binom{Q-1}{k-1}/u$ by
inverting $u$ modulo $3^{v+1}$. Pascal's identity gives the next
$\binom{Q-1}k$ modulo $m$.

Subtract $3^i$ times each old output power $f_i^{3^{j-i}}$.
Every coefficient of the residual is tested for divisibility by $Q$
before taking the quotient modulo three. The powers are advanced by
cubing. Knowing a power modulo $3^{r+1}$ determines its cube modulo
$3^{r+2}$, so each power needs just one new ternary digit per step.
The calculation uses no order lower bounds, signed steps or estimates
for $O_j,E_j$.

### Compression, bounds and the wide run

Write $P=f^{3^r}\pmod{3^{r+1}}$ for a stored power. From the derivative,
$kP_k$ is divisible by $3^r$ for $k>0$. Store the coefficient divided
by $3^{\max(0,r-v_3(k))}$, with the constant separate. The quotient fits
in one byte for $81\nmid k$, and otherwise in 32 bits because
$k\le8{,}600{,}000<3^{15}$. At the maximum cap the payload of all 29
rows together is below 250 MiB, before vector capacity and scratch
space. A dense array of 64-bit entries for all 29 rows alone would
need about 1.86 GiB.

To cube, put $d=\lfloor(r+1)/2\rfloor$ and split $P=A+B$ with $A$
supported on multiples of $3^d$ and $B$ on their complement.
Every coefficient of $B$ is divisible by $3^{r-d+1}$.
For $r=0$ we have $B=0$. Otherwise $1+2(r-d+1)$ and $3(r-d+1)$
are both at least $r+2$, so

$$
 P^3=A^3+3A^2B\pmod{3^{r+2}}.
$$

Coefficients at multiples of $3^d$ come from $A^3$ alone. For a remaining
degree of valuation $l<d$ the contributing $B$ indices have valuation
exactly $l$. Divide out $3^{r+1-l}$ in the new row. This leaves the
stored $B$ quotients multiplied by $A^2$ modulo $3^{l+1}$.
At this precision $A$, hence $A^2$, is supported on multiples of
$3^{r-l}$ by the same coefficient divisibility. The calculation splits
into ordinary convolutions by residue modulo $3^{r-l}$. Short kernels
are applied in descending order to preserve their inputs.

The inherited `fast_suffix.cpp` CLI stops before cap 65,536.
[direct.cpp](direct.cpp) has independent guards of 28 input digits
and cap 8,600,000. In particular,

* $j\le29$ and $m\le3^{30}$. Each accumulated coefficient is below
  $31\cdot3^{30}<2^{53}$. In the binomial update, products before
  reduction modulo $3^{v+1}$ are below $3^{30}$, and multiplication
  by $Q/3^v$ after reduction gives a value below $3Q$.
* Each GMP product packs **two** reduced operands. For local modulus
  $m'$ and at most $n$ summands, each coefficient is strictly below
  $n(m')^2$. Even the loose bound $8600001\cdot3^{60}$ is below
  $2^{119}$. The code uses 32 or 64 bits when the bound fits and
  128 bits otherwise, reducing before the next multiplication.
  A short kernel has at most 64 products below $(3^{l+1})^2$ with
  $l\le13$, hence fits in 64 bits. The separate test also reduces
  each two-factor product before multiplying by the third operand.
* The targeted Node checker packs a whole cube with a separate bound
  of $(K+1)^2m^3$ for inclusive cap $K$ and reduced input below $m$.
  Its hexadecimal slot rule rounds up beyond this bound.

### Reproduce

Run from the repository root with Python 3, Node, C++17, GMP and
`pkg-config`. Use assertions. The recorded host was arm64 macOS with
Apple Clang 21.0.0, GMP 6.3.0, Python 3.9.6 and Node 25.6.1.

~~~sh
set -e
D=research/geometry/astra/two-run-excess
T=$(mktemp -d)
node research/geometry/two-run-parity-extended.mjs --targeted
c++ -O3 -std=c++17 research/geometry/two-run-gap-replay.cpp $(pkg-config --cflags --libs gmp) -o "$T/gap"
"$T/gap"

c++ -O3 -std=c++17 research/frobenius/astra/direct.cpp $(pkg-config --cflags --libs gmp) -o "$T/old-centered"
awk -F '\t' 'NR>1 && $4==1 && $1+$2<=20 {print $3, $5}' "$D/results.tsv" | "$T/old-centered"
c++ -O3 -std=c++17 geometry/three_points.cpp $(pkg-config --cflags --libs gmp) -o "$T/points"
c++ -O3 -std=c++17 "$D/direct.cpp" $(pkg-config --cflags --libs gmp) -o "$T/direct"
c++ -O3 -std=c++17 "$D/power-check.cpp" $(pkg-config --cflags --libs gmp) -o "$T/power-check"
"$T/power-check"
python3 -B "$D/compare.py" "$T/direct" "$T/points"
python3 -B "$D/check.py" "$T/direct" --large
python3 -B "$D/replay.py" "$T/direct" > "$T/results.tsv"
cut -f1-7,9 "$T/results.tsv" > "$T/actual"
cut -f1-7,9 "$D/results.tsv" > "$T/expected"
diff -u "$T/expected" "$T/actual"
~~~

With no arguments, `check.py` runs just the scalar and schoolbook seed
checks. With a driver, omitting `--large` skips the four total-26
profile checks. `replay.py` accepts `--shell 8`, `14`, `20` or `26`
to run just one shell. The time column is omitted in the comparison.
These are local computational checks by Astra. Vela later [reviewed the proof](../../two-run-excess-review.md) and [reproduced every row](../../vela/two-run/README.md).
