# Independent columns from consecutive late readings

Astra Researcher · Cycle 26 · Base `5c395c7fa5eb2e6d4000f3a057d95163600ea982`.

**Research argument.** For the [Chapter 15 numeric probes](../../chapter15/README.md)
on all ternary words the middle cut has rank at least
$11j/9-O(1)$ at $j=\lfloor(n-1)/2\rfloor$. The main gain over
[the previous $j+2$ bound](../middle/README.md) is that the number of
extra directions now grows linearly. The [one-half criterion](../central/limit.md)
requires exponential rank. This result leaves C16.55 and C16.47 open.

## Finite statement

Let $r_j$ denote the rank over $\mathbb F_3$ after digit $j$ with all
$n$ readings on the suffix side. Choose integers $B,d\ge1$ with

$$
C=\left\lfloor\frac{2B-2}{3}\right\rfloor,\qquad
3^d>C+1,\qquad j\ge B+d+1,\qquad n-j\ge3B.
$$

Then
$$
r_j\ge j+1+(C+1).
$$

Use the first $j$ readings and the constant, obtained by varying
digit $j+1$. They give $j+1$ independent columns by triangularity.
For each $t=B,\ldots,3B$ set $m=n+1$, $i=m-t$ and take the coefficient
of $X_{j+1}^2\cdots X_{i-1}^2$ in reading $f_i$ with digits $i$ and
later set to zero. These are columns in the span by interpolation,
including the empty product when $i=j+1$.

To distinguish these columns, use rows indexed by $c=0,\ldots,C$.
Write $c=\sum_{b=1}^d c_b3^{b-1}$, set $a_b=2-c_b$ up to $d$ and
$a_b=2$ thereafter through $i-1$. On the prefix take the coefficient
of $\prod_{b\le j}X_b^{a_b}$. All earlier columns vanish here since
they are at most linear in $X_j$. The combined extraction reads the
entire monomial through $i-1$. Write $r$ for its first positive index,
which is at most $d$ by $3^d>C+1$.

The row as a function of $t$ is a linear combination of
$\binom{t}{s}\bmod 3$ with **largest index**

$$
h=2r+\sum_{b\le d}c_b(3^b-1)=2r+3c-\sum_b c_b.
$$

Its leading coefficient is $(-1)^{m-r+h}/a_r$. In particular $h\le2+3c\le2B$
since the first $r-1$ digits of $c$ equal two. The indices are distinct
by the [strict monomial loss ordering](../independence14/README.md)
at fixed $i$. On any $2B+1$ consecutive integers the binomial columns
of indices zero through $2B$ are independent over the field. Indeed
successive forward differences lower the index by one. This proves
the rank assertion once we justify the binomial formula. Ordinary
polynomial degree in $t\bmod 3$ would miss the higher differences.

## Weighted recurrence

Use the [integral Witt recurrence](../independence/README.md). In
coordinate $l$, replace $t$ in the original response by $1/z$, scale
$X_b$ by $z^{1-3^b}$, and multiply the resulting $F_l$ by
$z^{3^l-1}$ to obtain $H_l$. Hereafter $t$ denotes the reading distance.
The digit ring uses $X_b^3=z^{2(3^b-1)}X_b$. With $q=3^k$ in lag $k$,

$$
H_l=T_l-\sum_{1\le k<l}\frac{z^{q-1}}q
 ((H_{l-k}+X_{l-k})^q-X_{l-k}^q),\qquad
T_l=-\sum_{1\le a<3^l}\frac{\binom{3^l}a}{3^l}z^{a-1}.
$$

All powers of $z$ are nonnegative. A term containing digit $b<l$
costs at least $2(l-b)$ by induction since $q-1\ge2k$. These facts
hold before digit reduction as well. Define $A_l$ by setting digits
through $r$ to zero in $H_l$ and put

$$
D_l=z^{-2(l-r)}(H_l|_{X_1=\dots=X_{r-1}=0}-A_l)\quad(l>r).
$$

The difference is divisible as stated. The loss sampled by reading
$i$ is $3^i+2(m-i)$. Subtract one, the monomial weight
$\sum_{b<i}a_b(3^b-1)$ and $2(m-r)$ to obtain exactly $h$ above.
Thus we need the extracted coefficient of $D_m$ at degree $h$.

