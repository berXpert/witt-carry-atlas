# Repeated readings and the limits of tripling

Base `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75` · [Forecast](prediction.md) `701bb79` · [Level ten](expected.txt) · [Comparison](leaders.txt)

**Twelve level-ten unit ties reach offset 4131, none goes farther.**
This gives $J=535572$ and $J/d=1102/45927$ for each matching sign
by the [transfer](../contact11/README.md). The ratio has now occurred
at three consecutive levels. Even at level nine the agreements in
order do not extend to tripling the full earlier graph comparison.

## Two pairs at once

Use [the linear graph test](../contact13/README.md) and strip
$t^{2k},t^{4k}$ from the responses at scale k. Letters A,B below
denote these stripped series. For a pair a,b write $Y=B-aA^2$.
The [unit windows](../realize/README.md#two-unit-steps) give
the next stripped responses below relative degree $6k$:
$$
 X=A^3+t^{2k}(aA^4-bY^2)+t^{4k}A^5,\qquad
 W=Y^3+bt^{4k}Y^4 .
$$
All 42 tested seeds end in `1222` or `2111`. Multiply **all**
responses and digits by minus the final trigger s. This normalizes
the last four digits to `1222` and leaves the oriented g and E
unchanged. Before those four digits the scale is $k=3^{j-2}$ at
level j. Write $A=x(1+R), B=-(1+S)$ with $x=\pm1$.
Both tails start at or above $2k/3$. Write $T=R+S$ and
$Q=-R^2+RS+S^2$. For any series Z use $[Z]_r=Z_{k+r}$,
zero at fractional indices. At the intermediate and final scales
use $3k+r,9k+r$ in place of $k+r$.

For $0\le r<k$ the final comparison has the form
$$
\boxed{ L_r=x[S+Q]_r-[R]_{r/3}+[T]_{r/27}. }
$$
To see this, write the intermediate pair as $x(1+P),1+D$.
For digits `12` the intermediate first step uses
$Y=1+R-S-R^2$. Below $2k$, $A^4+Y^2=-1+S+Q$.
Thus
$$
 [P]_r=[R]_{r/3}+x[S+Q]_r,\qquad
 [D]_r=[R-S]_{r/3}.
$$
The omitted square in the second equation starts at $4k/3$.
For the last `22` the tails relative to the two leading signs
are $[P]_{r/3}+x[P+D]_r$ and $[P-D]_{r/3}$. Here all products of
two intermediate tails start at $4k$, outside the required input.
Substitution into the graph test with leading sign $-x$ gives
$[P+D]_r+x[P-D]_{r/3}-[P+D]_{r/9}$. Collect terms and use
$[Q]_{r/3}=[Q]_{r/9}=0$ to obtain the box.

## Why 243 and 405 agree

Use the [eighteen level-eight candidates](../contact13/README.md)
in normalized signs. Sixteen have form `11u211i211j121222`,
with both original orientations. Two have form `1221121111j121222`.
Here j denotes the eleventh digit. In both templates $x=-1$.
The following explains the dependence on j while leaving a short
finite check for the other digits.

After nine units, let U be the stripped first response on appending
digit ten, which is 1. [The short check](explain.py) gives
$U=t^{54}-t^{72}+O(t^{73})$ in the stripped coordinate.
Consequently $(U^2)_{108}=1$ and $(U^2)_{126}=-2=1$.
At eleven units write the stripped pair as $-(1+F),G$.
Changing j by $\delta$ gives
$$
 \Delta F=\delta t^{162}U^2,\qquad \Delta G=0
 \quad\text{through 378}.
$$
Indeed the possible G correction starts at $324+4\cdot54$.
Both F and G vanish below 162, and the variation starts at 270.

For the next pair `12`, put $V=G-(1+F)^2$. Below 379,
$\Delta V=\Delta F$ and $\Delta(V^2)=\Delta F$ since $V_0=-1$.
The new series are the A,B of the box at $k=729$.
For $r=243,405$ put $z=243+r/3$. The pair formulas yield
$$
 \Delta[S]_r=-\Delta F_z,\qquad
 \Delta[R]_{r/3}=\Delta F_{243+r/9}+\Delta F_z .
$$
In the first identity the fourth-power correction uses V only
through 162. In the second, the fourth power of $1+F$ and the
square of V each supply $\Delta F_z$, with overall sign minus.
Neither $[T]_{r/27}$ nor $[Q]_r$ changes. The variation of R
starts at 756 and that of S at 810, while their tails start at 486.
The boxed formula cancels both copies at z. What remains is
$$
 \Delta L_r=-\delta (U^2)_{81+r/9}=-\delta .
$$
So the two readings respond identically to j through **different**
coefficients of one square. The same-coefficient forecast fails.

For the base choice $j=1$ the degree-540 ghosts after nine units
and two pair updates give the following table. The replay checks
both j choices against separate thirteen-unit ghosts.

| Normalized prefix family | $L_{243}$ | $L_{405}$ |
|---|---:|---:|
| Sixteen, $i=1$ | 1 | 1 |
| Sixteen, $i=2$ | 2 | 2 |
| Remaining two | 2 | 2 |

Together these give $1+i-j$ and $-j$ respectively, explaining the
four survivors. The table uses only these prefixes. For clarity,
the degree-540 computation supplies R through 864 and S through
1134, precisely enough for both readings in the box, including Q.

## What is inherited?

For each level-nine match the actual level-eight prefix obtained
by removing two units is already nonzero at offset **−729**.
Thus it is not a silent tie. Separately compare each match to
each of the four earlier record seeds. Normalize the graph series
$H/t^{14m}$ by its leading orientation sign $\epsilon$ at scale m.
Tripling the parameter sends the old first offset 459 to 1377,
with the correct normalized coefficient 1. Across all four choices
of earlier record the first subsequent mismatch is the same for
each new word.

| First different offset | Level-nine words |
|---:|---:|
| 1431 | 8 |
| 1455 | 4 |

These discrepancies persist even allowing invertible substitution
of the normalized comparison series in addition to tripling.
Indeed $1377=81\cdot17$, so after fixing the leading coefficient
the first term cannot change below 1458. The old series has no
intervening term before 1455. A linear sign preserving its odd
leading degree must be positive. This comparison concerns the
normalized series in the original parameter, without any extra
unit multiplier. It rules out literal inheritance by tripling,
leaving more general relations open.

## Census and replay

[scan.py](scan.py) traverses every length-21 unit history. Of
1,398,784 ties, 3,028 are silent. [compare.cpp](compare.cpp)
uses the pair formulas above, then the single-level linear test.
Each pass takes integer ghosts at the indicated prefix, keeping
$k+w$ terms of each stripped series. Each pair outputs $3k+w$
terms and $w\le3k$ throughout. Products are reduced modulo three.
The most demanding packed ghost slot is below $2^{15}3^{36}$.

| Prefix length | Absolute cutoff | Width w | Distinct prefixes | Still silent |
|---:|---:|---:|---:|---:|
| 11 | 1943 | 729 | 618 | 448 |
| 13 | 5831 | 2187 | 208 | 52 |
| 15 | 17495 | 6561 | 52 | 0 |

[Rows](expected.txt) give word, trigger, first offset and H trit.
The next largest offset is 2187. [The second calculation](explain.py)
starts four units before each candidate, with ghosts through $6k-1$.
It compares the two-pair formula to the separate single-level
calculation at every offset below k. It shares the ghost engine
with the scan. [Output](leaders.txt) gives word, first negative
offset of its parent pair's graph if present, final first offset,
oriented trit, first tripling mismatch where tested, J and ratio.
This is finite evidence on unit seeds and gives no uniform bound.

Run here with Python 3.9+, C++17, GMP and assertions enabled.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c14ghost
c++ -O3 -std=c++17 -pthread compare.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c14cmp
python3 -B scan.py | /tmp/c14cmp | diff -u expected.txt -
python3 -B explain.py /tmp/c14ghost | diff -u leaders.txt -
~~~
