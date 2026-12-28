# Level nine · The third sharp endpoint

Base `42fbe51b15cd573f9f7675d1b48250d24b95b954` · [Prediction](prediction.md) · [Finite checks](expected.txt)

For any number of initial zeros followed by nineteen units with
orders $(39366,78732)$, write s for the second leading sign, d for
the last digit and $E=s B_{19}-A_{19}^2$. Then
$$
 d=s\quad\Longleftrightarrow\quad [E]\ne0\text{ in }H^1(C_{101579}).
$$
The inclusive endpoint **101578** is sharp for the trigger and
class. Exactly eight matching words first register there. Take
`2111e212211212` with either unit e, append any unit j, then
four copies of any unit. The [propagation proof](../delay15/README.md)
gives the coefficient and the opposite-digit siblings. This is
a research argument with finite checks, excluding interior zeros.
It does not imply sufficiency at the fourth scale.

## Conventions and inherited bounds

Use $m=729$, $M=t^{2m}$ and $\partial=t\,d/dt$. All letters
below denote responses **divided by their indicated baseline
monomial**. Write $h(F)=\operatorname{ord}\partial F$. Powers
stripped here are all multiples of three.

| Units | Digits just used | First and second | Baseline degrees |
|---:|---|---|---|
| 11 | | x,y | 486,972 |
| 12 | p | H,V | 972,1458 |
| 13 | p,k | D,R | 1458,2916 |
| 14 | i | L | 2916 |
| 15 | i,j | X,W | 4374,8748 |

The [sparse gaps](../support/README.md) give first signs constant
on odd rows and no positive offsets below 162,486,1458 on the
respective odd rows. Write $H=y-px^2$, $L=R-iD^2$,
$\rho=L_0=W_0$. The [level seven](../scale12/README.md) and
[level eight](../scale13/README.md) prefix checks and the
[differential estimates](../differential10/README.md) give
$$
 242\le\delta=h(x)\le364,\quad h(y)\ge404,\quad
 728\le\alpha=h(D)\le1084,\quad h(R)\ge1214.
$$
Consequently $h(H)=\delta$, $h(L)=\alpha$. Also
$2186\le h(X)\le3244$ and $h(W)\ge3644$. Indeed at row 15
the differential lower bounds apply, and appending any pair
giving a matching tie at 17 shifts the row-15 class by 21870
with nonzero multiplier by the [leading map](../compose/README.md).
The required source precision $33863-21870=11993$ is below 12392.
Hence the class of $\rho W-X^2$ has a hit by offset
$33862-21870-8748=3244$, necessarily from X.

For the remaining digits a,b,c,d put
$$
 P=X^2,\quad Y=W-aP,\quad z=\rho-a,\quad s=z-c\ne0,\qquad
 Q=aP^2-bY^2.
$$
The [two maps](../compose/README.md) use intermediate exclusive
cutoff $101579-65610=35969<17\cdot2187-1$. The last multiplier
kills opposite digits. For matching digits the shifts sum to
78732 and the baseline of Q is 17496. It suffices to show
$h(Q)\le5350=101578-96228$. Since
$$
 \partial Q=-a(P+bY)\partial P+bY\partial W,
$$
the case $1+bz\ne0$ ends by offset 3244.

## The delayed first response

Suppose $1+bz=0$. If $\rho=0$, then $a=b$ and $P+bY=bW$.
Write $u=\operatorname{ord}L\le\alpha$. By the
[unit and auxiliary windows](../delay15/README.md),
$$
 X=D^3+M(iD^4-jL^2)+M^2 D^5+O(M^3),\qquad
 W=L^3+jM^2 L^4+O(M^3),\quad
 \partial W=jM^2 L^3\partial L+O(M^4).
$$
Thus $h(P)=1458+\alpha$ and W starts at $3u$. If $u\le936$,
the first product contributes by $1458+1084+3\cdot936=5350$,
strictly before the second. Equality in that estimate would
require $u=936$ and $\alpha=1084$. The check below also
excludes $u=936$.