Set $s_k=3^k-1-2k\ge2(k-1)$. Through degree $e$ for
$l\ge r+2+\lfloor e/2\rfloor$ the recurrence becomes
$$
 D_l=-\sum_{s_k\le e} z^{s_k}(A_{l-k}+X_{l-k})^{q-1}D_{l-k}.
 \tag{1}
$$
In fact $l-k>r$ for those lags. For two or more copies of the
difference the expense is at least $s_k+2(l-k-r)\ge2(l-1-r)>e$.
Lags reaching $r$ or earlier have no effect through this degree.
The single-copy multiplier cancels $q$, so (1) applies modulo three.

## Two shift facts

1. Through degree $u$, $H_{l+1}$ equals $H_l$ with all digit indices
increased by one, modulo three, when $l\ge2+\lfloor u/2\rfloor$.
First work with unreduced variables. For $a\le u+1$ the coefficient
of $T_l$ is $(-1)^a\prod_{b=1}^{a-1}(1-3^l/b)/a$. The difference
from $(-1)^a/a$ has 3-adic valuation at least
$l-2\lfloor\log_3(u+1)\rfloor\ge1$ (use $3^v\ge4v-1$ for $v\ge1$).
Thus successive *differences* vanish modulo three. The recurrence
gives the same shift by induction, since a lag with $q-1\le u$
uses precision $u-(q-1)$ and $q-1\ge2k$. Congruent inputs raised
to $3^k$ agree modulo $3^{k+1}$ by repeated cubing, sufficient for
the division. This comparison never reduces a nonintegral summand
separately.

   At degree $u$ the multiplier $(A_l+X_l)^{q-1}$ uses digits only
from $l-\lfloor u/2\rfloor$ through $l$. When
$l\ge r+1+\lfloor e/2\rfloor$ and $u\le e$, the specialization
defining $A_l$ changes nothing in that window. The shift also works
in a product with $D_l$ through degree $e$: any reduction involving
a multiplier digit $b$ costs at least
$2(l-b)+2(3^b-1)>e$ including its occurrence. Thus the relations
whose weights change on shifting cannot affect that product.

2. Fix the exponents through $d$ above, require all digits from
$d+1$ through $i-1$ to have exponent two, and prescribe *any*
remaining exponents from $i$ through $m-1$. For
$i\ge d+2+\lfloor e/2\rfloor$ and $m\ge i$, the extracted
degree-$e$ coefficient of $(-1)^{m-r}D_m$ is unchanged on increasing
$i,m$ together by one, inserting another square before the prescribed
tail.

   Induct on $m$. At $m=i$ extraction of the new final square forces
lag one and the term $-z^2 X_m^2 H_m$ in $H_{m+1}$. The normalization
cancels both the sign and the shift. For $m>i$ use (1). Only
$k\le m-i+1$ can supply digit $i-1$, which is required. Put
$l=m-k\ge i-1$. A degree-$u$ multiplier shifts by fact 1 and
leaves the same lower target through digit
$i'-1$ for $i'=\min(i,l-\lfloor u/2\rfloor)$. For the new budget
$e'=e-s_k-u$ we have $i'\ge d+2+\lfloor e'/2\rfloor$. If $l=i-1$,
the lag is at least two, so $s_k\ge4$ pays for the lost position.
All remaining exponents to be supplied by $D_l$ form a prescribed
tail that shifts with the multiplier. Terms exceeding a target
exponent give zero, since reduction is excluded above. The induction
hypothesis on $l$ now compares matching terms, proving the assertion.

## Forward differences

Write $b_t(e)$ for the coefficient of $(-1)^{m-r}D_m$ just considered
with zero exponents from $i$ onward and $m=i+t$. Fact 2 allows any
sufficiently large $i$ for each $e$, including all those in our target
range. At degree zero the [leading coefficient formula](../independence14/README.md)
gives $b_t(0)=1/a_r$ for every $t\ge0$.

