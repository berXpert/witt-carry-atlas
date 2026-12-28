# Varying the first coefficient after the midpoint

Cycle 36 · base `b14612eed364c772da6818fade787834ab8d18c2` ·
[frozen prediction](prediction.md) · [lifting forecast](lift.md)

**Offset one already varies.** Fix any first unit $-\ell$,
followed by n pairs of units, and put $M=3^n$. In the original
parameter use the [joint targets](../mid35/README.md)
$$
 X_i=A[3M-M/3^i],\quad Y_i=B[5M-M/3^i]\quad(0\le i\le m),
 \qquad (u,v)=(A[3M],B[5M]).
$$
Here $m\le n$ and $X_0=\ell$. At the next offset write
$\alpha=A[3M+1]$ and $\beta=B[5M+1]$.

**Research theorem.** From five units on $\beta=0$ and
$\alpha$ takes just two possibly different readings per unit
string, $\alpha_0$ without initial zeros and $\alpha_+$ common
to all positive initial zero counts. At every sufficiently large
exact n one can prescribe **all four trits**
$(u,v,\alpha_0,\alpha_+)$ freely over any fixed sparse target,
including arbitrary $Y_0$. A single unit string realizes the
prescription across all zero counts. The construction below
uses $O(m^{1+\log_2 6})$ pairs. This is an upper bound on
sufficient length. The optimal rate is open.

## Controls and recurrence

The following [degree-46 calculations](low.txt) have two
pairs after the first unit, hence $M=9$. Every sparse slot
is included.

| Units | X | Y | $(u,v)$ | $(\alpha_0,\alpha_+)$ |
|---|---|---|---|---|
| 22112 | 111 | 220 | 12 | 12 |
| 22212 | 111 | 220 | 12 | 20 |
| 11112 | 201 | 220 | 12 | 10 |
| 11212 | 201 | 220 | 12 | 02 |

For the pair p,q write $z=Y_0-p$ for the updated constant.
At inputs with at least five units,
$$
 \beta'=0,\qquad
 \alpha'=p\ell(1+qz)\alpha+qz\beta.