For $u\ge936$ the finite check leaves exactly two prefixes
through digit i, both with $u=973$. Hence $\alpha=973$ and
$h(Q)=1458+973+2919=5350$. In both cases the eleven-unit
prefix is $P_{11}=P_9 11$ with $P_9=P_7 22$ and
$P_7=$ `2111e21`. Their second signs at 7,9,11 are $+,-,+$.
The fourteen-unit delay is precisely the alternating transition
$D(P_{11})$ of the [delay table](../delay15/README.md).
Reversing twice, order $3889=2916+973$ requires 1297 then
433. Larger delays in this image would require larger earlier
ones. The finite test on **all** tied thirteenth prefixes
excludes both larger delays and any competing history outside
the image. With $z=-a$ the trigger forces $c=d=a$ for a match.

## When W has constant term

Here $a=-\rho$, $b=\rho$. Reverse all signs of the responses
and digits from row 11 if necessary to take $\rho=1$.
This preserves orders by the unit identities. Then
$\partial Q=(W-P)\partial P+(W+P)\partial W$.
If $j=-1$ the leading derivative cancels inside X, so
$h(P)>1458+\alpha$. Since $W-P=O(M)$, the second product
wins at $2916+\alpha$. For $j=1$ set
$$
 J=iD^4-L^2,\quad T=(W-P)/M,\quad
 T=(L-D^2)^3/M+D^3 J+O(M).
$$
The derivative divided by $M^2$ has coefficients C,K on
$\partial D,\partial R$. Through coefficient offsets below 1458,
$$
 C=-iTD^4(D^2+L)+i(W+P)L^3 D,\qquad
 K=-TXL+(W+P)L^3.
$$
Indeed $\partial P/M=-X(iD^3\partial D+L\partial L-MD^4\partial D)$
up to $O(M^2)$, and $\partial L=iD\partial D+\partial R$.
We need a hit by $5350-2916=2434$ after division.

### Case i = 1

Here $R_0=-1$. C has constant $T_0-D_0$. Unless
$(R+D^2)_{486}=D_0$, the answer is $\alpha$. Otherwise
$K_0=1$ and C vanishes below 486, since the next possible
offset after 486 in the cubed input is 648 by sparse support.
At row 11, $H_0=-1$ in this orientation. The row-13 formulas
give $h(R)=972+\delta$ and $\alpha\ge486+\delta$,
strict if $k\ne H_0$, by differentiating
$D=x^3+t^{486}(px^4-kH^2)+O(t^{972})$ (the next terms
have derivative offset at least $972+\delta$). Thus for
$k\ne H_0$ the K term wins.

