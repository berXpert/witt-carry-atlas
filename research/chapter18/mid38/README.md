# Shared positive words for adjacent slots

Cycle 38 · base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8` ·
[forecast](prediction.md) · [costs](counts.txt) · [word checks](checks.txt)

**Research theorem.** For either first sign the [four-trit
coverage length](../mid37/README.md) satisfies
$$
 5m+5<N_m(\ell)
    = O\!\left(\frac{m^2\log\log m}{\log m}\right).
$$
The lower bound is inherited. The upper bound uses shared letters
in the descending swaps. It holds at every sufficiently large
exact pair count with the stated asymptotic cost. Linear length
remains open.

After first unit $-\ell$ and n further unit pairs let $M=3^n$.
Prescribe the sparse lists $X_i=A[3M-M/3^i]$ and
$Y_i=B[5M-M/3^i]$ through m in the original parameter, with
$X_0=\ell$. Prescribe both midpoint trits $A[3M],B[5M]$
and both readings of $A[3M+1]$, one without initial zeros
and one common to all positive zero counts. As in
[cycle 36](../mid36/README.md), one unit string works
simultaneously across zero counts.

## What is shared

A single parameter h moves a word U between two complementary
powers of a short word V. Each ternary digit j of h changes
its first coefficient at a different slot $i+3^j$. A pair
of such families controls both columns of data at those slots.
By interleaving the families we cover **adjacent** slots.
At width twelve the [finite construction](blocks.py) uses
these sets after slot one:

| i | Assigned slots | Free trits across both families |
|---:|---|---:|
| 1 | 2, 4, 10 | 6 |
| 2 | 3, 5, 11 | 6 |
| 5 | 6, 8 | 4 |
| 6 | 7, 9 | 4 |
| 3 | 12 | 2 |

The assigned sets are disjoint. The words need not commute.
The construction relies on the **first change** of each digit.
It does not triangularize two fixed surviving matrices, the
method excluded by [cycle 37](../mid37/README.md#why-the-interpolation-blocks-cannot-simply-be-replaced).

## Positive words for individual matrices

Use x for sparse slot number and $O(d)$ for a matrix divisible
by $x^d$. Products are in matrix order, so the rightmost word
acts first. Use the [positive returning words](../mid36/README.md#higher-slots-using-positive-words)
on $Y_0=0$. Each fixes either zero or $(1,0)^t$ at the midpoint
and preserves both offset readings. Write
$$
 H=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 K=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 S=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
We need matrices $I+x^tD+O(t+1)$ for $D\in\{H,K,S\}$.
For $t=c3^a$ with c of b ternary digits they cost at most
$$
 378 t\,18^{\lceil\sqrt b\rceil}                         \tag{1}
$$
pairs. Here and below an inverse used in a congruence must
be implemented with positive letters.

To prove (1), split the b digits into at most
$r=\lceil\sqrt b\rceil$ groups of width at most r, retaining
the original positions in t. Drop empty-valued groups.
The resulting degrees decrease strictly and sum to t.
For one group use cycle 36 directly. Otherwise use the
[descending differences](../mid37/README.md#descending-differences)
to produce words P,Q with $Q-P=x^tD+O(t+1)$. Start from
a zero and positive choice for H or K at the first degree.
For a later degree d insert an S word W of that degree,
replacing P,Q by $PWQ,QWP$ to apply the bracket with S.
It exchanges H and K. For final direction S use the bracket
of H with K at the last insertion instead. Choose the starting
direction accordingly. The resulting P and Q have the same
factor counts by degree and direction and fewer than $2^r$
cycle 36 factors each.

Use $QP^{-1}$ through degree t. Invert P factor by factor
in reverse order. For a factor of degree $d=f3^s$, $f<3^r$,
use $J-1$ repetitions, where J is the least power of three
with $Jd>t$. Indeed $(I+T)^J=I+T^J$, so this is exact
modulo $x^{t+1}$. Together with the corresponding Q factor
this uses J copies at equal cost per copy. By cycle 36 each
costs at most $126 f^3 3^s$ and $J\le3t/d$. The total per
factor is at most $378 t 3^{2r}$. This proves (1), including
the simpler one-group case. All the actual letters preserve
the arithmetic trits, independently of the sparse congruence.

## Moving several digits together

Let the anchor i be a sum of decreasing degrees
$d_1,\ldots,d_a$, each larger than the sum of all following
ones. Contiguous groups of ternary digits in i have this
property. Put $k=d_1$. Use (1) to obtain
$U=I+x^kD+O(k+1)$ for H or K and the 14-pair
$V=I+xS+O(2)$ of cycle 36. Choose N a power of three
at least $3k$ and at least three times the largest
assigned $3^j$. For $0\le h<N$ start with
$$
 A_h=V^hUV^{N-h},\qquad B_h=V^hU^2V^{N-h}.
$$
For each successive degree $t=d_2,\ldots,d_a$ take
$W=I+x^t S+O(t+1)$ by (1) and replace
$$
 (A_h,B_h)\longmapsto (A_h W B_h,\ A_h W^2 B_h).
$$
Use the final **first** word. Its length is independent of h.

Suppose $h'-h=\delta b$ with $b=3^j$ and $3\nmid\delta$.
At the start $A_{h'}$ is conjugate to $A_h$ by
$V^{\delta b}=I+\delta x^b S+O(b+1)$ since $S^b=S$.
This identity also holds for negative $\delta$ as a formal
series calculation. Writing $\Delta$ for the change from h
to $h'$, we obtain
$$
 \Delta A=\delta x^{k+b}[S,D]+O(k+b+1).
$$
The product $AB=I+O(3k)$ because $V^N=I+O(N)$ and
$U^3=I+O(3k)$. It is also conjugated, so
$\Delta(AB)=O(3k+b)$, zero through the desired slot $i+b$.

Here is the propagation check. After the degree u, let q be b
plus the sum of degrees consumed. Maintain
$$
 A,B=I+O(u),\quad AB=I+O(3u),\quad
 \Delta(AB)=O(i+b+1),\quad \Delta A=x^q F+O(q+1).
$$
Then $\Delta B=-x^q F+O(q+1)$, by expanding the product.
Also $BA=A^{-1}(AB)A=I+O(3u)$ and its variation is zero
through $i+b$, since $q+3u>i+b$. For the next degree
$t<u$, write $AWB=AB+A(W-I)B$. The change of the second
term starts at $q+t$ with coefficient $[F,S]$. The product
of the two new words is
$$
 AB+A(W^3-I)B+AW(BA-I)W^2B.
$$
It is $I+O(3t)$ and its variation again vanishes through
$i+b$. Indeed $q+3t>i+b$ because the remaining sum after
t is smaller than t. This proves the induction.

Since $[S,H]=-K$, $[S,K]=-H$ and subsequent brackets with
S exchange H and K, we can choose the initial D so the
first change in the final word is $-\delta H$ or $-\delta K$
at $i+b$, as desired. This holds for arbitrary settings of
earlier digits. No independence of the later coefficients
was assumed.

## Adjacent slots and length

For a dyadic interval $[M_0,2M_0)$ with $M_0\ge64$ choose
the largest $R=5^r$ with $2\cdot3^{4R/5-1}\le M_0$, $r\ge1$.
Then $R=\Theta(\log M_0)$. The first $4R/5$ powers of
three, starting at one, cover the units modulo R. Indeed
3 has order four modulo five and $3^4-1$ is divisible
by five exactly once. Taking a fifth power increases that
valuation by precisely one by binomial expansion. Thus
the order modulo $5^r$ is $4\cdot5^{r-1}$.

For each slot s in the interval choose $3^j$ congruent to s
if $5\nmid s$, otherwise to $s-1$. The anchor $i=s-3^j$
is in $[M_0/2,2M_0)$ and congruent to 0 or 1 modulo R.
There are $O(M_0/\log M_0)$ anchors. At each use two
families, one per direction. Distinct assigned slots
give distinct ternary digits. The [modular replay](cover.py)
checks the first four full intervals.

Each family costs $O(M_0\log\log M_0)$. To see this, read
the ternary digits of i from the left. After h digits take
$1+\lfloor h^2/9\rfloor$ more, clipping the last group.
Here h counts consumed digits, distinct from the rotation
parameter. For b digits so grouped, $\lceil\sqrt b\rceil
\le h/3+2$. If i has L digits the group degree is below
$3^{L-h}$. Each required direct word costs $O(i)$ by (1)
since $18^{1/3}<3$. The initial rotation also costs $O(i)$
using the least admissible N. Every insertion at most
doubles the longer length and adds $O(i)$. After h reaches
18, each full step sends $h/9$ to at least $(h/9)^2$.
Thus $2^a=O(\log L)$, proving the family bound. Empty
groups can be discarded without increasing a.

Concatenate all families in any fixed order, using the
previous direct controls for the bounded initial interval
and truncating the final interval as needed. A change at a
given slot remains the same there under surrounding matrices
with constant term I. Set trits in increasing slot order by
comparing the current full product to the target. H and K
act independently on $(\ell,0)^t$. This gives a bijection
from the $2m$ free control trits to the positive coefficients
for every fixed input with those constants. Use the same
[41-pair allowance](../mid36/README.md#assembling-a-word-of-any-sufficient-length)
to reach the initial fiber, set the arithmetic trits and
realize the desired final second constant. Summing the
interval costs, dominated up to a constant by the last,
proves the stated bound.

**Limit for this method.** Each rotation parameter controls
at most $1+\lfloor\log_3 m\rfloor$ assigned trits. A family
touching slot $s>m/2$ uses $\Omega(m)$ pairs since its
length includes $14N$ and $N\ge3\max(d_1,s-i)$ with
$i<2d_1$. Concatenating these families with distinct
assigned digits for the upper slots therefore costs
$\Omega(m^2/\log m)$. This is a limitation of the given
parameterization. The unrestricted lower bound remains linear.

## Finite replay

[blocks.py](blocks.py) uses a greedy finite cover instead of
the asymptotic residue cover. It chooses the largest remaining
group, breaking ties by least final slot then least anchor.
It tries every contiguous grouping for the direct and shared
words and can revert to the previous independent controls
on a group if cheaper. [counts.txt](counts.txt) reports m,
previous cost, selected cost and shared group count, then
cost and group count with sharing forced beyond slot one.
All costs include 41 pairs. At width twelve the result is
5249 pairs versus 13733, or 24 independent control trits
per 5208 central pairs. At width 42 the costs are 104999
and 256451. At width 729 they are 38146653 and 191677205.
The latter two are length calculations.

[check.py](check.py) verifies the 126 direct matrix slopes
through degree 42 and 164 single-digit changes at opposite
background settings on that width's forced shared schedule.
Two bit planes store the signs of the coefficients of each
matrix column. The actual word check uses the sparse and
midpoint recurrence and both offset readings. It covers all
[four previous holes](../mid37/controls.txt) at the selected
bound and seven pairs later, and six width-twelve targets
at the bound and three or five pairs later. There is no
additional claim on later offsets, derivatives, or contact.

Run from here with assertions enabled.

~~~sh
set -eo pipefail
python3 -B cover.py | diff -u cover.txt -
python3 -B blocks.py | diff -u counts.txt -
python3 -B check.py | diff -u checks.txt -
~~~
