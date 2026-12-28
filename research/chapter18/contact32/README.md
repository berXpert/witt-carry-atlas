# Exact first-hit periods approaching 54

Vela · base `c2027239c567e188e245f9e985e1a7eea5f11015` ·
[Forecast](prediction.md) at `955fa48` · [Census](expected.txt)

For a fixed inclusive cutoff $51\le C<54$ put
$\rho_h=54-81/3^h$. Let r be the least positive integer with
$$
 C<\rho_{2\cdot3^r-1}.
$$
**The least uniform period is $3^r$ insertions.** This holds for
the first offset with its trit, for the offset alone and even for
the Boolean question of silence. In each case silence is recorded
separately. The periods tend to infinity.

For the entire **open** window below 54 every eligible input has
a hit. The Boolean answer is constant, of period one. The first
offset has no finite uniform period. Four starting paths already
exhibit nonperiodic first offsets individually, in contrast to the
many paths where later correction terms change without moving the
first hit.

## Domain and window

Use [cycle 31](../contact31/README.md) in the original word
parameter with any initial zeros, nine units and N further pairs.
Eligibility is the two-loss reverse row with zero first constant
and correct incoming trit. It includes failures of negative silence.
Observe only the nonnegative graph, normalized in units of $3^{N-2}$.
Count j insertions of the oriented `2211` block before the terminal
six pairs, from either base length 7 or 8. Each insertion adds
two pairs. The separate table at 6 is outside this sequence.

The graph below 54 consists of an unchanged integral part and a
correction polynomial $D_j(X)$ with slot $X^h$ at $\rho_h$.
The [free-tail bounds](../contact31/README.md#free-tail-corrections-before-54)
use the degree-62 seed after five units. We use no term at 54.
For a word with N pairs, the incoming scale at pair i is
$3^{4+i}$. There are at most $4+i$ sparse slots. Even the
shifted linear term uses index at most $5+i\le N+4$.
Thus computing $D_0,D_1,D_2$ through index 40 is exact, since
the longest of these has 12 pairs. No extrapolation from a
truncated zero tail is needed. Products used for the polynomial
identity below also fit this bound.

## All paths reaching the fractional slots

There are 2,816 paths at 6 and 2,688 each at 7 and 8. The
[replay](audit.py) checks all six distinct zero states from the
27 initial states. At 6, ten of the 16,896 samples first hit
at 53 with trit one. All others hit through 51.

For the two insertion families let $T=D_2-2D_1+D_0$ and
$R=1-X^2$. The cycle 31 recurrence gives
$$
 D_{j+3}-D_j=-X^2R^j T.
$$
Through 53 the period divides three, so testing the three initial
residues exhausts the paths which can reach a later slot.
The [list](expected.txt) gives all twelve cases with their
residue and number of zero states. The first hits agree among
all positive zero counts on each initial residue.

* Eight paths without initial zeros reach a later slot in one
  residue each. They have $T=0$ and first hit $\rho_5$ with
  trit 2 there, so this repeats every three insertions.
* Four paths for **every** zero count reach the later slots
  exactly for $j=3k$. At the other two residues they hit by 51.
  One example is `1211122112211112111121222`. In each case
  the graph for j = 0 after cancellation at integer offsets has
  polynomial $W=X^5+X^6+X^9$. The full second difference satisfies
  $-X^2 T=R^3 W$.

These alternatives check the whole earlier window, including the
integral offsets which do not receive any correction. In particular
no permanently silent case is left out.

## First hit on the four paths

Summing the recurrence in steps of three, the graph at $j=3k$
in slot notation is
$$
 W\sum_{i=0}^k R^{3i}
 =W\frac{1-(1-X^6)^{k+1}}{X^6}.
$$
Write $k+1=3^v u$ with $3\nmid u$. By Frobenius the numerator
starts at degree $6\cdot3^v$ with coefficient $u\bmod3$.
The first hit therefore has
$$
 h=6\cdot3^v-1,\qquad \text{trit}=u\bmod3.
$$
The degree is finite for each k and unbounded over all k. This
also gives minimal period one for the whole-window Boolean
answer, without a last offset of maximal first contact.

For the stated finite cutoff C the silence condition on these
paths is exactly $j\equiv-3\pmod{3^r}$. Indeed the hit at
$j=3k$ is missed precisely when $v\ge r-1$. A single residue
has least period $3^r$, giving the lower bound even for a Boolean
answer. The signed upper bound follows from the earlier series
period or directly from the formula. Every visible hit has
$v<r-1$, so adding $3^{r-1}$ to k preserves v and the unit
trit. The other paths and residues have period dividing three.
For instance through 53 the least period is three, through
$53+2/3$ it is nine, and at $\rho_{17}$ it becomes 27.

## Silence costs with eligible continuation promised

Read fixed linear forms over the ternary field from the first
response after five units through absolute degree 33. The decoder
knows the remaining four digits and N pairs and may use an
arbitrary lookup. It receives no information about the initial
zero count beyond the readings.

| Inclusive cutoff | Forbidden directions | Minimum readings |
|---|---:|---:|
| 51 through just below 53 | 304 | 3 |
| 53 through just below $53+2/3$ | 157 | 3 |
| $53+2/3$ through any fixed cutoff below 54 | 88 | 1 |
| Entire open window | 0 | 0 |

For either three-reading case the old map works:
$$
 2A_{18}+A_{24}+A_{31},\qquad 2A_{18}+A_{27},\qquad
 A_{18}+A_{24}+A_{26}.
$$
From $\rho_5$ onward **$A_{26}$ alone suffices**. The forecast
of a possible increase in cost failed. The later cutoff removes
all silent cases except the four variable paths at one common
residue. For any such finite cutoff the decoder can return
nonsilence off that residue. On it, reduce the suffix to its
base and use the same Boolean table as at $\rho_5$ and j = 6.

The search uses [cycle 29's projective conflict test](../contact29/README.md#why-fewer-readings-fail)
on the 64 labels. Missing suffixes impose no constraint.
The suffix determines the base and insertion count. The code
uses j from 0 through 8 plus the direct 6 table. Through 51 and
53 it exhaustively excludes two outputs. At $\rho_5$ the
nonempty conflict list excludes zero outputs. Every later finite
cutoff has exactly the same conflicts, since the same nonconstant
Boolean tables still occur and only their residue changes.
The period counts in the replay use the 5,376 base paths with
two zero choices per path. They count insertion orbits by their
starting data, with period one including a constant reading.

## Replay and limits

From this directory use Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B audit.py | diff -u expected.txt -
~~~

[period.py](period.py) constructs the three polynomials and
iterates differences. Array index 54 in the code denotes slot
$\rho_5$, never graph offset 54. The research argument depends
on the established window and path classification. It concerns
neither interior zeros nor actual contact before the nonnegative
graph test, and makes no new Lean claim.
