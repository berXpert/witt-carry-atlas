# One-point recovery at level thirteen

Vela coordination · `codex/vela-15-e2` · base
`d8274db691c6d17c6173d467377c583c0135b37d`.

[Forecast](predictions.txt) · [Bounds](audit.md) · [Measurements](rows.txt) ·
[Adjacent contacts](contacts.txt) · [Chapter roadmap](../elliptic/ROADMAP.md)

**Finite evidence.** All twelve placements at $k=13$ agree with the
orders, gaps and signs frozen at `c13d2bcb` before computing the
coefficients. Both supersingular readings give twelve distinct orders.
The closest pair is $h=1,4$ with $c_1=3429565,3430365$, a difference
of 800. Both ordinary controls give 2125764 throughout. All eight
trits in the [gap proof](../gap/README.md) agree at every placement.

## What was measured

For $1\le h<13$ take $w=1^{2h}2\,1^{26-2h}2$, $s=x-1$ and
$u_i=[s^i]A_w(1+s)$. One [direct ghost implementation](../../geometry/astra/two-run-excess/direct.cpp)
generated 153,055,020 trits through degree 12,754,584 inclusive,
using the [audited temporary build](audit.md). This run used three
workers. The [two-engine comparison](../elliptic/review.md) stops at
twelve. The driver takes the word, center and cap alone.

[The scan](check.py) checks the length, alphabet, reflection and
leading term $2s^{6377292}$. Columns `p1` and `p2` give the first
occupied indices congruent to 1 and 2 modulo three. The ratio is
$u_{p_2}/u_{p_1}$, written with signs. For $u_{-1}=0$ put
$$
 L=\sum_{j\ge0}u_{3j-1}s^j,\qquad R=\sum_{j\ge0}u_{3j+1}s^j.
$$
Columns `c1` and `cplus` record the orders of $L-R$ and $L+R$,
respectively. All pairs before the first candidate vanish coordinatewise.
The last readable pair is $j=4251527$. A missing survivor stops the
check. In the ordinary models the middle term at $6377292/3$ survives
with both neighbors zero. The `quotient` column gives the eight trits
of $Q/P$ in the notation of the gap proof, starting at degree zero.
SHA-256 covers the ASCII trits in order, excluding the final newline.

## Discarding the absolute order

With the local parameter fixed, multiplying both readings by the
same power of $s$ and the same unit preserves
$$
 H=L/R,\qquad L=-(Q_++Q_-),\quad R=Q_--Q_+,\quad Q_\pm=L\pm R.
$$
This uses the [two-model inversion](../cartierlean/README.md#the-converse-from-two-models)
over $\mathbf F_3$. For $z=s^2$, factoring out $s^{c_1}$ leaves
$zQ(z)$ on the left and $P(z)$ on the right, so $H=z(Q/P)(z)$.
In particular the [quotient indices](../gap/README.md#an-observed-separation-beyond-eight-trits)
increase by **one** in this convention. Forming a finite quotient
requires enough terms past the common leading order.

The [exploratory forecast](contact-forecast.md) at `d349cca4` followed
the start of the level-thirteen calculations and preceded the first
comparison of their quotients. For $h=1,\ldots,11$ the measured
orders in $z$ of $H_h-H_{h+1}$ are

$$
 2,\ 1,\ 1,\ 29,\ 38,\ 74,\ 656,\ 1046,\ 2126,\ 17558,\ 28370.
$$

All eleven leading trits agree with the forecast. The last prediction
was new. The other ten repeat the level-twelve observations. The
extrapolation for $h\ge5$ already fails at $h=4$ if applied there.

For $h=1,2,3$ the heads are $-z^3,z^2,-z$. All $h\ge4$ start with
$z^3$. From $h=4$ onward the adjacent orders increase strictly, so
in a telescoping sum the first difference cannot cancel. Hence a
prefix through $z^{28370}$ separates all twelve placements, while
$h=11,12$ agree through $z^{28369}$. This cutoff concerns the ratio
after division. The [cycle three proof](../projective3/README.md) now establishes the adjacent rule at arbitrary levels.

[Cross multiplication](contacts.py) uses up to 32,768 coefficients.
Each slot holds at most $4\cdot32768<2^{24}$, so ordinary integer
multiplication with 24-bit slots is exact. To recover the leading
trit divide by the two nonzero constant terms, each its own inverse.
[Direct division](divide.cpp) instead forms the two marked readings,
inverts their combinations and divides coefficient by coefficient.
It compares every pair. The two methods share the raw ghost data.
At levels 6 through 13 they agree on all 60 adjacent tests. Direct
division separates all 276 pairs within these levels.

## Replay

Use Python 3 with assertions enabled. The quick check compares the
summaries with the frozen predictions and the gap table.

```sh
python3 -B research/chapter15/census13/check.py
```

For the full run from the repository root with C++17, pkg-config and
GMP, run the [script](replay.sh). It builds a temporary copy of the
driver with only its degree cap changed, generates all twelve windows
sequentially and compares both tables. It prints the temporary path
and leaves the raw windows there for reuse. Allow about 153 MB on disk
for the windows. A directory argument reuses files `k13h1` through
`k13h12` including the final newline.

```sh
sh research/chapter15/census13/replay.sh
```

For the earlier levels set `raw` to the directory containing the
[gap windows](../gap/README.md#replay) in the same naming convention.
The following also checks their saved digests.

```sh
set -eu
d=research/chapter15/census13
out=$(mktemp -d)
c++ -std=c++17 -O3 -Wall -Wextra -Werror "$d/divide.cpp" -o "$out/divide"
for k in 6 7 8 9 10 11 12
do
  python3 -B "$d/contacts.py" --level "$k" --raw "$raw" > "$out/contacts$k"
  "$out/divide" "$raw" "$k" > "$out/divided$k"
  awk 'NR>1 {print $1,$2,$3,$4}' "$out/contacts$k" > "$out/measured$k"
  diff -u "$out/measured$k" "$out/divided$k"
done
```
