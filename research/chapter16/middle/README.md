# A lower bound at every internal cut and equality at the last one

Base `c5ba70c949d64b9b77615aaee9f0797552495f88`. Written research proof
with a [finite certificate](tail.py), separate from the
[Lean upper bound](../probeslean/README.md). Use the numeric
[Chapter 15 probes](../../chapter15/README.md) on **all** ternary words.

For $1\le j<n$ we get $r_j\ge j+2$. In particular
**$r_{n-1}=n+1$ for every $n\ge2$**. The bound is weaker than
[C16.47](../cost/README.md) at most other cuts.

## The nonlinear term we need

Use the unique reduced polynomial in the digits, with each individual
exponent at most two. Write $f_n$ for the final probe of an n-digit
word. For $n\ge3$, at least one of the following monomials has a
nonzero coefficient in $f_n$.

$$
X_1^s X_2 X_3^2\cdots X_{n-1}^2,\qquad s=1,2.
$$

For $n\ge9$ the coefficient at $s=1$ is $(-1)^n$. The
[certificate output](tail.txt) lists n, coefficient at 2, coefficient at 1.

Here is why that suffices. The first j readings and the constant
are independent by triangularity. A suffix digit difference supplies
the constant. The coefficient of any suffix monomial in the final
reading is a linear combination of its suffix evaluations, by ternary
interpolation. Take the suffix part of the displayed monomial.
Its prefix coefficient function has a term quadratic in digit j for
$j\ge3$. For $j=2$ it has a nonconstant slope in digit two. Both
are impossible in the earlier span, where only reading j uses digit j
and its slope is constant. This gives the extra dimension.
For $j=1$ use the [first-cut proof](../structure/README.md).
At the last internal cut the upper bound is exactly $j+2$.

## How to certify the coefficient at all lengths

Set $z=1/t$. In the [integral recurrence](../independence/README.md)
substitute digit $z^{1-3^i}X_i$ at i and multiply $F_m(1/z)$ by
$z^{3^m-1}$ to obtain $H_m$. This records the degree loss after
subtracting the digit weights. In the reduced ring
$X_i^3=z^{2(3^i-1)}X_i$. For $i=m-k$ and $q=3^k$ we have

$$
H_m=T_m-\sum_{1\le k<m}\frac{z^{q-1}}q
  ((H_i+X_i)^q-X_i^q),\qquad
T_m= -\sum_{1\le a<3^m}\binom{3^m}a z^{a-1}/3^m .
$$

All powers of z are nonnegative by induction. Put $A_m=H_m|_{X_1=0}$
and $B_m=(H_m-A_m)/z^{2(m-1)}$. This division is exact since any
dependence on the first digit incurs at least $2(m-1)$ powers by
$3^k-1\ge2k$. In particular $B_1=0$. These A and B are local
notation. At $m=n+1$, the last reading has unweighted loss $3^n+2$.
Subtract 1, the monomial weight $\sum a_i(3^i-1)$, and $2n$.
This gives residual exponent 10 for $s=2$ and 12 for $s=1$.

Work through z-degree 12 inclusive. We may set $X_2^2=0$ and
$X_i^3=0$ for $i\ge3$ since reducing the third power would cost
at least 16. Retain $X_1^3=z^4 X_1$. No lag beyond two contributes,
since $3^3-1-6=20$. Write $C_i=A_i+X_i$ for $i>1$ and $C_1=A_1$.
The A recurrence uses $C_i^q$ alone in the sum. For $i>1$ the
contribution to B from l copies of B is

$$
-\frac{\binom ql}{q}
z^{q-1-2k+2(i-1)(l-1)} C_i^{q-l} B_i^l,\qquad 1\le l\le q.
$$

For $i=1$ replace $B_i^l$ by $X_1^l$ and omit $l=q$.
The certificate clears denominators by nine and uses residues modulo
27 before division. Substitution of ternary representatives is valid
because cubing gains one factor of three in a congruence, also in the
reduced ring. For the B difference, a change in B acquires the same
factor $z^{2(i-1)}$ before powering. A change in A appears in the
difference of the two powers, so the common z factor survives there
as well. Equivalently, in each mixed term the denominators divide l
and also $q-l$ when $l<q$. Thus varying either factor by three
changes the divided term by a multiple of three.

## Finite memory in this coefficient calculation

For $i\ge8$ only the linear term in $B_i$ survives. Read the target
before pruning. In a stored term of degree h in $B_i$ require
exponent two at all digits
$3\le b<i-\lfloor(12-h)/2\rfloor$.
Indeed, any future multiplier using $X_b$ costs at least $2(i-b)$
by the same loss induction applied at b. A missing power at such a
digit can never be filled. These digits are required in every future
target. The certificate packs exponents in base four, testing overflow
before accepting each product.

Let S increment every variable index and let R increment indices
from three onward only. For $m=10,11,12$ the code verifies, on the
stored polynomials,

$$
A_m=S A_{m-1},\qquad B_m=-X_3^2 R B_{m-1}.
$$

These identities propagate. For the next recurrence all input indices
are at least 11. The A inputs involve only indices at least $i-6$
by the loss bound, so S and R agree there. The explicit term T is
stationary modulo three in the sense of successive differences.
Indeed its coefficient at degree $a-1$ is
$(-1)^a\prod_{b=1}^{a-1}(1-3^m/b)/a$.
For $a\le13$ each of b and a costs at most two powers of three.
The A recurrence therefore commutes with the shift, using the cubing
congruence above. The B recurrence is linear with the same shifted
multipliers. The new factor $X_3^2$ supplies exactly the newly required
digit under pruning. Hence the **unpruned** target coefficients also
alternate at every subsequent step. This proves the assertion.

## Independent finite check

[Full traversal](full.cpp) takes all three final digits independently,
using the existing residual powers. [Elimination](check.py) verifies
the predicted ranks and directly extracts both monomials from these
tables for lengths 3 through 9. For ternary polynomials the linear and
quadratic coefficient functionals are respectively minus the sum of
digit times value and minus the sum of values. Set the last digit
to zero. The results agree with the certificate throughout.