$$
Indeed the [midpoint calculation](../mid35/README.md#midpoint-propagation-and-a-seed-exception)
uses $A^3+pA^4-q(B-pA^2)^2$ and $(B-pA^2)^3$.
The same expansions hold one degree further since the
[auxiliary bounds](../delay15/README.md#uniform-auxiliary-window)
and subsequent unit terms start at least at $10M$ and $16M$
respectively, with $M\ge9$. Cubes have no coefficient at
the requested degrees. Two positive stripped offsets start
at $4M/3>M+1$ by [sparse support](../support/README.md).
Thus only the constant times the offset $M+1$ enters the
products. Equivalently this is the [two-array recurrence](../cost25/README.md#two-vanishing-multipliers)
at index one.

[The seed check](low.py) runs the [scaled machine](../../../exploration/coverage08.py)
through degree 46 inclusive and compares the complete states
after 18 and 19 zeros. They coincide. For every zero count
0 through 18 and every five-unit string the check reads A
directly and B by subtracting A from the zero child's A.
It verifies both sparse lists, both midpoint trits, the
two-class rule for $\alpha$ and $\beta=0$. This covers 608
starts, retaining the [exceptional second pair](../mid35/README.md)
in the midpoint rule. The displayed recurrence proves
persistence of both classes and of the second-array zero.

When $\alpha\ne0$ its survival requires $q=z$ if $z\ne0$.
At $z=0$ either q works. With this choice the multiplier
is always a unit. Each control pair in the table therefore
extends to **every** longer odd unit count with agreement
on all available sparse slots, agreement at the midpoint
and disagreement in both readings of $\alpha$. Append the
same pairs with $p=\ell$ and q chosen as above to both words.
This does not assert free prescription of the growing full
lists.

## Exact small lengths

[The enumeration](low.py) keeps the sparse jet through m
and both midpoint trits as its key. A nine-bit mask records
the attainable pairs of offset readings. Start at five units
and take the union of the four images at each subsequent
level. A nonzero multiplier permutes the mask and zero sends
every nonempty mask to the singleton 00. Sparse updates
use the [pair formulas](../cost33/realization.md#the-pair-action)
with padding until all slots are present. The recurrence
is closed on this quotient.

| Width m | First single target with all nine offset pairs, $\ell=1,2$ | First complete coverage, $\ell=1,2$ |
|---:|---:|---:|
| 0 | 7, 8 | 18, 18 |
| 1 | 12, 14 | 28, 28 |
| 2 | 16, 16 | 33, 33 |
| 3 | 20, 21 | 39, 38 |

Lengths count pairs after the first unit. The single-target
test requires $Y_0\ne0$ and $(u,v)\ne(0,0)$, starting
at $n\ge\max(2,m)$. For $n<2$ fewer than nine words
are available at fixed first sign. The [output](low.txt)
also records the first variation in each individual offset
reading under those restrictions. Complete coverage requires
$3\cdot9^{m+2}$ distinct tuples. Once full it persists at
every greater length. Take $p=\ell$ and $q=z$ when nonzero,
otherwise $q=1$. This acts bijectively since the output
constant determines q, the sparse map is invertible at
fixed digits, the midpoint matrix has determinant $1+p\ell=2$
and the offset multiplier is nonzero. In particular both
signs miss exactly one tuple one pair before saturation
at width three.

## Loops preserving the arithmetic trits

Work with $Y_0=0$. Use x as the polynomial slot variable.
Take $P=p\ell$, $e=qz$, always choosing q as in the
survival rule. For a list of pairs returning to $Y_0=0$
the sparse matrix is the ordered product of
$$
 L(P,e)=\begin{pmatrix}1+P(1+e)x&ex\\P&1\end{pmatrix}.
$$
Indeed the affine translation accumulated in the second
coordinate is the sum of p so far. In the first update
it cancels with z, its negative. The translation vanishes
on return. At $x=1$ the same product on the midpoint is
taken before polynomial truncation. For the two offset
readings the multiplier is the product of $P(1+e)$.

Let $E=(1,0)^t$ and
$$
 H=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 K=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 S=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Each row below lists **P in application order**. Use
$p=P\ell$ and the survival choice of q. By direct
multiplication each returns to the zero fiber, preserves
E and the zero midpoint, has offset multiplier one, and
gives $I+xD+O(x^2)$ for the indicated D. These short
certificates are checked in [construct.py](construct.py).

| D | P string |
|---|---|
| $H$ | 111111121121111111211 |
| $-H$ | 211221121111211112111 |
| $K$ | 122112112112111111211 |
| $-K$ | 122111212121111111211 |
| 0 | 211221111211211112111 |
| $S$ | 21112121112111 |

The three restricted building blocks in the lifting
forecast are insufficient by themselves for an equal-length
choice of every first derivative matrix. The two-pair
loops have degree-one matrices $\pm H+S$, and the
three-pair loop has K. At fixed length the coefficient
of S is therefore fixed modulo three. The table permits
other returns. It only needs equal lengths for the five
choices $0,\pm H,\pm K$.

## Higher slots using positive words

We construct matrices $I+x^i D+O(x^{i+1})$ for all six
rows, using equal lengths for choices in $0,\pm H$ and
separately for $0,\pm K$. For S we need only one fixed
positive choice. The zero option can use a different
word for each family.

* If $3\mid i$, cube the corresponding lift at $i/3$.
  Since $(I+T)^3=I+T^3$ and $K^3=-K$, reverse the
  requested sign in the K family. H and S cube to themselves.
* Otherwise, for $i\ge2$ take $a=\lfloor i/2\rfloor$,
  $b=i-a$. Let U,V be positive lifts at a,b for the
  ordered directions $(K,S)$ for H, $(H,S)$ for K
  or $(H,K)$ for S. Use matrix products
  $UVU^2V^2$, $VUV^2U^2$ and $V^3U^3$ for positive,
  negative and zero. The actual letters are applied
  rightmost factor first. Since $3a>i$ here, cubes are
  identity through i. The first product is thus the
  commutator through i, with leading coefficient the
  bracket of the two directions by subtracting VU from
  UV. The brackets in the listed order are H,K,S.
  Reversing U,V negates this coefficient.

The costs $L_H(i),L_K(i),L_S(i)$ count pairs. They start
at $21,21,14$, triple on the cube step and otherwise
are three times the sum of the two child costs. They
are bounded by $21\cdot6^{\lceil\log_2 i\rceil}$
by induction. The [matrix replay](slopes.py) additionally
tests 294 direction choices through degree 42.

## Assembling a word of any sufficient length

The following is an explicit sufficient pair count:
$$
 n\ \ge\ 41+\sum_{i=1}^m (L_H(i)+L_K(i)).
$$
For a target with second constant z reserve at most two
final pairs using $p=\ell$ with the survival choice of q,
taking $-z\ell$ pairs modulo three from zero. Reserve
immediately before them up to seven repeats of P string
111. This triple has offset multiplier one and midpoint
matrix $\left(\begin{smallmatrix}2&2\\2&0\end{smallmatrix}\right)$.
Its powers send E through all eight nonzero vectors.
Since the final one or two pairs act invertibly on
the midpoint, the suffix can take E to any requested
nonzero midpoint. Use zero input for zero output.
Invert the suffix on the target sparse lists and both
offset readings.

Deduct the actual suffix length (at most 23) and all
slot costs. At least 18 pairs remain for a prefix.
By the width-zero result reach $Y_0=0$, the chosen
midpoint and both required offset readings at exactly
that length. Higher slots of this prefix can be arbitrary.
At each successive slot i append the H and K words with
the signs or zero chosen to set that slot. Their changes
on the constant column $(\ell,0)^t$ are $(\ell,0)^t$
and $(0,\ell)^t$ for the positive choices, independently,
with no changes below i. The reserved midpoint and both
offset readings persist. Applying the suffix finishes
the construction.

## Replay

Run with assertions enabled from this directory.

~~~sh
set -eo pipefail
python3 -B low.py | diff -u low.txt -
python3 -B slopes.py
python3 -B construct.py | diff -u constructed.txt -
~~~

[Constructed checks](constructed.txt) cover 30 actual
unit strings at widths 4 through 8, both signs, lengths
at the bound and one and two pairs longer. Long words
are checked with the recurrence. Only the seeds use
direct ghosts. The counts for widths 12, 24 and 42
are construction costs. No claim of sharp length there,
uniform distribution, derivative recovery or control
of subsequent offsets follows.
