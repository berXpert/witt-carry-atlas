# Exactly one record tail per length at either seed

Base `8c392b1bffd18d3e6e27932eeeead99c994b7263` · [Forecast](prediction.md) `4bcc971` · [Proof checks](check.py) · [Output](expected.txt)

**Theorem.** Start with either `122211211` or `211112122` and append
$N=6+k$ arbitrary unit pairs, $k\ge0$. Normalize the appended
digits by exchanging 1 and 2 for the second seed. Among ties there
is exactly one normalized tail reaching the chapter record
$J/d=1102/45927$. It gives equality. Write $S=$ `112112121222` and
let a bar exchange the digits. The tail is

$$
\begin{cases}
(2211)^a S & k=2a,\\
(2211)^a\,22\,\overline S & k=2a+1.
\end{cases}
$$

Equivalently, follow the alternating pairs for k steps and orient
S by the resulting second sign. The odd case answers the open
parity question in the forecast. There is no prescribed suffix
or first pair in the hypotheses. This research proof uses the
chapter's response windows with the given word coordinates.
Other seeds and arbitrary substitutions are outside its scope.

## Why at most two losses suffice

Use [the graph comparison](../blocks/README.md#1-the-test-and-its-outcome)
with $n=81\cdot3^k$ and final scale $729n$. A contender needs
silence below offset $51n$. Write $Tg=g^3$ and let d here denote
the common T-adic valuation of the graph row pulled back to the
seed, independent of the denominator in the ratio above. A step
gains one T or none. Call the latter a loss.

Suppose $d\le k+3$. The two seed arguments used this inequality
to bound a hit. We detail why they still apply to free tails.

* If the negative sparse slots vanish, the [shifted row](../contact21/README.md#absorb-the-injections)
  stripped of $T^d$ satisfies $U_0=0$, $U_1=V_0\ne0$ and
  $U_2+V_2=U_3$ from the seed alone. For the first seed its
  forced hit at $54\cdot3^d$ is at most $54/153$ of the target.
  The transported errors vanish there by the same valuation rule.
* At the second seed, follow the second sign $\beta$ forward.
  The first pair $a,b$ with $e=b(\beta-a)=-1$ must occur.
  Otherwise zero first constant propagates to the final graph
  row, which has nonzero first constant. If i pairs precede it,
  those i each gain a T on pullback and that pair gains none.
  Write $h=81\cdot3^i$, $j=d-i$ for the scale before it and the
  remaining valuation after it. If no earlier sign was zero,
  the preceding pairs alternate. The [delayed branch](../contact21/README.md#the-delayed-branch-at-every-length)
  gives a hit at $(h+1)3^j$. Its required inequality
  $j\le k-i+3$ follows directly from the assumed bound on d.
  If zero was visited, [the last-zero estimate](../contact22/README.md#stop-at-the-first-pair-that-loses-a-power)
  gives a hit by $(h+10)3^j$. Both are at most $91/153$ of
  the target. After that pair the estimates use only the valuation
  and sparse error bounds, regardless of the subsequent digits.

Thus a contender has $d\ge N-2$. We can discard paths as soon
as they lose three times.

## Count paths with multiplicity

Use the [reverse states](../contact23/README.md#even-a-free-continuation-cannot-restore-equality)
with $x=-1$. Start at either nonzero final trigger s, row
$(1+sT,s-T)$ and zero losses. For each unit pair a,b and current
trit z, multiply by
$$
\begin{pmatrix}T- a(1+bz)&bz\\-aT&T\end{pmatrix},
$$
replace z by $z+a$, and strip the common T if present. The row
degree is at most one plus losses, so four coefficients per
entry are exact. Count each labelled edge even when several
digits give the same state. Accept at trit 1 with the three
seed equations above. Each word starting at that trit fixes its
final trigger uniquely.

| Pairs | States | Paths within budget | Accepted paths |
|---|---:|---:|---:|
| 5 | 16 | 32 | 0 |
| 6 | 12 | 32 | 4 |
| 7 | 16 | 64 | 4 |
| 8 | 12 | 64 | 4 |
| 9 | 12 | 64 | 4 |
| 10 | 12 | 64 | 4 |

The complete counters at 8 and 10 agree entry by entry. The same
linear update repeats, proving the count for all lengths.
To identify all four paths replace S in the theorem by
$S_{ij}=(1i)(21)(1j)(12)(12)(22)$ for $i,j\in\{1,2\}$.
Direct pullback accepts both $S_{ij}$ and $22\,\overline{S_{ij}}$,
each with two losses. Prepending 2211 returns each accepted state
to itself. These four distinct words per length exhaust the count.

## Which positive coefficient survives?

The [six-pair projection](../blocks/predict.py) from integer ghosts
of the prefix gives these first offsets divided by n and trits,
for each seed and both parities. The checker tests $k=0,1,2,3$.
It checks negative silence separately. The prefix ghost cutoff is
$5n+2n/3-1$ inclusive, at most 12392.

| ij | Offset divided by n | Trit |
|---|---:|---:|
| 11 | 27 | 1 |
| 12 | 51 | 1 |
| 21 | 27 | 2 |
| 22 | 27 | 1 |

For propagation, orient the input to the last six pairs to second
sign 1. In odd parity this exchanges the digits and negates both
rows, preserving the normalized graph comparison. Inserting 2211
in that orientation extends the alternating run by two pairs.
For example, in the original odd orientation the extra block
following 22 is 1122.

Apply the [insertion calculation](../blocks/README.md#3-why-the-forced-block-cannot-improve-the-record)
to each terminal choice. The row and injections are unchanged
across choices since i and j act at zero output trits. Thus
insertion preserves negative silence and scales the linear
comparison by substitution $t\mapsto t^9$. The remaining
corrections below $54\cdot9n$ lie at
$729n(2/3-3^{-l})$, $l\ge1$. For each sign x and all $3^5$
first-row slot choices, solve for the five second-row slots
by negative silence. The [checker](check.py) subtracts the
old correction from the block and new terminal corrections.
For ij = 12 the first five differences are $(0,0,0,0,2)$.
The fifth lies at $483n>459n$. For the other choices the
first two differences vanish, enough to preserve the first
hit at $243n$. Hence the table holds indefinitely. Only ij = 12
reaches the target and its nonzero coefficient precludes improvement.

## Replay

With Python 3.9+, C++17 and GMP run here

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -std=c++17 -O3 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~
