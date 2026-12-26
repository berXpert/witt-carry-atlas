# Which twelve-digit words are vulnerable?

Here a word is vulnerable if another word with a different cancellation
flag differs in at most three positions among degrees 2 through 990.
The [census](../twelve/README.md) gives the same endpoints for unequal
gaps. We fitted the following digit test to those data. It **classifies**
all 531,441 words without evaluating a polynomial response. It does not
explain why every endpoint has one of these prefixes.

## A block test

Require 120 or 210 followed by nine nonzero digits. Number positions
from one. If positions 4 and 5 agree, ignore position 6 altogether.
Accept these last six digits, with * either 1 or 2.

| First five | Accepted suffixes |
|---|---|
| All four allowed prefixes with equal positions 4 and 5 | `11121*`, `22212*`, `121121`, `212212` |
| 21011 additionally | `211122`, `211211` |
| 21022 additionally | `122111` |

That gives 48 common cases and six additions. If 4 and 5 differ,
use this smaller table. Every unlisted case fails.

| First six | Last six |
|---|---|
| 120122 | 112121, 211212 |
| 120211 | 122121, 221211, 222111 |
| 120212 | 121122, 122121, 221211 |
| 210121 | 112122, 211212 |
| 210122 | 112121, 112122, 211212, 212211, 212212, 221212 |
| 210211 | 112121, 121121, 121122, 122121, 122212, 211121, 211211, 221121, 221211, 221212 |

The second branch contributes 26 endpoints. For example, 120111111211
and 120112111211 both pass. The analogous swap of digit six in
120211222111 makes 120212222111, which fails.

## How simple can an algebraic digit test be?

Inside the family use independent variables at positions 1 and 4 through
n. At each length allow any number of simultaneous polynomial equations
over the ternary field, without extra variables. Complexity here means
the largest total degree. This differs from the cost of *repairing*
readings with quadratic checks.

| Length | Family cutoff | Actual vulnerable words | Forced by all linear equations | Degree ≤2 | Degree ≤3 | Degree ≤4 |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 328 | 58 | 256 | 66 | 58 | — |
| 12 | 990 | 80 | 1,024 | 156 | 80 | — |
| 14 | 2970 | 140 | 4,096 | 293 | 152 | 140 |

**Three is the exact degree at twelve digits.** Even infinitely many
quadratic equations valid on the endpoints admit 76 additional words.
For a short obstruction, take any quadratic polynomial f. Its value on
the nonendpoint 120211121122 equals the sum of its values on

    120211221211 120212121122 210111111211 210111211122 210111211211

minus the sum on

    120212221211 210112111211 210112211122 210112211211

modulo three. All nine are endpoints. The script checks the identity
for the outer product of the digit vector augmented by 1, which contains
all quadratic, linear and constant monomials.

For the full test let M(x) list the square-free monomials of degree
at most d, including 1. Squares reduce to 1 on these units. A polynomial
vanishing on all endpoints corresponds to a vector orthogonal to their
evaluation rows. Thus x satisfies every such equation exactly when
M(x) belongs to the span of those rows. At twelve digits the cubic
matrix has 176 columns and endpoint rank 69. Row reduction verifies that
only the 80 desired words enter the span. This upper bound uses labels
for fitting. The block test above is the simpler way to apply it.

## A failed extrapolation

At twelve digits, equality of positions 4 and 5 means the
[residue](../ancestry/README.md) before the final six digits is zero.
Combining that condition with the six common suffixes accepts 48 words,
all vulnerable. At fourteen digits the same recipe accepts 96 words,
of which only 20 are vulnerable. The first false positive is
12012121111211. Residue zero and the final six digits do not suffice
for a length-independent prediction of this kind. The length-ten and
fourteen comparisons concern pairs **inside the two seed families**.

## Replay

Run `python3 check.py "$T" | diff -u results.txt -` with Python 3.10+,
NumPy and assertions enabled. T is the Chapter 17 replay directory
containing witnesses.tsv, f10, f12 and f14. The script compares the
digit-only test with the full witness table, then independently counts
all opposite-label pairs inside each family by packing the difference
of two ASCII rows into bits. The arithmetic generator remains shared.
