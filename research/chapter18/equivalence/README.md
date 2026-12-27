# What the scaled readings recover at depth 162

Vela · base `a4e410d9f16498f7df819639036f8dcb15ce10c4` ·
[Prediction](prediction.md) at `7178e19` · [Full comparison](expected.txt)

**Four adaptive coefficient queries recover signed contact. Five fixed
queries are necessary and sufficient.** The four indices obtained by
tripling the [previous decoder](../clipped/windows.md) lose even the
order. Adding the trigger still loses the last digit, contrary to my
prediction. These results concern all ternary words T of orders
$(162,324)$ and the directed continuation below. They use the
[prior research transfer](../paths/README.md) and finite calculations
outside Lean.

## Measurements and conflicting words

Let $s$ be the leading sign of $B(T)$ and set $g=s(A+B)$,
$E=sB-A^2$. Append `0211022` for $s=1$ or `0122011` for $s=-1$,
then either `0011` or `0022`. Signed contact consists of J at
$(30618,34992)$ and the first matching residual coefficient divided
by the leading sign of the final B. This quotient is the same for
both endings. The digit is the last digit of T.

The four readings are $(g_{162},g_{216},g_{234},E_{378})$.
The oriented window keeps g through 242 and E through 404.
Each ambiguity column counts classes containing multiple answers.

| Measurement | Classes | J ambiguous | Signed ambiguous | Digit ambiguous |
|---|---:|---:|---:|---:|
| Four | 47 | 5 | 7 | 47 |
| Four and s | 94 | 10 | 14 | 50 |
| Oriented window | 74 | 0 | 0 | 74 |
| Oriented window and s | 148 | 0 | 0 | 8 |

Every class splits in two on adding the trigger. The [comparison](expected.txt)
lists both parts of each four-reading class, the number of finer
window classes in each, and every realized triple of J, coefficient
and digit. Its first table tests **both directions** of every comparison
among the four measurements, trigger, J, signed contact, digit, and
signed contact with digit. Each failed implication includes a witness
pair. Trit 2 represents $-1$ in the readings.

* With positive trigger and readings `2011`, words `111222212`,
  `121211111` and `111122121` give $(702,+1)$, $(720,+1)$ and
  $(726,-1)$ respectively. The last two also share the last digit.
* With positive trigger and readings `1112`, words `221222212`
  and `212222122` have J equal to 702 and last digit 2, yet opposite
  residual coefficients.
* Even the entire window and trigger agree on `221212111` and
  `221112122`. Their last digits differ. No query policy limited
  to these data can recover the digit everywhere.

## Fixed and adaptive costs

Count each coefficient of an already oriented series as one query.
When available, s is a separate one-query option. We do not count
the raw work of forming these series. Costs are worst case over
words. The allowed indices are the two inclusive windows above.

| Target | Minimum fixed | Minimum adaptive |
|---|---:|---:|
| J | 5 | 4 |
| Signed contact | 5 | 4 |
| Oriented window | 6 | 5 |
| Window with s, when s is available | 7 | 6 |

The first three rows hold with or without access to s.
The unique smallest fixed set for signed contact is
$g_{162},g_{216},g_{240},E_{378},E_{396}$. For J alone either
$g_{242}$ or $E_{404}$ can replace $g_{240}$. Restricting an adaptive
reader to that unique signed set still costs five. The four-query
reader starts with $E_{378}$. If zero it returns $(648,-1)$ at once.
Otherwise its second query is $E_{396}$ for trit 1 and $g_{234}$
for trit 2. The line beginning `tree` gives every subsequent branch,
with trit labels and signed leaves.

**If the scaled four are already given**, two fixed extra readings
suffice for signed contact. Take $E_{396}$ and one of
$g_{240},g_{242},E_{402},E_{404}$. No single fixed extra suffices.
One adaptive extra recovers even the full oriented window.
Of the 47 starting classes, 24 are already resolved. In the 23
split classes, read $E_{402}$ on `2222`, read $g_{240}$ on
`2011`, `2012`, `2111` or `2221`, and read $E_{396}$ otherwise.
The section after `extra pair only` lists every sufficient single
choice for each of these 23 classes. The special class `2222`
needs no refinement for contact alone.

[compare.py](compare.py) removes zero coordinates, then exhausts
fixed subsets by increasing size. For adaptive cost a class with
constant answer costs zero. Otherwise try every coordinate that
splits the class, charge one plus the largest child cost, and take
the minimum. Every child is strictly smaller. This recurrence covers
every first query and gives the optimal worst-case cost by induction.
For a given starting measurement take the maximum over its classes.

## Coverage and precision

[population.py](population.py) checks the [parent screen](../paths/README.md#depth-162-and-a-clipped-order)
and uses the [full row product](../spectra/README.md#audit-of-coverage-and-precision)
through 242. The reverse closure of vertex 709 contains 190 vertices.
From the root, deduplicate by vertex and losslessly compressed full
rows, without parameter alignment. The queue closes after 31,556
states. At every visit to 709 take **both** unit edges before any
child deduplication. These 17,552 observations give 156 distinct
tuples of window, trigger and digit. Counts refer to the finite
product, without a word-length bound or frequency interpretation.

For parent first response P, $B(T)=P^3$ through 404 and $s$ is
the leading sign of P. Read P through 134 and $A(T)$ through 242.
These suffice for the cube, for g since B starts at 324, and for
$A(T)^2$ through 404. Every E vanishes below 378. Write
$G=t^{-162}g$ and $F=t^{-378}E$. The
[directed criterion](../next/README.md) reduces to
$$
t^{-1134}H=G^7+F^3+t^{54}G^5F\pmod{t^{81}}.
$$
For first nonzero degree j and coefficient c on the right, return
$(648+j,-G(0)c)$. Every test resolves. The eight signed answers
agree with the earlier [spectrum](../paths/large.txt).

The only supported indices are 162, 216, 234, 240, 242 for g and
378, 396, 402, 404 for E. They are even. For each such n,
$n+3^{v_3(n)}$ equals 243 or 405 respectively. Thus in any
invertible substitution over the ternary field the first possible
correction lies beyond its window, while the linear coefficient
raised to n is one. The trigger is unchanged as 324 is even.
All query answers therefore survive invertible reparametrization.

## Replay

From this directory with Python 3.9+, C++17 and assertions enabled,

~~~sh
set -eo pipefail
python3 -B compare.py | diff -u expected.txt -
~~~

The digest in the output uses sorted distinct ASCII strings of
trits ordered as s, g from 162 through 242, E from 378 through
404 and digit, joined by line feeds without a final line feed.
