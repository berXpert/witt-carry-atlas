# Level thirteen · Seventh sharp endpoint

Base `c03f0a53a48cd9db9d742a0dd8f3ce05bebee562` · [Forecast](prediction.md) · [Checks](expected.txt)

For arbitrary initial zeros followed by twenty-seven units
attaining orders $(3188646,6377292)$, let s be the second sign
and d the last digit. Then
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{27}-A_{27}^2]\ne0\text{ in }H^1(C_{8227499}).
$$
The sharp inclusive endpoint for the trigger and class is
**8227498**. Exactly eight matching words attain it. Take
`2111e21`, append six pairs alternating 22 and 11 starting
with 22, then `212`, an arbitrary unit and four copies of
a freely chosen unit. The digit e can be either unit.
The [delay theorem](../delay15/README.md) gives these
examples and their opposite-digit controls.

The minus comparison closes with sparse slots and the
81st power. The predicted 243rd power is unnecessary.
The plus comparison needs post-sparse information. Two
prefixes make the derivative products meet at offset 10942.
They add there. This research result excludes interior zeros
and leaves higher levels open.

## Inherited reductions

Shift the [sixth proof](../cost19/README.md) up two rows.
Let $r=t^{1458}$, $m=r^3$, $n=m^3$, $N=n^3$, $M=N^3$.
Use $\partial=t\,d/dt$, $h(F)=\operatorname{ord}\partial F$.
Letters below strip the baseline powers.

| Units | Digits | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | u,v | 1458,2916 |
| 14 | g | L | 2916 |
| 15 | g,j | X,Y | 4374,8748 |
| 16 | e | U | 8748 |
| 17 | e,f | A,B | 13122,26244 |
| 18 | a | H | 26244 |
| 19 | a,b | x,y | 39366,78732 |
| 20 | p | $y-px^2$ | 78732 |
| 21 | p,k | D,R | 118098,236196 |
| 22 | i | $R-iD^2$ | 236196 |
| 23 | i,q | $X_*,W_*$ | 354294,708588 |

Here j names the second digit of the new first pair and q
is the sixth proof's j. Write $\lambda=u_0=X_0=A_0$.
The [unit windows](../delay15/README.md) give
$$
 L=v-gu^2,\quad F=gu^4-jL^2,\quad
 X=u^3+rF+r^2u^5+O(r^3),\quad
 Y=L^3+jr^2L^4+O(r^3),\quad
 \partial Y=jr^2L^3\partial L+O(r^4).
$$
Repeat with successive cubes of r. Thus $U=Y-eX^2$,
$H=B-aA^2$. Earlier bounds give
$728\le h(u)\le1084$, $h(v)\ge1214$,
$2186\le h(X)\le3244$, $h(Y)\ge3644$,
$6560\le h(A)\le9724$ and $h(B)\ge10934$.

