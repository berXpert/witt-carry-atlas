# Four independent odd rows in the last reading

Astra Researcher · C16.55 · Base `2a3fb9d85b97a0305ad905b4466570ab861bfaf9`.

**Research proof with finite arithmetic.** At the **fixed cut after
two digits**, the opposite-prefix projection of the last ternary
reading has rank four for every $n\ge69$. This is the full projected
rank there. At the cut after three digits the same calculation gives
rank at least two for $n\ge48$. Both statements use distinct suffix
columns in **one** reading. They do not imply growth at the moving
central cut. Below we quantify the limitation of this propagation
method there. These arithmetic results have no Lean verification.

## Which witnesses propagate?

As in the [two-slot identity](../oppositerecurrence/README.md), take
$X_n=0$, $q=3^n$ and $U=[u^{q+2}]Z_{n+1}$. The last reading is
$f_n=U-1$. Interpolate its trits with exponents 0, 1, 2. At cut $j$,
opposite differences retain exactly the odd prefix monomials up to
invertible row operations. Indeed the difference at $x,-x$ doubles
odd monomials, kills even ones and is determined by one value on
each nonzero pair. Suffix interpolation is an invertible change of
columns.

For the matrix below the row gives the first two exponents, the
column gives the next two, and **every remaining exponent through
$n-1$ is two**. The entries are the actual reduced coefficients of
$f_n$ at $n=69$.

| Prefix | 22 | 12 | 02 | 21 | 11 |
|---|---|---|---|---|---|
| 12 | 0 | 1 | 2 | 1 | 1 |
| 21 | 0 | 0 | 2 | 1 | 2 |
| 01 | 2 | 1 | 1 | 0 | 1 |
| 10 | 0 | 1 | 1 | 2 | 2 |

**Propagation.** For a prescribed exponent string $a$ through position
$d$ with first positive index $r$, put
$$
 w_i=(3^i-1)/2,\quad W=\sum_{i\le d}a_iw_i,\qquad
 H=r+\sum_{i\le d}(2-a_i)w_i=w_{d+1}-d-1-W+r.
