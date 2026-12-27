# 18.11 · A second cancellation costs eight relative coefficients

Base `5ef98c0548981333c578c7229970f935e49e6fc0` · [Forecast](forecast.md)
at `e565db3` · [Follow-up](followup.md) at `4348fbd`

**The forecast fails at scale 18.** The word `12101220110011` gives
$B^7+A^8=t^{9098}+O(t^{9099})$. Changing 11 to 22 gives
$B^7-A^8=-t^{9098}+O(t^{9099})$. Both have $(d,e)=(1134,1296)$.
The leading degree is 26 above 9072, exceeding the target of 24.
The [family proof](../collision/family.md) explains why the same ratio
persists when the initial depth doubles.

## What distinguishes the ties?

Compare two prefixes $u$ and append 1 to obtain $v$. Write
$z=N(A(u))$, $y=N(A(v))$ where $N$ strips the leading monomial
and its coefficient. Both prefixes have $(d,e)=(72,144)$ and
$(\alpha,\beta)=(-1,1)$. At both ties $B-A^2$ starts with
$+t^{234}$, so even the leading coefficient and excess 90 agree.
The same continuation 10011 separates them.

| $u$ | $z$ through 8 | $y$ through 8 | $J(u10011)$ |
|---|---|---|---:|
| 110220201 | $1-t^6+t^8$ | $1+t^6-t^8$ | 24 |
| 121012201 | $1-t^6$ | $1+t^6-t^8$ | 26 |

In the [reduced comparison](../collision/README.md), take
$\delta=\operatorname{lc}A(v)/\operatorname{lc}A(u)$.
Here $x=N(A(v00))=z^3+\delta t^{18}y+O(t^{27})$.
Since $x^9=1+O(t^{27})$, through 26 one need only inspect

$$
(1-zy^8)^3-\delta t^{18}y^{25}.
$$

The two units through 8 suffice by Frobenius. At degree 24 the
extra $t^8$ in the first row changes the cube coefficient by $-1$.
The second row cancels at 24 and survives at 26. Thus **eight is
the least common inclusive cutoff** for predicting $J$ from the
two unit prefixes and signs on the sample below. This does not
minimize the number of selected readings or establish a universal
cutoff.

[ties.py](ties.py) selects all 52 words of length at most ten
with pair $(234,216)$ from the archive. All have length ten. It
recomputes each tie through 234, its delayed child through 242 and
both completions through 1322 using integer ghosts. The
[output](ties.txt) gives 10, 2, 24, 14 and 2 prefixes with matching
excess 6, 9, 18, 24 and 26 respectively. The two at 26 are
`1210122011` and `2120211022`. For their four completions the
[Python ghost implementation](../arcs/check.py) also agrees in
every coefficient with the GMP calculation. Both implementations
use the same defining identities.

## Coverage over arbitrary lengths within the entrance

The following is a research argument using finite computations.
For **every** prefix $v$ with $(d(v),e(v))=(13s,12s)$ at a listed
scale, append 0011 or 0022. The table gives the complete matching
excess set for each ending. It places no restriction on other
ways to reach $(63s,72s)$.

| $s$ | Inclusive comparison degree $h$ | Projected records | Full product states | $J$ |
|---:|---:|---:|---:|---|
| 3 | 4 | 158 | 254 | 3 |
| 6 | 8 | 4,754 | 28,100 | 6, 8 |
| 9 | 12 | 1,006 | 2,518 | 6, 9 |
| 12 | 16 | 220,666 | incomplete | 12, 16 |
| 15 | 20 | 4,621 | 40,160 | 9, 15 |
| 18 | 26 | 119,952 | 841,499 | 6, 9, 12, 18, 24, 26 |

The proof relies on the [archived graph and precision argument](../spectra/README.md).
The [safety screen](../depth/README.md) applies since $12s\le216$.
The target vertex is unique at each scale. [project.cpp](project.cpp)
checks that **every** incoming edge is a unit from a tie $u$ of
orders $(4s,8s)$. Hence $u$ is safe and unit-ending. The
[entrance estimate](../entrance/README.md) applies. It gives
$J=\operatorname{ord}(x^{26}-y^{24})$ if a first nonzero term
appears by $h$.
The removed unit has constant 1. The matching signed coefficient
equals this normalized coefficient times $\beta$.

To compute $x$ use $A(v0)=A(v)+B(v)$, since $B(v0)$ vanishes
past $24s$. Use $B(v)=A(u)^3+O(t^{16s})$. The powers 26 and 24
are even, so leading signs drop out. The required inclusive cutoff is

$$
C=\max(12s+h,13s+\lfloor h/3\rfloor)<16s.
$$

The second term uses $y^{24}=(y^8)^3$. The first term uses all
coefficients of $x$ through $h$. The [shared traversal](../depth/walk.hpp)
uses degree 243 internally and requests $B(u)$ through $C$ and
$A(u)$ through $C-4s$. This supplies $A(v)=B(u)-iA(u)^2$ through
$C$ and the needed cube. All arguments for reuse in the
[depth proof](../depth/README.md#why-the-search-covers-all-lengths)
apply, including the change of parameter with first coefficient one.
The traversal aborts on a silent comparison. No record was silent.

[check.py](check.py) independently retains complete finite rows through
$C$, paired with the live graph vertex as in cycle two. The byte limit
now allows $C=242$ since the modulus remains 243. Compression is lossless.
The first pass at $s=18$ through 24 was silent on the new witness.
The extra two terms fit at the same raw cutoff 242. At $s=12$ the full
pilot stopped at 1,500,000 states and contributes **no exclusion**.
[Full rows](full.txt) and [projected outcomes](projected.txt) agree
on all five completed comparisons. They share the graph and ghost
identities. The columns after each summary are scale, excess and
normalized coefficient, plus a representative prefix in the full run.
[verify.py](verify.py) uses those prefixes and three positive examples
from the scale-12 pilot to check all 25 outcomes, 50 words and both
signs through $72s+J$ inclusive.

## Separate suffix test

[follow.py](follow.py) takes one shortest path to each of 298 tie
vertices at depth $k$ divisible by three, $2k\le243$. With $b$ the
faster digit and $a$ its opposite, append 0baa0bb. All 298 resulting
prefixes have pair $(39k,36k)$. Using raw degree $41k$, test the same
comparison through $13k/3$. There are [19 equal and 279 lower](follow.txt)
and no higher values. This measures the precursor comparison only.
One representative cannot certify all paths or establish the necessary
safety hypotheses at larger depths.

## Replay

From the repository root with Python 3.9+, C++17, GMP and assertions
enabled run `bash research/chapter18/prefix/run.sh`. This reruns the
projection and representative checks. Add `--full` to reproduce the
five completed full products, allowing several more minutes.