The [last two maps](../compose/README.md) use intermediate
precision $8227499-5314410=2913089<17\cdot177147-1$.
For the sixth proof's final Q we need
$h(Q)\le433030=8227498-6377292-1417176$.
The opposite final digit vanishes. In the ordinary
nonzero-product case the sixth endpoint gives
$h(X_*)\le2742502-1771470-708588=262444$
because $h(W_*)\ge295244$.
The [remaining comparisons](../cost19/README.md#the-inherited-comparisons)
have the following scaled cutoffs.

* For $\rho=(W_*)_0=0$, write $l=\operatorname{ord}(R-iD^2)$.
  Compare $118098+h(D)+3l$ with a second order at least
  $\min(236196+3l+h(D),472392)$.
  Since $h(D)\le87484$, only $l\ge75816$ needs testing.
  In the delay orientation $k=-1$ ends by
  $l\le39366+29164$. For $k=1$ the
  [sixth delay proof](../cost19/README.md#delay-at-k--1)
  applies at triple weights. For $p=1$ the critical input
  has first positive offset at most $9724-6561=3163$,
  with triple below 13122. For $p=-1,b=-1$ the
  derivative hits by $26244+9724<36450$ after division
  by N. For $p=-1,b=1,a=-1$ the critical case has
  $\operatorname{ord}Y=2187$ and the ninth multiple
  of the first positive offset is at most
  $9(3244-2187)<13122$. On the alternating image
  $p=-1,a=b=1$ the [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends offsets below 25272 below 75816. The two offsets
  26245 become $24\cdot13122+1=314929$ in absolute
  degree, hence $l=h(D)=78733$. This gives
  $118098+4\cdot78733=433030$.
* Otherwise orient $\rho=1$. For $q=-1$ the answer
  is $236196+h(D)$. For $q=1$ division by $M^2$
  leaves 196834. For $i=-1$ compare
  $9w-118098+39366+h(x)$ and $78732+3w+h(x)$,
  where $w=\operatorname{ord}(y-px^2)\le26245$ excludes
  26244 by the sixth delay test. The earlier hit is by
  186631. The auxiliary cutoff satisfies
  $236196+186631<81\cdot5227$ and the mixed derivative
  starts at least at $157464+13122+19682$.
* At $i=1$ the same leading tests end at $h(D)$
  or $78732+h(x)$, leaving only $k=-1$ after a
  further division by $N^2$. The remaining budget is 118102.

## Plus comparison, p = 1

The [previous plus argument](../cost19/README.md#plus-branch)
applies at triple weights. Compare $3w-39366$,
$9w-157464$ and $13122+w$ for $w=3\operatorname{ord}H$
with $26244$ excluded. Without cancellation the earlier
hit is by $26244+26247+9724=62215$.
Only $w=19683$, $\lambda=1$ can cancel.
Put $Z=H/t^{6561}$. A first positive offset below 1458
ends the comparison by the ninth-power term. Otherwise
divide by $t^{45927}$ and work through 11992.
The row-19 auxiliary derivative is valid through 62215
by the same scaled scalar estimate. The coefficients
on $\partial A,\partial B$ through 3972 are
$$
 aA[T(A^2+bH)-bZ^3],\qquad b(TH-Z^3),\qquad
 T=(Z^9-Z^{27})/n .
$$
The next term of T starts at 6561.
Here $U_0=a$. If $f=a$, then $h(A)=4374+h(X)\le7618$,
giving a positive offset below 1458. For $f=-a$ we
have $h(A)=h(H)\ge8020$ and
$h(B)=8748+h(X)\le11992$, a difference of at most
3972. The derivative test therefore finishes unless
Z has a term at offset 1458 and another between
1459 and 1899 inclusive. Indeed these are the only
slots contributing to T through 3972. Both $A^2$ and
$Z^3$ are constant there and the second coefficient
is a unit.

### Recovering the gap

Orient $U_0=-1,f=1$ by a common sign change to
compute the gap. Set $S=H/m=(B+A^2)/m$.
The target is $\operatorname{ord}S=2187$.
For $e=1$, $Y_0=0$. Below 4374,
$$
 S=Y^3/m+\lambda(Y^2+X^2Y).
$$
Comparison of $3\operatorname{ord}Y-4374$ with
$\operatorname{ord}Y$ forces $\operatorname{ord}Y=2187$
and $\lambda=1$ for this target. Then with
$P=L/t^{729}$ the quotient by $t^{2187}$ begins
as $P^9+P^3$ below 1458. Its first positive offset
is at most $3(1084-729)<1458$.

For $e=-1$ we have $Y_0=L_0=1$. Put
$z=(Y-X^2)/r$, $C=(L^3-1)/r$,
$E=z+\lambda L+\lambda$.
Expanding the unit identities through 2629 gives
$$
 S/r=E^3/r+\lambda r(jL-C^2-z^2),\qquad
 z=(L-u^2)^3/r+\lambda F\quad\text{through 1362}.
$$
Indeed $S=z^3-X^3(Y^2+r^2 z^2)$ below 4374,
$Y=L^3+jr^2L^4+O(r^3)$ and $X^3=\lambda+O(r^3)$.
The sign inside E matters.
An exploratory test with the opposite sign missed the
two derivative ties below and was discarded.

For $j=-1$ the derivative of E through 1084 equals
$\lambda(\partial F+\partial L)$. Its first term is
at $h(u)$ because the multiplier on $\partial u$ has
constant $\lambda g\lambda(1+j+1)\ne0$.
Consequently $E^3/r$ has a hit at
$3h(u)-1458\le1794$, different from 729 and 1458
because $3\nmid h(u)$. The correction starts at
1458 with its next possible term at 1944. Hence the
target order and gap cannot both hold.

For $j=1$ the scan computes E through 1362 and the
correction through 1171. It needs u through 1058
and v through 1362. Holding v fixed, the first
variation of $F+L$ in u has order at least 486.
The cubed input uses only through 940. In the
correction, the variation of $L-z^2$ has zero
constant when $z_0=\lambda$ since
$\partial z/\partial u$ has constant $-g$.
The latter condition follows from $E_0=0$ on every
survivor. Higher variations are beyond precision.
The row-13 v request follows from the row-11 input
through 454 in the cube and 390 in the fourth power,
before the auxiliary correction at 1458.

### Two products meet

Among 138632 representatives passing the order test,
only two need the last comparison. The [direct ghosts](direct.txt)
at the recorded seventeen-unit prefixes give raw Euler
coefficients 2 at 8755 and 10942 for A and B respectively.
The raw eighteenth responses start at 32805 and have
coefficient 2 at relative offsets 0,1458,1701, with no
other terms through 1701. Reverse signs to take
$\lambda=1,a=-1$. All five coefficients become 1.
Cancellation of the constant in the first multiplier
requires $b=1$. Then T has first positive offset
$9(1701-1458)=2187$ with coefficient 1.
The two products meet at $8755+2187=10942$ with
coefficients $-1,-1$. Their sum is nonzero.

## Minus comparison, p = −1

Use [the sixth minus calculation](../cost19/README.md#minus-branch)
at triple weights with its notation $d_1,z,T,L_1,J,V,K$
local to this section. In particular this z differs from
the plus calculation. $H_0=1$. The case $b=-1$ ends
at $h(A)$ after the applicable divisions. At $b=1$
the two constant tests there and $T_0=-1$ remain
necessary. For $a=-1$ compare $27w-170586$,
$3w-13122$ and $4374+w$, where $w=\operatorname{ord}B$.
The first two add at 6561 and 8748 is excluded.
The bound is 20743 by the fifth Laurent formula at
nine times its original weights.

Suppose $a=1$, so $U_0=-1$. At $f=1$ the second term
wins by $8748+h(X)$. At $f=-1$ the next division by
$m^2$ gives coefficients on $\partial X,\partial Y$
$$
 V=L_1[X(X^2-U)-mX^4]-JU^3X,\qquad
 K=-L_1 U-JU^3,\qquad
 L_1=A(TB-1)/m,\quad J=TH-1 .
$$
The precision cost through here is
$236196+78732+26244+8748=349920$.
Through residual offset 6919 the sixth proof's error
bounds simply triple. We spell out the two remaining
branches.

### e = 1

Here $Y_0=L_0=0$. The [sparse check](sparse.py)
on the surviving inputs gives $\operatorname{ord}L\ge720$,
including 32 prefixes with equality. Thus
$w=\operatorname{ord}Y\ge2160$.
The earlier $729$-weight identity alone would not cover
the equality cases. The [extended identity](algebra.py)
at weight 720, tripled for this application, gives
through 5118
$$
 V=(X^3+XY+X^4m)Y^{81}/m^{40}
 -(1+X^4Y)Y^{27}/m^{13}
 +(1+X^4Y)Y^3/m-X^3Y^2 .
$$
The extra term $X^4Y^{81}/m^{39}$ enters the window
but never leads. The script uses exactly the
[previous weighted reduction](../cost19/README.md#minus-branch)
with the smaller lower bound. The polynomial cutoffs follow
from the same precision estimates as in the sixth proof. The three candidate
orders are $81w-174960$, $27w-56862$ and $3w-4374$.
Below 2187 the first wins, at 2187 their sum divided by
the leading trit of Y has coefficient $\lambda$, above it the third wins.
The other derivative adds the comparison $1458+w$
by the row-13 delayed calculation. If V has zero
constant then $K_0=-1$ as at the sixth endpoint.
The tie at 2916 is excluded by the fourth delay test.
This gives a hit by 6919.

### e = −1

Here $Y_0=L_0=1$, and $J_0=1$.
Through offsets below 4374,
$V=X(1-L_1Y)$, $K=1-L_1U$.
Thus $(L_1)_0=1$ is required for further cancellation.
It gives $K_0=-1$. To see what survives, use the
following normalized jets:
$$
 \xi=(X-\lambda)/r,\quad \eta=(Y-1)/r,
 \quad d=(A-\lambda)/m,\quad R=(B+1)/m .
$$
For the sparse formulas below in either e branch,
take $\eta=(Y-Y_0)/r$ and put
$\ell=L_0=Y_0$. The actual slot recursion is
$$
 \xi=(u^3-\lambda)/r+F,\quad \eta=(L^3-\ell)/r,
 \qquad
 d=\xi^3-[e=1]+r(\eta-e\lambda\xi),\quad
 R=(\eta+e\lambda\xi)^3,
$$
$$
 d_1=d^3+m(R-\lambda d),\qquad
 z=(R+\lambda d)^3+\lambda d_1,
$$
$$
 T=\lambda\frac{(z^9-\lambda)/n^3-d_1^3-\lambda z^3-1}{n}-d_1,
 \qquad L_1=-\lambda((T+1)/m+R).
$$
These equations concern offsets strictly below
729, 2187, 6561, 6561, 2187 in the respective
jets $(\xi,\eta),(d,R),(d_1,z),T,L_1$.
They follow by the unit windows and the sixth proof's
low-coefficient expansion. Positive slots at each scale
are the cutoff minus descending powers of three, by
[the sparse support](../support/README.md) and these
formulas. In particular V vanishes below 1458 once
its constant vanishes.

For precision accounting, index the slots with zero at
the constant. In d the shift by r reads the preceding
slot of $\eta-e\lambda\xi$. In $d_1$ the shift by m
acts the same way. Slot i of T reads
$z_{i+2},(d_1)_{i+1},z_{i+1},(d_1)_i$ in **slot**
indices. Slot i of $L_1$ reads $T_{i+1},R_i$.
The scalar tests in order are $z_0=\lambda$,
$z_1-(d_1)_0=-1$, $T_0=-1$, then $(L_1)_0=1$
when applicable. The needed new constant is
$$
 D_0=[t^0] \left(V/r\right)=-\lambda((L_1)_1+\eta_0).
$$
It uses input only through slot 5 of u,v, offset 726.
The [scanner](sparse.py) generates all 8192 unit histories
there. The slots are independent of the initial zero run.

If $j=-1$ then $h(F)>h(u)$ and the second product
wins. For $j=1$, divide the combination by $r^2$.
The first coefficient at zero becomes
$g\lambda(2D_0-1)$ by the [reusable step](../cost19/README.md#derivatives-at-k--1).
All 1472 remaining representatives give $D_0=1$,
so this coefficient is nonzero. Adding the division
cost 2916 and $h(u)\le1084$ stays within 6919.

## What would close an induction?

The first six input slots decide this last constant,
but do not force it to stay nonzero at arbitrary
lengths. The [extension check](sparse.txt) uses the
same six slots at scales $3^7,3^8$. At the first
scale the constant test still succeeds. At the second
there are eight cases with $D_0=2$, including the
nineteen-unit input `1211111222112211222` after its
g,j pair. This is a realizable failure of the indicated
constant test. It makes no assertion about the later
coefficients or the final endpoint.

The [extension forecast](extension.md) remains open.
In particular a preliminary sign error in the plus
comparison had suggested that sparse slots sufficed.
The corrected formula requires the extra gap and
product checks above. For 29 units one must control
the analogous gaps at 4374 and the product comparison
through 35976, or prove a different sufficient bound.
Neither the unverified 29-unit extrapolation nor a
31-unit counterexample is claimed.

## Replay

The [driver](scan.py) inserts [the new gap tests](next.inc)
into the [degree-814 reduction](../scale13/README.md#reducing-the-zero-prefix-calculation-to-degree-814).
The longest row-13 second value request uses row-11
values only through 454. The first value uses the
previous 572-slot window. No new full rows are needed.
The histogram blocks give the unprefixed control and
all 403 zero-count representatives, with numeric entries
denoting the first positive offset of Z below 1458.
The reported 138632 comparisons count only the refined
plus tests at order 729. Direct ghost controls are
needed for just the two unprefixed products.

Run here with Python 3, C++17, threads and GMP.
Existing complete level-eight rows may be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B algebra.py
python3 -B sparse.py | diff -u sparse.txt -
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
c++ -std=c++17 -O3 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$work/ghost"
python3 -B direct.py "$work/ghost" | diff -u direct.txt -
~~~