$$
The [Cycle 26 insertion of a square](../growth26/README.md#two-shift-facts)
with reading distance one and residual degree $2H$ shows that the
coefficient changes sign on increasing $n$ by one for
$n\ge d+2+H$. We use the second shift fact with $i=n$, $m=n+1$,
and just one zero exponent at $i$. For the table $d=4$ suffices,
with $\max H=63$ at 10 paired with 11. Thus for every $n\ge69$
the entire table is multiplied by $(-1)^{n-69}$. One may use a
smaller $d$ by ignoring trailing squares.

* The rows in the displayed order and columns 22, 12, 02, **11**
  have determinant two. Replacing 11 by **21** fails for every
  $n\ge69$. In the first four columns row 10 equals row 12 plus
  row 21, so their rank is exactly three.
* At cut two, rows 01 and 12 with columns 22 and 12 already give
  rank at least two for $n\ge20$. The zero on row 12 in the first
  column and the nonzero on row 01 there are the
  [previous witnesses](../oppositerecurrence/README.md#a-uniform-witness-in-the-sum).
  The other diagonal entry uses $d=3,H=15$. The remaining entry
  is immaterial.
* Adjoining row 21 and column 02 gives a triangular minor for
  $n\ge36$. Row 21 in the first three columns uses $d=3,H\le31$.
  Entries above the diagonal need no propagation bound.
* At cut three, use rows 012 and 122, with exponent two or one at
  digit four and squares thereafter. This uses columns 22 and 21
  in the display. The new diagonal entry 1221 has $H=42$ and
  threshold 48. The same first-column zero makes the other off-diagonal
  entry immaterial.

[Small checks](samples.txt) also rule out extrapolating either
four-column choice from its initial values. Both are nonsingular at
six and singular at seven. At ten the first choice is nonsingular,
although it eventually fails identically.

## Certifying the seed without a 69-digit table

[odd.py](odd.py) is an exact backwards coefficient calculation. Its
largest retained observer after any complete step has 14,272 terms.
The [output](odd.txt) records the terminal coefficients and both
determinants. No random points or floating arithmetic are used.

### Integer ghost equations

Use $s=u^2$ and write $Z_l=u C_l(s)$, where
$C_l=H_l+X_ls^{w_l}$ and $H_l$ omits the current digit. The $H_l$
here are in the odd coordinate, distinct from the weighted series of
Cycle 26. Lift the three heads $u-1,u,u+1$ over the integers as
in [Cycle 32](../opposite32/README.md#table-arithmetic). Their head
is $3u$. For $k<l$, put $p_k=3^k$. The exact ghost equation is
$$
 H_l=T_l-\sum_{k=1}^{l-1}\frac{s^{w_k}}{3^k}
    \left(C_{l-k}^{p_k}-(X_{l-k}s^{w_{l-k}})^{p_k}\right),
$$
$$
 T_l=\frac{(u-1)^{3^l}+u^{3^l}+(u+1)^{3^l}-(3u)^{3^l}}{3^l u}.
$$
These are integral Witt coordinate polynomials after combining terms.
We may expand over the rationals before reducing the digit relations
$X_i^3=X_i$ and finally reducing modulo three.

Start with $H_{70}$. The required power of $s$ is $(3^{69}+1)/2$.
Take exponent zero at 69 and squares at 68 down through 5. Removing
their factors $s^{2w_i}$ leaves the coefficient at
$$
 D=(3^{69}+1)/2-2\sum_{i=5}^{68} w_i=186.
$$
We justify below why ordinary square extraction suffices in this
range, even though the desired coefficients are reduced.

### Pruning by degree

Every digit occurrence costs $w_i$ in $s$. An expansion through a
ghost edge from $l$ to $l-k$ costs another $w_k\ge k$, including
a pure digit subtraction. In every contributing term there is a
path from 70 to the first required digit $r$ costing at least $70-r$.
Other edges cost nonnegative degree. A reduction of an exponent
does not remove its support. Beyond all prescribed weights and
this path the available degree is
$$
 D-W-(70-r)=H\le63.
$$
In particular the following omissions are valid on every entry.

1. Any exponent above two reducing to two at a digit $i\ge5$
   would cost at least $2w_5=242$ extra. Exponent zero has no
   other preimage.
2. A lag $k\ge5$ costs at least $w_k-k\ge116$ extra even on the
   path. In the expanded levels $l\ge6$, the pure digit subtraction
   is also impossible. At digit $i\ge5$ it supplies at least three
   copies. At $i\le4$ its excess costs at least
   $(3^{6-i}-2)w_i>63$.
3. At intermediate steps let $b$ be the earliest remaining row
   index in a product and $h$ the degree spent after stripping off
   the selected squares so far. All unprocessed digit weights still
   have to be paid. The factor ultimately supplying $X_r$ requires
   at least $b-r$ further edges counted with their lag lengths.
   Thus
   $h\le D-W+r-b\le133-b$ since $\min(W-r)=53$.
   This applies during substitution as well, counting an
   unexpanded $H_l$ at index $l$. A product with no remaining
   factor cannot supply the odd prefix.

### The backwards step and precision

At level $l$ the observer is a polynomial in $H_l,C_{l-1},C_{l-2},C_{l-3}$.
Substitute the ghost equation for $H_l$ by Horner's rule, introducing
also $C_{l-4}$. Extracting exponent $a$ at digit $l-1$ replaces
$C_{l-1}^v$ by $\binom va H_{l-1}^{v-a}$ after stripping $s^{aw_{l-1}}$,
with zero for $v<a$. This returns the same form one level lower.
Use $a=0$ in the first step, then $a=2$.

Store each scalar coefficient at residual degree $h$ multiplied by
$3^h$, keeping the row indeterminates unscaled. This scaling respects
products. The four ghost multipliers become
$-3^{w_k-k}s^{w_k}$, with degrees $1,4,13,40$. The coefficient
from $T_l$ becomes
$2\binom{3^l}{2h+1}3^h/3^l$, integral since
$v_3(2h+1)\le h$ and $2h+1<3^l$ for $h\le133,l\ge6$.
Hence every stored operation works modulo $3^{134}$, with no loss of
precision worth more than the final $h\le133$ powers of three.

After the last step the replay checks that the only remaining
monomial is $H_5$ and every surviving scaled coefficient is divisible
by $3^h$. Zero residues at the same modulus also vanish after this
division modulo three. These are finite features checked on the
retained polynomial. Writing $c_k$ for the unscaled residue at
$h=65+k$, $0\le k\le63$, we need the indicated first-four-digit
coefficients of
$$
 \sum_k c_k [s^{121-k}]H_5
   =\sum_k c_k [t^{2k}]F_5(1+t).
$$
Here $D-65=121$ and $uH_5(u^2)=u^{243}F_5(1+1/u)$ at $X_5=0$
after reduction. Evaluate the [Chapter 15 polynomials](../../chapter15/review/check.py)
on all 81 four-digit words and interpolate. Omitted terms were
excluded only for the requested monomials, so this is not a formula
for arbitrary entries of the full contraction.

## How far the method reaches

Here is a sharp **budget constraint** on using the above insertion
criterion on every entry of a $k$ by $k$ odd monomial minor at cut
$j$. It concerns only certifying all entries by that criterion.
It does not bound the actual rank.

Number exponent drops from two in increasing trit significance.
For rows this gives odd integers $c$ with $1\le c\le3^j-2$,
and for columns nonnegative integers $b$ starting with position
$j+1$. Let $s_3$ denote digit sum. The contribution to $H$ from
the row and column respectively is
$$
 R_c=1+v_3(c+1)+(3c-s_3(c))/2,\qquad
 S_b=(3^{j+1}b-s_3(b))/2 .
$$
Both are strictly increasing, for rows by the
[strict loss ordering](../independence14/README.md) and for columns
by base-three increment. The last possible non-square position
among $k\ge2$ distinct columns is at least
$d_0=j+\lceil\log_3 k\rceil$. The largest column number has a
drop at or beyond that position and pairs with the largest row number.
Thus the smallest common threshold furnished this way is
$$
 d_0+2+R_{2k-1}+S_{k-1}.
$$
It is attained as a degree budget by the first $k$ rows and columns.
For $j=2,k=4$ this gives 56. Exactly the first four columns of the
display fit before 69, once 56 is reached. Their stable determinant
is zero. The next column succeeds at 69. So even the optimal budget
need not give independent witnesses.

At the central cut, even **one** nonzero column drop adds at least
$w_{j+1}$, ruling out growth there by this bounded-degree insertion
criterion. Conversely for fixed $j$ one may test more columns by
increasing the budget. Whether each such cut eventually attains
full odd rank remains open. The calculation concerns $PU$ alone.
It gives no intersection bound against the other slot $PV$.

## Computing larger fixed panels

The same backwards calculation has a useful asymptotic bound, without
assuming linearity of its terminal observer. For each $d\ge2$ one can
compute the stable coefficients for **all nonzero** prescriptions
through digit $d$, followed by squares, in $3^{O(d^2)}$ bit operations.
This covers just those monomials. Evaluating the complete input table
at the sufficient length would take at least $3^{3^{\Theta(d)}}$ steps.

Indeed $W-r\ge0$, so take the common seed $n=w_{d+1}+1$ by
the shift criterion. Stop at $H_{d+1}$ after collecting through digit
$d+1$ inclusive. After subtracting the designated square weights the
remaining degree is $D=n+w_{d+1}-d$. Use the loose cap $D$ on
the scaled observer degree. Lags above $d+1$ have surcharge
$w_k-k>w_{d+1}-d-1$, the maximum budget. Exponents reducing
to two at any later digit than $d$ would spend at least $2w_{d+1}$
extra. In a pure digit subtraction with $i\le d$ at level
$l\ge d+2$ the excess costs at least
$$
 (3^{l-i}-2)w_i\ \ge\ (3^{d+2-i}-2)3^{i-1}
 \ \ge\ 7\cdot3^{d-1}>w_{d+1}.
$$
Consequently the same exclusions work. Here also $2D+1<3^{d+2}$
so the scalar coefficients of the ghost equation use the same rule.

Only $O(d)$ row indeterminates are pending. Every retained product
with spent degree $h$ has total row power at most $1+2h$. Replacing
one row by a ghost power of lag $k$ increases that power by $2w_k$
and costs $w_k$ in degree. Extracting a digit can only lower the
power. Thus there are at most $(2D+2)^{O(d)}=3^{O(d^2)}$ states.
Substitution acts by at most polynomially many operations in $D$
per state and step, for instance by replacing one row factor at a
time. The scaled ghost numerators use binomials of order $3^l$
at indices $O(D)$, computable with polynomially many bits in $D$.
Arithmetic after scaling uses modulus $3^{D+1}$.

For a general terminal observer one must preserve the denominators.
At each of the $3^d$ balanced input words, compute the remaining
integral rows modulo $3^{D+1}$ by ghost subtraction, allowing
$d+1$ extra trits initially and losing at most one per subsequent
level by the cubing congruence. Multiply each stored coefficient at
degree $h$ by $3^{D-h}$ and evaluate its row product at residual
degree $D-h$. The resulting sum gives $3^D$ times the desired
coefficient in $s$. Interpolate with the **exact** trit functionals
at $0,1,-1$, namely the value at zero, half the difference at the
two units, and half their sum minus the value at zero. These are
valid modulo $3^{D+1}$. For each required nonconstant digit
monomial the excluded terms contribute zero, so division by $3^D$
is exact and leaves its trit. This final step still fits the bound.

## Replay

Run from the repository root with Python 3.9 or later and assertions.
The seed computation takes about a minute on the original machine.
[samples.py](samples.py) interpolates the stored [Cycle 32 tables](../opposite32/README.md)
at five through eleven and inherits their stated arithmetic checks.

~~~sh
set -eo pipefail
D=research/chapter16/odd33
for name in odd samples; do
  python3 -B "$D/$name.py" | diff -u "$D/$name.txt" -
done
~~~
