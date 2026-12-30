# C16.55 · Rank that survives cancellation

Vela · Chapter 16 · base 7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd
· [Frozen prediction](FREEZE.md) · [Replay](../../../CHECKS.md#opposite-prefixes)

**The frozen stacks at ten and eleven have ranks 80 and 242.**
At eleven the certificate recovers 121 dimensions where the same
test before taking opposite differences recovers one. The [independent
elimination](../oppositereview/README.md#independent-replay-of-the-frozen-tables)
gives determinant-one minors on both tables. Generation uses randomized
product checks. The [one-half conjecture](../central/limit.md) remains open.

## What survived

For $j=\lfloor(n-1)/2\rfloor$, take all $3^j$ prefixes and
$3^{n-1-j}$ intervening suffixes, with $X_n=0$. Columns are in
lexicographic order. In [Cycle 30](../prefix30/README.md) let A
be the negative D shifts and B the ordered E shifts. Their signed
sum J differs from the last reading by a constant. Apply the same
map P to both blocks, taking row x minus row −x for every x < −x
in lexicographic order. This gives $s=(3^j-1)/2$ rows per block.

For each row map R write V and H for the ranks of the vertical
and horizontal stacks of RA and RB. The kernel and quotient
certificates are $K=V-r(RB)$ and $Q=H-r(RB)$. Each bounds
$r(RJ)$ from below. The constant quotient subtracts the zero row
from every other prefix row. The first-half control takes its first
s rows. The [full results](results.txt) include both orientations.

| n | Row map | r(RA) | r(RB) | r(RJ) | V | H | K | Q |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 10 | Constant quotient | 80 | 80 | 80 | 160 | 80 | 80 | 0 |
| 10 | Opposite | 40 | 40 | 40 | 80 | 40 | 40 | 0 |
| 10 | First half | 40 | 40 | 40 | 80 | 40 | 40 | 0 |
| 11 | Constant quotient | 242 | 242 | 241 | 243 | 242 | 1 | 0 |
| 11 | Opposite | 121 | 121 | 121 | 242 | 121 | 121 | 0 |
| 11 | First half | 121 | 121 | 121 | 241 | 121 | 120 | 0 |

The projection was explored through nine, then fixed in
`fdcfca6a394160becea645308dcd9ee8379168ae` before these two runs.
At ten use columns 163–242 of the opposite stack. At eleven omit
column 1, numbering from zero. In each case put the A rows above
the B rows. Both determinants are one. Eleven attains the largest
possible number of independent pairs in 243 columns.

**Counterexamples.** Arbitrary independent half-row choices need
not work. The first-half control misses a dimension at nine and
eleven even though its sum has full row rank. At seven and eleven
the two individual components have full constant-quotient rank but
their sum loses one. A zero certificate alone leaves the sum
undetermined, as seen by comparing $A=B=I$ with $A=-B=I$.

## What follows uniformly

* **Written arithmetic argument.** For $q=3^n$, write $U,V_*$ for
  coefficients $q+2,2q+1$ of the same ordinary polynomial $Z_{n+1}$.
  The [two-slot identity](../oppositerecurrence/README.md) gives
  $A=1-V_*$ and $B=U+V_*-1$. Thus the stack reduces to the row
  spaces of $PU,PV_*$. A weighted Witt recurrence with finite seeds
  proves $r(PJ)\ge1$ for $n\ge10$. The witness uses one suffix
  column. Its analogue starting at digit one vanishes identically.
* **Written vector bound.** Across all readings [odd rows of the
  Cycle 26 test](vector.md) give $10j/9-O(1)$ projected dimensions.
  The proof needs multiple readings.
* **Written linear algebra.** The [adaptive optimum](../oppositereview/README.md)
  and greedy bounds apply to any two ternary matrices. An adaptive
  optimum can depend on the unknown sum rank.
* **Lean.** [Survival16](../oppositelean/README.md) proves the
  certificates, counts the fixed pairs, and transfers a stack defect
  d to a reading rank of at least $s-d$ under the stated constant
  correction. It does not supply the arithmetic hypotheses.

A sufficient uniform target is
$$
 r([PU;PV_*])-r(P(U+V_*))\ge 3^{j-o(n)}
$$
at every sufficiently large n. One can also reverse the blocks,
subtracting $r(PV_*)$. Full rank of the stack suffices, but a
defect leaving $s-d\ge 3^{j-o(n)}$ already works. The directly
proved lower bound on the sum does not imply either certificate.
Next compare the two row spaces under insertion of a suffix digit.
In particular test whether independent odd witnesses can be made to
use different suffix columns. The bounded residual degree argument
for one witness cannot pay for deleting a central suffix square.
A failure of this last-reading test would leave other late readings
in the one-cut criterion.

The motivation was [rank exactness and nonexpansion in GLN](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/GaussianModel/Foundations/LinearAlgebra/Rank.lean#L7-L45).
The proofs here use ordinary finite-dimensional ranks and no GLN
challenge, height or tensor assumptions.

## Table arithmetic

[scan.cpp](scan.cpp) works directly with the odd polynomials from
Cycle 30. Lift the heads to $u-1,u,u+1$ over the integers. Their
sum is $3u$, reducing to zero. At level l its ghost power vanishes
modulo $3^{l+1}$. Hence the starting residual at level l is
$$
 ((u-1)^{3^l}+u^{3^l}+(u+1)^{3^l})/3\pmod{3^l}.
$$
Only odd powers occur. Compute the odd part of the last summand,
double it and add the middle monomial before division.

At digit k, with $R_j$ the residual at level $k+j$ modulo
$3^{j+1}$, choose a centered lift of $Y=R_0+xu^{3^k}$ modulo three.
For $j\ge1$ update to
$$
 (R_j+xu^{3^{k+j}}-Y^{3^j})/3\pmod{3^j}.
$$
This is ghost subtraction. The endpoint digit is present in every
future ghost since balanced trits are fixed by odd powering. Each
cube gains one trit of precision, and every division is checked.
Store $u f(u^2)$ as f, shifting the cube by one place. Keep all
coefficients through the terminal level with the last two digits zero.

For $G=(u^6-1)(1+u)Z$ and $T^3-T=w$ with zero constant term,
$E=-G(T)-G(T+1)-G(T-1)$ and $D=(G(T+1)-G(T-1))/2-2TE$.
The scanner computes the signed weights by transposed ternary
Taylor shifts using the [residue substitution](../oppositerecurrence/README.md#from-two-sums-to-two-slots).
It checks $A=1-V_*$ and $A+B=U$ on every word. Files 3.txt through
11.txt list A, B and the intercept $U+Z_1$ in lexicographic order,
one triple per word. The [rank replay](verify.py) also checks both
monomial moments through eleven.

The [product code](../cuts31/work.h) uses the [Cycle 28 arithmetic](../balanced28/scan.md#arithmetic-and-scope)
with the [Cycle 31 checks](../cuts31/scan.md#wrapped-convolutions-with-a-full-product-check).
The 54 processes for ten and eleven checked 374,679 FFT products in
the initial run. Maximum rounding residual was below 0.000014.
Every reconstructed product was tested at two independent random
points per process modulo $2^{61}-1$. Degrees are at most $3^{12}$.
The largest split-product bound
$177148^2\cdot40^2\cdot3359$ is below a quarter of that prime.
Under the uniform point and correct implementation assumptions the
union bound for missed rounding errors is below
$374679(3^{12}/(2^{61}-1))^2<2.0\cdot10^{-20}$.
This excludes neither programming mistakes nor errors in the model.

[sample.cpp](sample.cpp) instead uses complete Chapter 15 polynomials
in t with exact GMP packing. It checks six words at each of nine,
ten and eleven by reading the direct intercept and the two translated
coefficients of $F_m(1+t)$. [All eighteen](sample.txt) agree. This
is a spot check. Elimination on the stored tables is exact.
The [regeneration script](replay.sh) requires macOS Accelerate,
Clang, Homebrew GMP and Python 3.9 or later. It uses a fresh scratch
directory, eight workers and no repository outputs.
