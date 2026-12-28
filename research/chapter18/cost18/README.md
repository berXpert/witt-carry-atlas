# Level eleven · Fifth sharp endpoint

Base `5cc8af42cfd865de4aa57b79ccf2e2b1de4d1405` · [Forecast](prediction.md) · [Checks](expected.txt)

For any initial zeros followed by twenty-three units attaining
orders $(354294,708588)$, let s be the second sign and d the
last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{23}-A_{23}^2]\ne0\text{ in }H^1(C_{914171}).
$$
The sharp inclusive endpoint for the trigger and class is **914170**.
Exactly eight matching words reach it. Use `2111e21`, then
`22112211`, then `212`, one arbitrary unit and four copies
of another freely chosen unit. Here e is either unit. The
[delay theorem](../delay15/README.md) gives the lower bound
and opposite-digit siblings.

This research argument keeps the degree-814 input states.
The same derivative operation can be iterated under explicit
precision hypotheses. The resulting coefficients still need
new cancellation tests. I have no uniform bound on the input
precision or proof of sufficiency for every scale. Interior
zeros remain excluded.

## Reductions carried forward

Use [the fourth proof](../cost17/README.md) with row numbers
increased by two, $n=t^{1458}$, $N=n^3$, $M=N^3$. Every
response letter omits its baseline monomial. Write
$\partial=t\,d/dt$ and $h=\operatorname{ord}\partial$.

| Units | Digits | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | A,B | 1458,2916 |
| 14 | a | U | 2916 |
| 15 | a,b | x,y | 4374,8748 |
| 16 | p | H | 8748 |
| 17 | p,k | D,R | 13122,26244 |
| 18 | i | L | 26244 |
| 19 | i,j | X,W | 39366,78732 |

The [unit windows](../delay15/README.md) give
$$
 U=B-aA^2,\quad G=aA^4-bU^2,\quad
 x=A^3+nG+n^2 A^5+O(n^3),\quad
 y=U^3+bn^2U^4+O(n^3),\quad
 \partial y=bn^2 U^3\partial U+O(n^4).
$$
The next two pairs obey these same formulas with n replaced
successively by N and M. Write $\lambda=A_0=x_0$,
$H=y-px^2$, $L=R-iD^2$, $\rho=L_0$.
The earlier bounds give
$$
 728\le h(A)\le1084,\quad h(B)\ge1214,\quad
 2186\le h(x)\le3244,\quad h(y)\ge3644,
$$
$$
 6560\le\alpha=h(D)\le9724,\qquad h(R)\ge10934 .
$$

For the final four digits use $f,g,c,d$, $P=X^2$,
$Y=W-fP$, $s=\rho-f-c\ne0$, $Q=fP^2-gY^2$.
The [two maps](../compose/README.md) apply at intermediate
precision $914171-590490=323681<17\cdot19683-1$.
Opposite digits vanish. For matching digits we need
$h(Q)\le48118=914170-708588-157464$.
When $1+gY_0\ne0$, $h(Q)=h(X)\le29164$ from the
fourth endpoint by appending a matching pair
($304726-196830-78732$), since $h(W)\ge32804$.

