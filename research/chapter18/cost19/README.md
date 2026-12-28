# Level twelve · Sixth sharp endpoint

Base `18cd603a6fc6574e07a67ec3fd57740aa375ed82` · [Forecast](prediction.md) · [Checks](expected.txt)

For arbitrary initial zeros followed by twenty-five units
attaining orders $(1062882,2125764)$, let s be the second
leading sign and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{25}-A_{25}^2]\ne0\text{ in }H^1(C_{2742503}).
$$
The sharp inclusive endpoint for the trigger and class is
**2742502**. Exactly eight matching words attain it.
Use `2111e21`, then `2211221122`, then `121`, any one
unit and four copies of a freely chosen unit, with either
unit e. The [delay theorem](../delay15/README.md) gives
these examples and their opposite-digit controls.

This is a research proof with finite checks. The degree-814
states suffice again. The derivative recursion is explicit,
but I have no all-scale induction on its surviving terms.
This result excludes interior zeros and is independent of
the contact calculations.

## The inherited comparisons

Shift the [fifth proof](../cost18/README.md) up two rows.
All series letters have their baseline monomials removed.
Write $m=t^{1458}$, $n=m^3$, $N=n^3$, $M=N^3$,
$\partial=t\,d/dt$ and $h=\operatorname{ord}\partial$.
Use X,Y for the new **input** at row 13. Call the final
row before the last four units $X_*,W_*$.

| Units | Digits | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | X,Y | 1458,2916 |
| 14 | e | U | 2916 |
| 15 | e,f | A,B | 4374,8748 |
| 16 | a | H | 8748 |
| 17 | a,b | x,y | 13122,26244 |
| 18 | p | $y-px^2$ | 26244 |
| 19 | p,k | D,R | 39366,78732 |
| 20 | i | L | 78732 |
| 21 | i,j | $X_*,W_*$ | 118098,236196 |

Thus the letters U,H here are one pair earlier than in
the fifth proof. Set $\lambda=X_0=A_0=x_0$. The
[unit windows](../delay15/README.md) give
$$
 U=Y-eX^2,\quad G=eX^4-fU^2,\qquad
 A=X^3+mG+m^2X^5+O(m^3),\quad
 B=U^3+fm^2U^4+O(m^3),\quad
 \partial B=fm^2 U^3\partial U+O(m^4).
$$
Subsequent pairs use the same formulas with successive
cubes of m. In particular $H=B-aA^2$ and $L=R-iD^2$.

For the remaining digits $u,v,c,d$ put $P=X_*^2$,
$Q=uP^2-v(W_*-uP)^2$, $\rho=L_0$ and $s=\rho-u-c$.
The [last two maps](../compose/README.md) have intermediate
precision $2742503-1771470=971033<17\cdot59049-1$.
Opposite digits vanish. For matches the shifts total
2125764, the Q baseline is 472392 and the target is
$h(Q)\le144346$.

Here are the scaled bounds used from the preceding proofs.
The same leading map applied to the fifth endpoint gives
$h(X_*)\le914170-590490-236196=87484$ since
$h(W_*)\ge98414$. Earlier levels give $h(D)\le29164$,
$h(x)\le9724$, $2186\le h(A)\le3244$,
$h(B)\ge3644$, $728\le h(X)\le1084$ and $h(Y)\ge1214$.

* If $1+v(\rho-u)\ne0$, the first product wins by 87484.
  Otherwise at $\rho=0$ the product orders are
  $39366+h(D)+3l$ and at least
  $\min(78732+3l+h(D),157464)$, where $l=\operatorname{ord}L$.
  Only $l\ge25272$ needs testing. Normalize the row-17
  second sign so the row-18 first sign is $i=-1$.
  At $k=-1$, $l\le13122+h(x)\le22846$.
