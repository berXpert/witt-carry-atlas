# The equal ranks split at seventeen

Cycle 28 · Base `a1c86cb4ac6fd8a155f387da746fe0c1adb42bba`.
Research argument under the [word transfer law](../balance/proof.md)
with a finite starting panel and [integer checks](endpoints.txt).

Take the [generated stems at fifteen](../fifteen/README.md) and append
$k$ blocks, each zero followed by a unit. Mark both orientations of a
negated pair. Compare the larger of the two response orders on each
side, either directly (flag $R$) or after dividing by stem depth (flag
$N$). Use scalar ternary indicators, zero off this tree. We do not
count new roots or their descendants from other levels.

At length $15+2k$ the raw and normalized counts in pairs are

$$
 |R|/2=318+92\cdot2^k,\qquad |N|/2=326.
$$

For example at seventeen the counts are **502 and 326**. The two flags
have the same ranks everywhere at fifteen. At seventeen, cut ten has
ranks 16 and 15, and the signed combination $2N-R$ has rank 17.

## Which space changes?

Rows are prefixes and columns are suffixes. Compare the column spans on
the prefix side and the row spans on the suffix side. Put
$D=R-N$ and $T=N-D$. All ranks are over the ternary field.

* **Cuts one through nine.** The column spans coincide at every level.
  The row spans differ, gaining exactly $\operatorname{rank}D$ in the
  union over either one. This is why the costs of sending both answers
  together on these cuts are exactly those of sending either alone.
* **Cut ten.** At fifteen the row spans agree. After one or more
  blocks neither side agrees. The union has dimension 17 on both
  sides. The difference has rank three and the signed flag has the
  full union rank.
* **Cuts eleven onward.** From seventeen on, the row space of $N$
  lies in that of $R$. The column spaces are incomparable at eleven,
  and are disjoint on every cut at or after fifteen. See the
  [full ranks](results.txt) for the intermediate cuts.

For the first fourteen positions these are finite calculations at
$k=0,1,2,3$ followed by stabilization as proved below. The column-union
rank uses concatenation $[R\ N]$ and the row-union rank uses vertical
stacking. Those two measurements distinguish the change at ten from
an equality of dimensions alone.

## Four prescribed paths and one free choice

Read the 1,008 [measured words](../fifteen/ledger.txt). The rest of
the generated population has equal parent inputs on both sides
and stays equal by the [coverage argument](../fifteen/README.md).
For all listed words the delayed digit is the last unit, and each
negated pair has opposite delayed digits and the same high side.
Use four classes indexed by high side and final unit.

* In each class 159 equal-depth words $M_i$ have a gap. Its normalized
  value stays unequal only by retaining that high side at every step.
  For F use alternating units starting opposite the final unit.
  For G repeat that final unit. A switch resets the two normalized
  high orders to equal values, permanently removing this gap.
* Another 184 words $U$ have unequal depths. On them the high order
  difference has the strict sign of the depth difference. This remains
  true on either extension. Retention adds eight times the depth
  difference, while switching uses fifteen times the old depth.
  Of these words just four per class, $Z_i$, have a normalized gap.
  It persists only on the corresponding prescribed path.

This follows directly from the [two order updates](../census13/ranks.md).
For the prescribed suffix indicators $s_i$ and the indicator $a$ of
all legal suffixes, we obtain
$$
 R=\sum_i M_i\otimes s_i+U\otimes a,\qquad
 N=\sum_i(M_i+Z_i)\otimes s_i.
$$
Here sets denote their indicators. These formulas also hold at $k=0$
with all suffix factors equal to one. They give the counts above.

## All later ranks

For $k\ge3$ the five suffix factors are independent. Two units
distinguish the four prescribed strings, and three allow a fifth
choice. At any cut inside the original fifteen positions we may
replace these five vectors by five formal labels. This substitution
is injective and common to both flags, so all the individual and
union ranks stabilize. In particular the movement at cut ten ends
after one block. The remaining changes inside the original word
end after two, by equality of the tables at nineteen and twenty-one.

For a cut after position fifteen or later let $h\ge1$ be the number of
appended **unit** positions still unread. Each $h$ occurs twice.
Put $u=\min(2^h,5)$ and $v=\min(2^h,4)$. The ranks on this cut are

| $R$ | $N$ | $D$ | $T$ | Column union | Row union |
|---:|---:|---:|---:|---:|---:|
| $u$ | $v$ | $u$ | $u$ | $u+v$ | $u$ |

Indeed the nine left factors from the four $M_i$, four $Z_i$ and
$U$, including their respective partial paths, are independent.
They have disjoint parent supports except for $U$, which has words
outside every $Z_i$. Thus the five left factors for $R$ and four
for $N$ are jointly independent. The left factors for $D$ and $T$
are also separately independent, since their prescribed terms
use $-Z_i$ and $M_i-Z_i$ respectively, alongside a nonzero multiple
of $U$. The remaining prescribed paths span $v$ dimensions, and adding
the free path raises that to $u$. This proves the table.

In the [unit-line model](../cost/README.md) with the output one step
beyond the last digit, every additional block after $k=2$ adds
$2\log_2 5$ bits for $R$, four bits for $N$, and $2\log_2 9$ bits
for the joint numeric output $(R,N)$. The joint output cut has
constant rank two. These increments concern exact wire costs.

## Direct checks and replay

For a check independent of extrapolating the two orders, use the
[ghost scanner](../fifteen/measure.cpp) on **36 words** at seventeen.
Choose a smallest maximum-depth pair in each of eight strata at
fifteen, and one largest maximum-depth pair overall. The strata
are high side, depth equality and the two gap flags. Break ties
lexicographically. Check both unit choices on both orientations.
The ledger gives word, depth, two child orders, F and G orders and
exclusive cutoff. The cutoff is eight times the depth rounded up
to a multiple of 8,192. Every order must be witnessed below it.
These tests sample the generation. The counts use the transfer theorem.

The extended scanner handles companions through length 21. Initial
moduli reach $3^{23}$, cube inputs are below $3^{22}<2^{35}$,
and length is at most $2^{16}$. A coefficient sums at most $2^{32}$
products, hence fits below $2^{137}$. The wide path uses 18-byte
slots and reduces the leading eight bytes before appending ten more
in a 128-bit accumulator. The previous variable-width calculation
still applies when all inputs are below $2^{32}$.

From the root, with Bash, Python 3.10+, C++17, GMP and assertions enabled
run the following. Add local GMP include and library paths as needed.

```bash
set -eo pipefail
D=research/chapter16/descendants28
T=$(mktemp -d)
python3 -B "$D/check.py" | diff -u "$D/results.txt" -
c++ -O3 -std=c++17 "$D/../fifteen/measure.cpp" -lgmpxx -lgmp -o "$T/measure"
python3 -B "$D/check.py" "$T/measure" | diff -u "$D/endpoints.txt" -
```
