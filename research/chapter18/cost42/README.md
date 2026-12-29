# Level 28 · The last 64 comparisons at 57 units

Cycle 42 · base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` ·
[Prediction](prediction.md)

**Research conclusion under the inherited comparison lemmas and
finite censuses.** For any initial zero count followed by 57 units
at orders $(45753584909922,91507169819844)$, write s for the second
leading sign and d for the last digit. The sharp inclusive endpoint
given s and the [filtered discrepancy](../synthetic/README.md) is
$N=118055546249062$. In this domain

$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{57}-A_{57}^2]\ne0\quad\text{in }H^1(C_{N+1}).
$$

The new ingredient is a direct restart two pairs later. It closes
all remaining local tests. This deduction uses the earlier branch
reductions, including the word-to-derivative comparison in the
[55-unit ledger](../cost36/ledger.md), and the recorded exhaustive
runs in cycles 38–41. It has no Lean certificate. It gives no
induction over arbitrary lengths or words with interior zeros.

## The triple boundary

Every [remaining word](../cost41/pending.txt) has zero initial
zeros and division depth zero. Two fifteen-unit prefixes give
four prefixes at nineteen units. Use actual row-19 input arrays
from the [integer ghosts](ghost.cpp), with absolute origins
59049 and 98415, each through offset 19682. This includes
all earlier nonlinear products, including two midpoint factors.
The wrapper extends the integer accelerator's input limit only
for length 19 and two rows. The bounds
$118098\cdot3^{44}<2^{128}$ and $24\cdot3^{22}<2^{64}$
protect convolution and the ordinary ghost sum. Check both
sparse lists through index nine before transport.

Use [the same pullback](../cost33/forms.py) starting at stage
two. Include every dilation of each input, even at offset zero.
For output stage i from three onward, side e (first 0, second 1)
and dilation index j, its error starts at $b=3^{5+i+e+j}$.
Use the [pair error table](../cost30/README.md#corrections-through-twice-the-first-cutoff)
strictly below twice b. Work through the first hit. The
[scan](scan.py) gives the following exhaustive cases.

| K | Input minimum dilation | Errors at $3K$ as (i,e,j) | First hit | Raw trit | Count |
|---:|---:|---|---:|---:|---:|
| 531441 | 729 | none | 1595052 | 2 | 32 |
| 1594323 | 729 | (3,0,6), (3,1,5), (4,0,5) | 4782969 | 1 | 32 |

The first row hits at $3K+729$, so half the words are
silent at $3K$ itself as predicted. In the second
row add all three weighted errors before testing. There is
no earlier outstanding error on either branch. The largest
input index required at either hit is 6561. Both hits are
strictly within the depth-zero cap $3^{20}$.

[The second calculation](audit.py) propagates each input basis
column forward through the remaining pairs and computes the
leading errors directly from the sparse slots. It checks every
nonzero position through the hit and shares the integer ghosts
and terminal linear functional with the first calculation.
The [stage counts](ledger.txt) reduce 206464 weighted tests
to 25920, then 64 and zero. The earlier X and plus tests
are accounted for in [cycle 38](../cost38/report.txt).

## Scale comparison

Here are the substitutions into the [previous ledger](../cost36/ledger.md).
Keep its notation for digits, Euler order h and stripped responses.
Put $T=3^{18}$, $M=27T=3^{21}$. The five successive first
baselines at rows 39,41,43,45,47 are $6,18,54,162,486$ times T.
The second baselines double these. The digits and branch tests
are unchanged. Baseline shifts triple, an inherited upper
bound $cT+4$ retains the additive 4 by the earlier endpoint
theorems, and strict lower bounds $cT-1$ retain the loss of one.
For the last two maps $N+1-30(6561T)<17(6561T)-1$.
Opposite digits vanish. Subtracting $236196T+52488T$ leaves
$16038T+4$. The ordinary product ends by $9720T+4<10935T-1$.

* At zero rho compare $4374T+h(D_{51})+3l$ to
  $\min(8748T+3l+h(D_{51}),17496T)$. Since $h(D_{51})\le3240T+4$,
  only $l\ge2808T$ needs testing. The negative k bound is
  $1458T+1080T+4$. For positive k the two gap tests are
  $3(117T+4),9(39T+4)<486T$, and $1332T+4<1350T$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  takes offsets below $936T$ below $2808T$. The two preceding
  offsets $972T+1$ give $l=h(D_{51})=2916T+1$, hence equality.
* Orient nonzero rho to one. Negative q uses $8748T+h(D_{51})$.
  Positive q leaves $7290T+4$. For negative i compare
  $9w-2916T+h(x)$ and $2916T+3w+h(x)$ through $w=972T+1$,
  excluding $972T$. The bound $6912T+13$ precedes the mixed
  derivative at $7047T-1$ or later. For positive i use
  $h(D_{51})$ or $2916T+h(x)$ as before. The next division
  leaves $4374T+4$ for negative k.
* In the minus comparison use $27w-6318T,3w-486T,162T+w$.
  The first tie at $243T$ adds and $324T$ is excluded.
  The positive a,f branch uses $324T+h(X_*)$. For opposite f
  the division expense is $12960T$ with comparison through
  99280087533. For positive e the fourth slot forces
  $w\ge80T$. The 81st-power comparison through 73437706026
  uses $81w-6480T,27w-2106T,3w-162T$ against $54T+w$.
  The first three add with factor lambda at $81T$ and $108T$
  is excluded. For negative e and negative j use $108T+h(u)$.
  Positive j costs another $108T$ and leaves the sparse
  comparison with error at $108T$. Apply the [depth ledger](../cost38/ledger.txt)
  and [descent](../cost38/README.md#minus-descent) through
  fifteen slots. At each depth the two derivative bounds are
  strictly ordered below the baseline. Restoring divisions
  costs at most $12960T+216T<16038T$.
* In the independent plus comparison take $r=t^{54T}$ and
  $m=r^3$. Compare $3w-1458T,9w-5832T,486T+w$, excluding
  $972T$. Without cancellation use $972T+(972T+1594323)+360T+4$.
  Only $w=729T$ with positive lambda needs a gap below $54T$.
  For equal f,a the gap is at most $39T+4$. For opposite f
  and positive e use $3(13T+4)$. At negative e use the
  [corrected gap comparison](../cost20/README.md#recovering-the-gap)
  through $81T-729$. Negative j gives at most $66T+12$,
  before the next correction at $72T$. For positive j and
  negative g the gap is at most $39T+36$. For positive g
  use the [nonzero-sign formula](../cost36/ledger.md#independent-plus-comparison)
  at $k=3T+d$. The second summand vanishes at positive d
  through $3^{15}$ since $6T+(3T+3^{15})/3<8T$.
  All 59942623 tests resolve by $d=1594323$ and
  $9d<M$, before the correction.

For necessity take the [alternating construction](../delay15/README.md)
at 21 pairs. After `2111e21` use ten copies of `2211`, then
`22`, `121`, one unit j and four copies of a unit k. Switching
only the last k gives the same trigger and no visible class
through N. The matching word first appears at $418\cdot3^{24}+4$.
The [ledger check](ledger.py) lists the eight pairs and checks
the numerical comparisons. Their orders follow from the delay
theorem. No direct ghost expansion to N is used.

## Replay

Python 3.9+, C++17, pkg-config and GMP. For the upstream censuses
use the recorded commands in [38](../cost38/README.md#replay),
[39](../cost39/README.md#replay), [40](../cost40/README.md#replay)
and [41](../cost41/README.md#replay). For the new checks run here

~~~sh
set -eo pipefail
d=$(mktemp -d)
c++ -O3 -std=c++17 ghost.cpp $(pkg-config --cflags --libs gmp) -o "$d/ghost"
cut -c1-19 ../cost41/pending.txt | LC_ALL=C sort -u | "$d/ghost" > "$d/rows"
python3 -B scan.py "$d/rows" | diff -u results.txt -
python3 -B audit.py "$d/rows" | diff -u audit.txt -
python3 -B ledger.py | diff -u ledger.txt -
(cd ../cost38 && python3 -B report.py | diff -u report.txt - && python3 -B ledger.py | diff -u ledger.txt -)
~~~