* For $\rho\ne0$ normalize $\rho=1$. At $j=-1$ the
  answer is $78732+h(D)$. For $j=1$ division by $M^2$
  leaves 65614. At $i=-1$ the earlier delay
  $r=\operatorname{ord}(y-px^2)$ is at most 8749 and
  cannot be 8748 by the fifth result. As in the
  [two-product comparison](../cost16/README.md#case-i--1)
  compare $9r-39366+13122+h(x)$ and $26244+3r+h(x)$.
  These differ and the smaller is at most 62215.
  The auxiliary comparison scales since
  $78732+62215<27\cdot5227$ and the mixed derivative
  begins at least at $52488+4374+6560$.
* At $i=1$ the same constant test as
  [before](../cost18/README.md#reductions-carried-forward)
  ends at $h(D)$ unless $(R+D^2)/N$ has constant
  $\lambda$. Then $k=1$ ends at $26244+h(x)$, leaving
  $k=-1$. A further division by $N^2$ leaves 39370.

## Delay at k = 1

Apply [the fifth delay calculation](../cost18/README.md#delay-at-k--1)
with tripled weights. Here $L=R+D^2$.

* For $p=1$ compare $3w-13122$ and w where
  $w=3\operatorname{ord}H\le8748+3$. At $w=6561$,
  $\lambda=-1$, the first positive offset of $H/t^{2187}$
  is at most $3244-2187=1057$ since $h(H)=h(A)$.
  Its triple is below 4374, giving a hit before the target.
* For $p=-1$, $H_0=1$. At $b=-1$ differentiation gives
  a hit in $L/N$ by $8748+3244=11992<12150$.
  At $a=b=1$ use the [alternating reversal](../delay15/README.md#when-does-the-delay-propagate).
  Offsets below 8424 at the preceding delay map below
  25272. The only remaining two have offset 8749 and
  map to absolute order $24\cdot4374+1=104977$,
  so $l=26245=h(D)$. This yields
  $39366+4\cdot26245=144346$, with $c=d=u$ forced.
* At $a=-1,b=1$ the earlier Laurent comparison applies
  with $w=\operatorname{ord}B\le2919$. Compare
  $9w-13122$ and $3w$. Only $w=2187$, $\lambda=1$
  can cancel. Put $Z=B/t^{2187}$. After removing
  $t^{6561}$ from $L/N$ the formula below 4374 is
  $Z^9-A^{15}Z^3$. Since $A^{15}=1+O(t^{4374})$
  and $Z=(U/t^{729})^3+O(t^{2187})$, its order is
  nine times the first positive offset in $U/t^{729}$.
  That offset is at most $1084-729=355$ because
  $h(U)=h(X)$. This closes the delay outside the
  alternating image without another census.

## Derivatives at k = −1

In each comparison one can pull a pair of coefficients
back through the row map. For example if $V=mT$,
then $(V\partial A+J\partial B)/m^2$ has coefficients
$$
 T[eX(X^2+fU)-mX^4]+J fU^3 eX,\qquad
 TfU+JfU^3
$$
on $\partial X,\partial Y$ up to an additive derivative
error of order at least 2916. This follows by direct
differentiation. It requires no assertion about the
reducibility of the next coefficients.

### Plus branch

For $p=1$, use [the previous plus comparison](../cost18/README.md#plus-branch).
Its two constant tests give $\operatorname{ord}H\ge2106$
by the sparse gaps. With $w=3\operatorname{ord}H$
compare $3w-13122$, $9w-52488$ and $4374+w$.
The excluded 8748 cannot occur. Without cancellation
a hit occurs by $8748+8751+3244=20743$.
The only remaining case is $w=6561$, $\lambda=1$.
Put $Z=H/t^{2187}$ in this orientation. If the first
positive offset g of Z is below 486 the term at
$6561+9g$ wins. Otherwise divide by $t^{15309}$.
We need only through 4000 afterward. Indeed the row-17
auxiliary derivative is available through 20743 by
[the earlier scalar cancellation](../cost17/README.md#what-iterates)
at triple weights. The coefficients on $\partial A,\partial B$
through 1326 are
$$
 aA[T(A^2+bH)-bZ^3],\qquad b(TH-Z^3),\quad
 T=(Z^9-Z^{27})/n .
$$
This uses the longer Laurent expansion from the fourth
proof. The next term of T starts at 2187.

Since $H$ is delayed, $U_0=a$. If $f=a$ then
$h(A)=1458+h(X)\le2542$ and $g\le355$. For $f=-a$,
$g\ge486$ implies $h(A)=h(H)\ge2674$,
whereas $h(B)=2916+h(X)\le4000$. The difference is at
most 1326. When $g>486$, T has zero constant, so the
first coefficient is a unit. At $g=486$ the scan shows
**no further Z coefficient through 646**. Then T is
constant through 1326 because $9\cdot161>1326$.
The first coefficient either has a nonzero constant
or vanishes through that difference. The second is a
unit. This suffices for both b.

For this gap test one may orient $U_0=-1$, $f=1$ instead,
since simultaneous sign reversal preserves gaps. In
this orientation $H=B+A^2$. Put $S=H/m$. Through 1058
use
$$
 S=(U+X^2)^3/m-\lambda G .
$$
No $e=1$ reaches order 729 with silence through 1058.
For $e=-1$ the [fourth refinement](../cost17/README.md#delay-test-k--1)
computes S through 1459 using
$$
 S=(U+X^2)^3/m-X^3 G +m(U^4+G^2-X^8).
$$
The last parenthesis contributes just 1 there. X through
1058 suffices as $\partial G/\partial X$ vanishes below
486. Y through 1459 includes the correction
$\lambda t^{1458}$ from the ninth first response to
power 27. The scanner uses only through 1375 to check
the gap, so this last correction is also a control.

### Minus branch

For $p=-1$, $H_0=1$. Apply [the previous minus comparison](../cost18/README.md#minus-branch).
The case $b=-1$ ends after division by $n^2$ at $h(A)$.
For $b=1$ put
$$
 d_1=(x-\lambda)/n,\quad z=(y-x^2)/n,\quad
 C_*=z^9/n^3-x^3 z^3-x^3/n^3-y(y-x^2),
 \qquad T=x(C_*y-1)/n.
$$
The surviving conditions are $z_0=\lambda$,
$z_{1458}-(d_1)_0=-1$, $T_0=-1$.
The earlier tests otherwise give a hit by $h(A)$
after the applicable divisions. After division by
$n^2$ the coefficients on $\partial A,\partial B$ through
3164 are $aA[T(A^2+H)-1]$ and $TH-1$. Indeed
$C_*$ is needed only through $4374+3164<13122$.
The derivative error from this division starts at 8748.

For $a=-1$ the [fifth Laurent test](../cost18/algebra.py)
applies at tripled weights. For $w=\operatorname{ord}B\ge2106$
compare $27w-56862$, $3w-4374$ and $1458+w$.
The first two add at 2187. The excluded tie with the
third would require 2916. This gives a hit by 6919.
Here the fifth test uses coefficient precision
$3\cdot1706=5118$ in its **longer** formula retaining
the n term and the full second coefficient before
division. This precision is still below 13122 even
after adding 4374 for the computation of T.

For $a=1$, $U_0=-1$ and $H=B-A^2$.
The first coefficient is $A(TB-1)$.
It starts at least at 1458, as verified below. For
$f=1$ the leading derivative cancels in G, so the
second term wins at $2916+h(X)$.
For $f=-1$ put $L_1=A(TB-1)/m$, $J=TH-1$ and apply
the reusable step. Its output is
$$
 V=L_1[X(X^2-U)-mX^4]-JU^3X,\qquad K=-L_1 U-JU^3.
$$
Any hit through 2311 suffices, requiring the original
combination only through $8748+2916+2311=13975$.

To see the gaps and compute low slots, use
$d=(A-\lambda)/m$, $r=(B+1)/m$,
$W=r+\lambda d$, $C=r-\lambda d$. Through 1058,
$d=(X^3-\lambda)/m+G$ and $r=(U^3+1)/m$.
Through 2516 we have
$$
 d_1=d^3+mC,\qquad z=W^3+\lambda d_1,
 \qquad T=\lambda\frac{(z^9-\lambda)/n^3-d_1^3-\lambda z^3-1}{n}-d_1 .
$$
Indeed $H=1+mW+O(m^2)$, and $A^4-H^2=mC+O(m^2)$.
Computing T here needs z through 2223 and $d_1$
through 2296 or directly through 2516, all available
from the stated d,r slots. The first positive offsets
of d,r are at least 486, and the next after 486 is
at least 648 by the [sparse slots](../support/README.md).
Thus the first possible offsets of $d_1,z$ are 1458,
1944 and then at least 2106. This gives T no positive
offset below 1458. In particular $J_0=1$ and
$L_1=-\lambda((T+1)/m+r)$ through 1058.

For $e=-1$ the scanner checks V is either a unit or
vanishes below 486. It computes the derivative through
1786 in the latter case. The largest first hit is 1732.
The initial attempt to apply this cutoff to both e
left 72 unprefixed tests unresolved.

For $e=1$ the scanner verifies $w=\operatorname{ord}Y\ge729$
on every survivor. Here $w\le975$, $w\ne972$ by
[the row-12 test](../cost16/README.md#case-i--1).
A [weighted identity](algebra.py) through 1706 gives
$$
 V=(X^3+XY)Y^{81}/m^{40}
 -(1+X^4Y)Y^{27}/m^{13}
 +(1+X^4Y)Y^3/m-X^3Y^2.
$$
The script assigns weights 729 and 1458 to Y and m,
and reduces X powers modulo $6,18,54,162,486$ only
when the order of the discarded factor exceeds the
required precision. Indeed $X^j-1$ has order at least
$243j$ for those j by Frobenius. The substitutions
omit $O(m^3)$ in A,B and $O(n^2)$ in x,y, affecting
z only at order 2916 or higher. This suffices for z
through 2512, the longer request arising from $x^3 z^3$.
The polynomial cutoffs on $C_*,T,L_1$ are 7800,3200,1706,
exceeding or meeting the needs $7538,3164,1706$.

Now $h(X)=486+h(A_{11})$ and
$h(Y)=972+w+h(A_{11})$ with the row-11 first response
also normalized. Compare $81w-58320$, $27w-18954$,
$3w-1458$ and $486+w$. At 729 the first three
coefficients, divided by the common leading trit of Y, sum to $\lambda-1+1=\lambda$.
For larger w the third beats the first two. The tie
with the fourth at 972 is excluded. The $2w$ term
is later than the fourth. V has zero constant, forcing
$(L_1)_0=1$ and $K_0=-1$. The earlier hit is therefore
at most $972+975+364=2311$.

## Replay

The [driver](scan.py) uses the [degree-814 reduction](../scale13/README.md#reducing-the-zero-prefix-calculation-to-degree-814)
and replaces the tests after row 11. The minus derivative
scan requires X,Y values through 1058 and derivatives
through 1300,1786. The plus test uses the longer row-13
second value from the fourth proof. The scanner checks
[late derivative cancellation](../cost16/README.md#late-derivative-cancellation)
with $M=eV,N=J$ after removing s. Thus row-11 values
through 572 and derivatives through 652 and 814 respectively suffice. This
uses the complete states with the fixed point after
402 zeros and all 512 nine-unit words per representative.

The two histogram blocks show the unprefixed control
and all 403 representatives. Counts refer to refined
checks only. The complete block includes 390104
minus-branch lower bounds on w, 4838 plus gaps and
203112 minus derivative tests. The longer Laurent
identity explains why the previous short cutoff alone
does not close the induction.

Run here with Python 3, C++17 and threads. Existing
level-eight rows can be reused. Regenerating them needs
about 284 MB of temporary space.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B algebra.py
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
~~~
