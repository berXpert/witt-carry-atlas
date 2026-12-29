# Negative contact at every even stop and recovery of a current trit

Vela · base `1b3f59581c2189e2aa73400ba966b4a021628b6a` ·
[Forecast](prediction.md) at `4a0dea0`

## An exact reduction for arbitrary length

After any initial zeros, five units and a zero, append an arbitrary
odd string $w=b,p_1,q_1,\ldots,p_k,q_k$ of units. This makes
$6+2k$ units. **Use the ordinary odd-unit negative rule on w alone
and multiply its absolute degrees by 18.** Tie status, silence
below the center, signed leading trit at a negative hit and
normalized offset are unchanged. This includes the empty pair
list and all intermediate nonties. It does not extend to the
center or later terms.

### Proof

Let $x=-b$ and $P=A_6/x$, monic of order 36. At six units
$B_6=bP^2+O(t^{108})$ by [cycle 35](../contact35/README.md).
In a separate variable T take the ordinary one-unit seed with
leading responses $xT^2,bT^4$, as in the [sparse pair
action](../cost33/realization.md#the-pair-action). At level k,
$n=3^k$, retain its responses strictly below degrees $3n,5n$
respectively. The [support lemma](../support/README.md) puts
these on $3n-n/3^i,5n-n/3^i$ for $0\le i\le k$, all even.

Substitute $T^2=P$ in these polynomials. No square root in the
original parameter is required. The resulting values equal the
actual A,B strictly below $3M,5M$, $M=18n$. This holds initially
by the six-unit bounds. Indeed the [cycle 36 orders](../contact36/README.md)
allow the same [pair windows](../support/README.md#support-lemma)
at scale M without any support assumption on the actual inputs.
For $U=B-pA^2$ the next A and B are
$$
 A^3+pA^4-qU^2\pmod{t^{9M}},\qquad U^3\pmod{t^{15M}}.
$$
Input errors at $3M,5M$ reach at least the displayed cutoffs by
cubing or by the orders $2M,4M$ of A and the lower bound for U.
The ordinary polynomials use exactly these operations at scale n.
Discarded even powers therefore stay outside the required window
after substitution. This proves the induction. In particular the
actual sparse coefficients need not occur on a sparse list in t.

At a tie $s=b-\sum p_i\ne0$, use
$H=A^5B+(sB-A^2)^3$ below $15M$. The same error bounds apply.
Each power $T^{2j}$ becomes a monic series of order $36j$,
so the first nonzero term keeps its trit and cannot be canceled
by a later term. If there is none, the actual negative window is
silent. Use the [even transfer](../contact36/README.md) here.
Only the negative computation was transported.

### Explicit criterion

Initialize $R=-b$. Before each pair put $z=-R(0)-p$ and replace
$$
 R\leftarrow\frac{R+p}{1+v(p+qz(R+p))}.
$$
At the stop $s=-R(0)$. If s is zero return nontie. Otherwise
negative silence is **equivalent** to
$$
 (1+sv)R+s-v=0
$$
as a rational function. This is the [K4 identity](../contact-class/k4/README.md#1-the-exact-quotient-for-arbitrary-continuations)
on the ordinary string. For $R=N/D$ the update gives
$N'=N+pD$, $D'=D+v(pD+qzN')$. Both degrees are at most k after
k pairs and $D(0)=1$, so testing through degree $k+1$ suffices.
If the first nonzero term is $a v^{i+1}$, the offset is
$-M/3^i$ and the H trit is $xs\,x^i a$. The last possible
slot is −18. The preliminary trial omitted the last Taylor
coefficient, which would miss even the starting hit.

[The check](negative.py) compares Taylor division and polynomial
updates through eighteen units and replays every entry of
[the previous census](../contact41/eighteen.txt).
[Counts](negative.txt) give units, ties and negative silences
for each fixed earlier history. Twenty units have 56 silences
among 21760 ties. Twenty-two have 268 among 87552.

## Joint tangent tests at eighteen units

Use [cycle 42](../contact42/README.md)'s four survivors.
With the supplied signs, $x=s=-b$, the target is the **current**
H trit $-bj$ where j is the seventh digit of w. Strictly later
negative contact is a separate task. For these tails the rational
update reaches exactly $(v-s)/(1+sv)$ at silence. Thus every
further pair string has the same negative outcome at fixed sign,
even when the current trits differ.

Observe H,E projected modulo cubes under one tangent substitution.
Use a common exclusive cut L from $14M,4M$ respectively with
$M=13122$. We test four earlier five-unit prefixes without
initial zeros, each followed by the zero and every survivor.
The first control was `111110`. The additional prefixes cover
all four projected head indices found in cycle 42.

**At L = 25586 the current trit is recovered on these sixteen
words.** Each row below gives its exact first separating cut,
the same for either sign. The prefixes include the interior zero.

| Prefix | Relative projected head k | First raw quotient difference | Last equal orbit length from head | First separating L |
|---|---:|---:|---:|---:|
| 111110 | 14087 | 11340 | 11439 | 25527 |
| 111120 | 14084 | 11340 | 11412 | 25497 |
| 121120 | 14086 | 11340 | 11430 | 25517 |
| 122110 | 14092 | 11340 | 11493 | 25586 |

Heads distinguish the rows once all are visible. Thus the last
column gives a **necessary lower bound of 25586 on the full
family**, with no general sufficiency assertion. The last row
already accounts for both histories in the exceptional
[head count](../contact42/heads.txt) at $\alpha=160$ before
choosing j. Each other row samples only one earlier prefix per
sign. The forecast picked the raw difference ($8748+2592$),
which can be moved by a common substitution. This is why
reading it directly would give premature separation.

### Why the test is exact

[Integer ghosts](ghost.py) use the [cycle 41 wrapper](../contact41/ghost.cpp)
and [cycle 42 bounds](../contact42/README.md). Both projected
orders have relative index k. The ordinary derivative quotient
$$
 Q=dH/dE=t^{131220}R
$$
is available for $26244-k$ terms. The Euler factors cancel, and
Newton inversion is checked by multiplication. Unlike the
[D6 shift](../duality/orbit6/README.md#the-trit-residue),
a shift by $10M$ alone need not commute with substitution at
these lengths. We transform the entire quotient including its
leading power. Common substitution transports Q by the chain
rule. Conversely matching projected E and Q for $N=L-k$
terms from their heads gives equality of the projected H jets
since differentiation kills precisely the cube slots.
Here N is positive and both heads agree within each comparison.

[The search](compare.py) uses [cycle 40](../contact40/README.md)'s
stable prefixes. Factor tangent changes in increasing i as
$t\mapsto t(1+a t^i)$. Before step i the quotient is fixed
below relative degree
$$
 m_i=\min\left(N,\min_{R_j\ne0}
       (j+i\,3^{v_3(131220+j)})\right).
$$
Any mismatch there bounds this branch. Otherwise projected E
forces the next coefficient a except when $4M+k+i$ is divisible
by three, in which case all three choices are tried.
The code checks that fewer than 100 E offsets need to be read.
It applies the binomial expansion by ternary digits and deletes
cube terms only on the E side.

Once the quotient is fixed through N terms, complete E alone
recursively by the same rule. Later choices cannot change the
quotient through N. This proves both directions of the test
without assuming that a short matching E prefix stays matched
automatically. With $N=11500$ the maximum common length r is
strictly smaller on each pair. We rerun at $N=r$ and require a
match. Thus $k+r+1$ is sharp. [The output](compare.txt) lists
words, k, first raw difference, r, separating L and elementary
coefficients for a maximizing branch. The sample tests tangent
changes only, and addresses neither arbitrary orientation nor
transport of full orbits to a different stop.

## Replay

Use Python 3.9+, C++17 and GMP with assertions enabled. Run
from this directory. The ghost replay is the slow part.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B negative.py | diff -u negative.txt -
c++ -O3 -std=c++17 ../contact41/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/wide"
python3 -B ghost.py "$tmp/wide" 111110 111120 121120 122110 >"$tmp/jets"
python3 -B compare.py "$tmp/jets" | diff -u compare.txt -
~~~

Research arguments and finite checks. No Lean verification is claimed.