For $k=H_0$ the finite check finds a hit by **1732** for
every surviving representative. Testing through 1786 requires
C through 1058, K through 572, and derivatives of D,R through
1300,1786. In T the cubed input is needed through
$486+\lfloor1058/3\rfloor=838$. For these requests use the cancellation below with
the [level-eight reduction](../scale13/README.md#reducing-the-zero-prefix-calculation-to-degree-814).
In particular $X=D_0$, $L^3=1$, $W+P=-1$ to the required
coefficient precision.

### Late derivative cancellation

This audit starts at `b98746a55b712f4703c04a29bf02ba478172e737`
with the D8 shifts corrected. It applies also to the scans in
[cost17](../cost17/next.inc), [cost18](../cost18/next.inc)
and [cost19](../cost19/next.inc). Write A,B for the row-11
inputs, X,Y for row 13, $i,j$ for the intervening pair,
$\ell=A_0$, $U=B-iA^2$ and $v=U_0=Y_0$. The reduction
supplies values through 572, $\partial A$ through 652
and $\partial B$ through 814. In particular the missing
or restored cube at 648 does not enter the argument.
Indeed in products through 814 a value later than 572
times a derivative starts no earlier than $573+242=815$.

Write E for any change of $\partial A$ starting at 653.
Row-11 values are constant through 161 by sparse support.
Differentiating the shifted terms $iA^4-jU^2$ and $jU^4$
therefore changes $\partial X,\partial Y$ by
$$
 t^{486}i\ell(1+jv)E,\qquad t^{972}ji\ell v E
$$
through 1300 and 1786 respectively. The higher shift
in X needs at most 328. For the combination
$M\partial X+N\partial Y$, $t^{486}\mid M$, the first
possible error is at $972+653=1625$. The scanner checks
$$
 (1+jv)M_{486+d}+jv N_d=0
 \quad(0\le d\le r-1625)
$$
for every hit r in this range. Thus the entire product
with E vanishes through the reported hit, irrespective
of later unknown digits. Here $M=C,N=K$. The other
scanners use their actual signed multipliers, removing
a common sign when present.

For the remaining users, [cost20](../cost20/README.md)
uses values only, with the first variation vanishing to
the required order. The cost21–23 scan drivers replace
the whole `run` method. The separate [term check](../cost22/term.py)
hits by 1268, below 1625 for a delayed product, and the
undelayed case tests X only through 1084, below $486+653$.
See the [row-19](../cost24/README.md#precision-audit),
[row-21](../cost25/README.md#precision-audit) and
[contact](../contact26/README.md#first-loss) checks
for the longer value and ratio requests. The reproduction
commands in each directory use the same 403 representatives.

### Case i = −1

Here $R_0=H_0=0$. Put $v=\operatorname{ord}H$. The finite
check gives $162\le v\le325$ and **no 324**. Then
$$
 \operatorname{ord}R=3v,\qquad
 \alpha=486+\delta,\qquad h(R)=972+3v+\delta .
$$
For the last equality one needs an extended auxiliary derivative
as detailed below. The other two follow from the row-13 formulas.

With $L=D^2+R$, the coefficient C satisfies
$$
 C= D^4(D^2+L) R^3/M + O(R^2,MR,M^2)
$$
where the error denotes the ideal generated by those three
quantities, interpreted by orders. Indeed the constant and
linear terms in R of
$D^7(D^2+L)(-D^4-L^2)-(L^3+D^6)L^3D$
cancel. For the pure M term set $R=0$. Then
$P=D^6-MD^7+O(M^3)$ and $W=D^6+M^2D^8+O(M^3)$,
with the derivative error of W of order at least $M^4$.
The coefficient of $\partial D$ in the divided expression
vanishes through first order in M. The factor X multiplying
$R^3/M$ also adds an error of order at least $R^3$.
All omitted derivative errors of order $M^2$ after division
are beyond 2434.

Thus C has order $9v-1458$, strictly earlier than all errors.
When $v<324$, the C term wins since
$9v-1458+486+\delta<972+3v+\delta$. When $v=325$,
$K_0=1$ and the K term wins. Both bounds are at most
$972+975+364=2311$. This treats the second potential long
delay separately from the alternating transition.

### The extra derivative precision at row 12

We require $\partial R$ through offset 2311, absolute degree
5227. The exact second unit formula gives the contribution
$k t^{972}H^3\partial H$ at that precision in addition to
the auxiliary derivative. Terms involving the fifth power
or $H^2 V^2$ start at offsets at least
$1944+5v$ and $1944+2v$ respectively. For the latter the
derivative is at least $1944+v+\delta>2311$.

Apply the [differentiated ghost computation](../scale13/README.md#the-surviving-scalar-cost)
to the auxiliary at row 12. The three preceding orders are
at least 486,324,162, so powers through 10,16,32 suffice.
The [scalar certificate](../scale13/verify.py) covers these.
Earlier costs begin at least at $81\cdot108$ and
$189\cdot54$, increasing on each parity. The divided ninth
power is beyond the cutoff. After stripping $t^{2916}$,
the surviving position-zero term and divided cube give
$$
 p t^{1944} x^9\partial x-t^{1458} V^2\partial V.
$$
They cancel through 2311 since $V=x^3+p t^{486}x^4+O(t^{972})$.
This proves the missing derivative equality.

## Replay

Run here with Python 3, C++17 and threads. The temporary rows
occupy about 284 MB. The first command checks the scalar costs.
The next two reuse the complete states through 814, with the
fixed point after 402 zeros. [scan.py](scan.py) retains the
row-11 reduction and substitutes [next.inc](next.inc) for
the later tests. For the 512 nine-unit words per zero count,
all four pairs to eleven units and both p are checked. When
H is delayed the test records v once for both k. Otherwise
both k are visited. The histogram shows v below 400, the
two long u values at 973 and the residual derivative offsets
above 1200. The blocks cover zero count zero and all 403
representatives respectively. The total counts different
tests together, including 541632 v tests and 373178 residual
derivative tests.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B -c 'import runpy; runpy.run_path("../scale13/verify.py")["scalar"]()'
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
~~~
