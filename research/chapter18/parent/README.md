# Last-digit recovery by comparing the two unit children

Base `ef17ce16c0a21933c879eefc7cd8bb10ed989f3f` · [Prediction](prediction.md) · [39-row table](expected.txt)

**The parent coefficient at degree $72k$ is the missing value.**
Each parent has two unit children. Their oriented readings at $72k$
are distinct and omit precisely that oriented parent coefficient.
Five combinations of the child readings are constant across the two
children. In the [joint census](../scaling/README.md), they recover
all omitted window coordinates by the formulas below and restrict the
missing value to one or two possibilities. Only 32 of 191 joint
profiles require a further order test in this procedure.

## Algebra at any positive integer scale k

Use $A,B$ for the parent and $A_b,B_b$ for its child by digit
$b=\pm1$ in $\mathbf F_3$. Assume orders $(36k,54k)$ for the parent,
$s=\operatorname{lc} A$, and
$$
 A_b=B-bA^2,\qquad B_b\equiv A^3\pmod{t^{144k}}.
$$
The unit-step identity and [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
give these under safety and a unit ending, with $P=108k$ and
$n=144k$. In particular $s=\operatorname{lc} B_b$ for both children.
Put $g=s(A_b+B_b)$, $E=sB_b-A_b^2$. Assume g vanishes strictly
between $54k$ and $72k$, and E below $126k$. Write
$(u,v,w,z)$ for g at $k(54,72,78,80)$ and $(r,p,q)$ for E at
$k(126,132,134)$. Write $a,f$ for g at $242k/3$ and E at
$404k/3$, respectively, interpreting nonintegral indices as zero.

We have $g\equiv s(B-bA^2)$ below $108k$ and
$E+g^2\equiv sA^3$ below $144k$, since the cross term with $B_b$
starts at $162k$. Frobenius forces A to vanish strictly between
$36k$ and $42k$. At offsets $6k,8k,26k/3$ above $36k$, the
coefficients of $sA$ are respectively
$$
 R=r-uv,\qquad Q=p-uw,\qquad h=q-uz.
$$
Indeed at the corresponding tripled degrees the square of g
contributes just the cross term with u, and $2=-1$. Similarly
$f-ua=sA_{404k/9}$, zero for $k=1,3$. For $k=1$ also $h=0$.

Denote the coefficients of $sB$ at $k(72,78,80,242/3)$ by
$M,N,O,D$. In squaring A at those degrees only the leading square
and its cross terms can enter. Hence
$$
 u=sB_{54k},\quad v=M-sb,\quad w=N+sbR,\quad
 z=O+sbQ,\quad a=D+sbh.
$$
These are translations along one line. Thus
$$
 K=(u,R,Q,w+vR,z+vQ)=(u,R,Q,N+MR,O+MQ),\qquad
 L=a+vh=D+Mh
$$
are independent of b. The two children have $v=M\pm1$ and
**$b=s(M-v)$**. With direct access to the parent this formula only
needs the unit identity, the two parent orders and the indicated
precision for $B_b$. The additional gap assumptions allow inference
from the child alone on the calibrated domain.

There is another way to see why a long silence can affect only one
sibling. Below $144k$,
$$
 E_b\equiv sA^3-B^2-bBA^2.
$$
The omitted fourth power starts at $144k$. For opposite digits
the discrepancy difference has order exactly $126k$. If one child
is silent there, the sibling has a nonzero discrepancy at that degree.

## Recovering the missing value without seeing the parent

The following dependencies are **finite facts** of the two censuses
at $k=1,3$. They are stronger than the algebraic identities alone.
Use 2 for $-1$ and compute K from $u,v,w,z,r,p$ in the order above.

1. Read $h,L$ and the set of M values in the [table](expected.txt).
   Then $q=h+uz$, $a=L-vh$, $f=ua$. This explains the three
   omitted coordinates without using the trigger or any order test.
2. Exclude $M=v$. Of 39 K values, 33 already have one candidate
   before exclusion. For the six with two candidates, only one
   v is shared between their possible children.
3. For that shared v, use $V=\min(3\operatorname{ord}E/k,412)$.
   The two final columns give the disjoint V sets in candidate order.
   Return $b=s(M-v)$. Here $r=p=q=a=f=0$ on every case needing V,
   so the earlier oriented windows cannot make that choice.

For example `111212111` and `122211212` at $k=3$ have $s=1$,
$K=20110$, $v=0$. They have identical windows through g degree 242
and E degree 410, and both give $J/k=216$ and normalized coefficient
$-1$. Their parent coefficients M are 1 and 2. The first has
$V=411$ and the second $V=412$. For this K and v a reading of 405
would also select 2. The two parents are distinct, as required
by the sibling difference formula.

## Checks and limits

[check.py](check.py) takes the [joint lookup](../scaling/joint.txt)
and [extended windows](../decoder/expected.txt), reconstructs the
39 rows, checks that each M admits precisely both other v values
and replays all 209 scale-labelled profiles. It checks the recovered
digit, omitted coordinates and the four-term signed contact test.
It independently computes the parent responses of the 161 larger
representatives using the integer ghost equations. To reproduce
from this directory with Python 3 and assertions enabled, run

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~

The coverage claim inherits the archive, safety and finite row bounds
of [the two-scale calculation](../scaling/README.md). The parent
reduction at depth 162 is [here](../paths/README.md#depth-162-and-a-clipped-order).
At depth 54 the script checks all 15 parent vertices have orders
$(36,54)$, are reached only by units and supply both unit children
to the 11 targets, with no incoming zero edge to a target. The measurements are invariant under invertible
parameter changes on the support proved by the finite censuses.
The table is fitted and checked on those same censuses, with no
claim of generalization to a new scale. In particular $9\mid k$
allows a new term $sA_{404k/9}$ in the last discrepancy coefficient.
No new-scale experiment or Lean proof is included here.
