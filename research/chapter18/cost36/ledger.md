# Level 27 · Comparison ledger for 55 units

[Statement and replay](README.md)

## Inherited precision

Shift the [twentieth ledger](../cost33/README.md#inherited-precision)
up one pair. Strip baseline powers, write
$h(F)=\operatorname{ord}\partial F$ for $\partial=t\,d/dt$
and use signs for digits. The digit h beside i is distinct
from the function h.

| Units | Pair | Responses | Baseline degrees |
|---:|---|---|---|
| 37 | | A,B | 774840978,1549681956 |
| 39 | i,h | P,Q | 2324522934,4649045868 |
| 41 | p,q | u,v | 6973568802,13947137604 |
| 43 | g,j | $X_*,Y_*$ | 20920706406,41841412812 |
| 45 | e,f | $A_*,B_*$ | 62762119218,125524238436 |

Use the preceding ledger's names for later rows.
The [last two maps](../compose/README.md) require
$39351848749691-25418658283290=13933190466401<17\cdot847288609443-1$.
Opposite digits vanish. For matches the shifts total
30502389939948 with baseline 6778308875544, leaving 2071149934198.
The ordinary first product ends by
$13117282916566-8472886094430-3389154437772=1255242384364$,
before the other derivative at 1412147682404 or later.
The remaining comparisons use triple weights. Earlier
endpoint bounds grow by at most three and lower bounds of
the form $k3^n-1$ by at least three.

* At $\rho=0$ compare $564859072962+h(D_{49})+3l$
  with the other lower bound
  $\min(1129718145924+3l+h(D_{49}),2259436291848)$.
  Here $D_{49}$ is the first row-49 response and l
  the row-50 delay. Since $h(D_{49})\le418414128124$
  only $l\ge362625577704$ needs testing. For $k=-1$
  use $188286357654+139471376044$. For $k=1$ use
  $3(46490458684-31381059609)<62762119218$,
  $125524238436+46490458684<174339220050$ and
  $9(15496819564-10460353203)<62762119218$.
  The [reverse rule](../delay15/README.md#when-does-the-delay-propagate)
  sends alternating offsets below 120875192568 below
  362625577704. The two preceding offsets 125524238437
  give absolute degree $24\cdot62762119218+1=1506290861233$,
  so $l=h(D_{49})=376572715309$ and
  $564859072962+4\cdot376572715309=2071149934198$.
* Otherwise orient $\rho=1$. For $q=-1$ use
  $1129718145924+h(D_{49})$. At $q=1$ the first
  division leaves 941431788274. At $i=-1$ compare
  $9w-564859072962+188286357654+h(x)$ with
  $376572715308+3w+h(x)$ for $w\le125524238437$
  excluding 125524238436. The earlier hit is by
  892616806669. Use $1129718145924+892616806669<387420489\cdot5227$.
  The mixed derivative starts at least at
  $753145430616+62762119218+94143178826$.
* At $i=1$ the same tests end at $h(D_{49})$
  or $376572715308+h(x)$. Only $k=-1$ remains after
  the next division, with budget 564859072966.

## Stopping at the first delayed pair

Apply the [preceding minus comparison](../cost33/README.md#stopping-at-the-first-delayed-pair).
For $a=-1$ compare $27w-815907549834$, $3w-62762119218$
and $20920706406+w$. The first two add at 31381059609
and 41841412812 is excluded. At $a=f=1$ use
$41841412812+h(X_*)$. For $a=1,f=-1$ the divisions
cost 1673656512480 and the comparison is valid through
33093362511.

For $e=1$ the least first slot of $L=v-gu^2$ is slot four,
$3486784401(1-3^{-4})=3443737680$. Hence
$w=\operatorname{ord}Y_*\ge10331213040$.
The [81st-power comparison](../cost20/algebra.py)
through 24479235342 uses $81w-836828256240$,
$27w-271969183278$ and $3w-20920706406$ against $6973568802+w$.
At 10460353203 the first three agree, with leading sum
divided by the leading trit equal to $\lambda=u_0$.
The tie at 13947137604 is excluded.

At $e=-1$ orient $L_0=1$. At $j=-1$ use
$13947137604+h(u)$. For $j=1$ after the scalar tests
and a further division of cost 13947137604, use
$C\partial u+E\partial v$ with error starting at 13947137604.
Only $D_0=-1$ remains, with $C_0=0,E_0=1$.
Set $b=2324522934$, $M=3b/2=3486784401$, $W=Q-pP^2$.
At offsets $M(1-3^{-i})$ use
$C_i=g\lambda(-D_i-v_i-(g-1)\lambda u_i)$.

### Sparse descent

Use the [closed test](../cost32/README.md#repeated-division-as-an-explicit-test)
with current first input baseline B. At depth j write
$\epsilon=(-1)^j$. If the local second constant w
vanishes, stop dividing and seek a nonzero first
multiplier term before $2B$. Otherwise divide by
$t^{2B}$ exactly when $qw=1$ and $C_1=\epsilon$.
The second multiplier constant then changes to
$-\epsilon$. On failure the first derivative wins.

The driver retains fourteen slots of C, each reading
through slot $i+5$ of twenty. The successive first
derivative bounds are 1721868844, 573956284, 191318764, 63772924, 21257644, 7085884, 2361964, 787324, 262444, 87484, 29164, 9724, 3244, 1084. Each is below its local B and the
respective second derivative lower bound 1937102444, 645700814, 215233604, 71744534, 23914844, 7971614, 2657204, 885734, 295244, 98414, 32804, 10934, 3644, 1214. As in the
preceding proof the cost after an earlier division at
baseline n down to B is $n-3B$. Its error remains at
least $\min(3B+h(P_n),3B+n)$, above the delayed hit
since the earlier input $P_n$ has larger derivative
order. Restoring all divisions gives a bound below
$3b+1721868844<13947137604$ and
$1673656512480+2\cdot13947137604<2071149934198$.

## Independent plus comparison

Use the [preceding plus proof](../cost33/README.md#independent-plus-comparison)
at triple weights. With $r=t^{6973568802}$, $m=r^3$,
$U=Y_*-eX_*^2$, $H=B_*-aA_*^2$, compare
$3w-188286357654$, $9w-753145430616$ and $62762119218+w$
for $w=3\operatorname{ord}H$. The preceding delay
excludes 125524238436. Without cancellation use
$125524238436+125524769877+46490458684=297539466997$.
Only $w=94143178827$ with $\lambda=1$ can cancel.
A positive gap of $Z=H/t^{31381059609}$ below 6973568802
suffices.

* For $f=a$ use $h(A_*)=20920706406+h(X_*)\le36417525970$,
  giving gap at most 5036466361.
* Otherwise orient $U_0=-1,f=1$ with either first
  sign. Now $\operatorname{ord}(H/(mr))=3486784401$.
  At $e=1$ use $3(5165606524-3486784401)<6973568802$.
* At $e=-1$ use the [corrected comparison](../cost20/README.md#recovering-the-gap)
  through 10460352960 with $E_1=(Y_*-X_*^2)/r+\lambda L+\lambda$.
  At $j=-1$ the hit $3h(u)-6973568802\le8523250770$
  differs from 3486784401 and 6973568802. The correction
  has no next term below 9298091736. For $j=1$ we need
  $\operatorname{ord}E_1=3486784401$.
* For $g=-1$ put $J=W/t^{1162261467}$. The [same cancellation](../cost23/README.md#zero-constant-of-v)
  gives $Z=J^{27}+J^9\bmod r$, with gap at most
  $9(1721868844-1162261467)=5036466393$.

For $g=1$ keep the digits through p raw and q normalized.
Set $\sigma=p-Q_0\ne0$, $\ell=P_0$, $\lambda=\sigma\ell$,
$W=\sigma(Q-pP^2)$. Through 1176610374 the [nonzero-sign formula](../cost23/README.md#nonzero-constant-of-v)
for $E_1/t^{2324522934}$ has support only at $3k$
with coefficient
$$
 \lambda W_{774840978+k}+[3\mid k] (W+P^2)_{774840978+k/3}
 +[k=0]\lambda(q-\sigma p).
$$
The target is first nonzero $k=387420489$. For
$0<k\le392203458$ the second summand vanishes by the
next slot at 1033121304.