Assume $1+gY_0=0$. The [previous product comparisons](../cost17/README.md#what-iterates)
reduce the problem as follows.

* At $\rho=0$, $f=g$, $P+gY=gW$. For $u=\operatorname{ord}L$
  the first derivative product starts at $13122+\alpha+3u$
  and the second no earlier than
  $\min(26244+3u+\alpha,52488)$. Only $u\ge8424$ needs
  checking. Normalize signs to $H_0=i=-1$. If $k=-1$
  then $u\le\alpha=4374+h(x)\le7618$.
* Otherwise normalize $\rho=1$. The case $j=-1$ ends at
  $26244+\alpha$. For $j=1$ divide by $M^2$, leaving
  budget 21874. At $i=-1$, $v=\operatorname{ord}H\le2917$
  excludes 2916 by the [fourth delay test](../cost17/README.md#delay-test-k--1).
  Compare $9v-13122+4374+h(x)$ and $8748+3v+h(x)$
  as [before](../cost16/README.md#case-i--1). The earlier
  order is at most 20743. The auxiliary derivative proof
  scales because $26244+20743<9\cdot5227$, and the mixed
  derivative starts at least at $17496+1458+2186$.
* For $i=1$, $H_0=-1$ and the previous coefficient test
  ends at $\alpha$ unless $(R+D^2)/N$ has constant
  $\lambda$. At $k=1$ the second term then wins at
  $8748+h(x)$. This leaves $k=-1$.

## Delay at k = 1

Put $S=R+D^2=L$ and $q=H+x^2$. Modulo $N$,
$$
 S/N=q^3/N-x^3(px^4-H^2).
$$
A hit through 4050 suffices to exclude a new maximum,
with equality at 4050 also needing exclusion.

For $p=1$ we have $U_0=0$, $w=\operatorname{ord}y
=3\operatorname{ord}U\le2919$. Compare $3w-4374$ and w
since $q=y$, $px^4-H^2=-y^2-yx^2$. Only $w=2187$,
$\lambda=-1$ can cancel. Put $Z=U/t^{729}$. The first
positive offset l of Z is at most $1084-729=355$ since
$h(U)=h(A)$. After stripping $t^{2187}$ from $S/N$,
the expression below 1458 is $Z^9-Z^3$, first at $3l$.

For $p=-1$, $U_0=1$. Write $z=(y-x^2)/n$. Then
$$
 S/N=z^3-x^3(y^2+n^2 z^2)\pmod N .
$$
If $b=-1$ the derivative of G starts strictly after $h(A)$,
whereas $h(y)=2916+h(A)$. Differentiating $y^2+q^2$,
the other term $q\partial q$ starts later since
$\operatorname{ord}q\ge1458$. Thus a hit occurs by 4000.
For $a=b=1$ the row-13 second sign is $-1$. This is the
[alternating transition](../delay15/README.md#when-does-the-delay-propagate).
With $d_0=1458$, the previous delay at absolute degree
$6d_0+u_{old}=8748+u_{old}$ maps to triple its
degree below $8d_0$. Thus $u_{old}<2808$ gives $u<8424$.
The fourth test leaves only the two offsets 2917, mapping to
$24d_0+1=34993$, or $u=8749$. Then $\alpha=8749$ and
$13122+4\cdot8749=48118$, with $c=d=f$ forced for a match.

For $a=-1,b=1$ set $w=\operatorname{ord}B$. By the
[earlier row-12 test](../cost16/README.md#case-i--1),
$486\le w\le975$. The [Laurent certificate](algebra.py)
through 4050 gives
$$
 S/N=B^9/n^3-A^{15}B^3
 +n(A^{16}B^3+A^{14}B^4-A^{12}B^5)
 +n^2(AB^2-A^3B).
$$
Only the first two can lead. They tie at $w=729$ and
cancel only for $\lambda=1$. With $Z=B/t^{729}$ compute
the quotient by $t^{2187}$ through 1863 as
$$
 Z^9-A^{15}Z^3+n(Z^3-Z).
$$
This uses A through 621 and B through 1350. The latter
is available since the row-12 first cube needs offset
450 and the fourth power needs 378, with the auxiliary
correction only at 1458. The scan finds no hit later
than offset 729 in this quotient.

## Iterating a derivative comparison at k = −1

After dividing by $M^2 N^2$, the remaining budget is 13126.
We use only 6919. The [fourth derivative test](../cost17/README.md#derivative-test-k--1)
gives $V\partial x+J\partial y$. Write
$F=px^4+H^2$, $s_1=q^3/N-\lambda F$. Then
$s_{1,0}=\lambda$ in the surviving case. For coefficient
offsets below 4374 set
$$
 C_*=(s_1^3-x^3)/N-F,\qquad
 V=px[C_*(x^2-H)+1],\qquad J=1-C_*H .
$$
If $(C_*)_0\ne1$ the first product wins.
Otherwise $J_0=-1$ and V starts at least at 1458.
The omitted coefficient terms at offset 4374 are relevant
in one case below, where we use the longer Laurent formula.

The reusable step for any such pair of coefficients is
to divide by $n^2$ when $V=nT$. The new coefficients on
$\partial A,\partial B$ are
$$
 T[aA(A^2+bU)-nA^4]+JbU^3aA,\qquad
 TbU+JbU^3
$$
modulo derivative errors of order at least $n^2$.
This follows immediately from the unit windows. A later
quotient requires stronger error bounds. Coefficients
alone do not ensure that the resulting first term survives.

### Minus branch

For $p=-1$, $U_0=1$, $q=nz$ as above, $F=yq$. Thus
$C_*=z^9/n^3-x^3z^3-x^3/n^3-F$ below 4374
(replacing $\lambda$ by $x^3$ costs at least 4374).
Here $V=x(C_*y-1)$. For $b=-1$ the second term wins
after the reusable step since $h(G)>h(A)$.

For $b=1$ take $d_1=(x-\lambda)/n$. Through 1058 use
$d_1=(A^3-\lambda)/n+G$ and
$z=(U^3-1)/n+\lambda d_1$. The two constant tests are
$z_0=\lambda$ and $z_{486}-(d_1)_0=-1$. Through 1058,
$$
 T=\lambda\frac{(z^9-\lambda)/n^3-d_1^3-\lambda z^3-1}{n}-d_1.
$$
This needs z and $d_1$ through 838. If $T_0\ne-1$
the new first coefficient is a unit. Otherwise the
second coefficient has constant 1.

For $a=1$ the [scan](next.inc) evaluates the two
coefficients above with $J=-1$, $U^3=1$, dropping
the term with n. Through 1786 for the derivative this
is sufficient because $h(A)\ge728$. The last hit is 1732.

For $a=-1$, $B_0=0$. The two constant tests force
$B_{486}=B_{648}=0$, so $w=\operatorname{ord}B\ge702$.
The [second Laurent check](algebra.py) gives the first
new coefficient through 1706:
$$
 (A^{12}-A^{10}B-A^{13}n)B^{27}/n^{13}
 +(A^{18}-A^{16}B)B^3/n-A^3B^2 .
$$
Both Laurent checks use $A^{18}=1+O(t^{4374})$ and
$A^{54}=1+O(t^{13122})$ only when the term's weight
allows. Errors of order $n^3$ in x,y affect z only at
$n^2$, and the two cubings in $z^9$ protect its precision.
With $e$ the row-11 first noncube offset, $h(A)=486+e$
and $h(B)=972+w+e$. Compare $27w-18954$, $3w-1458$
and $486+w$. The first two tie at 729 and **add**
because $A_0^{12}=A_0^{18}=1$. Their minimum ties the
third only at the excluded 972. The term at $2w$ is
later than the third. Thus a hit occurs by 2311.

### Plus branch

For $p=1$, $U_0=0$. Apply the [fourth Laurent comparison](../cost17/README.md#derivative-test-k--1)
at triple weights. The two constant tests now force
$y_{1458}=y_{1944}=0$. Thus $\operatorname{ord}U\ge702$
by sparse support. For $w=3\operatorname{ord}U$ compare
$3w-4374$, $9w-17496$ and $1458+w$. Here
$h(x)=1458+h(A)$ and $h(y)=2916+w+h(A)$ by
the [auxiliary comparison](../cost17/README.md#what-iterates).
The excluded 2916 cannot occur. Without cancellation the
earlier term appears by 6919, within the available precision.
Only $w=2187,\lambda=1$ can cancel.

Put $Z=U/t^{729}$. The longer fourth Laurent formula
gives through 4703
$$
 V=t^{2187}(Z^9-Z^{27})-t^{4374}Z^6
$$
when Z has no positive offset below 162. Indeed
$y=t^{2187}Z^3+O(N)$, $x^{21}=1+O(N)$ and the factor
$1+y$ on the difference is invisible here. If Z has an
earlier positive offset l, V starts at $2187+9l<3645$
and its product wins. Otherwise put $T=V/t^{3645}$.
Divide by $t^{5103}$. Through coefficient offset 1058
the resulting pair is
$$
 aA[T(A^2+bU)-bZ^3],\qquad b(TU-Z^3).
$$
Indeed the auxiliary derivative at y is valid through
$5103+1786=6889$ by the same scalar cancellation as in
the fourth proof. The mixed derivative starts no earlier
than $5832+729+728$. Computing T uses Z through 279.
The scanner finds no unresolved comparison through 1786.

## Finite checks and replay

The [driver](scan.py) replaces the tests after row 11 in
the [degree-814 reduction](../scale13/README.md#reducing-the-zero-prefix-calculation-to-degree-814).
The two derivative checks need A,B through 1058 as values.
If the first coefficient begins at offset g below 486,
a unit wins immediately at g zero. Otherwise the scanner
checks the second coefficient is a unit and
$h(A)+g\ne h(B)$, with h clipped above 1786. This check
matters because the bounds on $h(B)-h(A)$ alone do not
give a gap of 486. For the remaining products the first
coefficient begins at least at 486. Thus A,B derivatives
through 1300,1786 suffice. The longer B request in the
delay test uses only row-11 values through 450. For $0<g<486$
the scanner checks $h(A)+g<1625$, below the first
possible error of $h(B)$, and $h(A)\le1084$ is safe.
For the later products it checks
[late derivative cancellation](../cost16/README.md#late-derivative-cancellation)
with $M=aV,N=J$. Thus row-11 values through 572 and
derivatives through 652 and 814 respectively suffice.

The two histogram blocks give the unprefixed control and
all 403 zero-count representatives. Each representative
supplies all 512 nine-unit words followed by all four-digit
unit extensions. The histogram counts only the refined
tests. The complete block has 74152 delay tests (reporting
u), 3222 plus and 216008 minus tests (reporting offsets
after division). The first attempt to end the minus branch
through 1786 without splitting by a left 72 unprefixed
comparisons unresolved. The extra Laurent comparison
settles these.

Run here with Python 3, C++17 and threads. Existing rows
from level eight suffice. To regenerate them allow 284 MB
of temporary storage.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B algebra.py
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
~~~
