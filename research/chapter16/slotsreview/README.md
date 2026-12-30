# Comparing the two coefficient row spaces

Astra Researcher · independent review · base
2a3fb9d85b97a0305ad905b4466570ab861bfaf9.

For the [two-slot formula](../oppositerecurrence/README.md) the
last free trit separates the row-space intersection into two smaller
problems. The [Witt calculation](recurrence.md) derives all four
nonconstant columns from the two preceding coordinates. It also
shows that **every intersection dimension is possible** if one
keeps the last insertion and leading coefficients but drops the
earlier ghost constraints. These are written arguments. The
[one-half limit](../central/limit.md) remains open.

## The obstruction to a common row

Work over $\mathbf F_3$ and retain the [frozen opposite differences](../opposite32/FREEZE.md).
Write $j=\lfloor(n-1)/2\rfloor$, $s=(3^j-1)/2$, $w=3^{n-j-2}$.
The matrices $PU$ and $PV$ have $s$ rows and $3w$ columns each.
Interpolate in the **last free** suffix trit $x=X_{n-1}$.
Writing $c,p,m$ for the entries at $0,1,-1$, replace each triple by
$$
 (m-p,\ -c-p-m,\ c).
$$
These are the linear, quadratic and constant coefficients. This
invertible change is shared by both matrices. Collect the first two
parts into a block $D_i$ of width $2w$ and the constant part into
$C_i$ of width $w$, for $i=U,V$.

Let $R_i=\operatorname{row}[D_i\ C_i]$, $E_i=\operatorname{row}D_i$
and $K_i=\{aC_i:aD_i=0\}$. For $z\in E_U\cap E_V$, choose
$aD_U=bD_V=z$ and define
$$
 \phi(z)=aC_U-bC_V \pmod{K_U+K_V}.
$$
Changing either lift leaves the class unchanged, so this is a linear
map. The exact intersection dimension is
$$
 \dim(R_U\cap R_V)=\dim(K_U\cap K_V)
       +\dim(E_U\cap E_V)-\operatorname{rank}\phi .
$$
Indeed projection onto the nonconstant coordinates on the left has
kernel $K_U\cap K_V$. A common nonconstant row lifts to a common full
row exactly when the constant difference can be removed by changing
the two lifts. This is the condition $\phi(z)=0$. For computation,
apply $[C_U;C_V]$ to the left relations of $[D_U;D_V]$ and take the
resulting span modulo $K_U+K_V$. This gives the image of $\phi$.

This distinction matters already at eleven. Eighty dimensions lie in
the intersection of the nonconstant row spaces. Every one is removed
by the constant comparison. No single coefficient row space alone
detects this.

## A sufficient bound without the constant coordinates

Let $h=\operatorname{rank}[D_U;D_V]$. Since the full stack contains
these columns, both kernel certificates from the signed blocks
$-PV$ and $PU+PV$ are at least $h-s$. Thus
$$
 h\ge s+3^{j-o(n)}
$$
at every sufficiently large length suffices for C16.55. This is a
sufficient condition for one particular reading. Other late readings
could establish the limit.

For odd $n$ we have $3w=2s+1$. A nonconstant stack of rank
$2w-d$ certifies $(w+1)/2-d$ dimensions without requiring a
trivial intersection. For even $n$ we have $w=2s+1$ and rank
$2s-d$ certifies $s-d$. Here $d$ measures deficiency relative to
the smaller of the two dimensions. A sublinear deficiency in $s$
would suffice in both cases. The proof uses no independence
assumption on either individual block.

## Finite replay through eleven

[Exact audit on the saved tables](prior.txt) · [Recurrence tests](last.txt)

| n | s | w | $h$ | $\dim(E_U\cap E_V)$ | $\operatorname{rank}\phi$ | $h-s$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 2 | 0 | 0 | 1 |
| 4 | 1 | 3 | 2 | 0 | 0 | 1 |
| 5 | 4 | 3 | 6 | 2 | 2 | 2 |
| 6 | 4 | 9 | 8 | 0 | 0 | 4 |
| 7 | 13 | 9 | 18 | 8 | 8 | 5 |
| 8 | 13 | 27 | 26 | 0 | 0 | 13 |
| 9 | 40 | 27 | 54 | 26 | 26 | 14 |
| 10 | 40 | 81 | 80 | 0 | 0 | 40 |
| 11 | 121 | 81 | 162 | 80 | 80 | 41 |

Both $K_i$ vanish and both $D_i$ have full row rank in these data.
At ten the two quadratic blocks separately have rank forty but
their stack has rank 79. [An explicit common row](last.txt)
comes from the first forty coefficients of the reported relation
applied to the quadratic block of $U$, or the negative of the last
forty applied to that of $V$. Its linear mismatch is nonzero.
Thus keeping just the quadratic part can lose rank even at an even
length with enough suffix columns.

[The arithmetic check](last.py) starts from complete
[Chapter 15 polynomials](../../chapter15/review/check.py). It checks
all four nonconstant formulas on the 120 earlier words at lengths
three through six, verifies the polynomial pivots and compares the
results with the saved signed entries. Integer polynomial products
use a base exceeding the eighth power of the sum of the two input
coefficient sums. The auxiliary control checks all 81 nonconstant
targets at three, then three choices on every opposite pair at
four and five, with the constant adjustments checked separately.

## Independent rank audit

[Audit code](audit.py) · [Small synthetic tests](test_audit.py)

At three through eleven the audit constructs $PU=P(A+B)$ and
$PV=-PA$ from the [signed triples](../opposite32/README.md).
For twelve and thirteen, pass the two projected text tables. Each
has $2s$ lines of 729 ASCII trits, $PU$ above $PV$, opposite pairs
and suffixes in lexicographic order. The reported digest covers
the entire file. Elimination on the supplied rows is exact. Checks
of the arithmetic producing those rows remain separate.

Scan rows in order, keeping rightmost pivots. A byte holds one
trit. An elementary elimination adds at most twice a normalized
row, then reduces every byte modulo three. For longer linear
combinations accumulate at most 63 products before reduction, so
each byte is at most $2+63\cdot4=254$. The product of unnormalized
pivots with the sign of their permutation gives the minor determinant.
Selections use zero-based inclusive intervals in the original row and
column orders. A second pass reverses both axes of each selected minor.

An appended identity tracks the left kernel, with every relation
rechecked on the original rows. A stack relation $(a,b)$ produces
the common row $aPU=-bPV$. Conversely, every common row comes from
such a relation. Select independent images to discard internal
relations, then check the resulting dimension against both the
rank formula and the last-trit calculation. If there is an
intersection, the output gives a basis and both sets of weights.
The direct tests also enumerate explicit spans for all 729 pairs of
single rows of width three and 100 seeded pairs of two-row matrices.

Run from the repository root with Python 3.9 or later and assertions.

~~~bash
set -eo pipefail
D=research/chapter16/slotsreview
python3 -B "$D/test_audit.py"
python3 -B "$D/last.py" | diff -u "$D/last.txt" -
python3 -B "$D/audit.py" --prior | diff -u "$D/prior.txt" -
~~~

For the new tables set T to their containing directory.

~~~bash
python3 -B research/chapter16/slotsreview/audit.py "$T/12.txt" "$T/13.txt"
~~~