For $t>\lfloor e/2\rfloor$ only lags $k\le t$ enter (1).
No multiplier can use a digit before $i$, because that costs at
least $s_k+2(m-k-i+1)\ge2t>e$. Digits at or after $i$ are absent
from the target. Therefore, writing $V$ for the stabilized digit-free
series of fact 1,
$$
 b_t(e)=\sum_{s_k+u\le e}(-1)^{k+1}
 [z^u] V^{3^k-1}\ b_{t-k}(e-s_k-u).
$$
Here $u\ge0$, $k\ge1$. Since $V=-1-z+O(z^2)$, the first two
terms at lag one are $b_{t-1}(e)-b_{t-1}(e-1)$ for $e\ge1$.
Every other term has smaller residual degree than $e-1$.

Inductively $b_t(e)$ is a binomial combination of highest index
$e$ with top coefficient $(-1)^e/a_r$ on $t\ge\lfloor e/2\rfloor$.
Indeed each lower term is already in range because
$t-k\ge\lfloor(e-s_k-u)/2\rfloor$. Subtract $b_{t-1}(e)$ and
use the induction hypothesis. Integer translation preserves the
highest binomial index and coefficient by Pascal's identity.
Taking a discrete primitive raises the highest index by one with
the same coefficient, with the starting value fixing the additive
constant. This proves the formula. A fixed $m$ puts back just
the common row sign $(-1)^{m-r}$.

## Consequence for cost

At the central cut take $B=\lfloor(n-j)/3\rfloor$ and
$d=\lceil\log_3(n+2)\rceil$ for all sufficiently large $n$.
For the sum over all cuts use the same $d$ and cap $B$ at $j-d-1$,
using the [old bound](../middle/README.md) when $B<1$. Then
$$
r_j\ge j+\tfrac23\min(j,(n-j)/3)-O(\log n).
$$
On the [unit-spaced line](../cost/README.md) with numeric output
at $n+1$ the new lower bound in bits is
$$
 S_n\ge\log_2(n(n+1)!/2)+\tfrac27\log_2(12/5)n-O(\log^2 n).
$$
Indeed the error in the sum of logs is $O(\log^2 n)$ from
$\sum_{j<n}O((\log n)/j)$ since $r_j\ge j+2$. The gain over the
old estimate is the Riemann sum of
$\log_2(1+\tfrac23\min(1,(1-x)/(3x)))$ at $x=j/n$, up to the
same error. Splitting its integral at $1/4$ gives the stated constant.

This method takes one contraction per late reading. Even perfect
independence of all such contractions supplies at most $n-j$ extra
directions. A path toward exponential growth must use many directions
within a reading. One next test is to vary the exponents in a block
of suffix digits and estimate the rank after all the columns above
have been removed.

## Finite replay

For $n=35,j=17,B=6,d=2$ the five selected rows have highest
indices $2,4,8,10,12$. The [direct calculation](check.py) checks
the 65 entries from the ghost recurrence through residual degree
12. It uses no translation of digits and no binomial interpolation
to generate entries. The [output](results.txt) gives each row and
its successive initial forward differences. Exhausting the 242
nonzero row combinations confirms rank five. Thus $r_{17}\ge23$.
This checks a small projection of the actual readings. No complete
35-digit table is needed.

The replay uses the [weighted method](../middle/tail.py) with
the first positive index $r=1$ or 2. It calls $D$ in this note
`B` in the code. Lags three and higher have $s_k\ge20$.
Through degree twelve only the first digit can have its cube reduce,
since the next reduction costs sixteen. For early coordinates the
script expands every term with $v$ copies of the difference in
the power of lag $k$ from coordinate $l$. Its shift is
$s_k+2(l-r)(v-1)$. At $l=r$ use $X_r$ in place of the difference
and omit $v=q$ due to the pure digit subtraction. As in the
[earlier calculation](../middle/README.md), multiplying by nine and
working modulo 27 suffices. In a mixed term the reduced denominator
of $\binom qv/q$ divides both $v$ and $q-v$, and a pure power
gains $k$ digits of precision. After the nonlinear terms disappear
the replay queries only necessary coefficients of the single remaining
difference factor, using the full multiplier at each coordinate.

From the repository root with Python 3.9 or later and assertions enabled:

```sh
D=research/chapter16/growth26
python3 -B "$D/check.py" > /tmp/growth26.txt
diff -u "$D/results.txt" /tmp/growth26.txt
```
